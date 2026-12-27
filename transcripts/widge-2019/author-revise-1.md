# widge-2019 · author-revise-1 · run 51974866823

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/widge-2019 | head -80; cat transcripts/widge-2019/verifier-1-report.md; ls paper questions transcripts/widge-2019
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48/tool-results/brolr1t9e.txt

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
Sat Dec 26 16:38:54 UTC 2026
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
package.json
paper
papers
pnpm-lock.yaml
[... 466 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 50,
 "limit": 420
}
```

```
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
65	variant. When more sources disagree (the Methods, the analysis code, the
66	stimulus software), the Methods come first, then the paper's analysis code,
67	then other software.
68	
69	### 3. Write the claims file
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c docs/protocol.md; wc -l docs/protocol.md; ls attempts | grep widge; ls attempts/widge* claims/widge* executed/*widge* summaries/*widge* 2>/dev/null; cat entries/widge-2019/entry.yaml entries/widge-2019/README.md; nproc; free -g; df -h . $TMPDIR; which python; python --version
```

```
50016 docs/protocol.md
819 docs/protocol.md
widge-2019-01.yaml
attempts/widge-2019-01.yaml
claims/widge-2019.yaml

executed/widge-2019:
reproduce_widge_2019.ipynb
result.json
schema_version: 1
name: widge-2019
type: reproduction
title: Deep brain stimulation, cognitive control and frontal theta (Widge et al. 2019)
description: Tests the findings of Widge et al. (2019) on OpenNeuro ds001784, which holds the
  Multi-Source Interference Task of 14 people with deep brain stimulation of the internal capsule
  (ON and OFF), the task EEG and MRI of eight of them and resting EEG of five. It covers response
  times and errors, theta power and evoked potentials at the scalp and in 20 cortical labels, and
  their relation to response time and depression scores. The head models of the paper are not
  deposited, so the source analysis uses substitutes made from the deposited MRI. The subjects' own
  picture ratings, the effort task and the epilepsy control data are not in the dataset.
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/widge-2019/afmsit.py
```

```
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
  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption. Source space (oct-6, patch
  statistics) and mesh (ico-4) follow that README; loose 0.2, depth 0.8 and the shrunk covariance follow the Methods.
- source_kernel, template, label_courses: dSPM, SNR 1, normal orientation, mapping to the template with 25 smoothing steps and
  pca_flip (Methods, EEG source localization; code, Primary, cell 7, and Preprocessing, cell 17). fsaverage is not in the
  dataset; its oct-6 points are taken on the deposited registration spheres and its normals as the subjects' mean normals.
- power, lowpass, cluster_test: criterion of fig3c-dbs-theta-aifg-stim and fig4c-dacc-erp-interference. Decimation by 7
  before the wavelets (207 Hz, after the 50 Hz filter) cannot change a result.
- rest_epochs: criterion of figs4b-resting-theta-unchanged (code, figures_02, cell 14).
"""
[... 342 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 469,
 "limit": 351
}
```

````
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
480	4. **Summary.** A table of all claims and outcomes, how the analysis differs
481	   from the paper's, and what was found about the dataset.
482	
483	### 4. Lock, check and run
484	
485	```bash
486	python tools/entry.py lock entries/<name>
487	python tools/entry.py all  entries/<name>    # check, then run from a clean environment
488	```
[... 331 more lines not kept]
````

**Agent calls Bash**

```bash
cat attempts/widge-2019-01.yaml
```

```
<persisted-output>
Output too large (58KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48/tool-results/bys8qscp0.txt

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
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells'][a:b],a):
    print(f"=== [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain'); print('--- out:'); print(''.join(t)[:6000] if t else o.get('output_type'))
E
python $TMPDIR/show.py executed/widge-2019/reproduce_widge_2019.ipynb 0 45 > $TMPDIR/a.txt;python $TMPDIR/show.py executed/widge-2019/reproduce_widge_2019.ipynb 45 200 > $TMPDIR/b.txt; wc -c $TMPDIR/*.txt; cat executed/widge-2019/result.json | head -c 1500
```

```
63441 /tmp/claude-1001/a.txt
 88520 /tmp/claude-1001/b.txt
151961 total
{
 "entry": "widge-2019",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_widge_2019.ipynb",
   "ok": true,
   "seconds": 594,
   "error": null
  }
 ]
}
```

**Agent calls Bash**

```bash
head -c 30000 attempts/widge-2019-01.yaml | tail -c 27500
```

```
est do not (t from -9.19 to -9.82). With ON, 10 of 14 subjects are faster, and two contribute
    the largest changes (sub-09 -233 ms, sub-10 -148 ms). The inverse link gives t = 10.0 for faster responses.
  deviations:
  - Valence and arousal enter the model as the published norms of the pictures, the only ratings in the
    dataset, where the paper uses each subject's own ratings.
  - 3821 trials are kept where the paper keeps 3785, with the outlier rule of the code (Preprocessing,
    cell 1).
- claim: figs1d-no-dbs-interference-interaction
  outcome: reproduced
  notebook: reproduce_widge_2019.ipynb
  output: claim:figs1d-no-dbs-interference-interaction
  notes: The DBS x Interference coefficient is -0.0138 (95% interval -0.0298 to 0.0023, t = -1.68, p =
    0.092), close to the printed t = -1.68, p = 0.093 and interval -0.031 to 0.002. The ON minus OFF difference
    of the means is -34.7 ms in control and -50.5 ms in interference trials. With the inverse link t =
    -1.05, p = 0.29.
  deviations:
  - Valence and arousal enter the model as the published norms of the pictures, the only ratings in the
    dataset, where the paper uses each subject's own ratings.
  - 3821 trials are kept where the paper keeps 3785, with the outlier rule of the code (Preprocessing,
    cell 1).
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 attempts/widge-2019-01.yaml
```

```
the correction (corrected p
    = 0.091 and 0.066).
  deviations:
  - Valence and arousal enter the model as the published norms of the pictures, the only ratings in the
    dataset, where the paper uses each subject's own ratings.
  - 2148 trials of 8 subjects enter, after the behavioral exclusions and the 150 uV rejection. The paper
    does not give its number.
- claim: figs4b-resting-theta-unchanged
  outcome: reproduced
  notebook: reproduce_widge_2019.ipynb
  output: claim:figs4b-resting-theta-unchanged
  notes: With one value per subject the test gives U = 7, one-sided p = 0.148 and two-sided exact p =
    0.310. The paper has U = 5, p = 0.072. The median is -88.69 dB with OFF and -89.71 dB with ON. With
    the epochs of all subjects pooled, the other reading of the Methods, the difference is significant
    (294 and 283 epochs, p = 4e-05), so the absence of a change rests on five values per state.
  deviations:
  - The recordings last 61 to 106 s where the paper says at least 2 min, so 54 to 60 clean epochs are
    used per recording where the paper cut 60.
- claim: figs4c-resting-theta-per-subject
  outcome: not_reproduced
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 30000 $TMPDIR/a.txt
```

```
=== [0] markdown id=cell-000 tags=None
# Reproducing Widge et al. (2019) from OpenNeuro ds001784

Paper: Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019), *Deep brain stimulation of the internal capsule enhances human cognitive control and prefrontal cortex function*, Nature Communications ([doi:10.1038/s41467-019-09557-4](https://doi.org/10.1038/s41467-019-09557-4)).

Dataset: [OpenNeuro ds001784](https://openneuro.org/datasets/ds001784/versions/1.1.2), snapshot 1.1.2 ([doi:10.18112/openneuro.ds001784.v1.1.2](https://doi.org/10.18112/openneuro.ds001784.v1.1.2)). The paper cites the dataset without a version. 1.1.2 is the most recent published snapshot, so it is pinned. The files are read from their versioned addresses into memory.

The claims are those of `claims/widge-2019.yaml`, written from the version of record as served by Europe PMC (PMC6449385), its supplement, and the paper's code at [github.com/mghneurotherapeutics/EMOTE-afMSIT](https://github.com/mghneurotherapeutics/EMOTE-afMSIT), commit 1634712.

Fourteen people with deep brain stimulation (DBS) of the ventral internal capsule did the Multi-Source Interference Task (MSIT) with DBS ON and OFF. The dataset holds the behavior of all 14, the task EEG and MRI of eight and resting EEG of five. The head models of the paper are not deposited, so every claim on the cortical labels rests on substitutes made here from the deposited MRI.

| Claim | Status |
|---|---|
| `fig1c-interference-slows-rt` | tested |
| `fig1d-dbs-speeds-rt` | tested |
| `figs1d-no-dbs-interference-interaction` | tested |
| `results-error-rate-unchanged` | tested |
| `figs1a-valence-effect` | blocked, data missing |
| `figs1b-arousal-effect` | blocked, data missing |
| `figs1c-model-selection` | blocked, data missing |
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 $TMPDIR/a.txt | head -c 29500;
```

```
ring(float_format=lambda v: f"{v:.4g}"))
--- out:
--- identity link, 3821 trials, 14 subjects; seconds for identity, 1/s for inverse
                  coef       se      t         p       lo       hi
Intercept       0.7055  0.03635  19.41 6.722e-84   0.6342   0.7767
interference    0.2239 0.004101  54.59         0   0.2158   0.2319
dbs           -0.03689 0.003892 -9.478 2.589e-21 -0.04452 -0.02926
valence      -0.009718  0.00616 -1.578    0.1146 -0.02179 0.002355
arousal        0.03141  0.00773  4.063 4.838e-05  0.01626  0.04656
trial         -0.04784 0.006698 -7.143 9.138e-13 -0.06097 -0.03472

--- out:
--- inverse link, 3821 trials, 14 subjects; seconds for identity, 1/s for inverse
                 coef       se      t          p       lo       hi
Intercept       1.455  0.05332  27.29 5.713e-164    1.351     1.56
interference  -0.3727 0.006915  -53.9          0  -0.3863  -0.3592
dbs           0.06656 0.006651  10.01  1.419e-23  0.05353   0.0796
valence       0.02966  0.01042  2.848   0.004404 0.009246  0.05008
arousal      -0.05054  0.01328 -3.806  0.0001414 -0.07657 -0.02451
trial          0.0826  0.01147  7.201  5.995e-13  0.06012   0.1051
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59501 $TMPDIR/a.txt; head -c 24000 $TMPDIR/b.txt
```

```
ON, and with OFF it is below zero at three samples (8, 17 and 27 ms, lowest -0.06 dB). The coarser head models give the same picture. Seven of the 8 subjects are above their own baseline on average (0.38 to 3.40 dB) and sub-02 is below (-0.51 dB).
=== [43] markdown id=cell-043 tags=None
### `fig3c-dbs-theta-aifg-stim`

> DBS increased task-evoked theta power in left anterior inferior frontal gyrus for nearly the whole decision period between the MSIT onset and the mean response.

Source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph 1; Figure 3c.
=== [44] code id=cell-044 tags=['claim:fig3c-dbs-theta-aifg-stim']
OWN.update(power="fig3c-dbs-theta-aifg-stim")
def share(c, a, b): return sum(max(0, min(e, b)-max(s, a)) for s, e, m in zip(c.start, c.end, c.mass) if m > 0)/(b-a)
def judge(k, i=0):
    c = sig(k, "dbs", "theta", "stim", AI, i); s = share(c, 0, .727); return s, share(c, 0, rt_mean), "reproduced" if s >= .9 else "partially reproduced" if s > 0 else "not reproduced"
print("main"); show(sig("power", "dbs", "theta", "stim", AI)); print("   share of 0 to 0.727 s, share to the attempt's own mean response, outcome:", judge("power")); print("five seeds:", [(round(judge("power", i)[0], 3), judge("power", i)[2]) for i in range(5)])
for k in VAR["power"]: print(k); show(sig(k, "dbs", "theta", "stim", AI)); print("   ", judge(k))
t, y = curve("power", "stim", AI); w = (t >= 0) & (t <= .727); print("per subject ON - OFF, 0 to 0.727 s, dB:", {s: float((y[(df.subject == s) & (df.dbs == 1)][:, w].mean()-y[(df.subject == s) & (df.dbs == 0)][:, w].mean()).round(2)) for s in A.EEG})
fig, ax = plt.subplots(1, 2, figsize=(12, 3.6), sharey=True)
for a, l, lim in ((ax[0], "stim", (-.65, 1.1)), (ax[1], "resp", (-1, 1))):
    t, y = curve("power", l, AI); b0 = curve("power", "stim", AI); b0 = b0[1][:, (b0[0] >= -.9) & (b0[0] <= -.5)].mean()
    for d, col in ((0, "#2a78b5"), (1, "#c8402f")):
        z = y[df.dbs == d]; m = z.mean(0)-b0; 
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/b.txt | head -c 29500
```

```
| changes of direction 43 | zero crossings 15
ON | range -0.038 to 0.178 dSPM | positive at 89 % of samples | changes of direction 41 | zero crossings 13

--- out:
<Figure size 700x300 with 1 Axes>
=== [66] markdown id=cell-066 tags=None
**Result: Reproduced.** Between the picture onset and 1.4 s after the MSIT onset the mean time course of left aIFG changes direction 43 times with OFF and 41 times with ON, and crosses zero 13 times in each. It ranges from -0.137 to 0.061 dSPM with OFF and from -0.037 to 0.178 with ON, where it is positive at 90% of the samples.
=== [67] markdown id=cell-067 tags=None
### `figs2cd-theta-non-phase-locked`

> Most of the task-related low-frequency power in the source signal was non-phase-locked; the phase-locked part showed very little change.

Source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph 1; Supplementary Figure 2C and 2D.
=== [68] code id=cell-068 tags=['claim:figs2cd-theta-non-phase-locked']
for way in ("mean", "median"):
    t = subj["sub-01"]["phase"][way][0]-.4; P = 10*np.log10(np.array([subj[s]["phase"][way][1] for s in A.EEG]).mean((0, 2))); w = (t >= 0) & (t <= .727)   # subjects and states averaged, then dB
    n, f = P[0][:, w].mean(), P[1][:, w].mean(); print(f"evoked response removed as the {way}: non-phase-locked {n:+.3f} dB, with the evoked response {f:+.3f} dB, phase-locked (difference) {f-n:+.3f} dB")
    print("   per subject (non-phase-locked, phase-locked):", {s: tuple(np.round([(x := 10*np.log10(subj[s]['phase'][way][1].mean(1)))[0][:, w].mean(), (x[1]-x[0])[:, w].mean()], 2).tolist()) for s in A.EEG})
--- out:
evoked response removed as the mean: non-phase-locked +1.121 dB, with the evoked response +1.221 dB, phase-locked (difference) +0.100 dB
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +53501 $TMPDIR/b.txt | head -c 29500
```

```
uced', 'reproduced', 'reproduced']
interference clusters at FCz, uncorrected p:
   FCZ           erp   resp   -708 to  -572 ms  mass   179.1  p 0.011  q 0.017
   FCZ           erp   resp   -539 to  -477 ms  mass    77.7  p 0.128  q 0.128
   FCZ           erp   resp   -462 to  -226 ms  mass   346.7  p 0.000  q 0.000
p of the response-locked clusters under the five seeds: [[0.011, 0.128, 0.0], [0.01, 0.13, 0.0], [0.012, 0.126, 0.001], [0.012, 0.144, 0.0], [0.013, 0.141, 0.0]] | smallest stimulus-locked p: [nan, nan, nan, nan, nan]
largest |t| stimulus-locked: 2.65

=== [97] markdown id=cell-097 tags=None
**Result: Reproduced.** At FCz interference has two response-locked clusters with p < 0.05, both before the response, from -708 to -572 ms (p = 0.011) and -462 to -226 ms (p below 0.001), close to the shading of the paper's figure. No stimulus-locked cluster reaches 50 ms (largest |t| 2.65). The five seeds agree.
=== [98] markdown id=cell-098 tags=None
### `figs5cd-dbs-erp-fcz`

> DBS slightly changed the evoked potential at sensor FCz in both the stimulus-locked and the response-locked analysis.

Source: Supplementary Figure 5C and 5D and legend.
=== [99] code id=cell-099 tags=['claim:figs5cd-dbs-erp-fcz']
OWN.update(fcz="figs5cd-dbs-erp-fcz")
def judge(i): n = sum(len(sig("fcz", "dbs", None, l, None, i, "p")) > 0 for l in ("stim", "resp")); return ["not reproduced", "partially reproduced", "reproduced"][n]
print("five seeds:", [judge(i) for i in range(5)]); c = clusters("fcz"); print("DBS clusters at FCz (positive mass, ON more positive), uncorrected p:"); show(c[c.term == "dbs"]); print("p under the five seeds:", [clusters("fcz", i).query("term == 'dbs' and p < 0.2")[["lock", "p"]].round(3).values.tolist() for i in range(5)])
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +83001 $TMPDIR/b.txt
```

```
data.

| Claim | Outcome | Result |
|---|---|---|
| `fig1c-interference-slows-rt` | Reproduced | interference slows responses by 224 ms |
| `fig1d-dbs-speeds-rt` | Reproduced | responses are 37 ms faster with DBS ON |
| `figs1d-no-dbs-interference-interaction` | Reproduced | no interaction of DBS and trial type |
| `results-error-rate-unchanged` | Reproduced | error rates of 1.74% and 1.69% |
| `figs1a-valence-effect` | Blocked, data missing | valence and response time |
| `figs1b-arousal-effect` | Blocked, data missing | arousal and response time |
| `figs1c-model-selection` | Blocked, data missing | model selection |
| `fig2b-eefrt-press-rate-unchanged` | Blocked, data missing | EEfRT press rate |
| `fig2c-eefrt-choice-rt-slower` | Blocked, data missing | EEfRT choice times |
| `fig2d-eefrt-every-subject-slower` | Blocked, data missing | EEfRT choice times per subject |
| `figs2a-no-practice-effect` | Blocked, data missing | no practice effect in controls |
| `fig3ab-task-theta-peak-fz` | Partially reproduced | theta rises at Fz, with the peak at its neighbours |
| `fig3cd-task-theta-aifg` | Reproduced (assumption) | theta in left aIFG stays above baseline, over all trials |
| `fig3c-dbs-theta-aifg-stim` | Partially reproduced | DBS raises left aIFG theta over part of the decision period |
| `fig3d-dbs-theta-aifg-resp` | Reproduced (seed sensitive) | DBS raises left aIFG theta from -179 to 91 ms around the response |
| `fig3ef-dbs-specific-to-theta` | Partially reproduced | DBS effects are mostly in theta, with more in alpha and beta than in the paper |
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/widge-2019.yaml'))
for c in d['claims']:
    if c.get('criterion') and c['id'] not in ('fig2b-eefrt-press-rate-unchanged','fig2c-eefrt-choice-rt-slower','fig2d-eefrt-every-subject-slower','figs2a-no-practice-effect','figs1a-valence-effect','figs1b-arousal-effect'):
        print('##',c['id']); print(' S:',c['statement'],'\n E:',c.get('expected')); print(' C:',c['criterion'])
E
ls questions/widge* 2>/dev/null; git show --stat HEAD | head -20; git log --oneline | head; grep -n "verifications" -A30 schemas/*.json | head -90; ls ~/.claude 2>/dev/null | head -3; ls entries/widge-2019 -la; ls -la
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/entry.py; grep -n "def \|venv\|environ" tools/entry.py | head -80; lscpu | grep -i "model name"; cat entries/widge-2019/requirements.in; grep -l "verifications:" attempts/*.yaml | head -3; tail -60 transcripts/widge-2019/author-report.md
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48/tool-results/bq1468woh.txt

Preview (first 2KB):
Sat Dec 26 16:39:26 UTC 2026
## fig1c-interference-slows-rt
 S: Cognitive interference slowed response times in the MSIT by 224 ms on average. 
 E: [{'quantity': 'slowing of response time, interference against control', 'value': 224, 'tolerance': 22.4, 'unit': 'ms'}]
 C: The behavioral GLM of the Methods (Statistical analysis, behavior): per-trial response time, gamma distribution, identity link, random intercept for subject, fixed effects interference, DBS (both dummy coded), valence, arousal and trial number within the run, no interaction, all scaled to the 0 to 1 interval. Valence and arousal are the subjects' own ratings (Supplementary Figure 1 legend). Trials left out are missing responses, errors, trials after an error, and outliers under a gamma fitted to each subject's ON and OFF trials together. The Methods define an outlier as "RT likelihood <0.005"; the code (Preprocessing, cell 1) reads this as a cumulative probability below 0.005 or above 0.995, with the gamma's location fixed at 0, and that is used. The paper retains 3785 trials and excludes 247; the attempt reports its own counts beside these. "On average" can be read as (a) the GLM coefficient of interference in ms or (b) the difference of the mean response times of the retained trials. Reproduced when the slowing is within tolerance under either reading and the Wald test of the coefficient has p < 0.05; partially reproduced when the coefficient is positive with p < 0.05 but neither reading is within tolerance. The code's only response-time GLM (figures_01, cell 29, for the AIC plot) uses an inverse link; it is shown as a variant.
## fig1d-dbs-speeds-rt
 S: Subjects responded faster in the MSIT with DBS ON than OFF, by 34 ms on average. 
 E: [{'quantity': 'reduction of r
[... 2 more lines not kept]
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
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48/tool-results/bq1468woh.txt; wc -c $f; head -c 29000 $f | tail -c 26000
```

```
40091 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48/tool-results/bq1468woh.txt
n interference trials, are given either way. The level of the printed interval (-0.031 to 0.002) is not stated.
## results-error-rate-unchanged
 S: The MSIT error rate did not differ between DBS ON (1.74%) and OFF (1.69%). 
 E: [{'quantity': 'error rate, DBS ON', 'value': 1.74, 'tolerance': 0.174, 'unit': 'percent'}, {'quantity': 'error rate, DBS OFF', 'value': 1.69, 'tolerance': 0.169, 'unit': 'percent'}]
 C: The binomial test is not described and is not in the code. The printed rates equal 35 and 34 errors in 2016 trials per state (14 subjects x 144 trials), and an exact one-sided binomial test of 34 in 2016 against the rate 35/2016 gives p = 0.48, so that test is used, with all presented trials as the denominator. The errors counted can be read as (a) wrong responses only or (b) wrong and missed responses (the Methods count missed trials as incorrect in the practice blocks only). Reproduced when, under one reading, both rates are within tolerance and the test has p at or above 0.05; partially reproduced when the test finds no difference but no reading puts both rates within tolerance; not reproduced when the test has p < 0.05. The two-sided test is shown as a variant.
## figs1c-model-selection
 S: Response times were best explained by a model with the main effects of interference, DBS, valence, arousal and trial number and no interaction terms. 
 E: None
 C: Akaike's information criterion of the GLM of fig1c-interference-slows-rt as terms are added in the order of Supplementary Figure 1C (interference, DBS, valence, arousal, trial number, arousal x valence), as in figures_01, cells 28 to 31. The legend says that Arousal x Valence, DBS x Arousal and DBS x Valence raised the criterion, and that DBS x Interference and Arousal x Interference lowered it marginally with confidence intervals that include zero. Reproduced w
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48/tool-results/bq1468woh.txt; tail -c +29001 $f; python - <<'E'
import json,yaml
s=json.load(open([__import__('glob').glob('schemas/attempt*.json')][0][0]))
print(json.dumps(s['properties'].get('verifications'),indent=1))
d=yaml.safe_load(open('attempts/adams-2017-01.yaml')); print(yaml.safe_dump(d['verifications'],width=150)[:5000])
E
```

```
the same trials. A label counts when either time-lock exceeds 0.25; so counted, the figure has five (SFG, pMFG 2, aMFG 2, aIFG and pIFG). The tolerance is one label, a tenth of those tested. The stated direction, more theta with faster responses, is a negative r; in the figure it holds in SFG, aMFG 2 and aIFG, while pMFG 2 and pIFG are positive. Reproduced when the count is within tolerance and r is negative in left aMFG 2 and aIFG in both time-locks; partially reproduced when one of the two holds. The paper gives no p-value here.
## fig5c-theta-madrs-correlation
 S: The DBS-induced theta change in left aIFG correlated with the change in depression score from the pre-implant baseline (r = 0.76). With both changes signed as in Figure 5c, subjects with a larger theta increase had improved less. 
 E: [{'quantity': 'Pearson correlation of the theta change with the MADRS change (now minus baseline)', 'value': 0.76, 'tolerance': 0.076}]
 C: Per subject, the ON minus OFF difference of mean theta power in left aIFG, stimulus-locked (measure of fig3c-dbs-theta-aifg-stim), over the period of the significant DBS clusters, taken as the code takes it, from the start of the first to the end of the last (figures_02, cell 9; the Methods say the integrated height over the cluster period, which differs by a constant factor only). The MADRS change is the score at recording minus baseline (FU and BL in Table 1), so that negative is improvement. Reproduced when Pearson's r is within tolerance and p < 0.05 by Fisher's Z; partially reproduced when r is positive with p < 0.05 but out of tolerance. The p of the t distribution, which the code uses, is shown beside it (both round to 0.03 for r = 0.76 and n = 8). If the attempt finds no significant cluster, the period read from Figure 3c (about -0.02 to 0.77 s from the MSIT onset) is used and stated as an assumption.
## fig5d-theta-response-auc
 S: The DBS-induced theta change separated clinical responders from non-responders with an area unde
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/widge-2019/verifier-1.md | tail -40 | cut -c1-600; grep -n "random_state\|widge" -r .github 2>/dev/null | head; ls executed/widge-2019 -la; which uv; ls ~/.cache/uv 2>/dev/null | head; ls -d executed/*/.venv 2>/dev/null; python -c "import mne; print(mne.__version__)"
```

```
Exit code 1
6. **[does not affect a conclusion]** The EEG regressions use the published norms in place of the subjects' own ratings (`eeg_design`), and section 4 does not say so.
   - Cell 8 reports the missing ratings and cell 19 gives a no-ratings variant for the main response-time model only. There is none for figs1d or the EEG.
   - In the retained trials of the EEG subjects, the norms are uncorrelated with DBS and interference (|r| at most 0.005), so the effect should be small. It could still matter for the borderline results in B4.
   - The valence and arousal terms in cells 31 and 72 do not test the paper's regressors.

7. **[does not affect a conclusion]** The resting-state deviations are not all stated (`rest_epochs`, cell 61).
   - The authors' code applies a projection file where one exists. The snapshot has none, the helper uses the average reference, and the notebook does not mention it.
   - Five of the ten recordings give 54 to 58 epochs, not 60. Recordings last 61 to 106 s where the paper says at least 2 min.
   - This may contribute to figs4c, where small shifts change the counts.

8. **[does not affect a conclusion]** Label and source tests add one to the permutation p-value and sensor tests do not (`cluster_test`, cell 30). This matches the authors' code but is not explained.

9. **[does not affect a conclusion]** The notebook keeps 3821 trials where the paper keeps 3785, and the gap of 36 is unexplained. The outlier variants in cells 19 and 21 keep more trials, not fewer.

10. **[does not affect a conclusion]** `behavior` carries the post-error flag from the last OFF trial to the first ON trial. This marks 2 trials and matches the authors' code.

11. **[does not affect a conclusion]** Two criteria are weak tests.
    - figs2b passes for almost any signed source estimate.
    - figs6 counts correlations above 0.25, which arise by chance in 55% of tests with 8 subjects (cell 85).
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && W= mkdir -p dev cache; uv venv -q --python 3.13 dev/venv && uv pip sync -q --python dev/venv/bin/python $W/entries/widge-2019/requirements.lock.txt && uv pip install -q --python dev/venv/bin/python nbformat pyyaml jsonschema && dev/venv/bin/python -c "import mne,scipy;print(mne.__version__,scipy.__version__)"
cat > dev/common.py <<'E'
import sys,os,time,hashlib
W=' sys.path.insert(0,W+'/entries/widge-2019'); sys.dont_write_bytecode=True
import afmsit as A
C=os.environ.get('TMPDIR','/tmp/claude-1001')+'/cache/'
_r=A.read
def read(n):
    p=C+hashlib.md5(n.encode()).hexdigest()
    if not os.path.exists(p):
        b=_r(n); open(p+'.t%d'%os.getpid(),'wb').write(b); os.rename(p+'.t%d'%os.getpid(),p); return b
    return open(p,'rb').read()
A.read=read
import pickle
def _files(orig=A.files):
    p=C+'files.pkl'
    if os.path.exists(p): return pickle.load(open(p,'rb'))
    f=orig(); pickle.dump(f,open(p,'wb')); return f
A.files=__import__('functools').cache(_files)
E
cat > dev/det.py <<'E'
from common import *; import numpy as np, sys, pickle
t=time.time(); beh=A.behavior(); s='sub-01'
ep=A.stimulus_epochs(s,beh); print('epochs',time.time()-t, float(np.abs(ep['data']).sum()))
m=A.mris(s); S=A.head_surfaces(m,4); M,fit=A.coregister(ep['info'],S); print(M.round(6),fit)
import mne; e=mne.EpochsArray(ep['data'][:,:,(ep['times']>=-.5)&(ep['times']<=0)].astype(float),ep['info'],tmin=-.5)
c=mne.compute_covariance(e,method='shrunk',n_jobs=1); print('cov',np.linalg.norm(c.data),c['method'] if 'method' in c else '', c['loglik'] if 'loglik' in c else '')
print(c.get('shrinkage'),{k:v for k,v in c.items() if k not in('data','names','eig','eigvec','projs')})
E
cd dev; for k in "" Haswell SkylakeX; do echo "== $k"; OPENBLAS_CORETYPE=$k venv/bin/python det.py; done; date -u
```

```
1.13.2 1.18.1
== 
epochs 19.01923131942749 472.30413818359375
[[ 9.96217e-01  7.91900e-02 -3.57940e-02 -4.52000e-04]
 [-8.30220e-02  9.88965e-01 -1.22702e-01  7.45060e-02]
 [ 2.56830e-02  1.25209e-01  9.91798e-01  4.78770e-02]
 [ 0.00000e+00  0.00000e+00  0.00000e+00  1.00000e+00]] {'median': np.float64(2.5315827495935626), 'p90': np.float64(5.096083744169771), 'offset': np.float64(0.03937542797772571), 'pitch': np.float64(7.129498008666239), 'roll': np.float64(-1.7679730320433664), 'yaw': np.float64(-4.6649347078324155), 'n': 229}
cov 4.2975398002329856e-10 shrunk None
None {'dim': 55, 'bads': [], 'nfree': 201101, 'diag': False, 'kind': 1 (FIFFV_MNE_NOISE_COV), 'method': 'shrunk', 'loglik': None, 'estimator': <mne.cov._ShrunkCovariance object at 0x7ff0b02d5fd0>}
== Haswell
epochs 5.19609260559082 472.30413818359375
[[ 9.96217e-01  7.91900e-02 -3.57940e-02 -4.52000e-04]
 [-8.30220e-02  9.88965e-01 -1.22702e-01  7.45060e-02]
 [ 2.56820e-02  1.25209e-01  9.91798e-01  4.78770e-02]
 [ 0.00000e+00  0.00000e+00  0.00000e+00  1.00000e+00]] {'median': np.float64(2.531590334231305), 'p90': np.float64(5.096087889631265), 'offset': np.float64(0.039375366357995864), 'pitch': np.float64(7.129491663340908), 'roll': np.float64(-1.767960563027795), 'yaw': np.float64(-4.664934066758994), 'n': 229}
cov 4.297537928559144e-10 shrunk None
None {'dim': 55, 'bads': [], 'nfree': 201101, 'diag': False, 'kind': 1 (FIFFV_MNE_NOISE_COV), 'method': 'shrunk', 'loglik': None, 'estimator': <mne.cov._ShrunkCovariance object at 0x7fe425511d30>}
== SkylakeX
epochs 5.097375392913818 472.30413818359375
[[ 9.96217e-01  7.91900e-02 -3.57940e-02 -4.52000e-04]
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > stage1.py <<'E'
from common import *; import sys, pickle
s=sys.argv[1]; t=time.time(); beh=A.behavior(); ep=A.stimulus_epochs(s,beh); m=A.mris(s); an=A.anatomy(s)
pickle.dump((ep,m,an),open(C+s+'.pkl','wb'),4); import resource; print(s,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
venv/bin/python -c "
from common import *
A.behavior()"
time (echo sub-01 sub-02 sub-03 sub-04 sub-05 sub-11 sub-13 sub-14 | tr ' ' '\n' | xargs -P3 -I{} venv/bin/python stage1.py {})
```

```
sub-01 17 2.419924
sub-03 28 2.434904
sub-02 30 2.426376
sub-04 30 2.463848
sub-05 28 2.462656
sub-11 27 2.394408
sub-13 28 2.320388
sub-14 29 2.463548

real	1m34.646s
user	1m26.595s
sys	0m21.982s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > stage2.py <<'E'
from common import *; import sys, pickle, numpy as np
s=sys.argv[1]; tag=os.environ['OPENBLAS_CORETYPE']; t=time.time(); ep,m,an=pickle.load(open(C+s+'.pkl','rb')); t1=time.time()
S=A.head_surfaces(m,4); M,fit=A.coregister(ep['info'],S); t2=time.time(); f=A.forward(ep['info'],an['src'],S,M); t3=time.time(); k=A.source_kernels(ep,f,an)[25]; t4=time.time()
pickle.dump((S,M,fit,f['sol']['data'],f['nsource'],k),open(C+f'k-{s}-{tag}.pkl','wb')); print(s,tag,[round(x) for x in (t1-t,t2-t1,t3-t2,t4-t3)])
E
time (for s in 01 02 03 04 05 11 13 14; do for k in Haswell SkylakeX; do echo sub-$s $k; done; done | xargs -P4 -L1 sh -c 'OPENBLAS_CORETYPE=$1 venv/bin/python stage2.py $0')
cat > cmp.py <<'E'
from common import *; import pickle,numpy as np
for s in A.EEG:
    a,b=[pickle.load(open(C+f'k-{s}-{t}.pkl','rb')) for t in('Haswell','SkylakeX')]; r=lambda x,y: np.abs(x-y).max()/np.abs(x).max()
    print(s,'skin',r(a[0]['skin'],b[0]['skin']),'M',np.abs(a[1]-b[1]).max(),'nsrc',a[4],b[4],'fwd',r(a[3],b[3]) if a[4]==b[4] else None,'K',[r(x,y) for x,y in zip(a[5],b[5])], 'rot',round(a[2]['pitch'],2),round(a[2]['roll'],2),round(a[2]['yaw'],2))
E
venv/bin/python cmp.py
```

```
Exit code 1
Segmentation fault (core dumped)
sub-01 SkylakeX [1, 3, 92, 18]
sub-02 SkylakeX [1, 3, 93, 19]
Segmentation fault (core dumped)
Segmentation fault (core dumped)
Segmentation fault (core dumped)
sub-03 SkylakeX [1, 1, 97, 22]
sub-04 SkylakeX [2, 2, 97, 23]
Segmentation fault (core dumped)
Segmentation fault (core dumped)
sub-05 SkylakeX [1, 1, 96, 25]
Segmentation fault (core dumped)
sub-11 SkylakeX [1, 2, 95, 20]
Segmentation fault (core dumped)
sub-13 SkylakeX [1, 1, 85, 14]
sub-14 SkylakeX [1, 2, 87, 15]

real	7m33.273s
user	22m5.435s
[... 6 more lines not kept]
```

**Agent**

Building the fine-mesh forward model takes about 95 s per subject, so I'll use the coarse mesh for the machine comparison and one subject to locate the crash.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -i 's/S=A.head_surfaces(m,4)/S=A.head_surfaces(m,int(os.environ.get("G","3")))/' stage2.py
(echo Haswell; echo Zen; echo SkylakeX; echo Cooperlake) | xargs -P4 -I{} sh -c 'OPENBLAS_CORETYPE={} timeout 100 venv/bin/python -X faulthandler stage2.py sub-13 2>&1 | head -12'; date -u; nproc; lscpu | grep -o "avx512[a-z_0-9]*" | tr '\n' ' '
```

```
Fatal Python error: Segmentation fault

Current thread 0x00007f2e3cc1dbc0 (most recent call first):
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 659 in inv
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/mne/bem.py", line 283 in _fwd_bem_multi_solution
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/mne/bem.py", line 338 in _fwd_bem_linear_collocation_solution
  File "/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/mne/bem.py", line 448 in make_bem_solution
  File "<decorator-gen-69>", line 12 in make_bem_solution
  File "entries/widge-2019/afmsit.py", line 181 in forward
  File "/tmp/claude-1001/dev/stage2.py", line 3 in <module>

Extension modules: numpy._core._multiarray_umath, numpy.linalg._umath_linalg, _cyutility, pandas._libs._cyutility, pandas._libs.tslibs.ccalendar, pandas._libs.tslibs.np_datetime, pandas._libs.tslibs.dtypes, pandas._libs.tslibs.base, pandas._libs.tslibs.nattype, pandas._libs.tslibs.timezones, pandas._libs.properties, pandas._libs.tslibs.fields, pandas._libs.tslibs.timedeltas, pandas._libs.tslibs.tzconversion, pandas._libs.tslibs.timestamps, pandas._libs.tslibs.offsets, pandas._libs.tslibs.strptime, pandas._libs.tslibs.parsing, pandas._libs.tslibs.conversion, pandas._libs.tslibs.period, pandas._libs.tslibs.vectorized, pandas._libs.ops_dispatch, pandas._libs.missing, pandas._libs.hashtable, pandas._libs.algos, pandas._libs.interval, pandas._libs.lib, pandas._libs.ops, pandas._libs.groupby, pandas._libs.hashing, pandas._libs.arrays, numpy.random._common, numpy.random.bit_generator, numpy.random._bounded_integers, numpy.random._pcg64, numpy.random._generator, numpy.random._mt19937, numpy.random._philox, numpy.random._sfc64, numpy.random.mtrand, pandas._libs.tslib, pandas._libs.sparse, pandas._libs.internals, pandas._libs.index, pandas._libs.writers, pandas._libs.join, pandas._libs.indexing, pandas._libs.window.aggregations, pandas._libs.window.indexers, panda
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; ulimit -s; for n in 300 642 1926; do for th in 1 2; do OPENBLAS_CORETYPE=Haswell OPENBLAS_NUM_THREADS=$th timeout 60 venv/bin/python -c "
import numpy as np;x=np.random.default_rng(0).normal(size=($n,$n));y=np.linalg.inv(x);print($n,$th,abs(y@x-np.eye($n)).max())" 2>&1 | tail -1; done; done
venv/bin/python - <<'E'
import pickle,os
C=os.environ['TMPDIR']+'/cache/'
a=pickle.load(open(C+'k-sub-13-SkylakeX.pkl','rb'));b=pickle.load(open(C+'k-sub-13-Cooperlake.pkl','rb')); import numpy as np
print([np.abs(x-y).max() for x,y in zip(a[5],b[5])])
E
sed -n 60,110p dev/venv/lib/python3.13/site-packages/mne/cov.py >/dev/null; grep -n "def _get_ch_whitener\|def _smart_eigh\|rank" venv/lib/python3.13/site-packages/mne/minimum_norm/inverse.py | head -20
```

```
16384
300 2 1.951810781851914e-13
[np.float64(0.0), np.float64(0.0)]
sed: can't read dev/venv/lib/python3.13/site-packages/mne/cov.py: No such file or directory
1704:    rank,
1810:            rank=rank,
1836:    noise_cov = prepare_noise_cov(noise_cov, info, info_picked["ch_names"], rank)
1842:        rank=rank,
1885:    rank=None,
1911:    %(rank_none)s
1981:        rank,
2104:    n_nzero = compute_rank_inverse(inv)
2111:def compute_rank_inverse(inv):
2112:    """Compute the rank of a linear inverse operator (MNE, dSPM, etc.).
2121:    rank : int
2122:        The rank of the inverse operator.
2127:        rank = np.sum(eig > 0)
2130:        rank = inv["noise_cov"]["dim"] - ncomp
2131:    return rank
2216:    n_ch_eff = compute_rank_inverse(inv)
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for k in Sandybridge Nehalem Prescott; do OPENBLAS_CORETYPE=$k OPENBLAS_NUM_THREADS=1 timeout 60 venv/bin/python -c "
import numpy as np;x=np.random.default_rng(0).normal(size=(1000,1000));y=np.linalg.inv(x);print('$k',abs(y@x-np.eye(1000)).max())" 2>&1 | tail -1; done
echo "01 02 03 04 05 11 13 14" | tr ' ' '\n' | sed 's/^/sub-/;s/$/ SkylakeX/' > jobs; for s in 02 04 13; do echo sub-$s Sandybridge; done >> jobs
sed -i '/sub-13 SkylakeX/d' jobs; time xargs -P4 -L1 sh -c 'OPENBLAS_CORETYPE=$1 venv/bin/python stage2.py $0 2>&1 | tail -1' < jobs
```

```
Sandybridge 3.870306852782335e-13
Nehalem 3.7675418340654687e-13
Prescott 4.286293542321573e-13
sub-03 SkylakeX [0, 1, 9, 23]
sub-04 SkylakeX [0, 1, 9, 24]
sub-01 SkylakeX [3, 2, 11, 21]
sub-02 SkylakeX [3, 2, 11, 23]
sub-11 SkylakeX [1, 1, 10, 21]
sub-05 SkylakeX [1, 1, 10, 22]
sub-14 SkylakeX [1, 1, 10, 20]
sub-02 Sandybridge [1, 2, 12, 21]
sub-13 Sandybridge [1, 1, 8, 14]
sub-04 Sandybridge [1, 1, 8, 17]

real	1m47.128s
user	5m43.615s
sys	0m19.462s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > cmp.py <<'E'
from common import *; import pickle,numpy as np
for s in ('sub-02','sub-04','sub-13'):
    a,b=[pickle.load(open(C+f'k-{s}-{t}.pkl','rb')) for t in('Sandybridge','SkylakeX')]; r=lambda x,y: np.abs(x-y).max()/np.abs(x).max()
    print(s,'skin',r(a[0]['skin'],b[0]['skin']),'M',np.abs(a[1]-b[1]).max(),'nsrc',a[4],b[4],'fwd',r(a[3],b[3]) if a[4]==b[4] else None,'K',[float(r(x,y)) for x,y in zip(a[5],b[5])])
E
venv/bin/python cmp.py
```

```
sub-02 skin 0.0 M 1.3868978750858352e-07 nsrc 8189 8189 fwd 2.0987915184128748e-07 K [0.0001631096132098739, 0.0001503252587999511]
sub-04 skin 0.0 M 6.267937963100323e-08 nsrc 8188 8188 fwd 1.1799843187506778e-07 K [0.00017651659210142975, 0.00021634634731792113]
sub-13 skin 0.0 M 6.938500155651006e-06 nsrc 8151 8151 fwd 2.453498992975099e-05 K [0.0006503179054845013, 0.0007271158385938468]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > stage3.py <<'E'
from common import *; import sys, pickle, numpy as np, mne
s=sys.argv[1]; tag=os.environ['OPENBLAS_CORETYPE']; ep,m,an=pickle.load(open(C+s+'.pkl','rb'))
S=A.head_surfaces(m,3); _,M,fit,_,_,_=pickle.load(open(C+f'k-{s}-SkylakeX.pkl','rb'))
f=A.forward(ep['info'],an['src'],S,M); t=ep['times']; q=(t>=-.5)&(t<=0)
e=mne.EpochsArray(ep['data'][:,:,q].astype(float),ep['info'],tmin=-.5); D=e.get_data(); D-=D.mean(2,keepdims=True)
cov=mne.compute_covariance(e,method='shrunk',n_jobs=1); emp=mne.compute_covariance(e,method='empirical',n_jobs=1)
inv=mne.minimum_norm.make_inverse_operator(ep['info'],f,cov,loose=.2,depth=.8)
pickle.dump(dict(fwd=f['sol']['data'],cov=cov.data,emp=emp.data,eig=np.sort(np.linalg.eigvalsh(cov.data)),eigw=inv['noise_cov']['eig'],sing=inv['sing'],n=emp['nfree']),open(C+f's3-{s}-{tag}.pkl','wb'))
E
for s in 02 13; do for k in Sandybridge SkylakeX; do echo sub-$s $k; done; done | xargs -P4 -L1 sh -c 'OPENBLAS_CORETYPE=$1 venv/bin/python stage3.py $0 2>&1 | tail -1'
venv/bin/python - <<'E'
import pickle,os,numpy as np
C=os.environ['TMPDIR']+'/cache/'
for s in('sub-02','sub-13'):
    a,b=[pickle.load(open(C+f's3-{s}-{t}.pkl','rb')) for t in('Sandybridge','SkylakeX')]
    print(s,{k:float(np.abs(a[k]-b[k]).max()/np.abs(a[k]).max()) for k in a}); print(a['eig'][:6],a['eig'][-1]); print(b['eig'][:6]); print(a['eigw'][:5],a['sing'][-3:]); print(b['eigw'][:5])
E
```

```
sub-02 {'fwd': 3.178528983375974e-14, 'cov': 3.4156449997614894e-07, 'emp': 1.8786452264179234e-15, 'eig': 1.0746374440359456e-07, 'eigw': 1.0746374564274887e-07, 'sing': 3.666969524190532e-05, 'n': 0.0}
[-9.86037581e-27 -3.70684401e-27  1.68342350e-26  9.60115719e-14
  1.14854026e-13  1.41164882e-13] 3.337681623524127e-10
[-3.77372012e-27  4.47201624e-27  8.35669075e-26  9.59757039e-14
  1.14818158e-13  1.41129014e-13]
[0.00000000e+00 0.00000000e+00 0.00000000e+00 9.60115719e-14
 1.14854026e-13] [4.38174252e-16 3.98593583e-16 1.20529288e-17]
[0.00000000e+00 0.00000000e+00 0.00000000e+00 9.59757039e-14
 1.14818158e-13]
sub-13 {'fwd': 5.6547434862962154e-14, 'cov': 1.0766044949770593e-06, 'emp': 2.265141398825567e-15, 'eig': 2.362199850871858e-07, 'eigw': 2.362199841130112e-07, 'sing': 0.00012810235668542675, 'n': 0.0}
[1.56506082e-26 2.71620712e-26 6.60313370e-14 6.96362429e-14
 7.91389197e-14 9.10573916e-14] 4.2455458614184177e-10
[-3.07670080e-26 -3.11278662e-27  6.59310487e-14  6.95359547e-14
  7.90386314e-14  9.09571033e-14]
[0.00000000e+00 0.00000000e+00 6.60313370e-14 6.96362429e-14
 7.91389197e-14] [3.04206167e-02 4.52138247e-16 1.06326984e-17]
[0.00000000e+00 0.00000000e+00 6.59310487e-14 6.95359547e-14
 7.90386314e-14]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; F=venv/lib/python3.13/site-packages/mne/cov.py; grep -n '"shrunk"' $F | head; grep -n "class _ShrunkCovariance" -A45 $F; grep -n 'method_ == "shrunk"\|this_method == "shrunk"\|elif method_ == "shrunk"' -A28 $F
```

```
810:        "shrunk",
825:        "shrunk": {
854:        method = ["shrunk", "diagonal_fixed", "empirical", "factor_analysis"]
1424:            elif method_ == "shrunk":
1688:class _ShrunkCovariance(_EstimatorMixin):
1689-    """Aux class."""
1690-
1691-    def __init__(self, store_precision, assume_centered, shrinkage=0.1):
1692-        self.store_precision = store_precision
1693-        self.assume_centered = assume_centered
1694-        self.shrinkage = shrinkage
1695-
1696-    def fit(self, X):
1697-        """Fit covariance model with oracle shrinkage regularization."""
1698-        from sklearn.covariance import shrunk_covariance
1699-
1700-        self.estimator_ = EmpiricalCovariance(
1701-            store_precision=self.store_precision, assume_centered=self.assume_centered
1702-        )
1703-
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n 1290,1424p venv/lib/python3.13/site-packages/mne/cov.py; cat > cov.py <<'E'
from common import *; import sys, pickle, numpy as np, mne
import sklearn.model_selection as ms
s=sys.argv[1]; ep,m,an=pickle.load(open(C+s+'.pkl','rb')); t=ep['times']; q=(t>=-.5)&(t<=0)
O=ms.GridSearchCV
class G(O):
    def fit(self,X,*a,**k):
        r=super().fit(X,*a,**k); print(os.environ['OPENBLAS_CORETYPE'],X.shape,X.dtype,repr(self.best_estimator_.shrinkage),repr(np.trace(X.T@X)/X.shape[0]/X.shape[1]),np.round(self.cv_results_['mean_test_score'][:4],6),np.sort(np.linalg.eigvalsh(X.T@X/len(X)))[:3]); return r
ms.GridSearchCV=G
e=mne.EpochsArray(ep['data'][:,:,q].astype(float),ep['info'],tmin=-.5); mne.compute_covariance(e,method='shrunk',n_jobs=1)
E
for k in Sandybridge SkylakeX; do echo $k; done | xargs -P2 -I{} sh -c 'OPENBLAS_CORETYPE={} venv/bin/python cov.py sub-13'
```

```
eigvec = eigvec.conj().T
    return eig, eigvec


@verbose
def _compute_rank_raw_array(
    data, info, rank, scalings, *, log_ch_type=None, on_few_samples="warn", verbose=None
):
    from .io import RawArray

    return _compute_rank(
        RawArray(data, info, copy="auto", verbose=_verbose_safe_false()),
        rank,
        scalings,
        info,
        log_ch_type=log_ch_type,
        on_few_samples=on_few_samples,
    )


[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cp $OLDPWD/entries/widge-2019/afmsit.py old_afmsit.py 2>/dev/null || cp entries/widge-2019/afmsit.py old_afmsit.py
cat > cov2.py <<'E'
from common import *; import sys, pickle, numpy as np, mne
def shrunk(ep,folds=3):
    t=ep['times']; m=(t>=-.5)&(t<=0); x=ep['data'][:,:,m].astype(float); X=x.transpose(0,2,1).reshape(-1,x.shape[1]); n=len(X)
    w,U=np.linalg.eigh(X.T@X/n); U=U[:,w>1e-9*w[-1]]; Z=X@U; r=U.shape[1]; cut=np.array_split(np.arange(n),folds); G=[Z[c].T@Z[c] for c in cut]
    def shr(C,a): return (1-a)*C+a*np.trace(C)/r*np.eye(r)
    best=[]
    for a in np.logspace(-4,0,30):
        q=0
        for i in range(folds):
            S=shr(sum(G[j] for j in range(folds) if j!=i)/(n-len(cut[i])),a); q-=np.linalg.slogdet(S)[1]+np.trace(np.linalg.solve(S,G[i]/len(cut[i])))
        best.append(q)
    a=np.logspace(-4,0,30)[int(np.argmax(best))]; return U@shr(sum(G)/n,a)@U.T,a,r,n
for s in sys.argv[1:]:
    ep,m,an=pickle.load(open(C+s+'.pkl','rb')); t0=time.time(); c,a,r,n=shrunk(ep); t1=time.time()
    e=mne.EpochsArray(ep['data'][:,:,(ep['times']>=-.5)&(ep['times']<=0)].astype(float),ep['info'],tmin=-.5); o=mne.compute_covariance(e,method='shrunk',n_jobs=1); t2=time.time()
    print(os.environ.get('OPENBLAS_CORETYPE'),s,'shrink',a,'rank',r,'n',n,o['nfree'],repr(np.linalg.norm(c)),'rel to mne',np.abs(c-o.data).max()/np.abs(c).max(),'eig',np.linalg.eigvalsh(c)[-r:][:2],np.linalg.eigvalsh(o.data)[-r:][:2],'sec',round(t1-t0,1),round(t2-t1,1))
E
(echo sub-13 SkylakeX;echo sub-13 Sandybridge;echo sub-02 SkylakeX;echo sub-02 Sandybridge) | xargs -P4 -L1 sh -c 'OPENBLAS_CORETYPE=$1 venv/bin/python cov2.py $0'
```

```
SkylakeX sub-13 shrink 0.0004893900918477494 rank 48 n 188034 188033 np.float64(6.668817484254882e-10) rel to mne 0.0003074159423307041 eig [7.9096765e-14 8.2700248e-14] [6.59310487e-14 6.95359547e-14] sec 0.2 9.3
Sandybridge sub-13 shrink 0.0004893900918477494 rank 48 n 188034 188033 np.float64(6.668817484254883e-10) rel to mne 0.00030795391647426564 eig [7.9096765e-14 8.2700248e-14] [6.60313370e-14 6.96362429e-14] sec 0.2 9.9
SkylakeX sub-02 shrink 0.008531678524172805 rank 55 n 182226 182225 np.float64(4.4237892084516365e-10) rel to mne 0.007018667267071935 eig [2.98422292e-13 3.17105754e-13] [9.59757039e-14 1.14818158e-13] sec 0.3 10.3
Sandybridge sub-02 shrink 0.008531678524172805 rank 55 n 182226 182225 np.float64(4.423789208451638e-10) rel to mne 0.007018928176384169 eig [2.98422292e-13 3.17105754e-13] [9.60115719e-14 1.14854026e-13] sec 0.3 10.6
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/mne012 && cd $TMPDIR/mne012 && U=$(curl -s https://pypi.org/pypi/mne/0.12.0/json | python -I -c "import json,sys;print([u['url'] for u in json.load(sys.stdin)['urls'] if u['packagetype']=='sdist'][0])"); echo $U; curl -sL $U -o m.tgz; tar xzf m.tgz --wildcards '*/mne/cov.py'; F=$(ls */mne/cov.py); grep -n "def _compute_covariance_auto" -A110 $F; grep -n "class ShrunkCovariance\|class _ShrunkCovariance" -A60 $F | head -75; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  F="paper/10.1038-s41467-019-09557-4.txt"; grep -n -i "covariance\|shrunk\|regulariz" "$F" | cut -c1-900; grep -n -i "EEG preprocessing" -A12 "$F" | cut -c1-2500 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit1.py <<'E'
p='entries/widge-2019/afmsit.py'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# registration: same numbers on every machine; options for variants
r('def head_surfaces(m,grade=4):','def head_surfaces(m,grade=4,skull=(2.,8.),scalp=.2):')
r('''    skin=last(tv>np.maximum(.2*ref,2*bg))
    inner=brain+2.; skin=np.clip(skin,inner+5,inner+28); skin=_relax(skin,tris,3); skin=np.maximum(skin,inner+6)
    outer=np.minimum(inner+6,skin-2.5)''','''    skin=last(tv>np.maximum(scalp*ref,2*bg)); thick=skull[1]-skull[0]
    inner=brain+skull[0]; skin=np.clip(skin,inner+5,inner+28); skin=_relax(skin,tris,3); skin=np.maximum(skin,inner+6)
    outer=np.minimum(inner+thick,skin-2.5)''')
r('x0=np.r_[pitch,0,0,0,0,0,.3]; o=least_squares(f,x0,loss="soft_l1",f_scale=2.,','x0=np.r_[pitch,0,0,0,0,0,.3]; o=least_squares(f,x0,loss="soft_l1",f_scale=2.,ftol=1e-10,xtol=1e-10,gtol=1e-10,')
r('if best is None or o.cost<best.cost: best=o\n    x=best.x;','if best is None or o.cost<best.cost-1e-6: best=o\n    x=best.x.round(4);')
r('def source_kernels(ep,fwd,anat,smooths=(25,)):','''def shrunk_covariance(ep,space="channels"):
    """The "shrunk" noise covariance (Methods) from -0.5 to 0 s: the shrinkage of largest likelihood on three contiguous folds, out of 30 from 1e-4 to 1.
    "channels" shrinks over all channels, as MNE-Python 0.12 (the paper's version) does; "rank" within the space the projections leave. MNE-Python 1.13
    is not used for this: with data of reduced rank it repeats a component, and its result differs between processors."""
    t=ep["times"]; x=ep["data"][:,:,(t>=-.5)&(t<=0)].astype(float); X=x.transpose(0,2,1).reshape(-1,x.shape[1]); n=len(X); w,U=np.linalg.eigh(X.T@X/n); U=U[:,w>1e-9*w[-1]]
    if space=="rank": X=X@U
    p=X.shape[1]; cut=np.array_split(np.arange(n),3); G=[X[c].T@X[c] for c in cut]; grid=np.logspace(-4,0,30); shr=lambda C,a:(1-a)*C+a*np.trace(C)/p*np.eye(p); L=[]
    for a in grid:
        S=[shr((sum(G)-g)/(n-len(c)),a) for g,c in zip(G,cut)]; L.append(-sum(np.linalg.slogdet(s)[1]+np.trace(np.linalg.solve(s,g/len(c))) for s,g,c in zip(S,G,cut)))
    a=grid[int(np.argmax(L))]; C=shr(sum(G)/n,a); C=U@C@U.T if space=="rank" else U@(U.T@C@U)@U.T     # the projections leave no noise outside their space
    return mne.Covariance((C+C.T)/2,ep["info"]["ch_names"],[],ep["info"]["projs"],n-1),float(a)
def source_kernels(ep,fwd,anat,smooths=(25,),space="channels"):''')
r('''    info=ep["info"]; t=ep["times"]; m=(t>=-.5)&(t<=0); mn=mne.minimum_norm
    e=mne.EpochsArray(ep["data"][:,:,m].astype(float),info,tmin=-.5)
    cov=mne.compute_covariance(e,method="shrunk",n_jobs=1); inv=''','''    info=ep["info"]; mn=mne.minimum_norm; cov,_=shrunk_covariance(ep,space); inv=''')
open(p,'w').write(s)
E
cd $TMPDIR/dev && python edit1.py && cat > t1.py <<'E'
from common import *; import sys,pickle,numpy as np,mne
s=sys.argv[1]; tag=os.environ['OPENBLAS_CORETYPE']; ep,m,an=pickle.load(open(C+s+'.pkl','rb')); S=A.head_surfaces(m,3); t=time.time(); M,fit=A.coregister(ep['info'],S); t1=time.time(); f=A.forward(ep['info'],an['src'],S,M); t2=time.time(); k={}
for sp in('channels','rank'): k[sp]=A.source_kernels(ep,f,an,space=sp)[25]
o=pickle.load(open(C+f'k-{s}-SkylakeX.pkl','rb')); q=np.concatenate; rr=lambda a,b: [float(np.corrcoef(q(a).ravel(),q(b).ravel())[0,1].round(5)),float((np.linalg.norm(q(a))/np.linalg.norm(q(b))).round(4))]
print(s,tag,'shrink',A.shrunk_covariance(ep)[1],A.shrunk_covariance(ep,'rank')[1],'vs MNE1.13 (r, norm ratio): channels',rr(k['channels'],o[5]),'rank',rr(k['rank'],o[5]),'sec',round(t1-t),round(t2-t1),round(time.time()-t2),flush=True)
pickle.dump((M,k),open(C+f't1-{s}-{tag}.pkl','wb'))
E
(for s in 01 02 03 04 05 11 13 14; do echo sub-$s SkylakeX; done; echo sub-02 Sandybridge; echo sub-13 Sandybridge) > jobs; time xargs -P4 -L1 sh -c 'OPENBLAS_CORETYPE=$1 venv/bin/python t1.py $0 2>&1 | tail -3' < jobs
venv/bin/python - <<'E'
import pickle,os,numpy as np
C=os.environ['TMPDIR']+'/cache/'
for s in('sub-02','sub-13'):
    a,b=[pickle.load(open(C+f't1-{s}-{t}.pkl','rb')) for t in('Sandybridge','SkylakeX')]; print(s,np.abs(a[0]-b[0]).max(),[float(np.abs(x-y).max()/np.abs(x).max()) for x,y in zip(a[1]['channels'],b[1]['channels'])])
E
```

```
sub-01 SkylakeX shrink 0.0001 0.0017433288221999873 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0002] rank [0.99839, 0.9156] sec 0 11 24
sub-03 SkylakeX shrink 0.0001 0.0017433288221999873 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0004] rank [0.9961, 0.8857] sec 2 11 26
sub-04 SkylakeX shrink 0.0001 0.0012689610031679222 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0002] rank [0.99822, 0.9096] sec 1 11 27
sub-02 SkylakeX shrink 0.0001 0.008531678524172805 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0001] rank [0.97251, 0.7113] sec 2 11 29
sub-05 SkylakeX shrink 0.0001 0.0006723357536499335 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0003] rank [0.99928, 0.9393] sec 0 11 26
sub-11 SkylakeX shrink 0.0001 0.0003562247890262444 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0025] rank [0.99925, 0.9257] sec 2 10 23
sub-13 SkylakeX shrink 0.0001 0.0004893900918477494 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0003] rank [0.99935, 0.9184] sec 0 10 25
sub-14 SkylakeX shrink 0.0001 0.008531678524172805 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0002] rank [0.98418, 0.7909] sec 2 10 23
sub-13 Sandybridge shrink 0.0001 0.0004893900918477494 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0003] rank [0.99935, 0.9184] sec 0 7 17
sub-02 Sandybridge shrink 0.0001 0.008531678524172805 vs MNE1.13 (r, norm ratio): channels [1.0, 1.0001] rank [0.97251, 0.7113] sec 1 7 20

real	1m58.845s
user	6m25.048s
sys	0m17.427s
sub-02 2.168404344971009e-19 [2.3734829700227187e-12, 2.4712433523247243e-12]
sub-13 0.0 [3.3879455613797036e-12, 3.1519008258709004e-12]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > reg.py <<'E'
from common import *; import pickle,numpy as np
from scipy.spatial.transform import Rotation as R
P={};N={};S={};Mx={}
for s in A.EEG:
    M,k=pickle.load(open(C+f't1-{s}-SkylakeX.pkl','rb')); ep,m,an=pickle.load(open(C+s+'.pkl','rb')); S[s]=A.head_surfaces(m,3); I=ep['info']; N[s]=I['ch_names']; e=np.array([c['loc'][:3] for c in I['chs']]); P[s]=dict(zip(N[s],((M[:3,:3]@e.T).T+M[:3,3])*1e3)); Mx[s]=(ep['info'],m)
    c=S[s]['center']; print(s,{q:P[s][q].round().astype(int).tolist() for q in('FZ','CZ','OZ') if q in P[s]}, 'brain box centre',c.round().tolist(),'elec-scalp mm fz/cz/oz')
pickle.dump((P,S),open(C+'reg.pkl','wb'))
D={s:{n:(p-S[s]['center'])/np.linalg.norm(p-S[s]['center']) for n,p in P[s].items()} for s in A.EEG}
for s in A.EEG:
    o=[q for q in A.EEG if q!=s]; ch=[n for n in N[s] if sum(n in D[q] for q in o)>=5]; ref=np.array([np.mean([D[q][n] for q in o if n in D[q]],0) for n in ch]); ref/=np.linalg.norm(ref,axis=1)[:,None]; x=np.array([D[s][n] for n in ch])
    rot,_=R.align_vectors(ref,x); v=np.rad2deg(rot.as_rotvec()); print(s,'rotation to the others mean (deg: about x pitch, y roll, z yaw)',v.round(1),'total',np.linalg.norm(v).round(1),'residual deg',np.rad2deg(np.arccos(np.clip((rot.apply(x)*ref).sum(1),-1,1))).mean().round(1))
E
venv/bin/python reg.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > prof.py <<'E'
from common import *; import pickle,numpy as np
ep,m,an=pickle.load(open(C+'sub-13.pkl','rb')); M,k=pickle.load(open(C+'t1-sub-13-SkylakeX.pkl','rb')); S=A.head_surfaces(m,3); an2=an
t=time.time(); D=A._smoother(an['src'][0],25,an['src'][0]['vertno'][an['pts'][0]]); print('smoother one hemi',time.time()-t)
R,_=A.response_epochs(ep)
tm=[(int(r.endswith('rh')),np.flatnonzero(an['member'][r]),np.ones(an['member'][r].sum())) for r in A.ROIS]; ops=[(k['channels'][h][ix].astype(float),f) for h,ix,f in tm]
t=time.time(); Y=A.label_courses(ep['data'],ops); Yr=A.label_courses(R,ops); print('courses',time.time()-t); t=time.time(); p=[A.power(Y[:,j],Yr[:,j],ep['trials']) for j in range(4)]; print('power 4 labels',time.time()-t); t=time.time(); l=A.lowpass(Y,Yr); print('lowpass',time.time()-t, sum(v[1].nbytes for v in l.values())/1e6)
E
venv/bin/python prof.py
```

```
sub-01 {'FZ': [-4, -5, 135], 'CZ': [0, -73, 122], 'OZ': [2, -134, 13]} brain box centre [0.0, -16.0, 40.0] elec-scalp mm fz/cz/oz
sub-02 {'FZ': [5, 32, 99], 'CZ': [5, -32, 106], 'OZ': [4, -115, 17]} brain box centre [2.0, -12.0, -0.0] elec-scalp mm fz/cz/oz
sub-03 {'FZ': [3, 33, 91], 'CZ': [5, -36, 95], 'OZ': [-2, -115, 3]} brain box centre [2.0, -4.0, 2.0] elec-scalp mm fz/cz/oz
sub-04 {'FZ': [4, 35, 82], 'CZ': [0, -31, 90], 'OZ': [-6, -126, 9]} brain box centre [0.0, -17.0, -5.0] elec-scalp mm fz/cz/oz
sub-05 {'FZ': [-9, 17, 89], 'CZ': [6, -48, 90], 'OZ': [16, -122, -8]} brain box centre [2.0, -19.0, -3.0] elec-scalp mm fz/cz/oz
sub-11 {'FZ': [1, 43, 91], 'CZ': [8, -19, 96], 'OZ': [11, -98, 15]} brain box centre [0.0, 3.0, 8.0] elec-scalp mm fz/cz/oz
sub-13 {'FZ': [-2, 53, 79], 'CZ': [0, -1, 105], 'OZ': [2, -100, 48]} brain box centre [2.0, -6.0, 31.0] elec-scalp mm fz/cz/oz
sub-14 {'FZ': [10, 62, 80], 'CZ': [12, -1, 95], 'OZ': [-3, -92, 25]} brain box centre [0.0, 4.0, 6.0] elec-scalp mm fz/cz/oz
sub-01 rotation to the others mean (deg: about x pitch, y roll, z yaw) [-21.5   2.9   0.2] total 21.7 residual deg 4.7
sub-02 rotation to the others mean (deg: about x pitch, y roll, z yaw) [ 2.9 -2.4 -1.2] total 3.9 residual deg 7.4
sub-03 rotation to the others mean (deg: about x pitch, y roll, z yaw) [-4.8 -1.   3.3] total 5.9 residual deg 2.6
sub-04 rotation to the others mean (deg: about x pitch, y roll, z yaw) [5.  2.1 5.8] total 8.0 residual deg 1.6
sub-05 rotation to the others mean (deg: about x pitch, y roll, z yaw) [-6.3  1.8 -8.4] total 10.7 residual deg 2.2
sub-11 rotation to the others mean (deg: about x pitch, y roll, z yaw) [-0.4 -2.3 -4.1] total 4.8 residual deg 1.9
sub-13 rotation to the others mean (deg: about x pitch, y roll, z yaw) [16.   3.7  1.1] total 16.5 residual deg 8.8
sub-14 rotation to the others mean (deg: about x pitch, y roll, z yaw) [10.7 -4.2  3.6] total 12.1 residual deg 3.6
Shell cwd was reset to
```

```
smoother one hemi 4.002877950668335
courses 2.9785358905792236
power 4 labels 0.8975741863250732
lowpass 2.123157024383545 45.08672
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > reg2.py <<'E'
from common import *; import pickle,numpy as np
P,S=pickle.load(open(C+'reg.pkl','rb')); X={}
for s in A.EEG:
    ep,m,an=pickle.load(open(C+s+'.pkl','rb')); X[s]=np.concatenate([h['rr'][h['vertno']][q] for h,q in zip(an['src'],an['pts'])])*1e3
pickle.dump(X,open(C+'cx.pkl','wb'))
def sim(a,b):
    ca,cb=a.mean(0),b.mean(0); U,d,V=np.linalg.svd((a-ca).T@(b-cb)); R=(U@np.diag([1,1,np.sign(np.linalg.det(U@V))])@V).T; k=((b-cb)*((a-ca)@R.T)).sum()/((a-ca)**2).sum(); return lambda p:(p-ca)@R.T*k+cb,R,k
ref=X['sub-04']
for _ in range(10): ref=np.mean([sim(X[s],ref)[0](X[s]) for s in A.EEG],0)
from scipy.spatial.transform import Rotation as Ro
E={}
for s in A.EEG:
    f,R,k=sim(X[s],ref); E[s]={n:f(np.array(p)[None])[0] for n,p in P[s].items()}; print(s,'pose deg',np.rad2deg(Ro.from_matrix(R).as_rotvec()).round(1),'scale',round(k,3),'rms mm',np.sqrt(((f(X[s])-ref)**2).sum(1).mean()).round(1),{q:E[s][q].round().astype(int).tolist() for q in('FZ','CZ','OZ')})
c=(ref.min(0)+ref.max(0))/2
for s in A.EEG:
    o=[q for q in A.EEG if q!=s]; ch=[n for n in E[s] if sum(n in E[q] for q in o)>=5]; r=np.array([np.median([E[q][n]-c for q in o if n in E[q]],0) for n in ch]); x=np.array([E[s][n]-c for n in ch]); u=lambda v:v/np.linalg.norm(v,axis=1)[:,None]
    rot,_=Ro.align_vectors(u(r),u(x)); v=np.rad2deg(rot.as_rotvec()); print(s,'rotation needed to match others',v.round(1),'mean distance to others mm',np.linalg.norm(r-x,axis=1).mean().round(1),'after',np.linalg.norm(rot.apply(x)-r,axis=1).mean().round(1))
E
venv/bin/python reg2.py
```

```
sub-01 pose deg [-2.   2.4 -4.5] scale 0.913 rms mm 5.7 {'FZ': [1, -5, 85], 'CZ': [-1, -67, 75], 'OZ': [-8, -126, -23]}
sub-02 pose deg [ 0.  -1.2 -3.4] scale 0.938 rms mm 5.5 {'FZ': [5, 24, 73], 'CZ': [2, -36, 80], 'OZ': [-3, -114, -4]}
sub-03 pose deg [ 4.3 -1.9 -1.3] scale 0.933 rms mm 4.9 {'FZ': [0, 14, 82], 'CZ': [1, -50, 81], 'OZ': [-5, -117, -10]}
sub-04 pose deg [ 0. -0. -0.] scale 0.893 rms mm 5.0 {'FZ': [4, 28, 74], 'CZ': [0, -30, 81], 'OZ': [-5, -115, 9]}
sub-05 pose deg [-8.6  1.2 -8.5] scale 0.932 rms mm 5.3 {'FZ': [1, 28, 71], 'CZ': [6, -34, 81], 'OZ': [2, -116, 2]}
sub-11 pose deg [ -6.9   3.8 -10.6] scale 0.976 rms mm 5.2 {'FZ': [15, 32, 71], 'CZ': [11, -27, 83], 'OZ': [-6, -112, 14]}
sub-13 pose deg [14.8 -4.5 -3.3] scale 0.972 rms mm 5.4 {'FZ': [-5, 26, 67], 'CZ': [-7, -32, 79], 'OZ': [-5, -111, 1]}
sub-14 pose deg [ 4.7 -1.9  0.2] scale 0.937 rms mm 4.9 {'FZ': [8, 33, 69], 'CZ': [9, -27, 78], 'OZ': [-3, -107, 5]}
sub-01 rotation needed to match others [-18.7   1.6   0.9] mean distance to others mm 25.7 after 14.4
sub-02 rotation needed to match others [-2.6 -1.6 -2.3] mean distance to others mm 6.3 after 4.3
sub-03 rotation needed to match others [-10.2   1.6   0.1] mean distance to others mm 13.0 after 6.1
sub-04 rotation needed to match others [3.9 2.3 2.1] mean distance to others mm 7.4 after 4.7
sub-05 rotation needed to match others [ 0.3 -1.5 -4. ] mean distance to others mm 6.8 after 4.2
sub-11 rotation needed to match others [ 7.  -7.2  3.6] mean distance to others mm 13.6 after 5.4
sub-13 rotation needed to match others [1.2 7.8 2.1] mean distance to others mm 10.3 after 4.4
sub-14 rotation needed to match others [ 4.3 -2.8 -0.8] mean distance to others mm 9.8 after 7.7
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > info.py <<'E'
from common import *; import io, requests, mne, numpy as np, pickle
for s in('sub-01','sub-13'):
    n=f"derivatives/eeg_derivatives/{s}/eeg/{s}_task-afmsit_acq-concat_eeg.fif"; b=open(C+hashlib.md5(n.encode()).hexdigest(),'rb').read(3_000_000)
    try:
        i=mne.io.read_info(io.BytesIO(b)); print(s,'ok',len(i['ch_names']),len(i['dig']),i['bads'])
    except Exception as e: print(s,type(e),e)
r=requests.get(A.files()[n]['urls'][0],headers={'Range':'bytes=0-2999999'},timeout=60); print(r.status_code,len(r.content))
E
venv/bin/python info.py
```

```
sub-01 <class 'TypeError'> fname must be an instance of path-like, got <class '_io.BytesIO'> instead.
sub-13 <class 'TypeError'> fname must be an instance of path-like, got <class '_io.BytesIO'> instead.
206 3000000
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -i "s/i=mne.io.read_info(io.BytesIO(b))/d,p=A._tmp(b,'x-raw.fif'); i=mne.io.read_info(p)/" info.py; venv/bin/python info.py; venv/bin/python - <<'E'
from common import *; import io,mne
s='sub-13'; n=f"derivatives/eeg_derivatives/{s}/eeg/{s}_task-afmsit_acq-concat_eeg.fif"; f=io.BytesIO(open(C+hashlib.md5(n.encode()).hexdigest(),'rb').read(3000000))
from mne._fiff.tag import read_tag_info
import struct
p=0;k=0
while p<2900000 and k<700:
    f.seek(p); kind,typ,size,nxt=struct.unpack('>iIii',f.read(16)); 
    if size>50000 or nxt!=0: print(p,kind,typ,size,nxt)
    p=nxt if nxt>0 else f.tell()+size; k+=1
    if nxt<0: break
E
```

```
Exit code 1
sub-01 ok 65 232 []
sub-13 ok 65 166 ['FP1', 'FP2', 'F7', 'F5', 'F6', 'F8', 'C2', 'TP9', 'P9', 'IZ']
206 3000000
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
ImportError: cannot import name 'read_tag_info' from 'mne._fiff.tag' (/tmp/claude-1001/dev/venv/lib/python3.13/site-packages/mne/_fiff/tag.py)
```

**Agent**

A 3 MB prefix of each recording holds the electrode positions, so registration can be its own quick stage before the heavy work. I'll write that stage and test it.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
p='entries/widge-2019/afmsit.py'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('def coregister(info,S):','''def coregister(info,S,rotation=None):
    """Fit of the digitized points to the scalp. With `rotation` (a rotation vector) only the position and the distance to the scalp are fitted."""''')
r('''    best=None
    for pitch in''','''    best=None; g=lambda y:f(np.r_[rotation,y])
    if rotation is not None:
        o=least_squares(g,np.r_[0,0,0,.3],loss="soft_l1",f_scale=2.,ftol=1e-10,xtol=1e-10,gtol=1e-10,bounds=(np.r_[-1.5,-1.5,-1.5,0],np.r_[1.5,1.5,1.5,.8])); o.x=np.r_[rotation,o.x]; best=o
    for pitch in [] if rotation is not None else''')
r('yaw=np.rad2deg(x[2]),n=len(p))','yaw=np.rad2deg(x[2]),n=len(p),cost=best.cost)')
r('ROIS=[f"{r}-{h}"','''def electrodes(sub):
    """Measurement info of the task recording (electrode positions, digitized points), from the first 3 MB of the file."""
    n=f"derivatives/eeg_derivatives/{sub}/eeg/{sub}_task-afmsit_acq-concat_eeg.fif"; q=requests.get(files()[n]["urls"][0],headers={"Range":"bytes=0-2999999"},timeout=120); q.raise_for_status()
    d,p=_tmp(q.content[:3000000],"x-raw.fif"); i=mne.io.read_info(p); return mne.pick_info(i,mne.pick_types(i,eeg=True,exclude="bads"))
def register(sub):
    info=electrodes(sub); S=head_surfaces(mris(sub),4); M,fit=coregister(info,S); return dict(info=info,S=S,M=M,fit=fit)
def on_mri(info,M): return {c["ch_name"]:(M[:3,:3]@c["loc"][:3]+M[:3,3])*1e3 for c in info["chs"]}
def common_brain(anat):
    """For each subject the similarity transform (rotation, scale, shift) that takes its white surface to the group mean, by the matched template points."""
    X=[np.concatenate([h["rr"][h["vertno"]][q] for h,q in zip(k["src"],k["pts"])])*1e3 for k in anat]
    def sim(a,b):
        a0,b0=a.mean(0),b.mean(0); U,_,V=np.linalg.svd((a-a0).T@(b-b0)); Q=(U@np.diag([1,1,np.sign(np.linalg.det(U@V))])@V).T; k=((b-b0)*((a-a0)@Q.T)).sum()/((a-a0)**2).sum(); return Q,k,b0-k*Q@a0
    ref=X[0]
    for _ in range(20): ref=np.mean([(k*x@Q.T+h) for x in X for Q,k,h in [sim(x,ref)]],0)
    return [sim(x,ref) for x in X],(ref.min(0)+ref.max(0))/2
def cap_positions(regs,sims): return {s:{n:k*Q@p+h for n,p in on_mri(regs[s]["info"],regs[s]["M"]).items()} for s,(Q,k,h) in zip(EEG,sims)}
def cap_deviation(caps,centre,sub):
    """How far the cap of `sub` is from the median position of the other subjects' caps on the common brain: rotation (degrees, about the axes to the right, front and top) and mean distance (mm)."""
    from scipy.spatial.transform import Rotation as R
    o=[c for s,c in caps.items() if s!=sub]; ch=[n for n in caps[sub] if sum(n in c for c in o)>=5]; t=np.array([np.median([c[n] for c in o if n in c],0) for n in ch])-centre; x=np.array([caps[sub][n] for n in ch])-centre; u=lambda v:v/np.linalg.norm(v,axis=1)[:,None]
    return -np.rad2deg(R.align_vectors(u(t),u(x))[0].as_rotvec()),np.linalg.norm(t-x,axis=1).mean(),dict(zip(ch,t+centre))
def register_to_caps(reg,sim,target):
    """Registration of a subject whose fiducials are unusable: the rotation takes its electrodes to the median positions of the other subjects' caps, brought to its MRI; the position is then fitted to its scalp."""
    from scipy.spatial.transform import Rotation as R
    Q,k,h=sim; loc={c["ch_name"]:c["loc"][:3]*1e3 for c in reg["info"]["chs"]}; ch=list(target); a=np.array([loc[n] for n in ch]); b=(np.array([target[n] for n in ch])-h)@Q/k
    return coregister(reg["info"],reg["S"],R.align_vectors(b-b.mean(0),a-a.mean(0))[0].as_rotvec())
ROIS=[f"{r}-{h}"''')
open(p,'w').write(s)
E
cd $TMPDIR/dev; python edit2.py; cat > t2.py <<'E'
from common import *; import pickle,numpy as np
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    t=time.time()
    an=[pickle.load(open(C+s+'.pkl','rb'))[2] for s in A.EEG]
    with A.pool(4) as ex: regs=dict(zip(A.EEG,ex.map(A.register,A.EEG)))
    print('t',time.time()-t); sims,c=A.common_brain(an); caps=A.cap_positions(regs,sims)
    for s in A.EEG: v,d,tg=A.cap_deviation(caps,c,s); print(s,v.round(1),round(d,1),{k:round(float(v),2) for k,v in regs[s]['fit'].items()})
    _,_,tg=A.cap_deviation(caps,c,'sub-01'); M,fit=A.register_to_caps(regs['sub-01'],sims[0],tg); print(fit); old=regs['sub-01']['M']; regs['sub-01']['M']=M; caps=A.cap_positions(regs,sims); print(A.cap_deviation(caps,c,'sub-01')[:2],{q:A.on_mri(regs['sub-01']['info'],M)[q].round() for q in('FZ','CZ','OZ')})
    f=np.array([d['r'] for d in regs['sub-01']['info']['dig'][:3]])*1e3; print('fid on MRI',(f@M[:3,:3].T+M[:3,3]*1e3).round())
    pickle.dump((regs,old,sims,c),open(C+'regs.pkl','wb'))
E
venv/bin/python t2.py; date -u
```

```
t 9.45976448059082
sub-01 [19.8 -2.6 -2.2] 23.8 {'median': 2.53, 'p90': 5.1, 'offset': 0.04, 'pitch': 7.13, 'roll': -1.77, 'yaw': -4.66, 'n': 229.0, 'cost': 696.2}
sub-02 [0.2 3.7 3.7] 6.6 {'median': 1.87, 'p90': 4.2, 'offset': 1.84, 'pitch': 17.28, 'roll': 6.13, 'yaw': -1.75, 'n': 187.0, 'cost': 508.59}
sub-03 [12.7  1.  -0.2] 13.8 {'median': 2.51, 'p90': 5.13, 'offset': 0.01, 'pitch': 26.49, 'roll': 2.58, 'yaw': -3.54, 'n': 170.0, 'cost': 532.56}
sub-04 [-4.2 -1.9 -1.2] 5.9 {'median': 1.69, 'p90': 4.6, 'offset': 0.32, 'pitch': 18.23, 'roll': 0.06, 'yaw': -3.97, 'n': 214.0, 'cost': 514.34}
sub-05 [ 0.1 -1.9  1.9] 4.6 {'median': 2.06, 'p90': 4.27, 'offset': 0.78, 'pitch': 24.51, 'roll': 3.08, 'yaw': 9.37, 'n': 168.0, 'cost': 428.95}
sub-11 [-8.4  5.1 -5.4] 12.3 {'median': 2.34, 'p90': 4.72, 'offset': 2.77, 'pitch': 19.72, 'roll': -0.48, 'yaw': 4.6, 'n': 175.0, 'cost': 546.2}
sub-13 [ 4.8 -9.2 -1.4] 10.7 {'median': 2.05, 'p90': 5.25, 'offset': 1.75, 'pitch': 12.66, 'roll': -4.45, 'yaw': 2.0, 'n': 163.0, 'cost': 478.9}
sub-14 [-7.3  3.6  0.2] 10.9 {'median': 2.02, 'p90': 4.16, 'offset': 3.25, 'pitch': 14.49, 'roll': 4.96, 'yaw': -7.64, 'n': 168.0, 'cost': 428.44}
{'median': np.float64(2.913394319455051), 'p90': np.float64(5.797723345027561), 'offset': np.float64(0.0), 'pitch': np.float64(-7.740659812217421), 'roll': np.float64(0.30366763141933634), 'yaw': np.float64(-2.2288058230589023), 'n': 229, 'cost': np.float64(895.103533092392)}
(array([2.42948669, 0.19739127, 0.09559295]), np.float64(6.960089989444125)) {'FZ': array([ -3.,  23., 128.]), 'CZ': array([  2., -46., 132.]), 'OZ': array([   4., -131.,   41.])}
fid on MRI [[-54.  82.  23.]
 [ -3. 105.  20.]
 [ 62.  77.  23.]]
Sat Dec 26 17:00:09 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit3.py <<'E'
p='entries/widge-2019/afmsit.py'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''def _smoother(src,steps,at):''','''_SMOOTH={}
def _smoother(src,steps,at):
    k=(src["np"],steps,src["vertno"].tobytes(),at.tobytes())
    if k not in _SMOOTH: _SMOOTH[k]=_smoothing(src,steps,at)
    return _SMOOTH[k]
def _smoothing(src,steps,at):''')
i=s.index('def subject(sub,beh,anat,tmpl):'); j=s.index('def pool(n):')
s=s[:i]+'''HEADS=["coarse","thin skull","thick skull","scalp threshold","cap to front","cap to back","rank covariance","first registration"]
def _tilt(M,S,deg):
    """The registration M turned by `deg` about the left-right axis through the middle of the brain; positive takes the cap to the back."""
    a=np.deg2rad(deg); T=np.eye(4); T[:3,:3]=[[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]; T[:3,3]=(S["center"]-T[:3,:3]@S["center"])/1e3; return T@M
def subject(sub,beh,anat,tmpl,reg,first=None):
    """Everything the notebook needs from one subject's task EEG. `reg`: the registration (register, or register_to_caps); `first`: another one to show beside it.
    Models: 'main' (5120 triangles per shell), 'unmapped' (no template smoothing) and, on shells of 1280 triangles, those of HEADS: 'coarse' (as main), a skull of 3 or 9 mm
    in place of 6, the scalp cut at 0.35 of the brain's intensity in place of 0.2 (and registered again), the cap turned 10 degrees to the front or back, the covariance shrunk
    in the rank space, and the other registration. The variants are kept in half precision (steps below 0.01 dB and 0.004 dSPM)."""
    from scipy.spatial.transform import Rotation
    ep=stimulus_epochs(sub,beh); tr=ep["trials"]; n=ep["info"]["ch_names"]; R,_=response_epochs(ep); m=mris(sub); M=reg["M"]; info=ep["info"]
    out=dict(trials=tr,log=ep["log"],soa=ep["soa"],onsets=ep["onsets"],offsets=ep["offsets"],zeros=ep["zeros"],channels=n,shrinkage=(shrunk_covariance(ep)[1],shrunk_covariance(ep,"rank")[1]),amp=float(np.median(ep["data"].std(-1))*1e6))
    out["topo"]=topography(ep)[0]; z,c=n.index("FZ"),n.index("FCZ")
    out["fz"]={w:power(ep["data"][:,z],R[:,z],tr,w) for w in ("methods","code")}; out["fcz"]=lowpass(ep["data"][:,c]*1e6,R[:,c]*1e6)
    def courses(k): ops=[(k[h][ix].astype(float),f) for h,ix,f in tmpl]; return label_courses(ep["data"],ops),label_courses(R,ops)
    def measures(Y,Yr,norm="methods"): return [power(Y[:,j],Yr[:,j],tr,norm) for j in range(len(tmpl))]
    k=source_kernels(ep,forward(info,anat["src"],reg["S"],M),anat,(25,0)); j=ROIS.index("dlpfc_5-lh")
    Y=courses(k[25]); out["main"]=dict(methods=measures(*Y),code=measures(*Y,"code"),erp=lowpass(*Y)); out["phase"]={"mean":phase_split(Y[0][:,j],tr),"median":phase_split(Y[0][:,j],tr,np.median)}
    Y=courses(k[0]); out["unmapped"]=dict(methods=measures(*Y),erp=lowpass(*Y)); S=head_surfaces(m,3); T=head_surfaces(m,3,scalp=.35)
    models={"coarse":(S,M),"thin skull":(head_surfaces(m,3,skull=(2.,5.)),M),"thick skull":(head_surfaces(m,3,skull=(2.,11.)),M),"scalp threshold":(T,coregister(info,T,Rotation.from_matrix(M[:3,:3]).as_rotvec() if first is not None else None)[0]),
        "cap to front":(S,_tilt(M,S,-10)),"cap to back":(S,_tilt(M,S,10)),"rank covariance":(S,M)}
    if first is not None: models["first registration"]=(S,first)
    half=lambda d:{a:(t,x.astype(np.float16)) for a,(t,x) in d.items()}; F=None
    for name,(s,q) in models.items():
        if name=="rank covariance": f=F
        else: f=forward(info,anat["src"],s,q)
        if name=="coarse": F=f
        Y=courses(source_kernels(ep,f,anat,space="rank" if name=="rank covariance" else "channels")[25]); out[name]=dict(methods=[half(x) for x in measures(*Y)],erp=half(lowpass(*Y)))
    return out
'''+s[j:]
# cluster test options
r('def cluster_test(blocks,df,seed,n_perm=1000,add_one=True,min_len=.05):\n    """blocks: {key: (times, trials x times)}.','def cluster_test(blocks,df,seed,n_perm=1000,add_one=True,min_len=.05,ratings=True,without=None):\n    """blocks: {key: (times, trials x times)}. `ratings`: with the norms for valence and arousal in the model; `without`: a subject to leave out.')
r('''    thr=1.959963984540054; X=eeg_design(df); sub''','''    thr=1.959963984540054; use=np.ones(len(df),bool) if without is None else (df.subject!=without).to_numpy(); df=df[use]; X=eeg_design(df); names=[t for t in TERMS if ratings or t not in ("valence","arousal")]; X=X[:,[TERMS.index(t) for t in names]]; sub''')
r('t,y=blocks[k]; y=y.astype(np.float32);','t,y=blocks[k]; y=y[use].astype(np.float32);')
r('null=np.zeros((n_perm,len(TERMS),len(keys)))','null=np.zeros((n_perm,len(names),len(keys)))')
r('rows.append((TERMS[r[i]],)','rows.append((names[r[i]],)')
r('''    name,seed,add=j; return cluster_test(*_SHARED[name],seed=seed,add_one=add)''','''    name,seed=j; b,df,o=_SHARED[name]; return cluster_test(b,df,seed=seed,**o)''')
r('''    """jobs: (key of data, seed, add_one). data: {key: (blocks, trials)}, shared with the workers by fork."""''','''    """jobs: (key of data, seed). data: {key: (blocks, trials, options of cluster_test)}, shared with the workers by fork."""''')
r('dict(zip([(a,b) for a,b,_ in jobs],ex.map(_job,jobs)))','dict(zip(jobs,ex.map(_job,jobs)))')
open(p,'w').write(s)
E
cd $TMPDIR/dev; python edit3.py; cat > t3.py <<'E'
from common import *; import pickle,sys,resource
s=sys.argv[1]; regs,old,sims,c=pickle.load(open(C+'regs.pkl','rb')); beh=A.behavior(); an=[pickle.load(open(C+x+'.pkl','rb'))[2] for x in A.EEG]; tm=A.template(an); ep,m,a=pickle.load(open(C+s+'.pkl','rb')); A.stimulus_epochs=lambda *k:ep
t=time.time(); o=A.subject(s,beh,a,tm,regs[s],old if s=='sub-01' else None); pickle.dump(o,open(C+f'out-{s}.pkl','wb'),4); print(s,round(time.time()-t),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB',os.path.getsize(C+f'out-{s}.pkl')/1e6,o['shrinkage'],flush=True)
E
venv/bin/python - <<'E'
from common import *; import pickle
E
time (printf '%s\n' sub-01 sub-13 sub-02 | xargs -P3 -I{} venv/bin/python t3.py {}); free -g | head -2; date -u
```

```
sub-13 250 s 3.170988 GB 445.573723 (0.0001, 0.0004893900918477494)
sub-02 299 s 3.565996 GB 432.081421 (0.0001, 0.008531678524172805)
sub-01 304 s 3.535152 GB 516.26658 (0.0001, 0.0017433288221999873)

real	5m12.016s
user	14m12.177s
sys	0m21.228s
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           7          13
Sat Dec 26 17:06:04 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit4.py <<'E'
p='entries/widge-2019/afmsit.py'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''    ep=stimulus_epochs(sub,beh); tr=ep["trials"]; n=ep["info"]["ch_names"]; R,_=response_epochs(ep); m=mris(sub); M=reg["M"]; info=ep["info"]
''','''    M=reg["M"]; fine=forward(reg["info"],anat["src"],reg["S"],M)     # first, as it needs most memory
    ep=stimulus_epochs(sub,beh); tr=ep["trials"]; info=ep["info"]; n=info["ch_names"]; assert n==reg["info"]["ch_names"]; R,_=response_epochs(ep); m=mris(sub)
''')
r('k=source_kernels(ep,forward(info,anat["src"],reg["S"],M),anat,(25,0)); j=','k=source_kernels(ep,fine,anat,(25,0)); del fine; j=')
open(p,'w').write(s)
E
cd $TMPDIR/dev; python edit4.py; sed -i 's/^A.stim.*//; s/; ep,m,a=pickle.load(open(C+s+.\.pkl.,.rb.)); A.stimulus_epochs=lambda \*k:ep/; a=an[A.EEG.index(s)]\ndef se(*k):\n    return pickle.load(open(C+s+".pkl","rb"))[0]\nA.stimulus_epochs=se/' t3.py; cat t3.py
(printf '%s\n' sub-03 sub-04 sub-05 sub-11 sub-14 | xargs -P3 -I{} venv/bin/python t3.py {} > t3.log 2>&1; echo done >> t3.log) &
mkdir -p ../code; cd ../code; B=https://raw.githubusercontent.com/mghneurotherapeutics/EMOTE-afMSIT/16347125634f584175dcb16427db6a99740319fd; curl -s "https://api.github.com/repos/mghneurotherapeutics/EMOTE-afMSIT/git/trees/16347125634f584175dcb16427db6a99740319fd?recursive=1" | python -I -c "import json,sys;[print(t['path'],t.get('size')) for t in json.load(sys.stdin)['tree']]" | head -60; wait; cat ../dev/t3.log; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for s in 03 04 11; do venv/bin/python - sub-$s <<'E' &
from common import *; import pickle,sys
s=sys.argv[1]; r=pickle.load(open(C+'regs.pkl','rb'))[0][s]['info']; i=pickle.load(open(C+s+'.pkl','rb'))[0]['info']; a,b=r['ch_names'],i['ch_names']; print(s,len(a),len(b),set(a)^set(b),'bads',r['bads'],i['bads'])
E
done; wait; grep -n "bad" ../dev/venv/lib/python3.13/site-packages/mne/io/proj.py 2>/dev/null | head -2
```

```
sub-04 60 58 {'CP3', 'C2'} bads [] []
sub-11 60 58 {'CP1', 'C6'} bads [] []
sub-03 60 58 {'C2', 'CP1'} bads [] []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit5.py <<'E'
p='entries/widge-2019/afmsit.py'; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('n=info["ch_names"]; assert n==reg["info"]["ch_names"]; R','n=info["ch_names"]; fine=mne.pick_channels_forward(fine,n,ordered=True); R')
r('from the first 3 MB of the file."""','from the first 3 MB of the file. In three recordings two bad channels are still among them."""')
open(p,'w').write(s)
E
cd $TMPDIR/dev; python edit5.py; (printf '%s\n' sub-03 sub-04 sub-11 | xargs -P3 -I{} venv/bin/python t3.py {} > t3.log 2>&1) &
cd ../code; B=https://raw.githubusercontent.com/mghneurotherapeutics/EMOTE-afMSIT/16347125634f584175dcb16427db6a99740319fd/notebooks; for n in afMSIT_Preprocessing figures_02 afMSIT_Primary; do curl -s $B/$n.ipynb -o $n.ipynb; done
python -I - <<'E'
import json
for f,cs in(('afMSIT_Preprocessing',(1,)),('figures_02',(14,)),('afMSIT_Primary',(13,))):
    nb=json.load(open(f+'.ipynb')); cells=nb.get('cells') or nb['worksheets'][0]['cells']; code=[c for c in cells if c['cell_type']=='code']
    for c in cs:
        for lab,L in(('all',cells),):
            print('=====',f,c); print(''.join(L[c].get('source') or L[c].get('input',''))[:5500])
E
wait; cat ../dev/t3.log; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 298, in load
    return loads(fp.read(),
        cls=cls, object_hook=object_hook,
        parse_float=parse_float, parse_int=parse_int,
        parse_constant=parse_constant, object_pairs_hook=object_pairs_hook, **kw)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/__init__.py", line 352, in loads
    return _default_decoder.decode(s)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 345, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/json/decoder.py", line 363, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 2 column 1 (char 1)
sub-04 255 s 2.964148 GB 484.968462 (0.0001, 0.0012689610031679222)
sub-03 286 s 2.856 GB 464.496546 (0.0001, 0.0017433288221999873)
sub-11 305 s 2.867432 GB 469.614531 (0.0001, 0.0003562247890262444)
Sat Dec 26 17:17:40 UTC 2026
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; head -c 300 afMSIT_Preprocessing.ipynb; ls -la; B=https://api.github.com/repos/mghneurotherapeutics/EMOTE-afMSIT/contents/notebooks; curl -sL -H "Accept: application/vnd.github.raw" "$B/afMSIT_Preprocessing.ipynb?ref=16347125634f584175dcb16427db6a99740319fd" | head -c 200
```

```
<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN"
 "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html>
  <head>
    <title>503 Backend.max_conn reached</title>
  </head>
  <body>
    <h1>Error 503 Backend.max_conn reached</h1>
    <p>Backend.maxtotal 104
drwxr-xr-x  2 runner runner  4096 Dec 26 17:12 .
drwx------ 10 runner runner  4096 Dec 26 17:17 ..
-rw-r--r--  1 runner runner   470 Dec 26 17:12 afMSIT_Preprocessing.ipynb
-rw-r--r--  1 runner runner   469 Dec 26 17:12 afMSIT_Primary.ipynb
-rw-r--r--  1 runner runner 86226 Dec 26 17:12 figures_02.ipynb
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > load.py <<'E'
from common import *; import pickle,numpy as np,pandas as pd,zlib
import afmsit as A
subj={}
for s in A.EEG: subj[s]=pickle.load(open(C+f'out-{s}.pkl','rb'))
df=pd.concat([subj[s]["trials"] for s in A.EEG],ignore_index=True); BANDS=list(A.BANDS)
def join(get): return get(subj["sub-01"])[0],np.concatenate([get(subj[s])[1] for s in A.EEG])
def pw(m,n="methods"):
    f=lambda o:o[m] if m in o else o["coarse"]
    return {(l,r,b):join(lambda o:f(o)[n][j][l,b]) for l in("stim","resp") for j,r in enumerate(A.ROIS) for b in BANDS}
def ep(m):
    f=lambda o:o[m] if m in o else o["coarse"]
    return {(l,r,"erp"):(subj["sub-01"]["main"]["erp"][l][0],np.concatenate([f(subj[s])["erp"][l][1][:,j] for s in A.EEG])) for l in("stim","resp") for j,r in enumerate(A.ROIS)}
E
cat > tt.py <<'E'
from load import *
P=pw("main"); E_=ep("main"); s=zlib.crc32(b"widge-2019/fig3d-dbs-theta-aifg-resp")
for nm,b in(("power",P),("erp",E_)):
    for n in(100,300): t=time.time(); R,_=A.cluster_test(b,df,s,n_perm=n); print(nm,n,round(time.time()-t,1),flush=True)
E
venv/bin/python tt.py
```

```
power 100 1.6
power 300 3.6
erp 100 2.1
erp 300 5.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > main_tests.py <<'E'
from load import *
def main():
    fzb=lambda n:{(l,"FZ",b):join(lambda o:o["fz"][n][l,b]) for l in("stim","resp") for b in BANDS}
    fc={(l,"FCZ","erp"):join(lambda o:o["fcz"][l]) for l in("stim","resp")}
    d={"power":(pw("main"),df,{}),"power code":(pw("main","code"),df,{}),"erp":(ep("main"),df,{}),"fz":(fzb("methods"),df,dict(add_one=False)),"fz code":(fzb("code"),df,dict(add_one=False)),"fcz":(fc,df,dict(add_one=False))}
    T=dict(power=["fig3c-dbs-theta-aifg-stim","fig3d-dbs-theta-aifg-resp","fig3ef-dbs-specific-to-theta"],erp=["fig4c-dacc-erp-interference","fig4g-interference-arousal-only"],fz=["figs4a-dbs-theta-fz","figs4a-no-interference-theta-fz"],fcz=["figs5cd-dbs-erp-fcz"]); T["power code"]=["fig3ef-dbs-specific-to-theta"]; T["fz code"]=["figs4a-no-interference-theta-fz"]
    jobs=[(k,s) for k in d for c in T[k] for s in A.seeds(c)[:(5 if k in("power","fz") else 2)]]; t=time.time(); res=A.run_tests(d,jobs); print(len(jobs),'jobs',time.time()-t); pickle.dump({k:v[0] for k,v in res.items()},open(C+'main_tests.pkl','wb'))
if __name__=='__main__': main()
E
venv/bin/python main_tests.py & cd ../code; B=https://api.github.com/repos/mghneurotherapeutics/EMOTE-afMSIT/contents/notebooks; for n in afMSIT_Preprocessing figures_02 afMSIT_Primary; do curl -sL -H "Accept: application/vnd.github.raw" "$B/$n.ipynb?ref=16347125634f584175dcb16427db6a99740319fd" -o $n.ipynb; done
python -I - <<'E'
import json
for f,cs in(('afMSIT_Preprocessing',(1,)),('figures_02',(14,))):
    nb=json.load(open(f+'.ipynb')); L=nb['cells']; code=[c for c in L if c['cell_type']=='code']
    for c in cs:
        print('=====',f,c); print(''.join(code[c]['source'])[:4500]); print('--- by absolute index'); print(''.join(L[c]['source'])[:3500])
E
wait; date -u
```

```
===== afMSIT_Preprocessing 1
import os, shutil
import numpy as np
import pylab as plt
from mne import read_label, read_source_spaces, read_surface, set_log_level
set_log_level(verbose=False)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

fs_dir = '/space/sophia/2/users/EMOTE-DBS/freesurfs'
subject = 'BRTU'

parc = 'laus250'
label_dir = os.path.join(fs_dir,subject,'label',parc)
out_dir = os.path.join(fs_dir,subject,'label','april2016')

if os.path.isdir(out_dir): shutil.rmtree(out_dir)
os.makedirs(out_dir)
[... 239 more lines not kept]
```

**Agent**

Exclusion counts first, since the code's post-error flag becomes NaN after a missed trial. Then the outcomes on the corrected data.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > excl.py <<'E'
from common import *; import numpy as np,pandas as pd
from scipy.stats import gamma
b=A.behavior(); g=b.groupby('subject'); pm=g.missing.shift(1,fill_value=False).astype(bool); base=['missing','error','post_error','outlier']; ex=b[base].any(axis=1); print('main',ex.sum(),'+post-missed',(ex|pm).sum())
gd=b.groupby(['subject','dbs']); pe2=gd.error.shift(1,fill_value=False).astype(bool); print('post error within run',(b.missing|b.error|pe2|b.outlier).sum())
def out(sel,by,two=.005):
    o=pd.Series(False,index=b.index)
    for _,x in b[sel].groupby(by): a,_,s=gamma.fit(x.rt,floc=0); c=gamma.cdf(b.rt[x.index],a,scale=s); o[x.index]=(c<two)|(c>1-two)
    return o
valid=b.rt.notna(); clean=~(b.missing|b.error|b.post_error)
for n,o in {'per state':out(valid,['subject','dbs']),'after other exclusions':out(clean,'subject'),'per trial type':out(valid,['subject','interference']),'per state and type':out(valid,['subject','dbs','interference'])}.items(): e=b.missing|b.error|b.post_error|o; print(n,'outliers',o.sum(),'excluded',e.sum(),'with post-missed',(e|pm).sum())
print('missed+err',(b.missing|b.error).sum(),'rt over 1.5',(b.rt>1.5).sum(),'main + rt>1.5',(ex|(b.rt>1.5)).sum())
print('columns only one of each: ',{c:int((b[c]&(b[base].sum(axis=1)==1)).sum()) for c in base})
E
venv/bin/python excl.py
cat > view.py <<'E'
from common import *; import pickle,zlib,pandas as pd,numpy as np
R=pickle.load(open(C+'main_tests.pkl','rb')); AI='dlpfc_5-lh'
def g(k,c,i=0):
    x=R[k,A.seeds(c)[i]].copy(); o=np.where(x.lock=='stim',.4,0); x['start']=((x.start-o)*1e3).round(); x['end']=((x.end-o)*1e3).round(); return x
def sg(x,t,**k):
    x=x[(x.term==t)&(x.q<.05)]
    for a,b in k.items(): x=x[x[a]==b]
    return x
f3,f3d,f3e='fig3c-dbs-theta-aifg-stim','fig3d-dbs-theta-aifg-resp','fig3ef-dbs-specific-to-theta'
for i in range(5):
    x=g('power',f3,i); print('fig3c',sg(x,'dbs',label=AI,band='theta',lock='stim')[['start','end','mass','q']].round(3).values.tolist())
for i in range(5):
    x=g('power',f3d,i); y=x[(x.term=='dbs')&(x.label==AI)&(x.band=='theta')&(x.lock=='resp')]; print('fig3d',y[['start','end','q']].round(3).values.tolist())
def left(x): t=sg(x,'dbs',band='theta'); d=t.end-t.start; return (d[t.label.str.endswith('lh')].sum()/d.sum()).round(3),t.label.nunique()
for k,n in(('power',5),('power code',2)):
    for i in range(n):
        x=g(k,f3e,i); c=sg(x,'dbs').drop_duplicates(['lock','label','band']); print(k,'fig3ef',c.groupby('band').size().to_dict(),'left',left(x),sorted(sg(x,'dbs',band='theta').label.unique()))
print(sg(g('power',f3e),'dbs')[['lock','label','band','start','end','mass','q']].round(3).to_string())
print('int',sg(g('power',f3e),'interference')[['lock','label','band','start','end','mass','q']].round(3).to_string()); print(sg(g('power',f3e),'dbs_x_interference'))
print('CODE',sg(g('power code',f3e),'dbs')[['lock','label','band','start','end','mass','q']].round(3).to_string())
for c in('fig4c-dacc-erp-interference','fig4g-interference-arousal-only'):
    for i in range(2):
        x=g('erp',c,i); print(c,i,{t:len(sg(x,t)) for t in A.TERMS[1:]}); 
print(sg(x,'interference')[['lock','label','start','end','q']]); y=x[(x.term=='interference')&(x.label.isin(['dacc-lh','dacc-rh']))]; print(y.round(3).to_string()); print(sg(x,'dbs')[['lock','label','start','end','q']].round(3).to_string()); print(sg(x,'dbs_x_interference'),sg(x,'arousal'),sg(x,'valence'))
E
venv/bin/python view.py
```

```
main 211 +post-missed 243
post error within run 210
per state outliers 55 excluded 217 with post-missed 248
after other exclusions outliers 46 excluded 213 with post-missed 245
per trial type outliers 91 excluded 250 with post-missed 280
per state and type outliers 86 excluded 248 with post-missed 279
missed+err 102 rt over 1.5 53 main + rt>1.5 248
columns only one of each:  {'missing': 32, 'error': 62, 'post_error': 64, 'outlier': 44}
fig3c [[336.0, 703.0, 116.723, 0.023]]
fig3c [[336.0, 703.0, 116.723, 0.041]]
fig3c [[336.0, 703.0, 116.723, 0.023]]
fig3c [[336.0, 703.0, 116.723, 0.028]]
fig3c [[336.0, 703.0, 116.723, 0.028]]
fig3d [[-749.0, -662.0, 0.294], [-179.0, 91.0, 0.042], [863.0, 999.0, 0.148]]
fig3d [[-749.0, -662.0, 0.314], [-179.0, 91.0, 0.036], [863.0, 999.0, 0.187]]
fig3d [[-749.0, -662.0, 0.312], [-179.0, 91.0, 0.031], [863.0, 999.0, 0.193]]
fig3d [[-749.0, -662.0, 0.326], [-179.0, 91.0, 0.051], [863.0, 999.0, 0.191]]
fig3d [[-749.0, -662.0, 0.332], [-179.0, 91.0, 0.056], [863.0, 999.0, 0.187]]
power fig3ef {'alpha': 3, 'beta': 1, 'theta': 8} left (np.float64(0.574), 6) ['dacc-rh', 'dlpfc_1-lh', 'dlpfc_5-lh', 'pcc-rh', 'racc-lh', 'racc-rh']
power fig3ef {'alpha': 3, 'beta': 1, 'theta': 9} left (np.float64(0.617), 7) ['dacc-lh', 'dacc-rh', 'dlpfc_1-lh', 'dlpfc_5-lh', 'pcc-rh', 'racc-lh', 'racc-rh']
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nbedit.py <<'E'
import nbformat,re
p='entries/widge-2019/reproduce_widge_2019.ipynb'; nb=nbformat.read(p,4); by={c.id:c for c in nb.cells}
def r(i,a,b,n=1):
    c=by[f'cell-{i:03d}']; assert c.source.count(a)==n,(i,c.source.count(a),a); c.source=c.source.replace(a,b)
def after(i,kind,src,id,tags=None):
    k=nb.cells.index(by[i if isinstance(i,str) else f'cell-{i:03d}']); c=(nbformat.v4.new_code_cell if kind=='code' else nbformat.v4.new_markdown_cell)(src); c.id=id
    if tags: c.metadata['tags']=tags
    nb.cells.insert(k+1,c); by[id]=c
by['cell-003'].source='''# Task EEG of the eight analysed subjects (about 20 minutes): source spaces, registration of the caps, then epochs, substitute head models, source time courses and power.
with A.pool(4) as ex: anat = list(ex.map(A.anatomy, A.EEG)); regs = dict(zip(A.EEG, ex.map(A.register, A.EEG)))
tmpl = A.template(anat); sims, centre = A.common_brain(anat); caps_first = A.cap_positions(regs, sims); first = regs["sub-01"]
M, fit = A.register_to_caps(first, sims[0], A.cap_deviation(caps_first, centre, "sub-01")[2]); regs["sub-01"] = {**first, "M": M, "fit": fit}; caps = A.cap_positions(regs, sims)   # see "Registration of the caps"
with A.pool(3) as ex: subj = dict(zip(A.EEG, ex.map(A.subject, A.EEG, [beh]*8, anat, [tmpl]*8, [regs[s] for s in A.EEG], [first["M"]]+[None]*7, chunksize=1)))
del anat
print("minutes so far:", round((time.time()-T0)/60, 1))'''
r(5,'fit_mm=o["fit"]["median"], fit_p90_mm=o["fit"]["p90"], points=o["fit"]["n"]','fit_mm=regs[s]["fit"]["median"], fit_p90_mm=regs[s]["fit"]["p90"], points=regs[s]["fit"]["n"]')
after(5,'code','''# Trials left out, by subject and rule (a trial can meet several), and other readings of the rules.
b = beh; miss_before = b.groupby("subject").missing.shift(1, fill_value=False).astype(bool); rules = ["missing", "error", "post_error", "outlier"]; out = b[rules].any(axis=1)
print(b.groupby("subject")[rules].sum().assign(left_out=out.groupby(b.subject).sum(), after_a_miss=miss_before.groupby(b.subject).sum()).T.to_string())
def outliers(by):
    o = pd.Series(False, index=b.index)
    for _, x in b[b.rt.notna()].groupby(by): a, _, sc = stats.gamma.fit(x.rt, floc=0); c = stats.gamma.cdf(x.rt, a, scale=sc); o[x.index] = (c < .005) | (c > .995)
    return o
state = b[rules[:3]].any(axis=1) | outliers(["subject", "dbs"])
print("trials left out (paper: 247): as here", int(out.sum()), "| also those after a missed response", int((out | miss_before).sum()), "| outliers fitted per state", int(state.sum()), "| both", int((state | miss_before).sum()))
print("first ON trial left out for an error on the last OFF trial:", int((b.post_error & b.trial.eq(b.trial.min()) & b.dbs.eq(1)).sum()))''','cell-005a',['exclusions'])
r(10,'[p for k, p in subj[s]["dig"] if k == 1]','[d["r"]*1e3 for d in regs[s]["info"]["dig"][:3]]')
r(10,'M = subj[s]["M"]; m = [(M[:3, :3]@p + M[:3, 3]*1e3).round().astype(int).tolist() for k, p in subj[s]["dig"] if k == 1]','M = (first if s == "sub-01" else regs[s])["M"]; m = [(M[:3, :3]@d["r"]*1e3 + M[:3, 3]*1e3).round().astype(int).tolist() for d in regs[s]["info"]["dig"][:3]]')
r(11,'[k] for k, _ in subj[s]["dig"]','[int(d["kind"])] for d in regs[s]["info"]["dig"]')
after(15,'markdown','''### Registration of the caps

The paper registered the digitized caps to the MRI by hand and did not deposit the result. Here the digitized points are fitted to the scalp. The distance to the scalp cannot show a cap that is turned over a round head, so the caps are also compared with each other. Each subject's cortex is brought to the group's mean cortex by its matched template points (rotation, scale and shift), and its electrodes with it. A cap in the usual place then lies near the other subjects' caps.''','cell-015a')
after('cell-015a','code','''def row(c, reg, s): v, d, _ = A.cap_deviation(c, centre, s); e = A.on_mri(reg["info"], reg["M"]); return {**{k: e[k].round().astype(int).tolist() for k in ("FZ", "CZ", "OZ")}, "turned_to_back_deg": v[0].round(1), "tilted_deg": v[1].round(1), "turned_sideways_deg": v[2].round(1), "from_other_caps_mm": d.round(1), "scalp_median_mm": reg["fit"]["median"].round(2), "scalp_p90_mm": reg["fit"]["p90"].round(2)}
print("electrodes on the MRI (surface RAS, mm), rotation and mean distance from the median of the other caps, and distance of the digitized points from the scalp")
print(pd.DataFrame({**{s+(" by the scalp" if s == "sub-01" else ""): row(caps_first, first if s == "sub-01" else regs[s], s) for s in A.EEG}, "sub-01 by the caps": row(caps, regs["sub-01"], "sub-01")}).T.to_string())
fig, ax = plt.subplots(2, 8, figsize=(17, 4.6))
for j, s in enumerate(A.EEG):
    S = regs[s]["S"]; skin, brain = S["center"]+S["dirs"]*S["skin"][:, None], S["center"]+S["dirs"]*S["inner"][:, None]; e = np.array(list(A.on_mri(regs[s]["info"], regs[s]["M"]).values()))
    for a, (u, v) in ((ax[0, j], (1, 2)), (ax[1, j], (0, 2))):
        a.scatter(skin[:, u], skin[:, v], s=1, color="#c9c9c9"); a.scatter(brain[:, u], brain[:, v], s=1, color="#8fa8c0")
        if s == "sub-01": o = np.array(list(A.on_mri(first["info"], first["M"]).values())); a.scatter(o[:, u], o[:, v], s=9, facecolors="none", edgecolors="#2a78b5", lw=.7)
        a.scatter(e[:, u], e[:, v], s=9, color="#c8402f"); a.set_aspect("equal"); a.axis("off")
    ax[0, j].set_title(s, fontsize=10); f = A.on_mri(regs[s]["info"], regs[s]["M"]); [ax[0, j].annotate(k.title(), f[k][1:], fontsize=8) for k in ("FZ", "CZ", "OZ")]
plt.tight_layout(); plt.show(); print("top: from the side, front to the right; bottom: from the back. Gray scalp, blue-gray inner skull, red electrodes; open circles: sub-01 as fitted to the scalp alone")''','cell-015b',['registration'])
after('cell-015b','markdown','''TEXT-REG''','cell-015c')
r(19,'"10 subjects with the 0.4 s picture": beh','"also without trials after a miss": beh[beh.keep & ~miss_before], "10 subjects with the 0.4 s picture": beh')
r(25,'m = q.pivot_table(','r = A.gamma_glmm(q.rt, A.design(q, False).assign(dbs_x_interference=X.dbs*X.interference), q.subject)["table"].loc["dbs_x_interference"]; print("identity link without the ratings in the model: coefficient", round(r.coef, 4), "95% interval", round(r.lo, 4), "to", round(r.hi, 4), "t", round(r.t, 2), "p", round(r.p, 4))\nm = q.pivot_table(')
c=by['cell-034'].source; k=c.index('data = {"power"'); e=c.index('res = A.run_tests'); 
c=c[:k]+'''half = lambda m: (lambda o: o[m] if m in o else o["coarse"])     # only sub-01 has a first registration
def pw(model, norm): f = half(model); return {(l, r, b): join(lambda o: f(o)[norm][j][l, b]) for l in ("stim", "resp") for j, r in enumerate(A.ROIS) for b in BANDS}
def ep(model): f = half(model); return {(l, r, "erp"): (subj["sub-01"]["main"]["erp"][l][0], np.concatenate([f(subj[s])["erp"][l][1][:, j] for s in A.EEG])) for l in ("stim", "resp") for j, r in enumerate(A.ROIS)}
data = {"power": pw("main", "methods"), "power code": pw("main", "code"), "erp": ep("main"), "fcz": {(l, "FCZ", "erp"): join(lambda o: o["fcz"][l]) for l in ("stim", "resp")},
        **{k: {(l, "FZ", b): join(lambda o: o["fz"][n][l, b]) for l in ("stim", "resp") for b in BANDS} for k, n in (("fz", "methods"), ("fz code", "code"))}}
for m in ["unmapped"]+A.HEADS: data[f"power {m}"], data[f"erp {m}"] = pw(m, "methods"), ep(m)
for s in A.EEG: [subj[s].pop(m, None) for m in ["main", "unmapped"]+A.HEADS]       # the joined copies are used from here on
opt = {k: dict(add_one=not k.startswith("f")) for k in data}
for k in ("power", "erp", "fz", "fcz"):
    for n, o in (("without sub-01", dict(without="sub-01")), ("no ratings", dict(ratings=False)), ("10000", dict(n_perm=10000))): data[f"{k} {n}"], opt[f"{k} {n}"] = data[k], {**opt[k], **o}
OWN = {"power": "fig3c-dbs-theta-aifg-stim", "erp": "fig4c-dacc-erp-interference", "fz": "figs4a-dbs-theta-fz", "fcz": "figs5ab-interference-erp-fcz"}   # the claim whose seeds a cell uses
TESTS = {"power": [OWN["power"], "fig3d-dbs-theta-aifg-resp", "fig3ef-dbs-specific-to-theta", "figs1-no-eeg-dbs-interference-interaction", "figs7-interference-alpha-beta-timing"], "erp": [OWN["erp"], "fig4ef-no-dbs-effect-on-erp", "fig4g-interference-arousal-only", "figs1-no-eeg-dbs-interference-interaction"], "fz": [OWN["fz"], "figs4a-no-interference-theta-fz"], "fcz": [OWN["fcz"], "figs5cd-dbs-erp-fcz"]}
TESTS["power code"], TESTS["fz code"] = TESTS["power"], TESTS["fz"]; MANY = {"power 10000": TESTS["power"][1:4], "erp 10000": TESTS["erp"][2:], "fz 10000": TESTS["fz"], "fcz 10000": []}; VARSEED = {k: A.seeds(c)[0] for k, c in OWN.items()}
def seed(k, i=0): return VARSEED[k.split()[0]] if k not in TESTS and k not in MANY else A.seeds(OWN[k.split()[0]])[i]
jobs = [(k, A.seeds(c)[0]) for k, v in MANY.items() for c in v] + [(k, s) for k in TESTS for c in TESTS[k] for s in A.seeds(c)] + [(k, seed(k)) for k in data if k not in TESTS and k not in MANY]
'''+c[e:]
c=c.replace('A.run_tests({k: (v, df) for k, v in data.items()}, jobs)','A.run_tests({k: (v, df, opt[k]) for k, v in data.items()}, jobs)')
a=c.index('def pw(model, norm): return'); b=c.index('half = lambda m'); c=c[:a]+c[b:]
c=c.replace('VAR = {"power": ["power code", "power coarse", "power unmapped"], "erp": ["erp coarse", "erp unmapped"]}','ALT = A.HEADS+["unmapped", "without sub-01", "no ratings"]; VAR = {"power": ["power code"]+[f"power {m}" for m in ALT], "erp": [f"erp {m}" for m in ALT]}; J = {}     # J: the outcome of each claim as a function of the variant')
by['cell-034'].source=c
r(41,'t, y = data[k][lock, label, band]; t = t-(.4 if lock == "stim" else 0); return t, y','t, y = data[k][lock, label, band]; t = t-(.4 if lock == "stim" else 0); return t, y.astype(np.float32)')
nbformat.write(nb,p)
E
cd $TMPDIR/dev; cp entries/widge-2019/reproduce_widge_2019.ipynb orig.ipynb; python -c 1; venv/bin/python nbedit.py && echo ok; date -u
```

```
ok
Sat Dec 26 17:21:54 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/nbedit2.py <<'E'
exec(open('nbedit.py').read().split("by['cell-003'].source=")[0])
r(34,'J = {}     # J: the outcome of each claim as a function of the variant','J = {}\ndef fam(f, v): k = f"{f} {v}".strip(); return k if k in data else f      # the data of family f under variant v; the main data where the variant does not touch it\ndef keep(claim, f, **own): J[claim] = (f, own)      # the outcome of a claim as a function of the variant, with the claims whose seeds it uses')
f3e='fig3ef-dbs-specific-to-theta'; g4='fig4g-interference-arousal-only'
def add(i,line): c=by[f'cell-{i:03d}']; c.source+='\n'+line
add(41,'''def judge(k): t, y = curve(k, "stim", AI); c = y.mean(0); return "reproduced" if (c[(t >= 0) & (t <= 1.1)] > c[(t >= -.9) & (t <= -.5)].mean()).all() else "not reproduced"
keep("fig3cd-task-theta-aifg", lambda v, j=judge: j(fam("power", v)))''')
add(44,'keep("fig3c-dbs-theta-aifg-stim", lambda v, j=judge: j(fam("power", v))[-1], power="fig3c-dbs-theta-aifg-stim")')
add(47,'keep("fig3d-dbs-theta-aifg-resp", lambda v, j=judge: j(fam("power", v))[-1], power="fig3d-dbs-theta-aifg-resp")\nprint("10,000 permutations, this claim\'s first seed:", judge("power 10000"), "| all q of the cluster at the response:", clusters("power 10000").query("term == \'dbs\' and label == @AI and band == \'theta\' and lock == \'resp\'")[["start", "end", "p", "q"]].round(4).values.tolist()); print("code normalization, five seeds:", [judge("power code", i) for i in range(5)])')
add(50,f'print("10,000 permutations:", *counts("power 10000")); print("code normalization, five seeds:", [counts("power code", i) for i in range(5)]); keep("{f3e}", lambda v: counts(fam("power", v))[-1], power="{f3e}")')
add(53,f'print("10,000 permutations:", left("power 10000")); print("code normalization, five seeds:", [left("power code", i) for i in range(5)]); keep("figs3-dbs-theta-left-favored", lambda v: left(fam("power", v))[-1], power="{f3e}")')
add(56,f'keep("discussion-dbs-theta-medial-lateral", lambda v: groups(fam("power", v))[1][4:], power="{f3e}")')
add(59,'''def both(k): R_ = ranking(k, "stim", "trials"); return ["not reproduced", "partially reproduced", "reproduced"][sum(R_[c].idxmax() == "left aIFG" for c in R_)]
keep("results-aifg-largest-theta-effects", lambda v: both(fam("power", v)))''')
add(62,f'print("10,000 permutations:", *timing("power 10000")); keep("fig3g-theta-cluster-timing", lambda v: timing(fam("power", v))[-1], power="{f3e}")')
add(71,'for k in ("fz without sub-01", "fz no ratings", "fz 10000"): print(k, *judge(k))\nkeep("figs4a-dbs-theta-fz", lambda v, j=judge: j(fam("fz", v))[-1], fz="figs4a-dbs-theta-fz")')
r(74,'[("fz code", 0)]','[("fz code", i) for i in range(5)] + [(k, 0) for k in ("fz 10000", "fz without sub-01", "fz no ratings")]')
add(74,'''def judge(k): c = clusters(k); return "not reproduced" if ((c.term == "interference") & (c.band == "theta") & (c.q < .05)).any() else "reproduced"
keep("figs4a-no-interference-theta-fz", lambda v, j=judge: j(fam("fz", v)), fz="figs4a-no-interference-theta-fz")''')
add(87,'keep("fig4c-dacc-erp-interference", lambda v, j=judge: j(fam("erp", v))[-1], erp="fig4c-dacc-erp-interference")')
add(90,'keep("fig4ef-no-dbs-effect-on-erp", lambda v: "not reproduced" if len(sig(fam("erp", v), "dbs")) else "reproduced", erp="fig4ef-no-dbs-effect-on-erp")')
add(93,f'print("10,000 permutations:", *judge("erp 10000")); keep("{g4}", lambda v, j=judge: j(fam("erp", v))[-1], erp="{g4}")')
add(96,'''def judge2(k): a, b = sig(k, "interference", None, "resp", col="p"), sig(k, "interference", None, "stim", col="p"); pre = a[a.end <= 0]; return "reproduced" if len(pre) and not len(b) else "partially reproduced" if len(pre) else "not reproduced"
print({k: judge2(k) for k in ("fcz without sub-01", "fcz no ratings")}); keep("figs5ab-interference-erp-fcz", lambda v: judge2(fam("fcz", v)), fcz="figs5ab-interference-erp-fcz")''')
add(99,'''def judge3(k): return ["not reproduced", "partially reproduced", "reproduced"][sum(len(sig(k, "dbs", None, l, col="p")) > 0 for l in ("stim", "resp"))]
print({k: judge3(k) for k in ("fcz without sub-01", "fcz no ratings")}); keep("figs5cd-dbs-erp-fcz", lambda v: judge3(fam("fcz", v)), fcz="figs5cd-dbs-erp-fcz")''')
r(102,'for a, b in (("power code", "erp"), ("power coarse", "erp coarse"), ("power unmapped", "erp unmapped")):','for a, b in [(fam("power", v), fam("erp", v)) for v in ["code"]+ALT]:')
add(102,f'keep("fig3g-dbs-separate-from-interference", lambda v, j=judge: j(fam("power", v), fam("erp", v))[-1], power="{f3e}", erp="{g4}")')
add(105,'''print("10,000 permutations, smallest corrected p:", {k: clusters(k).query("term == @T").q.min().round(4) for k in ("power 10000", "erp 10000")}); show(sig("erp 10000", T))
keep("figs1-no-eeg-dbs-interference-interaction", lambda v: "not reproduced" if len(sig(fam("power", v), "dbs_x_interference"))+len(sig(fam("erp", v), "dbs_x_interference")) else "reproduced", power="figs1-no-eeg-dbs-interference-interaction", erp="figs1-no-eeg-dbs-interference-interaction")''')
add(108,'keep("figs7-interference-alpha-beta-timing", lambda v, j=judge: j(fam("power", v))[1].split("s, ")[1], power="figs7-interference-alpha-beta-timing")')
s=by['cell-112'].source; a=s.index('for k in ("power",'); b=s.index('print("with 8 subjects'); 
by['cell-112'].source=s[:a]+'''def judge(k): c = corr(k); n = int((c.abs() > .25).any(axis=1).sum()); neg = bool((c.loc[["left aMFG 2", "left aIFG"]] < 0).all().all()); return c, n, neg, ["not reproduced", "partially reproduced", "reproduced"][(abs(n-5) <= 1) + neg]
for k in ["power"]+[v for v in VAR["power"] if v != "power no ratings"]:
    if "without" in k: continue
    c, n, neg, o = judge(k); print(f"{k}: {n} of 10 labels above 0.25 in either time-lock (stim {int((c.stim.abs() > .25).sum())}, resp {int((c.resp.abs() > .25).sum())}); negative in aMFG 2 and aIFG in both: {neg}; {o}")
    if k in ("power", "power code"): print("  ", c.round(2).T.to_string().replace("\\n", "\\n   "))
keep("figs6-theta-rt-correlation", lambda v, j=judge: j(fam("power", v))[-1] if v != "without sub-01" else "")
x8 = np.arange(8) != A.EEG.index("sub-01"); print("without sub-01, r in left aIFG and aMFG 2 (stim, resp):", {name(r): [round(stats.pearsonr(onoff("power", r, "theta", l)[x8], rt8[x8])[0], 2) for l in ("stim", "resp")] for r in (AI, "dlpfc_4-lh")})
'''+s[b:]
r(115,'''for k in ("power code", "power coarse", "power unmapped"): x, w = dtheta(k)''','''for k in VAR["power"]: x, w = dtheta(k)''')
add(115,'keep("fig5c-theta-madrs-correlation", lambda v, j=judge: j(dtheta(fam("power", v))[0]).split("; ")[1], power="fig3c-dbs-theta-aifg-stim")')
r(118,'for k in ("power", "power code", "power coarse", "power unmapped"):','for k in ["power"]+VAR["power"]:')
add(118,'keep("fig5d-theta-response-auc", lambda v: "reproduced" if abs(max(x := auc(resp[A.EEG], dtheta(fam("power", v))[0]), 1-x)-.87) <= .087 else "not reproduced", power="fig3c-dbs-theta-aifg-stim")')
after(125,'markdown','''## 9. How the outcomes depend on the choices

Every claim on the regressions, judged under each variant of section 4 with the first seed of its test (R reproduced, P partially reproduced, N not reproduced; a dot where the variant gives the outcome of the main analysis). The `code` column has the power normalization of the paper's code, and `10000` the main analysis with 10,000 permutations, run for the claims whose outcome changes with the seed and those that share their tests. `without sub-01` and `no ratings` change the regressions only, so the clinical correlations use all subjects there. The main analysis decides the outcomes.''','cell-125a')
after('cell-125a','code','''C1 = {"reproduced": "R", "partially reproduced": "P", "not reproduced": "N", "": ""}; TAB = {}
for claim, (f, own) in J.items():
    OWN.update(own); m = C1[f("")]; TAB[claim] = {"main": m}
    for v in ["code", "10000"]+ALT:
        if v == "10000" and not (own and all(own[k] in MANY[f"{k} 10000"] for k in own)): TAB[claim][v] = ""; continue
        o = C1[f(v)]; TAB[claim][v] = "." if o == m else o
TAB = pd.DataFrame(TAB).T; print(TAB.rename(columns={"scalp threshold": "scalp", "cap to front": "front", "cap to back": "back", "rank covariance": "rank cov", "first registration": "first reg", "without sub-01": "no sub-01"}).to_string())''','cell-125b',['choices'])
after('cell-125b','markdown','TEXT-CHOICES','cell-125c')
r(126,'## 9. Blocked','## 10. Blocked')
nbformat.write(nb,p)
E
cd $TMPDIR/dev; venv/bin/python nbedit2.py && cat > mkdev.py <<'E'
import nbformat
nb=nbformat.read('entries/widge-2019/reproduce_widge_2019.ipynb',4)
for c in nb.cells:
    if c.id=='cell-002': c.source='import sys; sys.path.insert(0,"/tmp/claude-1001/dev"); import common\n'+c.source.replace('A.files()','A.files()')
    if c.id=='cell-003': c.source=c.source.replace('with A.pool(4) as ex: anat = list(ex.map(A.anatomy, A.EEG)); regs = dict(zip(A.EEG, ex.map(A.register, A.EEG)))','import pickle; anat=[pickle.load(open(common.C+s+".pkl","rb"))[2] for s in A.EEG]\nwith A.pool(4) as ex: regs = dict(zip(A.EEG, ex.map(A.register, A.EEG)))').replace('with A.pool(3) as ex: subj = dict(zip(A.EEG, ex.map(A.subject, A.EEG, [beh]*8, anat, [tmpl]*8, [regs[s] for s in A.EEG], [first["M"]]+[None]*7, chunksize=1)))','subj={s:pickle.load(open(common.C+f"out-{s}.pkl","rb")) for s in A.EEG}')
nbformat.write(nb,'dev.ipynb')
E
venv/bin/python mkdev.py; uv pip install -q --python venv/bin/python ipykernel nbconvert; venv/bin/python -m ipykernel install --prefix venv --name devk >/dev/null 2>&1; (time JUPYTER_PATH=$PWD/venv/share/jupyter venv/bin/jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.kernel_name=devk --ExecutePreprocessor.timeout=3000 dev.ipynb --output dev_out.ipynb) 2>&1 | tail -8; date -u; free -g | head -2; venv/bin/python - <<'E'
import json
for c in json.load(open('dev_out.ipynb'))['cells']:
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print(c['id'],o['ename'],o['evalue'][:300])
E
```

```
[NbConvertApp] Converting notebook dev.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 1433576 bytes to dev_out.ipynb

real	15m55.820s
user	52m6.014s
sys	0m28.021s
Sat Dec 26 17:38:31 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           5          14
cell-087 TypeError list indices must be integers or slices, not str
cell-090 TypeError list indices must be integers or slices, not str
cell-093 TypeError list indices must be integers or slices, not str
cell-096 TypeError list indices must be integers or slices, not str
cell-099 TypeError list indices must be integers or slices, not str
cell-102 TypeError list indices must be integers or slices, not str
cell-105 TypeError list indices must be integers or slices, not str
cell-108 TypeError list indices must be integers or slices, not str
cell-112 TypeError list indices must be integers or slices, not str
cell-115 TypeError list indices must be integers or slices, not str
[... 3 more lines not kept]
```

**Agent**

All the failures come from one thing: the resting-state cell reuses the name `J`. I'll rename it and cache the test results in the development copy so later passes are quick.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -i 's/^nbformat.write(nb,p)$/r(77,"J = [(s, st, w)","todo = [(s, st, w)"); r(77,"zip(J, ex.map(A.rest_epochs, *zip(*J)))","zip(todo, ex.map(A.rest_epochs, *zip(*todo)))")\nnbformat.write(nb,p)/' nbedit2.py; cp orig.ipynb entries/widge-2019/reproduce_widge_2019.ipynb; venv/bin/python nbedit.py && venv/bin/python nbedit2.py
cat >> common.py <<'E'
_rt=A.run_tests
def run_tests(data,jobs,workers=4):
    p=C+'res.pkl'; done=pickle.load(open(p,'rb')) if os.path.exists(p) else {}
    todo=[j for j in jobs if j not in done]
    if todo: done.update(_rt(data,todo,workers)); pickle.dump(done,open(p,'wb'))
    return {j:done[j] for j in jobs}
A.run_tests=run_tests
_re=A.rest_epochs
def rest_epochs(*a):
    p=C+'rest-'+'-'.join(a)+'.pkl'
    if not os.path.exists(p): pickle.dump(_re(*a),open(p,'wb'))
    return pickle.load(open(p,'rb'))
A.rest_epochs=rest_epochs
E
cat > rundev.sh <<'E'
cd $TMPDIR/dev; venv/bin/python mkdev.py; JUPYTER_PATH=$PWD/venv/share/jupyter venv/bin/jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.kernel_name=devk --ExecutePreprocessor.timeout=3000 dev.ipynb --output dev_out.ipynb >/dev/null 2>&1
venv/bin/python - <<'P'
import json
for c in json.load(open('dev_out.ipynb'))['cells']:
    for o in c.get('outputs',[]):
        if o['output_type']=='error': print(c['id'],o['ename'],o['evalue'][:300])
P
E
venv/bin/python - > o1.txt <<'E'
import json
for c in json.load(open('dev_out.ipynb'))['cells']:
    if c['cell_type']=='code':
        print('###',c['id'],c['metadata'].get('tags')); print(''.join(''.join(o.get('text') or []) for o in c['outputs'])[:7000])
E
bash rundev.sh; date -u; sed -n '/### cell-003/,/### cell-008/p;/### cell-010/,/### cell-011/p;/### cell-015b/,/### cell-034/p' o1.txt | cut -c1-420
```

```
Sat Dec 26 17:54:18 UTC 2026
### cell-003 None
minutes so far: 0.3

### cell-005 ['sanity']
             trials  interference  images  missed  wrong  kept  mean_rt  max_rt  picture_to_MSIT_s
subject dbs                                                                                       
sub-01  0       144            72      72       0      1   137    0.652   1.026              0.416
        1       144            72      72       0      1   141    0.621   0.973              0.416
sub-02  0       144            72      72       0      0   143    0.780   1.362              0.417
        1       144            72      72       0      1   140    0.761   1.411              0.417
sub-03  0       144            72      72       0      2   139    0.748   1.260              0.417
        1       144            72      72       0      4   136    0.689   1.100              0.417
sub-04  0       144            72      72       0      0   142    0.682   1.227              0.417
        1       144            72      72       0      0   140    0.695   1.187              0.416
sub-05  0       144            72      72       0      5   135    0.796   1.415              0.417
        1       144            72      72       0      1   142    0.779   1.306              0.417
sub-06  0       144            72      72       0      7   129    1.166   2.715              0.716
        1       144            72      72       0      6   131    1.211   2.479              0.716
sub-07  0       144            72      72       1      1   139    0.945   1.927              0.716
[... 139 more lines not kept]
```

**Agent**

No errors on the second pass. Now the regression results and the table of outcomes by variant.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > dump.py <<'E'
import json
for c in json.load(open('dev_out.ipynb'))['cells']:
    if c['cell_type']=='code':
        print('###',c['id'],c['metadata'].get('tags')); print(''.join(''.join(o.get('text') or []) for o in c['outputs']).replace('np.float64(','(').replace('np.int64(','('))
E
venv/bin/python dump.py > o2.txt; sed -n '/### cell-125b/,$p' o2.txt; sed -n '/### cell-034/,/### cell-059/p' o2.txt | head -c 26000
```

```
### cell-125b ['choices']
                                          main code 10000 coarse thin skull thick skull scalp front back rank cov first reg unmapped no sub-01 no ratings
fig3cd-task-theta-aifg                       R    .            .          .           .     .     .    .        .         .        .         .          .
fig3c-dbs-theta-aifg-stim                    P    .            .          .           .     .     .    .        .         .        N         N          .
fig3d-dbs-theta-aifg-resp                    R    .     .      N          N           .     .     N    N        N         .        N         N          N
fig3ef-dbs-specific-to-theta                 P    R     .      R          R           .     .     N    R        .         .        N         N          .
figs3-dbs-theta-left-favored                 R    .     .      N          .           .     N     .    .        .         N        N         .          .
discussion-dbs-theta-medial-lateral          R    P     .      .          .           .     .     .    .        .         .        .         P          .
results-aifg-largest-theta-effects           P    .            .          .           .     .     .    .        .         .        .         .          .
fig3g-theta-cluster-timing                   R    .     .      .          .           .     .     P    P        .         .        N         N          P
figs4a-dbs-theta-fz                          P    .     .      .          .           .     .     .    .        .         .        .         .          .
figs4a-no-interference-theta-fz              N    R     .      .          .           .     .     .    .        .         .        .         R          .
fig4c-dacc-erp-interference                  N    .            .          .           .     .     P    .        .         .        .         P          .
fig4ef-no-dbs-effect-on-erp                  N    .            .          .           .     .     .    .        .         .   
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/### cell-059/,/### cell-078/p' o2.txt | grep -v "power unmapped\|power coarse" | cut -c1-900 | head -c 24000
```

```
### cell-059 ['claim:results-aifg-largest-theta-effects']
power          stim mean over trials   {'DBS effect': 'left aIFG 0.82 dB, rank 1; largest left aIFG 0.82, left pIFG 0.66, left pMFG 1 0.60', 'task effect': 'left aIFG 0.52 dB, rank 12; largest left rACC 0.98, left dACC 0.91, left aMFG 2 0.86'}
power          stim mean over subjects {'DBS effect': 'left aIFG 0.75 dB, rank 1; largest left aIFG 0.75, left pIFG 0.61, left pMFG 1 0.53', 'task effect': 'left aIFG 0.52 dB, rank 12; largest left rACC 0.98, left dACC 0.92, left aMFG 2 0.87'}
power          resp mean over trials   {'DBS effect': 'left aIFG 0.74 dB, rank 1; largest left aIFG 0.74, left pMFG 1 0.66, left pIFG 0.50', 'task effect': 'left aIFG 1.48 dB, rank 9; largest left rACC 2.31, right rACC 2.00, left aMFG 2 1.85'}
power          resp mean over subjects {'DBS effect': 'left aIFG 0.63 dB, rank 1; largest left aIFG 0.63, left pMFG 1 0.59, right dACC 0.49', 'task effect': 'left aIFG 1.48 dB, rank 9; largest left rACC 2.32, right rACC 2.01, left aMFG 2 1.85'}
power code     stim mean over trials   {'DBS effect': 'left aIFG 0.90 dB, rank 1; largest left aIFG 0.90, left aMFG 2 0.77, left pMFG 1 0.60', 'task effect': 'left aIFG 0.52 dB, rank 12; largest left rACC 0.98, left dACC 0.91, left aMFG 2 0.86'}
power code     stim mean over subjects {'DBS effect': 'left aIFG 0.81 dB, rank 1; largest left aIFG 0.81, left aMFG 2 0.71, left pMFG 1 0.54', 'task effect': 'left aIFG 0.52 dB, rank 12; largest left rACC 0.98, left dACC 0.92, left aMFG 2 0.87'}
power code     resp mean over trials   {'DBS effect': 'left aIFG 0.69 dB, rank 1; largest left aIFG 0.69, left pMFG 1 0.64, left aMFG 2 0.41', 'task effect': 'left aIFG 1.24 dB, rank 10; largest left rACC 1.99, right rACC 1.75, left aMFG 2 1.61'}
power code     resp mean over subjects {'DBS effect': 'left aIFG 0.58 dB, rank 2; largest left pMFG 1 0.60, left aIFG 0.58, right aIFG 0.38', 'task effect': 'left aIFG 1.24 dB, rank 10; largest left rACC 2.00, right rACC 1.76,
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/### cell-087/,/### cell-108/p' o2.txt | cut -c1-1500 | head -c 28000
```

```
### cell-087 ['claim:fig4c-dacc-erp-interference']
left dACC, corrected p < 0.05, five seeds:
   {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
   {'interference': [], 'dbs': []} not reproduced
   {'interference': [], 'dbs': []} not reproduced
   {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
   {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
erp coarse {'interference': [], 'dbs': []} not reproduced
erp thin skull {'interference': [], 'dbs': []} not reproduced
erp thick skull {'interference': [], 'dbs': []} not reproduced
erp scalp threshold {'interference': [], 'dbs': []} not reproduced
erp cap to front {'interference': [('stim', 298, 559)], 'dbs': []} partially reproduced
erp cap to back {'interference': [], 'dbs': []} not reproduced
erp rank covariance {'interference': [], 'dbs': []} not reproduced
erp first registration {'interference': [], 'dbs': []} not reproduced
erp unmapped {'interference': [], 'dbs': []} not reproduced
erp without sub-01 {'interference': [('stim', 298, 557)], 'dbs': []} partially reproduced
erp no ratings {'interference': [], 'dbs': [('stim', 1237, 1415)]} not reproduced
erp | every interference cluster in left and right dACC, corrected or not:
   left dACC     erp   stim    298 to   362 ms  mass   -93.1  p 0.121  q 0.166
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -n '/### cell-108/,/### cell-125b/p' o2.txt | cut -c1-1500 | head -c 26000
```

```
### cell-108 ['claim:figs7-interference-alpha-beta-timing']
main, five seeds:
   16 (a) 13 inside 0.5 to 1.1 s, partially reproduced (b) 12 overlap 0.527 to 0.927 s, partially reproduced
   16 (a) 13 inside 0.5 to 1.1 s, partially reproduced (b) 12 overlap 0.527 to 0.927 s, partially reproduced
   17 (a) 14 inside 0.5 to 1.1 s, partially reproduced (b) 13 overlap 0.527 to 0.927 s, partially reproduced
   17 (a) 14 inside 0.5 to 1.1 s, partially reproduced (b) 13 overlap 0.527 to 0.927 s, partially reproduced
   16 (a) 13 inside 0.5 to 1.1 s, partially reproduced (b) 12 overlap 0.527 to 0.927 s, partially reproduced
power code 18 (a) 15 inside 0.5 to 1.1 s, partially reproduced (b) 14 overlap 0.527 to 0.927 s, partially reproduced
power coarse 15 (a) 11 inside 0.5 to 1.1 s, partially reproduced (b) 10 overlap 0.527 to 0.927 s, partially reproduced
power thin skull 19 (a) 14 inside 0.5 to 1.1 s, partially reproduced (b) 15 overlap 0.527 to 0.927 s, partially reproduced
power thick skull 12 (a) 10 inside 0.5 to 1.1 s, partially reproduced (b) 10 overlap 0.527 to 0.927 s, partially reproduced
power scalp threshold 15 (a) 12 inside 0.5 to 1.1 s, partially reproduced (b) 11 overlap 0.527 to 0.927 s, partially reproduced
power cap to front 25 (a) 21 inside 0.5 to 1.1 s, partially reproduced (b) 20 overlap 0.527 to 0.927 s, partially reproduced
power cap to back 6 (a) 6 inside 0.5 to 1.1 s, reproduced (b) 6 overlap 0.527 to 0.927 s, reproduced
power rank covariance 18 (a) 15 inside 0.5 to 1.1 s, partially reproduced (b) 13 overlap 0.527 to 0.927 s, partially reproduced
power first registration 16 (a) 13 inside 0.5 to 1.1 s, partially reproduced (b) 12 overlap 0.527 to 0.927 s, partially reproduced
power unmapped 21 (a) 15 inside 0.5 to 1.1 s, partially reproduced (b) 14 overlap 0.527 to 0.927 s, partially reproduced
power without sub-01 23 (a) 19 inside 0.5 to 1.1 s, partially reproduced (b) 20 overlap 0.527 to 0.927 s, partially reproduced
power no ratings 17 (a) 14 inside
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; venv/bin/python - <<'E' &
import json,base64
for c in json.load(open('dev_out.ipynb'))['cells']:
    if c['id']=='cell-015b':
        for o in c['outputs']:
            if 'data' in o and 'image/png' in o['data']: open('reg.png','wb').write(base64.b64decode(o['data']['image/png']))
E
venv/bin/python - <<'E'
from common import *
b=A.behavior(); q=b[b.keep]; X=A.design(q,False); X['dbs_x_interference']=X.dbs*X.interference; L=['interference','dbs','trial']
a=[A.gamma_glmm(q.rt,X[L[:k]],q.subject)['aic'] for k in(1,2,3)]; f=A.gamma_glmm(q.rt,X[L+['dbs_x_interference']],q.subject); r=f['table'].loc['dbs_x_interference']; print(a,f['aic']-a[-1],r.lo,r.hi)
n=A.gamma_glmm(q.rt,X[['dbs','trial']],q.subject)['aic']; print('without interference',n)
E
wait; grep -n "first registration" o2.txt | head -3; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/reg.png"
}
```

```
[np.float64(-4840.888695210005), np.float64(-4922.871200312347), np.float64(-4973.068459703648)] -0.8887906422696688 -0.030048853758760964 0.002137663589690836
without interference -2703.4449074898544
460:power first registration
493:power first registration ((-189, 81, (0.041)), 'reproduced')
520:power first registration {'theta': (12), 'alpha': (4), 'beta': (5)} partially reproduced
Sat Dec 26 17:54:58 UTC 2026
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/texts.py <<'E'
# result text per claim: (cell id of the conclusion, heading, text)
T={}
def t(claim,cell,head,*s): T[claim]=(f'cell-{cell:03d}',head,' '.join(s))
t('fig1c-interference-slows-rt',20,'Reproduced','The interference coefficient of the gamma GLM is 223.9 ms (95% interval 215.8 to 231.9, t = 54.6) and the difference of the means is 229.1 ms, both within 22.4 ms of 224. The slowing is present in all 14 subjects (127 to 329 ms). It is 210.3 ms in the 10 subjects whose picture preceded the task by 0.4 s, 232.7 ms when the outlier rule is read as a density below 0.005, 232.9 ms with no outlier rule and 224.7 ms when trials after a missed response are left out too. The inverse link gives t = -53.9.')
t('fig1d-dbs-speeds-rt',23,'Reproduced','The DBS coefficient is -36.9 ms (95% interval -44.5 to -29.3, t = -9.48), within 3.4 ms of 34, so reading (a) meets the criterion. The difference of the means, reading (b), is -41.0 ms and is outside. With the density reading of the outlier rule the coefficient is -38.9 ms and with no outlier rule -40.4 ms, both outside the tolerance, and with trials after a missed response left out too it is -36.6 ms, inside. The match in size depends on the outlier rule; the sign and the test do not (t from -9.19 to -9.82). With ON, 10 of 14 subjects are faster, and two contribute the largest changes (sub-09 -233 ms, sub-10 -148 ms). The inverse link gives t = 10.0 for faster responses.')
t('figs1d-no-dbs-interference-interaction',26,'Reproduced','The DBS x Interference coefficient is -0.0138 (95% interval -0.0298 to 0.0023, t = -1.68, p = 0.092), close to the printed t = -1.68, p = 0.093 and interval -0.031 to 0.002. Without valence and arousal in the model it is -0.0140 (t = -1.70, p = 0.089), so the use of the norms does not decide the outcome. The ON minus OFF difference of the means is -34.7 ms in control and -50.5 ms in interference trials. With the inverse link t = -1.05, p = 0.29.')
t('fig3cd-task-theta-aifg',42,'Reproduced under an assumption','Over all trials left aIFG theta is above baseline at all 114 samples from the MSIT onset to 1.1 s (0.26 to 1.84 dB), reading (a). Per state, reading (b), it is above baseline throughout with ON, and with OFF it is below zero at seven samples (8 to 27 and 94 to 123 ms, lowest -0.06 dB). Reading (a) holds under every variant of section 9. Seven of the 8 subjects are above their own baseline on average (0.38 to 3.40 dB) and sub-02 is below (-0.51 dB).')
t('fig3c-dbs-theta-aifg-stim',45,'Partially reproduced','Left aIFG has one positive DBS theta cluster, from 336 to 703 ms after the MSIT onset (corrected p = 0.023), which covers 50.5% of the decision period against the 90% asked for. All five seeds give this cluster. With the power normalized as in the paper\'s code it runs from 114 to 722 ms (83.7%), still below 90%. The other head models, registrations and covariance cover 39.8 to 49.1%, and leaving the ratings out changes nothing. Without the mapping to the template no cluster is significant, and none is without sub-01, whose change is the largest (2.19 dB). Mean theta over the period is higher with ON in all 8 subjects (0.06 to 2.19 dB).')
t('fig3d-dbs-theta-aifg-resp',48,'Reproduced, and sensitive to the seed','Left aIFG has a positive DBS theta cluster from -179 to 91 ms around the response, within 50 ms of the paper\'s limits, with corrected p = 0.042. The p-value is close to the threshold. Under the claim\'s five seeds it is 0.042, 0.036, 0.031, 0.051 and 0.056, so the last two give no significant cluster, and with 10,000 permutations it is 0.039. The code\'s normalization gives the cluster under all five seeds (-189 to 101 ms, p = 0.016 to 0.035). It is not significant with four of the eight coarser head models of the variants tried (default, thin skull, cap to front, cap to back) nor with the other covariance, without the mapping to the template, without sub-01 or without the ratings, so the result is fragile.')
t('fig3ef-dbs-specific-to-theta',51,'Partially reproduced','Labels with a DBS cluster, summed over the two time-locks, are 8 in theta, 3 in alpha and 1 in beta, so theta outnumbers the other bands together, but these have 4 where the paper has 3. All five seeds give this outcome (theta 8 to 11, alpha 3, beta 1 to 3), as do 10,000 permutations (9, 3 and 1). The beta effect and that of alpha in right pMFG 1 are decreases with ON. With the normalization of the paper\'s code there are 6 to 8 in theta and 1 or 2 in the other bands under the five seeds, which would be reproduced. Coarser head models would also meet the criterion (8, 2 and 1), and turning the cap to the front or leaving out sub-01 would fail it (11, 7 and 7, and 2, 2 and 3). In left aIFG the ON minus OFF difference after the MSIT onset is 0.75 dB in theta, 0.22 in alpha and -0.20 in beta.')
t('figs3-dbs-theta-left-favored',54,'Reproduced','Six labels have a DBS theta cluster, three of them on the right, and the left labels hold 57.4% of the summed duration, above the half the criterion asks for. The five seeds give 57.4, 61.7, 50.1, 53.6 and 51.1%, and 10,000 permutations 53.6%, so the margin is small. With the normalization of the paper\'s code the left share is 86.7 to 92.7%. With sub-01 registered by the scalp alone, as in the first version of this analysis, it is 48.5% and the claim would not be reproduced, and the same holds with the default coarser head model (50.0%), another scalp threshold (46.1%) and without the mapping (44.0%).')
t('discussion-dbs-theta-medial-lateral',57,'Reproduced','Positive DBS theta clusters are found in the cingulate (left and right rACC, right dACC, right mCC), in dorsolateral PFC (left pMFG 1) and in ventrolateral PFC (left aIFG), so each of the three groups has one, under all five seeds and all head models. SFG has none, as in the paper\'s figures, so with medial PFC read as SFG alone, reading (b), the claim would hold in part. With the normalization of the paper\'s code no cingulate label has a cluster, and without sub-01 no ventrolateral label has one; both would be partial.')
t('results-aifg-largest-theta-effects',60,'Partially reproduced under an assumption','From 0 to 400 ms after the MSIT onset left aIFG has the largest ON minus OFF theta difference of the 20 labels (0.82 dB over trials, 0.75 dB over subjects), but ranks 12th for the rise over baseline (0.52 dB; left rACC, the largest, has 0.98 dB). Every variant of section 9 gives the same outcome. Around the response it also ranks first for DBS (0.74 dB, left pMFG 1 0.66 dB) and ninth for the task (1.48 dB).')
t('fig3g-theta-cluster-timing',63,'Reproduced','Of the significant DBS theta cluster mass, 86.0% of the stimulus-locked part lies between the MSIT onset and the mean response, and 88.9% of the response-locked part before the response, both within tolerance of 79.93 and 87.73%. The first is near the upper limit of 87.92%. Reading (b), the code\'s mean over clusters, gives 85.6 and 84.6%. Over the five seeds reading (a) gives 85.9 to 87.8% and 88.9 to 93.5%. The code\'s normalization gives 75.0 and 88.2%. Turning the cap by 10 degrees to the front or back puts the first share out of tolerance (89.0 and 89.5%), and without sub-01 there is no stimulus-locked cluster to measure.')
t('figs2b-source-oscillations',66,'Reproduced','Between the picture onset and 1.4 s after the MSIT onset the mean time course of left aIFG changes direction 41 times with OFF and 39 times with ON, and crosses zero 13 and 11 times. It ranges from -0.138 to 0.057 dSPM with OFF and from -0.035 to 0.186 with ON, where it is positive at 92% of the samples. The criterion is a weak test, since almost any signed source estimate would meet it.')
t('figs2cd-theta-non-phase-locked',69,'Reproduced','From the MSIT onset to the mean response the non-phase-locked theta increase in left aIFG is 1.105 dB and the phase-locked change 0.104 dB. With the median evoked response, as in the code, they are 1.148 and 0.060 dB. The non-phase-locked part is the larger in 7 of the 8 subjects. In sub-05 it is about zero, and in sub-02 it is a decrease of 0.65 dB.')
t('figs4a-dbs-theta-fz',72,'Partially reproduced','Fz has a positive DBS theta cluster from -12 to 268 ms (corrected p = 0.024), whose end matches and whose start is 212 ms later than the paper\'s, and one from -720 to -286 ms before the response (corrected p below 0.001), whose start is 106 ms earlier. The second stimulus-locked cluster, 529 to 674 ms, has the paper\'s limits but does not survive the correction (p = 0.072, corrected 0.108). One alpha cluster is significant (-459 to -305 ms from the response), where the paper has none. All five seeds and 10,000 permutations agree, and leaving out the ratings changes nothing. With the normalization of the paper\'s code there are three theta clusters, -186 to 268 ms, 529 to 722 ms and -701 to -295 ms, and none in alpha or beta. Five of the six limits are then within 50 ms.')
t('figs4a-no-interference-theta-fz',75,'Not reproduced','One theta cluster of the interference term is significant, from -1000 to -836 ms, at the start of the response-locked window (corrected p = 0.023, 0.023 to 0.037 over the five seeds and 0.034 with 10,000 permutations). No stimulus-locked theta cluster is. With the normalization of the paper\'s code the same cluster has a corrected p of 0.0504 to 0.063 over the five seeds, which would be reproduced, and without sub-01 no theta cluster is significant (smallest corrected p 0.168). In alpha there are response-locked clusters from 313 to 487 and 506 to 641 ms (corrected p = 0.010), and in beta stimulus-locked ones from 664 to 732 and 799 to 877 ms, close to those of the paper\'s figure, which do not survive the correction (corrected p = 0.091 and 0.066).')
t('fig4c-dacc-erp-interference',88,'Not reproduced','Left dACC has no interference cluster with corrected p < 0.05 under any of the five seeds. Before correction it has three stimulus-locked ones, 298 to 362 ms (p = 0.121), 387 to 443 ms (p = 0.228) and 499 to 554 ms (p = 0.126), in and just after the paper\'s 291 to 473 ms. They join into one significant cluster, 298 to 559 ms, with the caps turned 10 degrees to the front, and 298 to 557 ms without sub-01, which would be partial. The other variants have none. The outcome therefore depends on head models and registrations that this analysis had to replace, and it cannot be assigned to the paper. Three of the five seeds, the first among them, give a DBS cluster in left dACC, from 1237 to 1415 ms.')
t('fig4ef-no-dbs-effect-on-erp',91,'Not reproduced','Eighteen DBS clusters in nine labels have a corrected p < 0.05, among them left aIFG (-23 to 238 and 273 to 677 ms after the MSIT onset, -431 to 105 ms around the response), right dACC (358 to 668 ms) and right pMFG 2 (554 to 1072 ms). The five seeds give 13 to 18 clusters in 7 to 9 labels, and every variant has some (3 to 17). The differences are small, at most 0.26 of the standard deviation of single trials in any label. The labels and the count change with the head model, which is a substitute here. At FCz, which needs none, DBS has an effect in the paper as well.')
t('fig4g-interference-arousal-only',94,'Partially reproduced, and sensitive to the seed','Interference has stimulus-locked clusters in left mCC (327 to 569 ms), right mCC (-2 to 180 ms) and left SFG (401 to 600 ms), all with corrected p = 0.043, and none in dACC, so two of the three midline labels show the effect. DBS has clusters in five labels, where the paper has none, and arousal has none. The interference effects are at the threshold. Four of the five seeds give them and one gives none, and with 10,000 permutations none is significant, which would be not reproduced. The default coarser head model and the thicker skull have none either. With the caps turned to the front and without sub-01 all three midline labels have a cluster.')
t('figs5ab-interference-erp-fcz',97,'Reproduced','At FCz interference has two response-locked clusters with p < 0.05, both before the response, from -708 to -572 ms (p = 0.011) and -462 to -226 ms (p below 0.001), close to the shading of the paper\'s figure. No stimulus-locked cluster reaches 50 ms (largest |t| 2.65). The five seeds agree, and so do the tests without sub-01 and without the ratings.')
t('figs5cd-dbs-erp-fcz',100,'Reproduced','At FCz DBS has a cluster from 364 to 468 ms after the MSIT onset (p = 0.022) and one from 6 to 92 ms after the response (p = 0.022), both more positive with ON, at the times shaded in the paper\'s figure (p = 0.024 for both). Over the five seeds p is 0.022 to 0.025 and 0.019 to 0.029. Without the ratings the outcome is the same, and without sub-01 only one of the two time-locks has a cluster.')
t('fig3g-dbs-separate-from-interference',103,'Not reproduced','DBS has stimulus-locked theta clusters in four labels (left aIFG, left pMFG 1, left and right rACC) and interference has none in theta, so no label has both. Interference has evoked potential clusters along the midline (left SFG, left and right mCC), as in the paper. DBS has evoked potential clusters too, in five labels, which the criterion excludes. The five seeds agree. Of the variants only the covariance shrunk in the rank space, where DBS has no evoked potential cluster, would be reproduced. As the evoked potentials depend on the substitute head models, the failure cannot be assigned to the paper.')
t('figs1-no-eeg-dbs-interference-interaction',106,'Reproduced, and sensitive to the seed','No cluster of the DBS x Interference term has a corrected p < 0.05, among 50 clusters in band power (smallest corrected p 0.308) and 18 in evoked potentials (0.060). Fz and FCz have none. The result for evoked potentials depends on the seed. Three of the five give one cluster, in right aMFG 1 from -185 to 97 ms around the response, with a corrected p that rounds to 0.050. With 10,000 permutations its corrected p is 0.068 and there is no significant cluster. Three variants have such a cluster (another scalp threshold, the caps turned to the front, no mapping to the template).')
t('figs7-interference-alpha-beta-timing',109,'Partially reproduced','Of 16 stimulus-locked interference clusters in alpha and beta, 13 lie inside 0.5 to 1.1 s after the MSIT onset, reading (a), and 12 overlap 0.527 to 0.927 s, reading (b). The three outside (a) are in right dACC (alpha, 1118 to 1408 ms), left SFG (alpha, 1176 to 1417 ms) and right SFG (beta, 1427 to 1523 ms), beyond the end of the axis of the paper\'s figure at 1.1 s, which could not have shown them. Read strictly, "all" does not hold and the claim would be not reproduced; the outcome is partial by the rule stated above the test. Both readings give the same outcome, as do the five seeds and every variant but one (the caps turned to the back, where all 6 clusters are inside).')
t('figs6-theta-rt-correlation',113,'Not reproduced','All ten left labels have a correlation above 0.25 in absolute size in one of the time-locks, where the paper has five, and all are positive, so subjects with more theta were less quickened. In left aIFG r is 0.51 and 0.46, and in left aMFG 2 0.66 and 0.63. With the normalization of the paper\'s code four labels exceed 0.25 and r is negative in left aMFG 2 (-0.44, -0.33) and aIFG (-0.05, -0.17), which would be reproduced. The head models and registrations do not change the outcome. The criterion is a weak test, since with 8 subjects a correlation above 0.25 arises by chance in 55% of tests.')
t('fig5c-theta-madrs-correlation',116,'Not reproduced','Over the cluster of left aIFG (336 to 703 ms) r = -0.21 between the theta change and the MADRS change (p = 0.64 by Fisher\'s Z, 0.62 by the t distribution), where the paper has r = 0.76. Over the period of Figure 3c (-20 to 770 ms) r = -0.15. With the normalization of the paper\'s code r = 0.60 (p = 0.12) over its own cluster and 0.69 (p = 0.061) over the period of Figure 3c, positive as in the paper but not significant. Leaving out one subject at a time, r stays between -0.36 and 0.08 (-0.06 without sub-01), and the other head models and registrations give -0.33 to -0.08.')
t('fig5d-theta-response-auc',119,'Not reproduced','The area under the curve is 0.60 (interval 0.5 to 1.0 under all five seeds) for five responders and three others, where the paper has 0.87. With the normalization of the paper\'s code it is 0.867 (interval 0.57 to 1.0), the paper\'s values, with the larger theta change in non-responders, which would be reproduced. The other head models and registrations give 0.53 or 0.60.')
t('fig5eh-hypomania-weak-association',125,'Reproduced','For the response time change r = -0.52 (p = 0.070, 13 subjects, area 0.86), close to the threshold and to the paper\'s r = -0.49, p = 0.09. For the theta change r = -0.10 (p = 0.84, 7 subjects, area 0.58), where the paper has r = 0.14 and the same area. With the normalization of the paper\'s code the theta change gives r = -0.08, and with coarser head models -0.14.')
E
echo ok; cd $TMPDIR/dev; venv/bin/python - <<'E'
import pickle,os
r=pickle.load(open(os.environ['TMPDIR']+'/cache/res.pkl','rb'))
from common import A
import zlib
for s in A.seeds('figs4a-no-interference-theta-fz'):
    x=r['fz code',s][0]; x=x[(x.term=='interference')&(x.band=='theta')]; print(x[['lock','p','q']].values.tolist())
for s in A.seeds('figs1-no-eeg-dbs-interference-interaction'): x=r['erp',s][0]; print(x[x.term=='dbs_x_interference'].q.min())
E
```

```
ok
[['stim', 0.131, 0.1572], ['resp', 0.06, 0.06]]
[['stim', 0.145, 0.174], ['resp', 0.063, 0.063]]
[['stim', 0.14, 0.168], ['resp', 0.05, 0.05]]
[['stim', 0.137, 0.16440000000000002], ['resp', 0.059, 0.059]]
[['stim', 0.12, 0.144], ['resp', 0.046, 0.06133333333333333]]
0.05994005994005994
0.06993006993006992
0.049950049950049945
0.049950049950049945
0.049950049950049945
Shell cwd was reset to
```

**Agent**

The numbers check out, apart from two wordings I'll fix. Next come the text cells, the summary, the README and the attempt record.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; python - <<'E'
s=open('texts.py').read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('has a corrected p of 0.0504 to 0.063 over the five seeds, which would be reproduced','has a corrected p of 0.050 to 0.063 over the five seeds, never below 0.05, which would be reproduced')
r('It is not significant with four of the eight coarser head models of the variants tried (default, thin skull, cap to front, cap to back) nor with the other covariance, without the mapping to the template, without sub-01 or without the ratings, so the result is fragile.','Of the eight variants on the coarser mesh three give it (thicker skull, other scalp threshold, first registration) and five do not, and it is not significant without the mapping to the template, without sub-01 or without the ratings either, so the result is fragile.')
r('Coarser head models would also meet the criterion (8, 2 and 1), and turning','The default coarser head model would also meet the criterion (8, 2 and 1), and turning')
r('and without sub-01 there is no stimulus-locked cluster to measure.','leaving out the ratings does so for the second (99.5%), and without sub-01 there is no stimulus-locked cluster to measure.')
open('texts.py','w').write(s)
E
cat > nbedit3.py <<'E'
exec(open('nbedit2.py').read().split("r(34,'J = {}")[0]); from texts import T
def res(cid,head,s): by[cid].source=f'**Result: {head}.** {s}'
for k,(cid,h,s) in T.items(): assert by[cid].source.startswith('**Result'),cid; res(cid,h,s)
r(62,'per.append((s & e).sum()/s.sum()*100)','per.append((s & e).sum()/s.sum()*100 if s.any() else np.nan)      # the code counts to 1.5 s after the picture'); r(62,'np.mean(per)','np.nanmean(per)')
by['cell-015c'].source='''Seven caps lie 5 to 14 mm from the median of the others, turned by at most 13 degrees. The cap of sub-01, fitted to the scalp alone, is turned to the back by 20 degrees and lies 24 mm away, with its rear electrodes on the neck (open circles). The points of this subject fit the scalp as well as those of the others (median 2.5 mm), so that distance did not show it, and its fiducials cannot be used (above). In the analysis the cap of sub-01 therefore has the rotation that takes its electrodes to the median positions of the other seven caps, and only its position is fitted to the scalp. It then lies 7 mm from the others, and its points 2.9 mm from the scalp (median). This assumes that the cap was worn in the usual place. The first registration is kept as a variant, and all results are also given without this subject.'''
r(6,'and 3821 are kept, where the paper keeps 3785.','and 3821 are kept, where the paper keeps 3785. Most of the 36 trials of difference are explained if trials after a missed response are left out as well, which gives 243 trials left out against the 247 of the paper. The Methods and the code leave out trials after an error only (in the code the flag of a trial after a miss is not a number and does not count), so this is shown as a variant. As in the code, the flag passes from the last OFF trial to the first ON trial, which marks 2 trials.')
r(6,'with a median distance of 1.7 to 2.5 mm.','with a median distance of 1.7 to 2.9 mm. How the caps sit on the head is checked below.')
r(30,'The same models with the norms are shown for information; they decide nothing.','The same models with the norms are shown for information; they decide nothing. The terms of `figs1c-model-selection` that need no ratings are also run in models without them.')
c=by['cell-031']; c.source+='''
Q = A.design(q, False).assign(dbs_x_interference=X.dbs*X.interference); aic = [A.gamma_glmm(q.rt, Q[["interference", "dbs", "trial"][:k]], q.subject)["aic"] for k in (1, 2, 3)]; f = A.gamma_glmm(q.rt, Q[["interference", "dbs", "trial", "dbs_x_interference"]], q.subject); r = f["table"].loc["dbs_x_interference"]
print("no ratings in the model, identity link: AIC with interference, + DBS, + trial number:", np.round(aic, 1).tolist(), f"; + DBS x interference {f['aic']-aic[-1]:+.2f}, 95% interval {r.lo:.4f} to {r.hi:.4f}")'''
r(32,"These numbers say nothing about the subjects' own ratings.","These numbers say nothing about the subjects' own ratings. In models without ratings, DBS and trial number lower the AIC (from -4840.9 to -4922.9 and -4973.1) and DBS x Interference lowers it by 0.89 with an interval that includes zero, as the paper says of these terms. The claim needs the rating terms as well, so it stays blocked.")
by['cell-033'].source='''## 4. The regressions on the task EEG

All claims on clusters use the four families of tests run here: band power in the 20 labels, evoked potentials in the 20 labels, band power at Fz and the evoked potential at FCz. Each claim whose criterion runs such a test has its own five seeds: that of the claim and the same plus 1000, 2000, 3000 and 4000. A claim whose criterion takes the clusters of another claim uses that claim's results.

Three things to know about the tests:

- **Ratings.** The paper's regressions have each subject's own valence and arousal ratings of the pictures. They are not in the dataset, so the published norms take their place in every regression here. The valence and arousal terms below are therefore not the paper's. The variant `no ratings` leaves both out.
- **p-values.** The p-value of a cluster is the share of shuffles with a larger cluster. The tests on the labels add one to both counts and the tests at Fz and FCz do not, as in the paper's code (Primary, cell 13). A p-value of zero is therefore possible at the sensors only.
- **Noise covariance.** It is computed as MNE-Python 0.12, the version of the paper's code, does it. MNE-Python 1.13, used for the rest, repeats a component when the data have reduced rank, and its result differed between processors, so that a first version of this notebook gave different clusters on different machines.

The variants use the first seed of one claim per family (`fig3c-dbs-theta-aifg-stim`, `fig4c-dacc-erp-interference`, `figs4a-dbs-theta-fz`, `figs5ab-interference-erp-fcz`), except `code` and `10000`, which use the seeds of the claims:

- `code`: power normalized as the paper's code does it, each trial first divided by its own median over time, and medians for the baseline. The Methods do not describe this. They come first here, as the criterion says.
- `10000`: the main analysis with 10,000 permutations in place of 1000, under the first seed of the claim.
- `coarse`: head models of 1280 triangles per shell in place of 5120. The next seven are made on this mesh and are to be compared with it.
- `thin skull`, `thick skull`: a skull of 3 or 9 mm in place of 6. `scalp threshold`: the scalp cut at 0.35 of the brain's intensity in place of 0.2, with the caps registered again.
- `cap to front`, `cap to back`: every cap turned by 10 degrees. `first registration`: sub-01 fitted to the scalp alone.
- `rank covariance`: the noise covariance shrunk within the space the projections leave.
- `unmapped`: without the 25 smoothing steps of the mapping to the template surface.
- `without sub-01`: seven subjects. `no ratings`: no valence and arousal in the model.

Times are in seconds from the MSIT onset (0.4 s after the picture) or from the response.'''
c=by['cell-076']; c.source+='''

The epochs differ from the paper's in three ways. The recordings last 61 to 106 s where the paper says at least 2 minutes, so five of the ten give 54 to 58 clean epochs and not 60. The paper's code applies a file of projections (against blinks, for example) to a recording that has one and the average reference otherwise (figures_02, cell 14). The snapshot has no such file for the resting recordings, so the average reference is used for all. The variant `code` takes the epochs as the code cuts them, from 1 to 61 s with 0.2 s before each for a baseline.'''
r(107,'Source: Supplementary Figure 7 and its legend.','''Source: Supplementary Figure 7 and its legend.

The criterion says when the claim is reproduced (all clusters meet the reading) and gives no rule for less. The rule for the other outcomes is this attempt's, from the protocol's definition of a partial reproduction ("holds only in part"): partially reproduced when some but not all clusters meet the reading, not reproduced when none does.''')
r(84,'With the epochs cut as in the paper\'s code the test gives three and none.','With the epochs cut as in the paper\'s code the test gives three and none, which would be partially reproduced, so the outcome also depends on how the epochs are cut. The missing projections may contribute.')
by['cell-125c'].source='''What the table shows:

- **Power normalization.** With the version of the paper's code, `fig3ef-dbs-specific-to-theta`, `figs4a-no-interference-theta-fz`, `figs6-theta-rt-correlation` and `fig5d-theta-response-auc` would be reproduced, and `discussion-dbs-theta-medial-lateral` only in part.
- **Permutations.** With 10,000 permutations, of the claims run, only `fig4g-interference-arousal-only` changes. Its interference clusters are then not significant.
- **Head models and registration.** No variant changes the claims on the theta change and clinical response (`fig5c-theta-madrs-correlation`, `fig5d-theta-response-auc`) or `fig4ef-no-dbs-effect-on-erp`. The claims at the threshold (`fig3d-dbs-theta-aifg-resp`, `figs3-dbs-theta-left-favored`, `fig4g-interference-arousal-only`, `figs1-no-eeg-dbs-interference-interaction`) and `fig4c-dacc-erp-interference` change with some of them.
- **sub-01.** Without this subject left aIFG has no significant DBS theta cluster, although the difference has the same sign in the other seven. The DBS theta results in left aIFG rest on it to a large part.
- **Ratings.** Leaving the norms out changes `fig3d-dbs-theta-aifg-resp` and `fig3g-theta-cluster-timing`, both near a limit, and no other claim.'''
s=by['cell-127'].source
def q(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
q('16 claims are reproduced, 6 partially reproduced, 10 not reproduced, and 7 blocked for missing data.','17 claims are reproduced, 7 partially reproduced, 8 not reproduced, and 7 blocked for missing data.')
q('`figs3-dbs-theta-left-favored` | Not reproduced (seed sensitive) | DBS theta effects are spread evenly over the hemispheres','`figs3-dbs-theta-left-favored` | Reproduced | the left labels hold a little over half of the DBS theta effects')
q('with more in alpha and beta than in the paper','with one more in alpha and beta than in the paper')
q('| Not reproduced | the evoked potential part of the separation is missing','| Not reproduced | DBS changes evoked potentials as well as theta')
q('DBS changes evoked potentials in four labels','DBS changes evoked potentials in nine labels')
q('`fig4g-interference-arousal-only` | Not reproduced | no interference effect on evoked potentials survives correction','`fig4g-interference-arousal-only` | Partially reproduced (seed sensitive) | interference changes evoked potentials in mCC and SFG, not in dACC, and DBS does too')
i=s.index('- The head models, the coregistration'); j=s.index('**What was found about the dataset**')
s=s[:i]+'''- The head models, the coregistration and the template surface are substitutes made from the deposited files. This bears on every claim about the cortical labels, and most on those about evoked potentials. A failure there cannot be assigned to the paper, whose results at FCz, which need no head model, are found here.
- The cap of sub-01 is registered with the help of the other subjects' caps, because its fiducials are unusable and a fit to the scalp alone turns it by 20 degrees.
- The regressions use the published norms of the pictures as valence and arousal.
- 3821 behavioral trials are kept where the paper keeps 3785.
- Power follows the Methods. The paper's code normalizes each trial first, and with that version four of the claims that fail or hold in part here would be reproduced (section 9).

'''+s[j:]
by['cell-127'].source=s
nbformat.write(nb,p)
E
venv/bin/python nbedit3.py && bash rundev.sh; venv/bin/python dump.py > o3.txt; diff o2.txt o3.txt | head -40; grep -n "TEXT-" entries/widge-2019/*.ipynb; date -u
```

```
121c121
< minutes so far: 0.4
---
> minutes so far: 0.5
315a316
> no ratings in the model, identity link: AIC with interference, + DBS, + trial number: [-4840.9, -4922.9, -4973.1] ; + DBS x interference -0.89, 95% interval -0.0300 to 0.0021
320c321
< minutes so far: 15.2
---
> minutes so far: 1.2
604c605
< power code {'a_mass': ((75.0), (88.2)), 'b_code': (nan, 86.8)} reproduced
---
> power code {'a_mass': ((75.0), (88.2)), 'b_code': (83.9, 86.8)} reproduced
1066c1067
< minutes in all: 15.5
---
> minutes in all: 1.4
Sat Dec 26 17:57:58 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > final1.py <<'E'
exec(open('nbedit.py').read().split("by['cell-003'].source=")[0])
r('125','','',0) if False else None
c=by['cell-125c']; a=c.source.index('- **Head models and registration.**'); b=c.source.index('- **sub-01.**')
c.source=c.source[:a]+'''- **Head models and registration.** No variant changes the claims on the theta change and clinical response (`fig5c-theta-madrs-correlation`, `fig5d-theta-response-auc`), `figs6-theta-rt-correlation` or `fig4ef-no-dbs-effect-on-erp`. Those that change with at least one head model, registration or covariance are `fig3d-dbs-theta-aifg-resp`, `fig3ef-dbs-specific-to-theta`, `figs3-dbs-theta-left-favored`, `fig3g-theta-cluster-timing`, `fig4c-dacc-erp-interference`, `fig4g-interference-arousal-only`, `fig3g-dbs-separate-from-interference`, `figs1-no-eeg-dbs-interference-interaction` and `figs7-interference-alpha-beta-timing`.
'''+c.source[b:]
r(33,'and its result differed between processors, so that a first version of this notebook gave different clusters on different machines.','and its result differs between processors (seen while preparing this version, not shown here), so that a first version of this notebook gave different clusters on different machines.')
nbformat.write(nb,p)
E
venv/bin/python final1.py
cat > final2.py <<'E'
W='entries/widge-2019/'
p=W+'afmsit.py'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption.''','''  points are fitted to the scalp. Skull at 2 to 8 mm outside the brain mask is an assumption; subject() makes variants of it.''')
r('''- source_kernel, template, label_courses:''','''- register_to_caps, cap_deviation: SUBSTITUTE, for sub-01 only, whose fiducials are unusable and whose cap a fit to the scalp turns by 20 degrees.
  The rotation comes from the other subjects' caps on a common brain (common_brain). Assumes a cap worn in the usual place.
- shrunk_covariance: the "shrunk" method (Methods, EEG source localization) as MNE-Python 0.12, the version the code pins, computes it (mne/cov.py).
- source_kernels, template, label_courses:''')
r('''- rest_epochs: criterion of figs4b-resting-theta-unchanged (code, figures_02, cell 14).''','''  add_one: the code adds one to both counts for the labels and not for the sensors (Primary, cell 13).
- rest_epochs: criterion of figs4b-resting-theta-unchanged (code, figures_02, cell 14). The code applies a projection file where a recording has
  one and the average reference otherwise; the snapshot has none for the resting recordings, so the average reference is used.''')
open(p,'w').write(s)
p=W+'README.md'; s=open(p).read()
r('| `figs3-dbs-theta-left-favored` | Not reproduced (seed sensitive) |','| `figs3-dbs-theta-left-favored` | Reproduced |')
r('| `fig4g-interference-arousal-only` | Not reproduced |','| `fig4g-interference-arousal-only` | Partially reproduced (seed sensitive) |')
r('several outcomes depend on it. The reasons','several outcomes depend on it, and a table of the\noutcomes under other head models, registrations and tests. The cap of sub-01 is registered with the\nhelp of the other subjects\' caps, because its fiducials are unusable. The reasons')
r('other DBS state, amplitudes, the fit of the digitized points to the scalp, and repeated files.','other DBS state, amplitudes, the fit of the digitized points to the scalp, the place of each cap\nagainst the other caps, and repeated files.')
r('It takes about half an hour.','It takes about 40 minutes.')
open(p,'w').write(s)
p=W+'entry.yaml'; s=open(p).read(); r('runtime_minutes: 30','runtime_minutes: 40'); open(p,'w').write(s)
E
python final2.py; cd  sed -n 28,75p entries/widge-2019/README.md; grep -n "add_one\|cluster_test:" entries/widge-2019/afmsit.py | head; uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py check entries/widge-2019 2>&1 | tail -15; date -u
```

```
| `results-aifg-largest-theta-effects` | Partially reproduced (assumption) |
| `fig3g-theta-cluster-timing` | Reproduced |
| `figs2b-source-oscillations` | Reproduced |
| `figs2cd-theta-non-phase-locked` | Reproduced |
| `figs4a-dbs-theta-fz` | Partially reproduced |
| `figs4a-no-interference-theta-fz` | Not reproduced |
| `figs4b-resting-theta-unchanged` | Reproduced |
| `figs4c-resting-theta-per-subject` | Not reproduced (assumption) |
| `fig3g-dbs-separate-from-interference` | Not reproduced |
| `figs1-no-eeg-dbs-interference-interaction` | Reproduced (seed sensitive) |
| `fig4c-dacc-erp-interference` | Not reproduced |
| `fig4ef-no-dbs-effect-on-erp` | Not reproduced |
| `fig4g-interference-arousal-only` | Partially reproduced (seed sensitive) |
| `figs5ab-interference-erp-fcz` | Reproduced |
| `figs5cd-dbs-erp-fcz` | Reproduced |
| `figs7-interference-alpha-beta-timing` | Partially reproduced |
| `figs6-theta-rt-correlation` | Not reproduced |
| `fig5c-theta-madrs-correlation` | Not reproduced |
| `fig5d-theta-response-auc` | Not reproduced |
| `fig5ab-rt-change-not-clinical` | Reproduced |
[... 26 more lines not kept]
```

**Agent**

The entry passes its checks. I'll start the full clean run now and prepare the attempt record alongside it, since the record isn't part of what the run reads.

**Agent calls Bash**

```bash
cd  grep -o "+ 1[^\"]*\|+1[^\"]*" $TMPDIR/code/afMSIT_Primary.ipynb | head -8; date -u; (time uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py all entries/widge-2019) > $TMPDIR/run.log 2>&1; tail -12 $TMPDIR/run.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/record.py <<'E'
import yaml,re,sys
W=''; p=W+'attempts/widge-2019-01.yaml'
import subprocess
d=yaml.safe_load(subprocess.run(['git','-C',W,'show','HEAD:attempts/widge-2019-01.yaml'],capture_output=True,text=True,check=True).stdout)
sys.path.insert(0,'.'); from texts import T
O={o['claim']:o for o in d['outcomes']}; first={k:o['outcome'] for k,o in O.items()}
Q={}
Q['fig3cd-task-theta-aifg']='Open question. Does the statement that theta was above baseline for the entire post-MSIT period (Results, Figure 3c) refer to all trials together or to each DBS state? The first holds here, and the second fails at seven samples with DBS OFF. The first was assumed.'
Q['results-aifg-largest-theta-effects']='Open question. How were the labels ranked to call anterior IFG the area with the largest task and DBS theta effects (Results, biomarker section, paragraph 1)? Here left aIFG is first for DBS and 12th of 20 for the task effect from 0 to 400 ms after the MSIT onset, the window assumed, and first and ninth around the response.'
for k,(c,h,s) in T.items(): O[k]['notes']=s+(' '+Q[k] if k in Q else '')
n=O['figs4c-resting-theta-per-subject']; a='With the epochs cut as in the paper\'s code the test gives three and none.'; assert a in n['notes']; n['notes']=n['notes'].replace(a,'With the epochs cut as in the paper\'s code the test gives three and none, which would be partially reproduced, so the outcome also depends on how the epochs are cut. The missing projections may contribute.')
n=O['figs1c-model-selection']; n['notes']+=' In models without ratings, DBS and trial number lower the AIC and DBS x interference lowers it by 0.89 with an interval that includes zero, as the paper says of these terms, but the claim needs the rating terms as well.'
def out(k,o,seed=None):
    O[k]['outcome']=o; O[k].pop('seed_sensitive',None)
    if seed: O[k]['seed_sensitive']=True
out('figs3-dbs-theta-left-favored','reproduced'); out('fig4g-interference-arousal-only','partially_reproduced',True)
O['fig3g-theta-cluster-timing']['measured']=[86.0,88.9]; O['fig5c-theta-madrs-correlation']['measured']=-0.21
cap='The fiducials of sub-01 are unusable, and a fit of its points to the scalp turns its cap to the back by 20 degrees against the other seven caps. Its rotation is therefore taken from the median electrode positions of the other caps on a common brain, and only its position is fitted to the scalp. This assumes a cap worn in the usual place.'
dev2='After round 1 of verification two steps of the source analysis were changed. The cap of sub-01 was registered with the help of the other caps, and the "shrunk" noise covariance is computed as in MNE-Python 0.12, the version of the paper\'s code, because the function of version 1.13 gave results that differed between processors. Both were decided from the caps and the covariance alone, before their effect on the claims was seen. The first registration is shown as a variant.'
for o in d['outcomes']:
    D=[]
    for x in o.get('deviations',[]):
        if x.startswith('While the source analysis was being prepared'):
            x=x.replace('and nothing was changed afterwards. Only the version','and nothing else was changed before round 1 of verification. Only the version'); D+=[x,cap,dev2]; assert 'nothing else' in x; continue
        if x.startswith('A first version of the notebook used the seed'): x=x.replace('(corrected p = 0.068)','(corrected p = 0.068 then and 0.056 now)'); assert '0.056' in x
        if x.startswith('The recordings last 61') or x.startswith('54 to 60 epochs'):
            D+=[x,'The paper\'s code applies a file of projections to a resting recording that has one and the average reference otherwise (figures_02, cell 14). The snapshot has no such file, so the average reference is used for all.']; continue
        D.append(x)
    if D: o['deviations']=D
O['figs7-interference-alpha-beta-timing']['deviations'].append('The criterion gives a rule for "reproduced" only. The rule for a partial outcome (some but not all clusters meet the reading) is this attempt\'s, from the protocol\'s definition of a partial reproduction. Read strictly, the claim would be not reproduced.')
F=d['findings']
def fr(i,a,b): s=F[i]['statement']; assert s.count(a)==1,(i,a); F[i]['statement']=s.replace(a,b)
fr(2,'A coregistration that starts from the fiducials fails for this subject.','A coregistration that starts from the fiducials fails for this subject, and one that fits the points to the scalp alone turns its cap to the back by 20 degrees.')
j=next(i for i,f in enumerate(F) if f['kind']=='code_mismatch'); s=F[j]['statement']; a=s.index('With the code\'s version, shown as a variant'); b=s.index('Question for the authors.')
F[j]['statement']=s[:a]+'With the code\'s version, shown as a variant, the DBS theta cluster in left aIFG covers 84% of the decision period in place of 50%, alpha and beta have DBS clusters in 2 labels in place of 4 (3 in the paper), interference has no theta cluster at Fz, the area under the curve for clinical response is 0.867 (0.87 in the paper) in place of 0.60, and the correlations with response time have the paper\'s sign. '+s[b:]
j=next(i for i,f in enumerate(F) if 'RT likelihood below 0.005' in f['statement']); fr(j,'where the paper keeps 3785. Question','where the paper keeps 3785. If trials after a missed response are left out too, 3789 are kept, but neither the Methods nor the code says so. Question')
for f in F:
    if f['statement'].startswith('Question for the authors on fig3cd'): f['statement']=f['statement'].replace('fails at three samples','fails at seven samples')
    if f['statement'].startswith('Question for the authors on results-aifg'): f['statement']=f['statement'].replace('and second and ninth around the response','and first and ninth around the response')
R,V={},{}
N='No change of outcome. '
norm='The conclusion now gives the outcome under both normalizations, and section 9 of the notebook tabulates them for every claim. '
head='Section 9 now varies the skull thickness, the scalp threshold, the registration and the noise covariance, and leaves sub-01 out. '
b2='(Problem 2) Failures on source evoked potentials cannot be assigned to the paper, as the substitute head models are only weakly tested.'
def v(k,o,reason,resp): V[k]=o; R[k]=(reason,resp)
r_='reproduced'; p_='partially_reproduced'; n_='not_reproduced'; b_='blocked'
v('fig1c-interference-slows-rt',r_,'Coefficient 223.9 ms, t 54.6; difference of means 229.1 ms. Both are within 224 +/- 22.4. (Problem 9) The notebook keeps 3821 trials where the paper keeps 3785, and the gap of 36 is unexplained. (Problem 10) The post-error flag passes from the last OFF trial to the first ON trial, which marks 2 trials and matches the authors\' code.',N+'Added a table of exclusions by subject and rule. Leaving out trials after a missed response as well gives 243 trials against the paper\'s 247 and a coefficient of 224.7 ms, now shown as a variant. The passing of the post-error flag is stated and counted.')
v('fig1d-dbs-speeds-rt',r_,'Coefficient -36.9 ms, t -9.48, within 34 +/- 3.4. The difference of means, -41.0 ms, is outside. (Problem 9) The gap of 36 trials is unexplained.',N+'Added the variant without trials after a missed response (-36.6 ms) and the table of exclusions.')
v('figs1d-no-dbs-interference-interaction',r_,'t -1.68, p 0.092, interval -0.030 to 0.002. The paper prints t -1.68, p 0.093. (Problem 6) There is no variant without ratings for this model.',N+'Added the model without valence and arousal (t = -1.70, p = 0.089).')
v('results-error-rate-unchanged',r_,'Wrong responses 1.74% and 1.69%, one-sided p 0.477. Counting misses gives p 0.0007, but the criterion needs only one reading.','No change.')
v('figs1a-valence-effect',b_,'No self-reported ratings are deposited. The authors\' preprocessing code keeps objective and subjective ratings in separate columns, so the self-reports exist but were not deposited.','No change.')
v('figs1b-arousal-effect',b_,'Same reason as figs1a-valence-effect, no self-reported ratings are deposited.','No change.')
v('figs1c-model-selection',b_,'Same reason as figs1a-valence-effect. The terms without ratings can be examined, but the criterion cannot be completed. The notebook shows them behaving as claimed, but in models that also contain the norms.','Still blocked. Added the models without ratings for interference, DBS, trial number and DBS x interference, which behave as the paper says.')
v('fig2b-eefrt-press-rate-unchanged',b_,'No EEfRT file in the snapshot.','No change.')
for k in ('fig2c-eefrt-choice-rt-slower','fig2d-eefrt-every-subject-slower'): v(k,b_,'Same reason as fig2b-eefrt-press-rate-unchanged, no EEfRT file in the snapshot.','No change.')
v('figs2a-no-practice-effect',b_,'No epilepsy cohort in the snapshot.','No change.')
v('fig3ab-task-theta-peak-fz',p_,'Fz is above baseline (2.44 and 2.37 dB) but ranks 3 of 46 in both windows. The maxima, AF1 and AFz, are next to Fz.','No change.')
v('fig3cd-task-theta-aifg',r_,'With all trials, power is above baseline at 100% of samples. OFF alone dips to -0.07 dB at 8 to 27 ms. This rests on reading (a), which the claims file favors.',N+'With the corrected registration of sub-01, OFF is below zero at seven samples and not three.')
v('fig3c-dbs-theta-aifg-stim',p_,'One cluster, 365 to 664 ms, covers 41% of the period under all five seeds. The code variant covers 82%. Both are below 90%. (Problem 2) Skull thickness, scalp threshold and registration were never varied. (Problem 3) No cluster result was run without sub-01, which has the largest left aIFG theta change.',N+'The cluster is now 336 to 703 ms (50%). '+head+'It covers 40 to 49% under the other head models and is not significant without sub-01, which the conclusion says.')
v('fig3d-dbs-theta-aifg-resp',r_,'Fragile. Cluster -179 to 91 ms, q 0.036, limits within 50 ms. It passes in 4 of 5 own seeds and 3 of 5 seeds of the sibling claim. (Problem 4) More permutations would settle it.',N+'It passes in 3 of 5 own seeds now, and with 10,000 permutations (corrected p = 0.039). The conclusion lists the variants under which it is lost.')
v('fig3ef-dbs-specific-to-theta',p_,'Theta 13 labels, alpha 4, beta 5. Alpha plus beta exceeds three under every seed. (Problem 1) Under the code variant the claim changes to reproduced.',N+norm+'The counts are now 8, 3 and 1, and 8, 1 and 1 with the code\'s normalization, which is run under all five seeds.')
v('figs3-dbs-theta-left-favored',n_,'Left share 0.454. It is below one half in 4 of 5 seeds. (Problem 1) Under the code variant the claim changes to reproduced. (Problem 4) It changes in one seed, and more permutations would settle it.','Outcome changed to reproduced. The check of the caps that Problem 3 led to showed the registration of sub-01 to be turned by 20 degrees. With it corrected the left share is 57.4%, and above one half under all five seeds (50.1 to 61.7%) and with 10,000 permutations (53.6%). The first registration still gives 48.5% and is shown as a variant, and the conclusion says that the margin is small.')
v('discussion-dbs-theta-medial-lateral',r_,'Cingulate, left pMFG 1 and IFG clusters under every seed with reading (a). There is none in SFG, so reading (b) is partial.',N+'The conclusion now says that the claim would be partial with the code\'s normalization and without sub-01.')
v('results-aifg-largest-theta-effects',p_,'Left aIFG ranks 1 for the DBS effect and 12 of 20 for the task effect.',N+'All variants of section 9 give the same outcome.')
v('fig3g-theta-cluster-timing',r_,'Mass shares 86.9% and 89.6%, within tolerance under all five seeds. The stimulus-locked share is near the upper limit of 87.92%.',N+'The shares are now 86.0 and 88.9%. The conclusion says that the first is near the limit and which variants pass it.')
v('figs2b-source-oscillations',r_,'Both curves take both signs, with 15 and 13 zero crossings. (Problem 11) The criterion is a weak test, which passes for almost any signed source estimate.',N+'The conclusion now says that the test is weak.')
v('figs2cd-theta-non-phase-locked',r_,'Non-phase-locked +1.12 dB, phase-locked +0.10 dB.','No change of outcome (1.105 and 0.104 dB with the corrected registration).')
v('figs4a-dbs-theta-fz',p_,'Positive theta clusters at -12 to 268 ms and -720 to -286 ms. The 529 to 674 ms cluster fails (q 0.108) and there is an extra alpha cluster. (Problem 8) Sensor tests do not add one to the permutation p-value, which matches the authors\' code but is not explained.',N+'Section 4 now explains the p-values. Added the runs without sub-01, without ratings and with 10,000 permutations.')
v('figs4a-no-interference-theta-fz',n_,'Response-locked theta cluster, -1000 to -836 ms, q 0.023 to 0.037 under all five seeds. The code variant has none. (Problem 1) Under the code variant the claim changes to reproduced.',N+norm+'The code\'s normalization is run under all five seeds (corrected p 0.050 to 0.063).')
v('figs4b-resting-theta-unchanged',r_,'U 7, one-sided p 0.148. Pooled epochs give p 4e-5, but the criterion uses one value per subject. (Problem 7) The resting-state deviations are not all stated, the missing projection file among them.',N+'Section 6 and the deviations now state the projections, the average reference, the length of the recordings and the number of epochs.')
v('figs4c-resting-theta-per-subject',n_,'Under the Methods epochs and reading (a), OFF is higher in 4 and lower in 1. The code\'s epochs give 3 and 0, which would be partial. (Problem 7) The unstated deviations may contribute, as small shifts change the counts.',N+'The deviations are stated, and the conclusion says that the code\'s epochs would give a partial outcome.')
v('fig3g-dbs-separate-from-interference',n_,'DBS has evoked potential clusters in 7 labels and interference has none. '+b2,N+head+'With the corrected registration interference has midline clusters, and the outcome now rests on the DBS clusters alone. The conclusion says that the failure cannot be assigned to the paper.')
v('figs1-no-eeg-dbs-interference-interaction',r_,'Fragile. No power cluster under any seed. Right aMFG 1 has an evoked potential cluster in 2 of 5 seeds, and the first seed gives q 0.063. (Problem 4) More permutations would settle it.',N+'With 10,000 permutations no cluster is significant (corrected p 0.068 for the one in right aMFG 1). Under the seeds, 3 of 5 now give it, with a corrected p that rounds to 0.050.')
v('fig4c-dacc-erp-interference',n_,'No significant interference cluster in left dACC. The nearest, 300 to 352 ms, has q 0.220. '+b2,N+head+'Two variants give a cluster near the paper\'s (298 to 559 ms with the caps to the front, 298 to 557 ms without sub-01). The conclusion says so and that the failure cannot be assigned to the paper.')
v('fig4ef-no-dbs-effect-on-erp',n_,'9 to 16 significant DBS clusters across seeds, and 7 and 10 in the two model variants. '+b2,N+head+'All variants have DBS clusters (3 to 17). The conclusion now says that they depend on the head model.')
v('fig4g-interference-arousal-only',n_,'No interference cluster in dACC, mCC or SFG in 4 of 5 seeds. DBS and valence have clusters. (Problem 4) The outcome changes in one seed, and more permutations would settle it. '+b2,'Outcome changed to partially reproduced, and marked as sensitive to the seed. With the registration of sub-01 corrected, interference has clusters in mCC and left SFG under the claim\'s seed and three of the other four. With 10,000 permutations they are not significant, which the conclusion and notes say. The outcome is the one under the claim\'s own seed and the criterion\'s 1000 permutations, as the protocol asks.')
v('figs5ab-interference-erp-fcz',r_,'Clusters -708 to -572 and -462 to -226 ms, with no stimulus-locked cluster, under all five seeds.',N+'Added the tests without sub-01 and without ratings, which agree.')
v('figs5cd-dbs-erp-fcz',r_,'364 to 468 ms and 6 to 92 ms, p 0.022 each, ON more positive.',N+'Added the tests without sub-01, where one time-lock keeps a cluster, and without ratings, which agree.')
v('figs7-interference-alpha-beta-timing',p_,'12 of 14 clusters lie inside 0.5 to 1.1 s. The other two start at 1128 and 1437 ms. (Problem 5) The criterion defines only "reproduced", and the notebook does not state that it added a rule. Read strictly, the claim is not reproduced. The 1.1 s limit is the end of the figure\'s axis, so the paper\'s figure could not show the two later clusters.',N+'The notebook and a deviation now state the added rule, and the conclusion gives the strict reading and the limit of the axis. The counts are now 13 of 16.')
v('figs6-theta-rt-correlation',n_,'10 of 10 labels exceed 0.25, and all r are positive in aMFG 2 and aIFG. (Problem 1) Under the code variant the claim changes to reproduced. (Problem 11) Correlations above 0.25 arise by chance in 55% of tests with 8 subjects.',N+norm+'The conclusion says that the test is weak.')
v('fig5c-theta-madrs-correlation',n_,'r -0.24, p 0.586. The code variant gives r +0.58, p 0.138. (Problem 3) Leaving sub-01 out does not rescue the claim (r -0.12).',N+'With the corrected registration r is -0.21, and -0.06 without sub-01. The other head models and registrations are added (r -0.33 to -0.08).')
v('fig5d-theta-response-auc',n_,'Area 0.60 against 0.87 +/- 0.087. The code variant gives 0.867. (Problem 1) Under the code variant the claim changes to reproduced.',N+norm+'The other head models and registrations are added (area 0.53 or 0.60).')
v('fig5ab-rt-change-not-clinical',r_,'r 0.10, p 0.736, n 14; all trials with a response give p 0.811.','No change.')
v('fig5eh-hypomania-weak-association',r_,'Response time r -0.52, p 0.070; theta r -0.08, p 0.879.','No change of outcome (theta r = -0.10, p = 0.84 with the corrected registration).')
assert set(V)==set(O)
d['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',reviewed='Round 1. The executed notebook without its conclusions and summary, the helper module and the claims file, with the paper, the authors\' code and the archive\'s file list.',results=[dict(claim=k,agrees=V[k]==first[k],outcome=V[k],reason=R[k][0],response=R[k][1]) for k in O])]
print('disagree',[k for k in O if V[k]!=first[k]])
import collections; print(collections.Counter(o['outcome'] for o in d['outcomes']))
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=105))
E
cd $TMPDIR/dev && venv/bin/python record.py && cd  && git diff --stat -- attempts
```

```
+1)\n
+1)\n
+1])\n
+1])\n
+1)\n
+1)\n
+1])\n
+1])\n
Sat Dec 26 17:58:41 UTC 2026
Installed kernelspec registry-widge-2019 in executed/widge-2019/.venv/share/jupyter/kernels/registry-widge-2019
0 error(s)
pass  reproduce_widge_2019.ipynb  (1830 s)

real	30m51.289s
user	89m10.389s
sys	1m12.413s
Sat Dec 26 18:29:33 UTC 2026
```

```
disagree []
Counter({'reproduced': 17, 'not_reproduced': 8, 'blocked': 7, 'partially_reproduced': 7})
 attempts/widge-2019-01.yaml | 1451 +++++++++++++++++++++++++++++--------------
 1 file changed, 971 insertions(+), 480 deletions(-)
```

**Agent**

The clean run passed in 31 minutes. Now I'll compare its outputs with the development run the conclusions were written from, and run the record checks.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed "s#dev_out.ipynb#executed/widge-2019/reproduce_widge_2019.ipynb#" dump.py > dumpx.py; venv/bin/python dumpx.py > ox.txt; diff o3.txt ox.txt; cd  uv run --with pyyaml --with jsonschema --with nbformat python tools/entry.py check entries/widge-2019 2>&1 | tail -5; git status --short | head; git diff attempts/widge-2019-01.yaml | head -60; grep -c "—" entries/widge-2019/*.md attempts/widge-2019-01.yaml; grep -n -i "\brather\b\|genuinely\|—" attempts/widge-2019-01.yaml entries/widge-2019/* | head; awk 'length>0' /dev/null; git show HEAD:attempts/widge-2019-01.yaml | awk '{print length}' | sort -n | tail -1
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
s=json.load(open('executed/widge-2019/reproduce_widge_2019.ipynb'))
for c in s['cells']:
    if c['id'] in('cell-006','cell-125a','cell-125b','cell-125c','cell-127'): print('##',c['id'],''.join(c['source'])[:4500]); print(''.join(''.join(o.get('text') or []) for o in c.get('outputs',[]))[:4200])
E
grep -n "widge" -r summaries queue questions 2>/dev/null | head; ls tests | head -30; grep -n "sensor\|+ 1\|+1" $TMPDIR/code/afMSIT_Primary.ipynb | cut -c1-160 | head -12
```

```
121c121
< minutes so far: 0.5
---
> minutes so far: 15.2
321c321
< minutes so far: 1.2
---
> minutes so far: 30.1
1067c1067
< minutes in all: 1.4
---
> minutes in all: 30.4
0 error(s)
 M attempts/widge-2019-01.yaml
 M entries/widge-2019/README.md
 M entries/widge-2019/afmsit.py
 M entries/widge-2019/entry.yaml
 M entries/widge-2019/reproduce_widge_2019.ipynb
?? .bash_profile
?? .bashrc
[... 67 more lines not kept]
```

```
## cell-006 What the checks show:

- There are 14 subjects with 144 trials per state, half of them interference trials and 72 different pictures in each state. 211 trials are left out (33 missed, 69 wrong, 69 after an error, 50 outliers; a trial can count only once), and 3821 are kept, where the paper keeps 3785. Most of the 36 trials of difference are explained if trials after a missed response are left out as well, which gives 243 trials left out against the 247 of the paper. The Methods and the code leave out trials after an error only (in the code the flag of a trial after a miss is not a number and does not count), so this is shown as a variant. As in the code, the flag passes from the last OFF trial to the first ON trial, which marks 2 trials.
- Sex, diagnosis and the number of responders agree with Table 1 (8 women, 6 men, 12 MDD, 2 OCD, five responders among the EEG subjects). Hypomania is recorded for 13.
- Each EEG recording has 288 picture triggers. After a linear fit they follow the picture onsets of the behavior file with a spread of 0.5 to 3.0 ms, and of 0.9 to 1.8 s when the files of the two states are swapped, so the recordings hold OFF and then ON, on the clock of the behavior tables. The response triggers match the response times within 1 ms (median).
- The MSIT trigger follows the picture by 0.416 s. The analysis keeps the 0.4 s of the paper's code, so times from the MSIT onset are 16 ms late.
- The amplitudes (standard deviation 3.9 to 7.9 uV) are in the range of scalp EEG in microvolts. The digitized points fit the scalp surface with a median distance of 1.7 to 2.9 mm. How the caps sit on the head is checked below.
- No recording, table or image is deposited twice.

## cell-125a ## 9. How the outcomes depend on the choices

Every claim on the regressions, judged under each variant of section 4 with the first seed of its test (R reproduced, P partially reproduced, N not reproduced; a dot where the variant gives the outcome of the main analysis). 
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/code/afMSIT_Primary.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    for l in s.split('\n'):
        if 'p_val' in l.lower() or 'pval' in l.lower() or 'root_dir =' in l: print(i,l.strip()[:170])
E
ls -la entries/widge-2019/__pycache__; git log -1 --format=%h -- entries/widge-2019; git status --short entries attempts questions; date -u
```

```
3 root_dir = 'sensor'
5 root_dir = 'sensor'
5 p_values = [(np.abs(cs) < null_sums).mean() for cs in cluster_sums]
5 for t1, t2, cs, pval in zip(tmin,tmax,cluster_sums,p_values):
5 results['Pval'] += [pval]
5 cols = ['Contrast','Label','Freq','Tmin','Tmax','Tdiff','Score','Pval']
5 _, fdr = fdr_correction(df.loc[df.Contrast==contrast,'Pval'], alpha)
7 root_dir = '/autofs/space/sophia_002/users/EMOTE-DBS/afMSIT'
9 root_dir = '/space/sophia/2/users/EMOTE-DBS/afMSIT/source'
11 root_dir = '/space/sophia/2/users/EMOTE-DBS/afMSIT/source'
13 root_dir = '/autofs/space/sophia_002/users/EMOTE-DBS/afMSIT/source'
13 p_values = [((np.abs(cs) < null_sums).sum() + 1.) / (null_sums.shape[0] + 1.) for cs in cluster_sums]
13 for t1, t2, cs, pval in zip(tmin,tmax,cluster_sums,p_values):
13 results['Pval'] += [pval]
13 cols = ['Contrast','Label','Freq','Tmin','Tmax','Tdiff','Score','Pval']
13 _, fdr = fdr_correction(df.loc[df.Contrast==contrast,'Pval'], alpha)
total 96
drwxr-xr-x 2 runner runner  4096 Dec 26 17:59 .
drwxr-xr-x 3 runner runner  4096 Dec 26 17:59 ..
-rw-r--r-- 1 runner runner 86809 Dec 26 17:59 afmsit.cpython-313.pyc
[... 7 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**

The user (one real message) made me the author of reproduction attempt `widge-2019-01` (entry `entries/widge-2019`) in the registry at ` The task is protocol step 6 ("Hand over for verification"), revision after **round 1**:
- For each point in `transcripts/widge-2019/verifier-1-report.md`: fix it or say why not, and add any output it asked for. Where it disagrees with an outcome, change it and say why, or keep it and record the disagreement. (The "no outcome may change / `proposed`" rule applies to round 2 only.)
- Re-run with `python tools/entry.py all entries/widge-2019` and make every conclusion match the new numbers.
- Record the round under `verifications` in the attempt record: per claim, whether the verifier agreed, the outcome it would give, its reason (quoted or closely paraphrased, nothing added), and what I changed under `response`.
- Keep findings in their order, new ones at the end.
- Final message: a short report with what changed in the outcomes, what I added or corrected, and anything not done and why.

2. **Key Technical Concepts**
- OpenNeuro ds001784 v1.1.2; Multi-Source Interference Task with DBS ON/OFF; MNE-Python 1.13 source estimates (dSPM); three-shell BEM substitutes; cluster permutation tests with FDR; gamma GLMM; claim seeds from `zlib.crc32` plus 1000 to 4000.
- `tools/entry.py check/run/all`; the executed copy is in `executed/widge-2019/` (git-ignored) and is reused while the entry's hash is unchanged. **Any further edit to a file in `entries/widge-2019` (README included) forces another run of about 31 minutes.** The attempt record is not part of that hash.

3. **Files and Code Sections**

All changes are uncommitted, as the user asked.

- `entries/widge-2019/afmsit.py`. Added or changed:
  - `shrunk_covariance(ep, space)`: the "shrunk" covariance as in MNE 0.12, or in the rank space.
  - `electrodes`, `register`, `common_brain`, `cap_positions`, `cap_deviation`, `register_to_caps`; `coregister(..., rotation=)` with tight tolerances and rounding; `head_surfaces(..., skull=, scalp=)`; `_tilt`; `HEADS` variants; a cache for the smoother.
  - `subject(sub, beh, anat, tmpl, reg, first=None)`.
  - `cluster_test(..., ratings=, without=)`; `run_tests` data values are now `(blocks, trials, options)` and jobs are `(key, seed)`.
  - Docstring updated.
- `entries/widge-2019/reproduce_widge_2019.ipynb`. Added:
  - exclusions table (cell-005a), registration section with table and figure (cells 015a to 015c), figs1c models without ratings, figs1d without ratings.
  - Rewritten section 4 text (ratings, p-value add-one, covariance, list of variants); section 6 text on resting deviations; the stated partial rule for figs7.
  - New section 9 "How the outcomes depend on the choices" (cells 125a to 125c); blocked claims are now section 10.
  - All affected conclusions and the summary rewritten.
- `entries/widge-2019/README.md` (outcome table, registration note, 40 minutes) and `entry.yaml` (`runtime_minutes: 40`).
- `attempts/widge-2019-01.yaml`: regenerated by `$TMPDIR/dev/record.py` (which imports `texts.py` and starts from the HEAD version). New notes, deviations, measured values, `seed_sensitive` flags, updated finding statements (order kept, none added) and a `verifications` round 1 entry for all 39 claims, `agrees: true` for all. The large diff is partly re-wrapping of lines (width 105).
- Development files only in `$TMPDIR` (`/tmp/claude-1001`): `dev/`, `cache/`, `code/`, `mne012/`. Nothing there needs keeping.
- Nothing I did not create was changed outside `entries/widge-2019/` and the attempt record. No question was added to `questions/` because the verifier found no misreading of the claims file.

4. **Errors and fixes**
- **Machine-dependent results.** The executed copy the verifier read differed from my round-0 conclusions (13/4/5 clusters against 11/4/4). Cause: MNE 1.13 `compute_covariance(method="shrunk")` repeats a component when the data have reduced rank, so its result differs between CPU kernels. Replaced with an explicit version following MNE 0.12. Source kernels now agree across two emulated CPU kernels (Sandybridge, SkylakeX) to about 1e-12 for sub-02 and sub-13, and match the old ones with r = 1.0000 for all eight subjects. Haswell and Zen emulation crashed in `numpy.linalg.inv`, so those kernels were not compared.
- **sub-01's registration was wrong.** Fitted to the scalp alone its cap was turned back 20 degrees and lay 24 mm from the other caps (others 5 to 14 mm). Its rotation now comes from the other seven caps: 7 mm from them, scalp distance median 2.9 mm (was 2.5).
- First development run: the resting cell reused the name `J`, which broke later cells; renamed to `todo`. Three recordings have two bad channels missing from the file prefix's list; fixed by picking the forward model's channels.
- A temporary 503 when downloading the authors' code; fetched through the GitHub API instead.
- Repeated system notes (not from the user's own message) asked that slow commands be made faster by running independent parts in parallel, that measuring scripts take about a minute unless longer is needed, that no check be skipped, and that nothing I did not create be deleted without looking at it and asking.

5. **Problem Solving: outcomes and evidence**

Counts are now 17 reproduced, 7 partially reproduced, 8 not reproduced, 7 blocked (was 16, 6, 10, 7).

Two outcomes changed, both after sub-01's registration was corrected:
- `figs3-dbs-theta-left-favored`: not reproduced to **reproduced**. Left share 57.4%; 50.1 to 61.7% over five seeds; 53.6% with 10,000 permutations. The first registration gives 48.5%. No longer seed sensitive.
- `fig4g-interference-arousal-only`: not reproduced to **partially reproduced**, seed sensitive. Four of five seeds; with 10,000 permutations it would be not reproduced.

Still seed sensitive: `fig3d-dbs-theta-aifg-resp` (3 of 5 seeds; 10,000 permutations corrected p = 0.039) and `figs1-no-eeg-dbs-interference-interaction` (3 of 5 seeds give a cluster at corrected p of about 0.050; 10,000 permutations 0.068).

Other points for the report:
- With the code's normalization, fig3ef, figs4a-no-interference, figs6 and fig5d would be reproduced, and the medial-lateral claim only partial.
- Without sub-01, left aIFG has no significant DBS theta cluster.
- Leaving out trials after a missed response gives 243 exclusions against the paper's 247 (211 in the main analysis), so 4 trials stay unexplained.
- figs1d without ratings: t = -1.70, p = 0.089.

Checks run and results:
- `tools/entry.py all entries/widge-2019`: 0 errors, notebook passed in 1830 s (18:29 UTC).
- Executed text outputs compared with the development run the conclusions were written from: identical except the elapsed-minutes lines.
- `tools/entry.py check entries/widge-2019` after writing the record: 0 errors.
- Search for em dashes and "rather" in the record and entry: none found (it skipped `__pycache__`).
- Registration figure viewed in the development run: sub-01's first fit runs onto the neck, the corrected cap sits like the others.
- The repository's own `tests/` were not run.

6. **All user messages**
- The task message described in section 1. Constraints to keep, verbatim:
  - "Do not commit or push: the workflow commits your changes."
  - "do not change a claim's statement, expected values or criterion."
  - "Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings."
  - "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": "."
  - "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost."
  - "Time: this run started at 16:25 UTC and is stopped at 21:25 UTC ... At 20:40 UTC stop analysing and finish"
  - "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why."
- Organization and environment rules that still apply: plain measured prose without promotion; treat the user's and project's information as private; sandbox placeholder files (`.bashrc`, `.mcp.json`, `.idea` and similar, shown as untracked) must never be staged, committed or deleted.

7. **Pending Tasks**
- Only the final report remains.
- Two small things I noticed or had not confirmed, neither required by a failing check: (a) section 4 and the helper docstring cite "Primary, cell 13" for the add-one difference between label and sensor p-values; the verifier said it "matches the authors' code", but my own search of that notebook did not isolate the lines. (b) `entries/widge-2019/__pycache__` exists; `git status` did not list it among the lines shown, and I did not check whether it was there before.

8. **Current Work**

The clean run and record were finished, and I was doing a last read of the executed notebook's section 9 and summary. The table and its text agreed with each other. The last clock reading was 18:29 UTC, well before the 20:40 limit.

9. **Optional Next Step**

Give the final report, per "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why." Include under not done: exact cause of the last 4 excluded trials; the paper's own head models and ratings (not deposited), so source evoked potential failures cannot be assigned to the paper; main-text figure values the verifier could not confirm (figures are not under `paper/`); nothing committed or pushed. Edit entry files only if a real error is found, since that needs a new 31-minute run.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4cc79e06-2e5c-4bea-806b-6a589f98bf48.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The round 1 revision of `widge-2019-01` is finished. The full run passed (0 errors, 1,830 s), and `tools/entry.py check` still gives 0 errors after I updated the record. Nothing is committed or pushed.

## Outcomes
The counts are now 17 reproduced, 7 partially reproduced, 8 not reproduced and 7 blocked (previously 16, 6, 10 and 7). The verifier agreed with all 39 outcomes. Two changed afterwards, because I corrected sub-01's head registration:

- **`figs3-dbs-theta-left-favored`:** not reproduced to reproduced. The left share is 57.4%, and 50.1 to 61.7% over five seeds. The first registration gives 48.5%.
- **`fig4g-interference-arousal-only`:** not reproduced to partially reproduced. This holds for four of five seeds, but with 10,000 permutations it would be not reproduced.

Two other outcomes still depend on the random seed:

- **`fig3d-dbs-theta-aifg-resp`:** three of five seeds support the recorded outcome. With 10,000 permutations the corrected p is 0.039.
- **`figs1-no-eeg-dbs-interference-interaction`:** three of five seeds give a cluster at a corrected p of about 0.050. With 10,000 permutations it is 0.068.

## Corrected
- **sub-01's registration:** fitted to the scalp alone, the cap was turned back about 20 degrees and lay 24 mm from the other caps. Its rotation now comes from the other seven caps, which puts it 7 mm from them.
- **Results that varied by machine:** the installed MNE version's "shrunk" covariance gave different results on different processors. I replaced it with an explicit version that follows MNE 0.12. The source kernels now agree to about 1e-12 between two emulated processor types, checked for two subjects.
- **Conclusions:** I rewrote the affected conclusions, the README and the record to match the new run.

## Added
- An exclusions table and a registration section with a table and figure.
- The figs1c models and the figs1d test without ratings (figs1d: t = -1.70, p = 0.089).
- The rule used for "partially reproduced" on figs7.
- A new section 9 on how outcomes depend on analysis choices:
  - With the normalization in the authors' code, fig3ef, `figs4a-no-interference`, figs6 and fig5d would be reproduced, and the medial-lateral claim would be only partial.
  - Without sub-01, left aIFG has no significant DBS theta cluster.
- A round 1 entry under `verifications` for every claim. Findings keep their order, and none were added.

## Not done
- **Excluded trials:** four remain unexplained. Leaving out trials after a missed response gives 243 exclusions, against 247 in the paper. The main analysis excludes 211.
- **Source-level evoked potential failures:** these can't be attributed to the paper, because its head models and ratings were not deposited.
- **Main-text figure values:** those the verifier could not confirm remain unconfirmed, because the figures are not under `paper/`.
- **Other processor types:** two more emulated types crashed in `numpy.linalg.inv`, so I did not compare them.
- **Repository tests:** I did not run the repository's own `tests/`.
- **Questions:** I added none to `questions/`, because the verifier found no misreading of the claims file.

## End of run

68 turns, 112 minutes, $6.78 at API prices, result: success.
