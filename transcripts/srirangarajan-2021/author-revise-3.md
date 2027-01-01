# srirangarajan-2021 · author-revise-3 · run 53129304181

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/srirangarajan-2021/verifier-3-report.md; ls -R entries/srirangarajan-2021 | head -80; ls transcripts/srirangarajan-2021; wc entries/srirangarajan-2021/*
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d1cbc885-f46a-4bc8-8068-99e2d106bb84/tool-results/b4tqtkxjs.txt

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
Fri Jan  1 11:26:43 UTC 2027
# Verifier report, round 3

The claims file has 28 claims. The attempt record has 20 reproduced, 4 partially reproduced, 3 not reproduced and 1 blocked, with five proposed changes. I agree with all five. If they are adopted, the count becomes 20 reproduced, 7 partially reproduced, 0 not reproduced and 1 blocked.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig3a-nacc-effect-size | partially reproduced | yes, as a stated departure | – | The test holds: t = -2.06, p = 0.039, and p = 0.031 to 0.039 over alignment seeds (cells 90, 91). Group d is 2.53, 1.73, 1.84, so only MB4 is within tolerance. See note 1. |
| fig3a-mpfc-effect-size | reproduced | yes | – | The deciding test shows no effect (p = 0.62, cell 91). With O3 c, O1 a and O5 a, d is 1.341, 0.976, 1.013, all within tolerance. All five seeds agree (cell 90). See note 2. |
| tables2-nacc-activity | partially reproduced | yes, seed sensitive | – | Four of six means are within tolerance on the first readings and five with O5 b (cell 91). Four are needed. See note 3. |
| fig5-acme | partially reproduced | yes | – | The effect is -0.075 with p = 0.017, within tolerance, and the direct effect has p = 0.91. The share, 104.7%, is above the 97.394% limit (cells 90, 91). See note 4. |
| figs5-downsampled-mediation | partially reproduced | yes, but mark it seed sensitive | – | Detrended, the effect is -0.089 with p < 0.001, outside the interval of -0.08 to -0.001 (cell 91). See note 5. |

## The choice all five rest on: the high-pass filter (cells 88 to 92)

**The numbers derive from the data.** Cell 90 applies the same `judge` function with only the filter changed, in the VOI time courses and in the task model. TSNR is computed on unfiltered data, and the multi-band effect on it is unchanged, as it should be (t = -9.6338).

**The filter was examined after the results were known.** It began from a variant with no filter that gave p = 0.019 fo
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,260p docs/protocol.md
```

```
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 260,800p docs/protocol.md
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d1cbc885-f46a-4bc8-8068-99e2d106bb84/tool-results/bvyy7jqni.txt

Preview (first 2KB):
     what fraction match, and whether the matched records agree on what both
     describe, such as counts, layers, or the paper's own per-cell tables. A
     dataset that cannot be linked to the data it was published with is a
     finding about the dataset. Every claim that needs the match lists the
     link claim in `depends_on`, so it is blocked when the link fails. When
     the link holds only in part, the dependent claims are still tested, and
     their notes say how the partial link bears on them. A label that
     differs only in spelling (one cell type named two ways) is the same
     label: criteria compare identity, not spelling.
   - Outside data supplies only what the dataset lacks, such as a label for
     each cell. The analysis runs on the dataset's data.
   - A dataset the paper's authors deposited for this paper is one of the
     paper's datasets, not outside data, wherever it is. When you find one
     that the paper is not listed on (`papers/datasets/<paper>.yaml`), in an
     archive the registry reads (`docs/archives.md`), use it and list it
     under `inputs` as for any other source, and say in your report, by its
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl srirangarajan-2021-01 --include=* . 2>/dev/null | grep -v '^./.git/' ; ls; ls registry* attempts* 2>/dev/null | head -50; cat entries/srirangarajan-2021/README.md entries/srirangarajan-2021/entry.yaml entries/srirangarajan-2021/meta.py
```

**Agent calls Bash**

```bash
cat transcripts/srirangarajan-2021/author-revise-2-report.md; cat tools/entry.py | head -150
```

```
The round-2 revision is done. `python tools/entry.py all entries/srirangarajan-2021` passed (32 min), and the final check gives 0 errors. Nothing is committed or pushed.

## Outcomes
No verified outcome changed. I propose five changes for round 3, all with the same cause:

| Claim | Kept | Proposed |
|---|---|---|
| `fig3a-nacc-effect-size` | not reproduced | partially reproduced |
| `fig3a-mpfc-effect-size` | partially reproduced | reproduced |
| `tables2-nacc-activity` | not reproduced | partially reproduced |
| `fig5-acme` | not reproduced | partially reproduced |
| `figs5-downsampled-mediation` | reproduced | partially reproduced |

My high-pass filter removes one frequency (0.0103 Hz) that the authors' published time courses keep. AFNI's `3dFourier` also keeps it, and with that filter 170 of 180 time courses agree better with theirs. The paper doesn't name the program, and I looked at the filter only after the results were known. The notebook and record say both.

## Added
- **Filter:** a new notebook section repeats every imaging criterion with the `3dFourier` filter under all five alignment seeds.
- **Alignment:** the check is now also run on the round-1 alignment and on the version without a rigid start.
- **`fig5-acme`:** the notebook now shows that only scan order coded as a number gives the paper's t values, with the results under that coding.
- **Figure S5:** a comparison with its printed values. Three of four are closer without detrending, which speaks against the assumption this outcome rests on.
[... 165 more lines not kept]
```

```
./claims/srirangarajan-2021.yaml
./attempts/srirangarajan-2021-01.yaml
./transcripts/srirangarajan-2021/author-revise-1.md
./transcripts/srirangarajan-2021/verifier-2.md
./transcripts/srirangarajan-2021/verifier-3.md
./transcripts/srirangarajan-2021/author-revise-2.md
./transcripts/srirangarajan-2021/author.md
./questions/srirangarajan-2021.yaml
./entries/srirangarajan-2021/README.md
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
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^### \|^## " docs/protocol.md; awk '/^### 5\. /&&n++>=1{f=1} /^## Verifier/{f=0} f' docs/protocol.md | head -c 28000
```

```
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
811:### Round 3: proposed changes
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/srirangarajan-2021-01.yaml; head -c 29000 attempts/srirangarajan-2021-01.yaml
```

```
1253 13745 84985 attempts/srirangarajan-2021-01.yaml
schema_version: 3
id: srirangarajan-2021-01
datasets:
- archive: openneuro
  id: ds003858
  version: 1.0.1
  doi: 10.18112/openneuro.ds003858.v1.0.1
  relation: primary
paper: doi:10.1016/j.neuroimage.2021.118617
date: 2027-01-01
entry: srirangarajan-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/srirangarajan-2021-01.yaml | head -c 29000
```

```
the NAcc contrast gives p = 0.195.
  deviations:
  - AFNI cannot be installed from a Python lock file. Its steps are replaced by equivalents written for this entry
    and by ANTs for registration (listed in midprep.py).
  - Scan order is that of the authors' published table for the same subjects (osf.io/pef8g), as participants.tsv
    has it swapped for sub-09 and sub-10. The result with the listed order is shown.
  - The slice times of the sidecars are reversed for the 11 subjects whose images are stored from the top of the
    head down. The paper does not mention slice order.
  - The plain reading of the Methods, an affine of every run to the T1, is not used. Multi-band runs are aligned
    rigidly to the subject's MB1 run, that run to the T1 by a rigid and then an affine step, and the T1, after bias
    correction, to the template. The last two measure agreement over the brain only, without cutting the images.
    This was changed twice after results had been seen. First, the affine per run misplaced some MB4 runs. Then,
    after verifier round 1, a check of each T1 against the template showed sub-10 misplaced and the others 2 to
    4 mm off along z. Both changes were chosen on the agreement of the images and, for the second, its stability
    over seeds. An affine per run is shown as a variant.
  - Registration draws random samples. It was run under five seeds (derived from the name srirangarajan-2021/registration);
    the first gives the result.
  - The outcome of the model in Figure S3B is open. Round 1 tested the contrast only, although the claims file counts
    a present finding as reproduced when one reading holds. All readings are now applied, and the outcome rests
    on per-run d, which the legend of Figure S3 supports (main effects on effect size in NAcc and V1 VOIs). The
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/srirangarajan-2021-01.yaml | head -c 29000
```

```
output: finding-scan-order
- kind: metadata_error
  statement: One SliceTiming list per protocol serves all subjects, and it fits the storage order of sub-01 only.
    Images of sub-01 are stored from the bottom of the head up, and those of the other 11 subjects from the top
    down. In all 33 runs of those 11, neighbouring slices agree better after correction with the reversed list,
    clearly at MB4 and by small margins at MB1. At MB1 the differences are only 0.004 to 0.055. Nothing in the files
    shows the error. Applied as stored, a slice's time is wrong by up to 0.98 s at MB1 and 0.38 s at MB4. Here,
    with the listed times at all protocols, one outcome changes (the NAcc means of Table S2, from not to partially
    reproduced).
  about: data
  severity: critical
  versions:
  - 1.0.0
  - 1.0.1
  notebook: reproduce_srirangarajan_2021.ipynb
  output: finding-slice-timing
- kind: format_error
  statement: The events file of sub-10 run-1 writes trial types as $5, ($5), $1, ($1) and $0 in place of the documented
    +$5, -$5, +$1, -$1, +$0 and -$0. Its 24 $0 trials have no sign, so gain and loss control trials cannot be told
    apart in the file. They can be restored from the trial sequence, which is the same in all runs.
[... 456 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 attempts/srirangarajan-2021-01.yaml | head -c 29000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
ls -la executed executed/srirangarajan-2021 2>/dev/null | head -20; nproc; free -g | head -2; cd entries/srirangarajan-2021; python - <<'E'
import json
nb=json.load(open('reproduce_srirangarajan_2021.ipynb'))
out=open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else open(__import__('os').environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags')}\n"+''.join(c['source'])+"\n")
print(out.name)
E
wc $TMPDIR/nb.txt /tmp/claude/nb.txt 2>/dev/null; echo $TMPDIR; git -C ../.. diff --stat HEAD
```

```
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Jan  1 11:26 .
drwxr-xr-x 21 runner runner 4096 Jan  1 11:26 ..
drwxr-xr-x  3 runner runner 4096 Jan  1 10:52 srirangarajan-2021

executed/srirangarajan-2021:
total 1964
drwxr-xr-x 3 runner runner    4096 Jan  1 10:52 .
drwxr-xr-x 3 runner runner    4096 Jan  1 11:26 ..
-rw-r--r-- 1 runner runner     331 Jan  1 10:52 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 10:03 .venv
-rw-r--r-- 1 runner runner 1989537 Jan  1 10:52 reproduce_srirangarajan_2021.ipynb
-rw-r--r-- 1 runner runner     185 Jan  1 10:52 result.json
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
/tmp/claude-1001/nb.txt
  1473  16856 118419 /tmp/claude-1001/nb.txt
  1473  16856 118419 total
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 29500 $TMPDIR/nb.txt
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/nb.txt | head -c 29500
```

```
##### 0 markdown None
# Srirangarajan et al. (2021): multi-band imaging and mesolimbic reward signals

Tests the claims of Srirangarajan, Mortazavi, Bortolini, Moll and Knutson, "Multi-band FMRI compromises detection of mesolimbic reward responses", NeuroImage 2021 (doi:10.1016/j.neuroimage.2021.118617).

- Dataset: OpenNeuro ds003858, snapshot 1.0.1 (doi:10.18112/openneuro.ds003858.v1.0.1). The paper cites no version, so the newest is pinned. 1.0.0 is the only other one; the images and event files are the same in both (shown below).
- Text: the claims file was written from the paper's full text, its supplement, and the analysis code and preregistration in the OSF project pef8g.
- Reading: each file is streamed from the address OpenNeuro gives for the snapshot, which names the version of the file. The id of each file read is printed in the data check.
- Helpers: `midprep.py` (loading, preprocessing, maps), `midstats.py` (effect sizes, mixed models, mediation), `meta.py` (Table 2 and the authors' published tables). Letters such as M6 and O3 are the shared methods and open details at the head of `claims/srirangarajan-2021.yaml`.
- From outside: atlases named by the paper; Table 2 for the meta-analysis claims; the authors' published tables (osf.io/pef8g), which show who each subject is and settle some definitions. No imaging measure is taken from them.

| Claim | Here |
|---|---|
| `fig1-nacc-single-vs-multi`: Published NAcc effect sizes are larger in single-band studies | tested |
| `fig1-mpfc-single-vs-multi`: Published MPFC outcome effect sizes, single-band against multi-band | tested |
| `fig2-publication-bias`: Publication bias is stronger in multi-band studies | tested |
| `meta-brand-field-strength`: Scanner brand and field strength do not matter | tested |
| `meta-peak-location`: Peak locations do not differ between single-band and multi-band studies | blocked (peak coordinates not public) |
| `meta-age-trend`: Adolescents tend to show smaller effects than adul
[... 337 more lines not kept]
```

```
per prints -0.046 and 88.54%. Order as a number gives the three printed t values of the mediation (-3.25, -7.48, 4.25), and as a category it does not (-3.32, -7.30, 4.55), which settles O4. So where results below differ from the paper, the statistics are not the reason. Two printed statements do not follow from the tables: order has p = 0.107 in the NAcc and 0.183 in V1, where the text says p > 0.20.

The tables also settle which outcome contrast gives the printed MPFC effect sizes. Hits minus misses gives 1.44 and 1.09 at MB1 and MB4 (0.95 at MB8 from the trial table, which is cut off for sub-12, and 0.88 in the published one). The contrast the Methods and the claims file name, +$5 minus +$0, gives -0.06, -0.66 and -0.17 on the authors' own data.


##### 22 markdown None
## Direct comparison of the three protocols

Every test uses 36 values, one per subject and protocol. First readings of the open details are the main result; the other readings are shown with each claim. Per-run values are also compared with the authors' published ones.

##### 23 code ['sanity']
position = lambda o: {(s, mb): o[s].index(str(mb)) + 1 for s in SUBJECTS for mb in mp.MBS}
ORDER, ORDER_LISTED = position(of_match), position(as_listed)
OWN = {k: {**r, "voi": r["voi_own"]} for k, r in runs.items()}            # variant of the alignment
NATIVE = {k: {**r, "voi": r["voi_native"]} for k, r in runs.items()}      # variant of the VOI, with no regridding
T = ["mb", "order"]
first = {v: ms.summary(runs, ev, ORDER, v) for v in mp.VOIS}              # first reading of every open detail
def fmt(r):
    return f"t = {r['t']:6.2f}, p = {r['p']:.4f}"
def readings(voi, contrast, fits=("mb",), **extra):
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/nb.txt | head -c 29500
```

```
subjects, the highest power above 0.2 Hz is at 0.982 Hz for MB4, as claimed, but at 0.359 Hz for MB8, where breathing is expected. Power at MB8 does rise again above 0.8 Hz. In single subjects the highest peak lies between 0.7 and 1 Hz in 6 of 12 at MB4 and 4 of 12 at MB8, which meets reading (b), itself a partial match. All five alignment seeds agree.


##### 50 markdown None
### figs3-filtering-no-effect

**Claim.** Low-pass filtering at 0.25, 0.20 or 0.15 Hz does not significantly change the effects in any VOI.

> low-pass filtering had no significant effect on findings in any region (all std . ßs < 0.33, all p -values > 0.70)
>
> (Results, Direct comparison of original data, paragraph 3; Figure S3)

##### 51 code ['claim:figs3-filtering-no-effect']
rows = []
for v in mp.VOIS:
    c = "a" if v == "mpfc" else "ant"
    D = pd.concat([ms.summary(runs, ev, ORDER, v, lowpass=hi).assign(hz=hi or 0.0, level=i) for i, hi in enumerate((None, 0.25, 0.20, 0.15))])
    for cod in ("hz", "level"):
        for y in (c, c + "_d1"):
            D["x"] = D.mb * D[cod]
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88501 $TMPDIR/nb.txt
```

```
the alignment seeds), which would be not reproduced. Yet three of four values printed in Figure S5 are closer to that result: the effect (-0.04, here -0.039 without and -0.075 with detrending), the direct effect (t = -0.62, here -0.62 and 0.44) and multi-band factor on TSNR (t = -8.73, here -8.97 and -9.95). Only TSNR on d is closer with detrending. So the authors may not have detrended here. The outcome stands on detrending because the claims file assumes it, from the code of the main mediation, and counts a claim as reproduced when one reading holds.

**Proposed change: partially reproduced.** See "The filter as AFNI applies it", below.


##### 88 markdown None
## The filter as AFNI applies it

The Methods remove "frequencies below 1 cycle / 90 s or 0.011 Hz", in AFNI. The claims file lists how the filter is made among the choices that should not change an outcome (O10). This section, added after the second verification round, tests that. It compares two filters with the same cutoff: the one used above (`bandpass`, which keeps the Fourier bins at or above 1/90 Hz) and the one of AFNI's program 3dFourier (`fourier_afni`, written from its source, which pads the run with zeros and rounds the cutoff down to a bin). The paper does not name the program. The authors' published time courses show which filter is closer to theirs.

##### 89 code ['sanity', 'filter-check']
# How did the authors' high-pass filter work? Their trial table holds 20 s of the VOI time course from each trial's onset, so each run can be put together again.
def theirs_whole(v, s, mb):
    """The authors' VOI time course of a run on the run's own volumes (gaps filled linearly), and the share of volumes filled."""
    q = by_run[meta.OSF_VOI[v], m[s], mb]
    i = np.rint((ev[s, mb].onset.to_numpy() - mp.DROP_S) / mp.TR[mb]).astype(int)[q.trial.to_numpy() - 1] + q.tr.to_numpy() - 1
    n = len(runs[s, mb]["voi"][v])
    y = pd.Series(q.BOLD.to_numpy()[i < n]).groupby(i[i < n]).mean().reindex(range(n))
 
[... 329 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/srirangarajan-2021/midstats.py | head -c 29000
```

```
"""Measures and tests for Srirangarajan et al. (2021) on ds003858. "M" and "O" codes are those at the head of
claims/srirangarajan-2021.yaml, which cites the paper and its code (osf.io/pef8g) for each.

Windows (M4): anticipation 6 to 10 s and outcome 12 to 14 s after trial onset, the end not included.
The mixed models are those of the code, `y ~ 1 + ... + (1|subject)` in lme4: t values from the REML fit, p from the
likelihood ratio of maximum likelihood fits (R's anova). They are fitted here directly, as the model has one variance
ratio, which is found by bounded search (a variance of zero is allowed, as in lme4).
"""

import itertools

import numpy as np
import pandas as pd
from scipy import ndimage, optimize, stats

import midprep as mp

WINDOW = {"ant": (6, 10), "out": (12, 14)}       # M4


[... 290 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; grep -n "FILTERS\|afni\|bandpass\|^def \|maps\b\|filt" midprep.py; cat ../../executed/srirangarajan-2021/.clean-run.json
```

```
21:  for the VOI time courses and the maps. (The CSF and white matter signals of the task model are the same in both.)
24:- CSF and white matter signals: the paper does not say which VOIs; the template's own tissue maps above 0.95,
26:- High-pass filter: the paper gives the cutoff and AFNI, not the program. `bandpass` is the filter of the main analysis and
27:  `fourier_afni` that of 3dFourier, with which the notebook repeats every criterion.
57:AFNI_MAPS = ("z_afni", "resid_sd_afni")          # the task model with the filter as 3dFourier applies it
66:    "bn": "https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist_2024_0503/BN_Atlas_246_1mm.nii.gz",
71:def get(url, tries=5):
83:def nifti(content):
91:def snapshot(version=VERSION):
103:def table(files, name):
107:def bold_name(sub, mb):
114:def all_events(files, subjects):
139:def stream_bold(url):
175:def mni_grid():
176:    """The 3.4 mm grid in MNI space that group maps and VOIs are on."""
183:def _average_on_grid(vol, aff):
186:    sm = ndimage.uniform_filter(np.asarray(vol, np.float32), size=3)
192:def tal_from_mni(p):
201:def atlases():
247:def _ants(vol, aff):
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,re
nb=json.load(open('executed/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or not (i in (2,24) or 88<i<92): continue
    print('#####',i)
    for o in c['outputs']: print(''.join(o.get('text',[]))[:26000])
E
```

```
##### 2
36 runs preprocessed, and 33 once more with the slice times as listed, in 47.3 min; largest worker 2.6 GB

##### 24
Anticipation means (percent), mean SD of single samples in a run (+$5), and correlation with the published values over 36 runs:
    VOI            averaged on  +$5 MB1  +$5 MB4  +$5 MB8  +$0 MB1  +$0 MB4  +$0 MB8  SD MB1  SD MB4  SD MB8  r contrast   r d
   NAcc 3.4 mm MNI grid (main)    0.195    0.177    0.189   -0.014    0.032    0.029   0.289   0.379   0.478       0.638 0.840
   NAcc       run's own voxels    0.202    0.172    0.181   -0.010    0.025    0.021   0.300   0.424   0.518       0.673 0.836
   NAcc             own affine    0.195    0.193    0.196   -0.014    0.031    0.030   0.289   0.383   0.478       0.607 0.823
   NAcc              published    0.191    0.147    0.118   -0.008    0.011    0.017   0.390   0.468   0.464                  
   AIns 3.4 mm MNI grid (main)    0.207    0.256    0.232   -0.010    0.052    0.064   0.328   0.281   0.287       0.928 0.895
   AIns       run's own voxels    0.207    0.260    0.231   -0.005    0.054    0.066   0.326   0.284   0.290       0.925 0.885
   AIns             own affine    0.207    0.249    0.229   -0.010    0.049    0.066   0.328   0.276   0.284       0.930 0.902
   AIns              published    0.177    0.204    0.194   -0.010    0.037    0.031   0.288   0.269   0.270                  
     V1 3.4 mm MNI grid (main)    0.239    0.270    0.194   -0.050    0.017    0.050   0.368   0.341   0.406       0.910 0.950
     V1       run's own voxels    0.248    0.273    0.200   -0.052    0.022    0.050   0.377   0.348   0.417       0.909 0.942
     V1             own affine    0.239    0.268    0.194   -0.050    0.012    0.050   0.368   0.335   0.403       0.905 0.950
     V1              published    0.293    0.278    0.239   -0.045    0.011    0.003   0.416   0.347   0.424                  
left M1 3.4 mm MNI grid (main)    0.210    0.236    0.236    0.009    0.067    0.093   0.285   0.
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/srirangarajan-2021.yaml; cat questions/srirangarajan-2021.yaml
```

```
# Claims for Srirangarajan, Mortazavi, Bortolini, Moll & Knutson (2021), "Multi-band FMRI compromises
# detection of mesolimbic reward responses", NeuroImage, doi:10.1016/j.neuroimage.2021.118617, tested on
# OpenNeuro dataset ds003858.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC8626533, JATS XML flattened to text), with
# Methods, figure legends and Tables 1 to 3, and the supplement (NIHMS1756243-supplement-1.docx) with
# Tables S1 and S2 and the images of Figures S1 to S5. Not supplied: the images of Figures 1 to 5, so no
# value was read from them. The preregistration (AsPredicted 57984) was read by the checker from
# preregistration.pdf in the OSF project; where it and the Methods differ, the Methods are followed.
# Code read: OSF project pef8g, folder code, four R Markdown files. OSF has no commits; the files are
# dated 2021-05-04 (Figure3B_timecourse_plots.Rmd, Figure3B_timecourse_stats.Rmd, Figure5_mediation.Rmd)
# and 2021-10-10 (Figure3A_effectSize_VOIcomparison.Rmd). They plot and test summary tables. The code that
# preprocessed the images, extracted the VOIs, computed the effect sizes, made the whole-brain maps,
# filtered the data or ran the meta-analysis is not there. The project's data folder was not opened.
# Seen of the dataset: no data and no file listing. The registry's record of the match between paper and
# dataset (papers/match/openneuro-ds003858.yaml) was read.
#
# Data the paper used.
[... 162 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021; date -u; sed -n 1,62p midprep.py; sed -n 510,550p midprep.py; sed -n 600,870p midprep.py; sed -n 898,915p midprep.py
```

```
Fri Jan  1 11:27:27 UTC 2027
"""Loading and preprocessing of OpenNeuro ds003858, snapshot 1.0.1 (Srirangarajan et al. 2021): three runs of
the Monetary Incentive Delay task per subject, at multi-band factors 1, 4 and 8.

Everything is streamed into memory from the addresses OpenNeuro gives for the snapshot; nothing is written to disk.

Where each parameter comes from. "M1" to "M9" and "O1" to "O10" are the shared methods and the open details listed
at the head of claims/srirangarajan-2021.yaml, which cites the paper.

- Steps and their order, 12 s dropped, 4 mm smoothing, percent signal change, high-pass at 1/90 Hz (0.011 Hz),
  concatenated affine transformations to MNI: M1 (Methods, "Data preprocessing").
- VOIs: M2 (Methods, "Data analysis"). The atlases are named there; where each is read from is in `ATLAS`.
- GLM: M8. Serial correlation is ARMA(1,1) by REML per voxel, the method of the 3dREMLfit program the paper names;
  the grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, non-negative lag-one correlation) is that program's default.
- The paper used AFNI, which cannot be installed from a Python lock file. Each AFNI step is replaced by the
  equivalent written here (standard choices, O10): Fourier slice-timing shift to the start of the volume; rigid-body
  registration by weighted least squares to the middle volume (the method of 3dvolreg) with cubic resampling;
  Gaussian smoothing; affine registration by mutual information (ANTs, after N4 bias correction of the T1) in place of align_epi_anat
  and 3dAllineate.
- Each subject's MB1 run is aligned to the T1 by an affine; the multi-band runs are aligned to the MB1 run rigidly. An
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "O10\|fourier\|3dFourier" -r claims/srirangarajan-2021.yaml entries/srirangarajan-2021/*.py | head -30; for c in fig3a-nacc-effect-size fig3a-mpfc-effect-size fig3a-control-vois order-effects tables2-nacc-activity figs3-scan-effect-persists fig5-acme figs5-downsampled-mediation; do awk "/^- id: $c\$/{f=1;print;next} /^- id:/{f=0} f" claims/srirangarajan-2021.yaml | sed -n '/criterion/,$p'; echo; done; sed -n 795,840p docs/protocol.md; grep -n "proposed\|assumed\|seed_sens\|verifications" tools/entry.py | head -40; git log --oneline | head -3; ls attempts/*.yaml | wc -l; grep -ln "Round 3" attempts/*.yaml | head
```

```
claims/srirangarajan-2021.yaml:99:# O10 Standard choices that should not change an outcome: the AFNI program and interpolation for each step
entries/srirangarajan-2021/midprep.py:6:Where each parameter comes from. "M1" to "M9" and "O1" to "O10" are the shared methods and the open details listed
entries/srirangarajan-2021/midprep.py:15:  equivalent written here (standard choices, O10): Fourier slice-timing shift to the start of the volume; rigid-body
entries/srirangarajan-2021/midprep.py:27:  `fourier_afni` that of 3dFourier, with which the notebook repeats every criterion.
entries/srirangarajan-2021/midprep.py:52:VOX = 3.4                     # acquisition voxel, mm; group grid (O10)
entries/srirangarajan-2021/midprep.py:57:AFNI_MAPS = ("z_afni", "resid_sd_afni")          # the task model with the filter as 3dFourier applies it
entries/srirangarajan-2021/midprep.py:532:    """The shortest length of at least n that is a power of two times at most one 3 and at most one 5, as 3dFourier pads to."""
entries/srirangarajan-2021/midprep.py:536:def fourier_afni(y, tr, lo=HIGHPASS, hi=None):
entries/srirangarajan-2021/midprep.py:537:    """The filter as AFNI's 3dFourier applies it (src/fourier_filter.c): the line through the first and last sample is taken
entries/srirangarajan-2021/midprep.py:549:FILTERS = {"bins": bandpass, "3dFourier": fourier_afni}
entries/srirangarajan-2021/midprep.py:805:            f, df = fit(fourier_afni)
  criterion: M1 to M5, NAcc, anticipation contrast. Group d per protocol by the readings of O1; test
    of multi-band factor by M6 on the per-subject contrast (percent signal change), as the code
    does, with O4 to O6 and O9 open. Tolerances are the printed SEMs. Reproduced when multi-band
    factor has a negative coefficient with p < 0.05 and the three d values are within tolerance
    under one reading; partially reproduced when the test holds and d falls from MB1 to MB4 to MB8
    but not all values are within tolerance; not reproduced when th
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import re
p='entries/srirangarajan-2021/midprep.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""- High-pass filter: the paper gives the cutoff and AFNI, not the program. `bandpass` is the filter of the main analysis and
  `fourier_afni` that of 3dFourier, with which the notebook repeats every criterion.
""","""- High-pass filter: the paper gives the cutoff and AFNI, not the program. `fourier_afni`, written after AFNI's 3dFourier, is the
  filter of the main analysis, as the authors' published time courses keep a frequency that it keeps and `bandpass` removes.
  `bandpass` was the main filter until the third verification round; the notebook repeats every criterion with it.
""")
r('''AFNI_MAPS = ("z_afni", "resid_sd_afni")          # the task model with the filter as 3dFourier applies it''',
  '''FIRST_MAPS = ("z_bins", "resid_sd_bins")         # the task model with the first filter, `bandpass`''')
r('''FILTERS = {"bins": bandpass, "3dFourier": fourier_afni}
''','''def bandpass_low(y, tr, lo=HIGHPASS, hi=None):
    """`bandpass` with the cutoff a tenth lower, so 0.01 Hz for 1/90 Hz: a plain filter that also keeps the bin at 0.0103 Hz."""
    return bandpass(y, tr, 0.9 * lo, hi)


FILTERS = {"3dFourier": fourier_afni, "bins": bandpass, "bins, 0.01 Hz": bandpass_low}
''')
a=s.index("        if not as_listed:\n            f, df = fit(fourier_afni)"); b=s.index('        tick("glm")')
s=s[:a]+'''        if not as_listed:
            f, df = fit(bandpass)
            maps["z_bins"], maps["resid_sd_bins"] = full(t_to_z(f["coef"] / f["se"], df)), full(f["resid_sd"])
        f, df = fit(fourier_afni)
        maps["coef"], maps["se"], maps["resid_sd"] = full(f["coef"]), full(f["se"]), full(f["resid_sd"])
        maps["z"] = full(t_to_z(f["coef"] / f["se"], df))
        # the same with the frequencies taken out by the high-pass filter counted as lost degrees of freedom: the filter's trace,
        # which is the share of the padded series' frequencies removed times the samples of the run, without the mean
        m = _one35(n)
        lost = int(round(n * (2 * int(HIGHPASS * m * tr) - 1) / m)) - 1
        maps["z_df"] = full(t_to_z(f["coef"] / f["se"] * np.sqrt((df - lost) / df), df - lost))
        info["df"], info["df_filter"] = df, lost
        out["ab"] = np.array([np.mean(f["ab"][:, 0]), np.mean(f["ab"][:, 1]), np.mean(f["ab"][:, 0] >= 0.8)])
'''+s[b:]
r("(*SEED_MAPS, *AFNI_MAPS)","(*SEED_MAPS, *FIRST_MAPS)")
open(p,'w').write(s)
p='entries/srirangarajan-2021/midstats.py'; s=open(p).read()
r('highpass=mp.HIGHPASS, filt="bins")','highpass=mp.HIGHPASS, filt="3dFourier")')
r('seed_of, filt="bins")','seed_of, filt="3dFourier")')
open(p,'w').write(s)

import nbformat
P='entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def e(i,a,b):
    assert C[i].source.count(a)==1,(i,C[i].source.count(a),a); C[i].source=C[i].source.replace(a,b)
e(24,'("no high-pass filter, linear trend removed", "nacc", {"highpass": 0})','("no high-pass filter, linear trend removed", "nacc", {"highpass": 0, "filt": "bins"})')
e(48,'mp.bandpass(np.stack([runs[s, mb]["voi"]["nacc"]','mp.fourier_afni(np.stack([runs[s, mb]["voi"]["nacc"]')
e(48,'mp.bandpass(np.stack([runs[s, mb]["voi"][v]','mp.fourier_afni(np.stack([runs[s, mb]["voi"][v]')
# filter check: runs are not independent, and the plain alternative
e(89,'''print("Lowest frequency kept: `bandpass` of this notebook", round(float(np.ceil(872 / 90) / 872), 4), "Hz; 3dFourier, which''','''print("Lowest frequency kept: first filter (`bandpass`)", round(float(np.ceil(872 / 90) / 872), 4), "Hz; the same with a cutoff of 0.01 Hz", round(float(np.ceil(8.72) / 872), 4), "Hz; 3dFourier, which''')
e(89,'''print("3dFourier agrees better in", int((fits["3dFourier"] > fits["bins"]).sum()), "of", len(fits), "time courses")''',
'''by = fits.assign(run=[k[1:] for k in whole]).groupby("run")[list(mp.FILTERS)].mean()
for k in ("bins", "bins, 0.01 Hz"):
    print(f"3dFourier agrees better than '{k}' in {int((fits['3dFourier'] > fits[k]).sum())} of {len(fits)} time courses, and by the mean over the five VOIs in {int((by['3dFourier'] > by[k]).sum())} of {len(by)} runs")''')
C[90].source='''# Every criterion on the images with the first filter, in the VOI time courses and in the task model, under the five alignment seeds.
def with_first(i):
    return {k: {**r, "maps": {**r["maps"], "z": r["maps"]["z_bins"], "resid_sd": r["maps"]["resid_sd_bins"]}} for k, r in ms.at_seed(runs, i).items()}
FIRST = [ms.judge(with_first(i), ev, ORDER, at, seed_of, "bins") for i in range(5)]
# A plain filter with a cutoff of 0.01 Hz, on the VOI time courses. The task model was not fitted with it, so its two claims are left out.
PLAIN = ms.judge(runs, ev, ORDER, at, seed_of, "bins, 0.01 Hz")
MODEL = ("fig4-nacc-coefficient-not-lower", "fig4-residual-sd-larger")
short = {"reproduced": "reproduced", "partially_reproduced": "partially", "not_reproduced": "not"}
t = pd.DataFrame({"3dFourier (main)": {c: short[v[0]] for c, v in verdicts[0].items()}, **{f"first filter, seed {i + 1}": {c: short[v[0]] for c, v in x.items()} for i, x in enumerate(FIRST)},
                  "plain, 0.01 Hz": {c: "" if c in MODEL else short[v[0]] for c, v in PLAIN.items()}})
print(t.to_string())
CHANGED = [c for c in t.index if t.iloc[:, 0][c] != t.iloc[:, 1][c]]
print("\\nOutcomes that differ between 3dFourier and the first filter at the deciding seed:", CHANGED)
for c in FIRST[0]:
    print(f"\\n{c}\\n" + pd.DataFrame([{"run": "3dFourier (main)", **verdicts[0][c][1]}] + [{"run": f"first filter, seed {i + 1}", **x[c][1]} for i, x in enumerate(FIRST)]
                                   + ([] if c in MODEL else [{"run": "plain, 0.01 Hz", **PLAIN[c][1]}])).round(4).to_string(index=False))'''
C[90].metadata['tags']=['filter-outcomes']
C[91].metadata['tags']=['filter-outcomes']
e(91,'# The readings behind each outcome that changes, with the filter as 3dFourier applies it.\nAF = {"filt": "3dFourier"}','# The readings behind each outcome that depends on the filter, with 3dFourier.')
C[91].source=C[91].source.replace(', **AF)',')')
assert 'AF' not in C[91].source.replace('AFNI',''),[l for l in C[91].source.split('\n') if 'AF' in l]
nbformat.write(nb,P)
E
python $TMPDIR/edit1.py && grep -rn "proposed-changes\|filter-check" attempts/srirangarajan-2021-01.yaml questions/srirangarajan-2021.yaml entries/srirangarajan-2021; git diff --stat
cat > $TMPDIR/dev.py <<'E'
import sys,os,pickle,time
sys.path.insert(0,os.getcwd())
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg')
    import midprep, nbformat, contextlib
    cache=os.environ['TMPDIR']+'/runs.pkl'
    real=midprep.process_all
    def pa(*a,**k):
        if os.path.exists(cache): return pickle.load(open(cache,'rb'))
        o=real(*a,**k); pickle.dump(o,open(cache,'wb'),4); return o
    midprep.process_all=pa
    nb=nbformat.read('reproduce_srirangarajan_2021.ipynb',4); ns={}
    out=open(os.environ['TMPDIR']+'/out.txt','w')
    for i,c in enumerate(nb.cells):
        if c.cell_type!='code': continue
        t=time.time(); out.write(f'\n##### {i} {c.metadata.get("tags")}\n')
        with contextlib.redirect_stdout(out): exec(compile(c.source,f'cell{i}','exec'),ns)
        out.write(f'[{time.time()-t:.0f} s]\n'); out.flush()
E
ls executed/srirangarajan-2021/.venv/bin | grep -i "^python"; date -u
```

```
entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb:1762:     "filter-check"
 entries/srirangarajan-2021/midprep.py              | 28 +++++++-----
 entries/srirangarajan-2021/midstats.py             |  4 +-
 .../reproduce_srirangarajan_2021.ipynb             | 52 ++++++++++++----------
 3 files changed, 49 insertions(+), 35 deletions(-)
python
python3
python3.13
Fri Jan  1 11:28:21 UTC 2027
```

**Agent calls Bash**

```bash
cd entries/srirangarajan-2021 && time ../../executed/srirangarajan-2021/.venv/bin/python $TMPDIR/dev.py 2>&1 | tail -20; date -u; git status --short; tail -c 1500 $TMPDIR/out.txt
```

```
real	46m16.363s
user	166m18.420s
sys	4m1.277s
Fri Jan  1 12:14:42 UTC 2027
 M midprep.py
 M midstats.py
 M reproduce_srirangarajan_2021.ipynb
?? ../../.bash_profile
?? ../../.bashrc
?? ../../.gitconfig
?? ../../.idea
?? ../../.mcp.json
?? ../../.profile
?? ../../.ripgreprc
?? ../../.vscode
?? ../../.zprofile
?? ../../.zshrc
?? ../../scripts
 t(42) = 2.50, p = 0.0163
Table 2    voxel  r = 0.176, t(42) = 1.16, p = 0.2525
[... 32 more lines not kept]
```

**Agent**

All cells ran, and the preprocessing is now cached. Reading the outputs.

**Agent calls Bash**

```bash
cd  python - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/out.txt').read()
d={int(m.group(1)):m.group(0) for m in re.finditer(r'\n##### (\d+) .*?(?=\n#####|\Z)',t,re.S)}
import pickle; pickle.dump(d,open(os.environ['TMPDIR']+'/d.pkl','wb'))
for i in (23,24,27,29,33): print(d[i])
E
```

```
##### 23 ['sanity']
Correlation over 36 runs of this notebook's values with the authors' published ones:
  NAcc     {'ant_hi': 0.83, 'ant_lo': 0.86, 'ant': 0.86, 'ant_d1': 0.89} ; mean contrast here [0.228, 0.147, 0.142] , published [0.199, 0.137, 0.101]
  AIns     {'ant_hi': 0.94, 'ant_lo': 0.92, 'ant': 0.96, 'ant_d1': 0.93} ; mean contrast here [0.219, 0.202, 0.184] , published [0.187, 0.167, 0.163]
  V1       {'ant_hi': 0.93, 'ant_lo': 0.95, 'ant': 0.96, 'ant_d1': 0.98} ; mean contrast here [0.304, 0.254, 0.184] , published [0.338, 0.267, 0.236]
  left M1  {'ant_hi': 0.57, 'ant_lo': 0.57, 'ant': 0.67, 'ant_d1': 0.81} ; mean contrast here [0.217, 0.184, 0.155] , published [0.359, 0.325, 0.307]
  MPFC     {'ant_hi': 0.94, 'ant_lo': 0.91, 'ant': 0.92, 'ant_d1': 0.88} ; mean contrast here [0.122, 0.069, 0.113] , published [0.121, 0.066, 0.124]
  MPFC outcome, +$5 hits minus misses: {'hits': 0.9, 'misses': 0.89, 'contrast': 0.93, 'd': 0.93} ; mean contrast here [0.232, 0.174, 0.229] , published [0.216, 0.151, 0.182]
Share of samples left out by the 1 mm and 3 SD rules: {'nacc': 0.0057, 'mpfc': 0.0065, 'ains': 0.0043, 'v1': 0.0055, 'm1': 0.0043}
[0 s]


##### 24 None
Anticipation means (percent), mean SD of single samples in a run (+$5), and correlation with the published values over 36 runs:
    VOI            averaged on  +$5 MB1  +$5 MB4  +$5 MB8  +$0 MB1  +$0 MB4  +$0 MB8  SD MB1  SD MB4  SD MB8  r contrast   r d
   NAcc 3.4 mm MNI grid (main)    0.208    0.176    0.174   -0.021    0.028    0.032   0.295   0.382   0.469       0.856 0.892
   NAcc       run's own voxels    0.215    0.172    0.169   -0.013    0.019    0.025   0.306   0.428   0.515       0.865 0.888
   NAcc             own affine    0.208    0.190    0.180   -0.021    0.027    0.034   0.295   0.384   0.467       0.839 0.880
   NAcc              published    0.191    0.147    0.118   -0.008    0.011    0.017   0.390   0.468   0.464                  
   AIns 3.4 mm MNI grid (main)    0.224    0.256    0.
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import pickle,os
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
for i in (36,39,42,45,48): print(d[i])"
```

```
##### 36 ['claim:fig3a-control-vois']
AIns     multi-band t =  -1.16, p = 0.2313; group d (a) [2.4, 2.24, 2.59], (b) [1.35, 1.86, 1.77]; mean contrast [0.219, 0.202, 0.184]
          pairwise, MB1 with MB4: t =  -0.73, p = 0.4353
          pairwise, MB1 with MB8: t =  -1.25, p = 0.1928
  AIns: scan order as listed in participants.tsv t =  -1.19, p = 0.2213; slice times as listed t =  -1.24, p = 0.2013; each run's own affine t =  -1.25, p = 0.2001, group d (a) [2.4, 2.09, 2.58]
    VOI on the run's own voxels t =  -1.23, p = 0.2057, group d (a) [2.44, 2.32, 2.55]
mask  O5          O6   t mb  p mb  p mb (O4b)  da MB1  da MB4  da MB8  db MB1  db MB4  db MB8
ains run       enorm -1.163 0.231       0.257   2.403   2.241   2.587   1.351   1.864   1.767
ains run translation -1.163 0.231       0.257   2.403   2.241   2.587   1.351   1.864   1.767
ains all       enorm -1.112 0.252       0.275   2.522   2.512   2.640   1.392   1.794   1.782
ains all translation -1.112 0.252       0.275   2.522   2.512   2.640   1.392   1.794   1.782
By subject:
subject  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12
mb                                                                                                     
1         0.165   0.263   0.222   0.034   0.467   0.467  -0.015   0.309   0.304   0.097   0.026   0.289
4         0.143   0.409   0.210   0.042   0.187   0.305   0.185   0.119   0.238   0.236   0.041   0.305
8         0.264   0.401   0.187   0.205   0.108   0.200   0.316   0.092   0.168   0.040   0.074   0.155

V1       multi-band t =  -2.91, p = 0.0052; group d (a) [1.97, 1.82, 1.56], (b) [1.12, 1.19, 1.39]; mean contrast [0.304, 0.254, 0.184]
          pairwise, MB1 with MB4: t =  -1.21, p = 0.2004
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import pickle,os
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
for i in (51,54,59,62,65,68,71): print(d[i])"
```

```
##### 51 ['claim:figs3-filtering-no-effect']
    VOI filter coded      outcome   n    t mb   p mb  t filter  p filter  p mb x filter  p filter, no product  t filter at mean mb  p at mean mb
   NAcc       (a) Hz (a) contrast 144 -2.2432 0.0249   -0.2198    0.8261         0.7350                0.9094               0.1134        0.9097
   MPFC       (a) Hz (a) contrast 144 -0.5346 0.5930    0.1483    0.8821         0.9970                0.7917               0.2631        0.7925
   AIns       (a) Hz (a) contrast 144 -1.0524 0.2926    0.0260    0.9793         0.9387                0.8698               0.1633        0.8703
     V1       (a) Hz (a) contrast 144 -3.2322 0.0012    0.1114    0.9113         0.9933                0.8294               0.2147        0.8300
left M1       (a) Hz (a) contrast 144 -1.7293 0.0837   -0.0308    0.9754         0.9294                0.9375               0.0781        0.9378
   NAcc       (a) Hz        (b) d 144 -3.2946 0.0010    0.0801    0.9362         0.2241                0.0478               1.9825        0.0474
   MPFC       (a) Hz        (b) d 144 -0.3308 0.7408    0.1067    0.9150         0.9612                0.9042               0.1199        0.9046
   AIns       (a) Hz        (b) d 144  0.0915 0.9271    0.1195    0.9048         0.4841                0.2018               1.2741        0.2026
     V1       (a) Hz        (b) d 144 -2.6949 0.0070    0.1234    0.9018         0.8218                0.5714               0.5640        0.5728
left M1       (a) Hz        (b) d 144 -1.1812 0.2375    0.0461    0.9632         0.7339                0.5490               0.5973        0.5503
   NAcc    (b) level (a) contrast 144 -2.3480 0.0189    0.0611    0.9513         0.8627                0.7088               0.3721        0.7098
   MPFC    (b) level (a) contrast 144 -0.8144 0.4154   -0.3208    0.7484         0.7963                0.8479              -0.1911        0.8484
   AIns    (b) level (a) contrast 144 -0.9851 0.3246    0.5365    0.59
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import pickle,os
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
for i in (76,79,82,83,86): print(d[i])"
```

```
##### 76 ['claim:fig5-mediation-paths']
NAcc TSNR by subject:
subject  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12
mb                                                                                                     
1         203.0   214.0   249.0   213.0   179.0   195.0   228.0   192.0   233.0   236.0   202.0   187.0
4         109.0   104.0   114.0    87.0    77.0   110.0   106.0   113.0    94.0    95.0    93.0   116.0
8          82.0    92.0    92.0    86.0    68.0    99.0    88.0    60.0    81.0    83.0    81.0    87.0
Per run d (O2 a) by subject:
subject  sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12
mb                                                                                                     
1          0.68    0.92    0.95    0.19    0.81    1.10    0.77    1.35    1.82    0.50    0.12    0.62
4          0.54    0.92    0.24   -0.20    0.36    0.45    0.59    0.52    0.11    0.25    0.36    0.76
8          0.46    0.51    0.01    0.16    0.31    0.29    0.46   -0.06    0.63    0.40    0.32    0.25

TSNR first 100 volumes, detrended; O2 a: total t =  -3.58, p = 0.0008; mb on TSNR t =  -9.63, p = 0.0000; TSNR on d t =   4.75, p = 0.0000
TSNR first 100 volumes, detrended; O2 b: total t =  -1.53, p = 0.1194; mb on TSNR t =  -9.63, p = 0.0000; TSNR on d t =   1.93, p = 0.0517
TSNR first 100 volumes; O2 a: total t =  -3.58, p = 0.0008; mb on TSNR t =  -9.41, p = 0.0000; TSNR on d t =   4.86, p = 0.0000
TSNR first 100 volumes; O2 b: total t =  -1.53, p = 0.1194; mb on TSNR t =  -9.41, p = 0.0000; TSNR on d t =   2.10, p = 0.0371
TSNR O7 b, detrended; O2 a: total t =  -3.58, p = 0.0008; mb on TSNR t =  -7.44, p = 0.0000; TSNR on d t =   3.94, p = 0.0004
TSNR O7 b, detrended; O2 b: total t =  -1.53, p = 0.1194; mb on TSNR t =  -7.44, p = 0.0000; TSNR on d t =   1.39, p = 0.1552
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import pickle,os
d=pickle.load(open(os.environ['TMPDIR']+'/d.pkl','rb'))
for i in (89,90,91): print(d[i])"
```

```
##### 89 ['sanity', 'filter-check']
Share of volumes between trials that had to be filled: at most 0.06

Gain from this notebook's unfiltered time courses to the authors' (regression over 12 subjects), by frequency in Hz. 1/90 Hz is 0.0111:
          0.0057  0.0069  0.0080  0.0092  0.0103  0.0115  0.0126  0.0138  0.0149  0.0161
NAcc MB1    0.04    0.01   -0.01   -0.05    0.77    1.14    0.91    0.76    1.24    1.05
NAcc MB4    0.02    0.04    0.00   -0.01    0.55    0.80    0.57    0.88    0.55    0.82
NAcc MB8    0.03    0.00    0.01    0.00    0.88    0.65    1.01    0.66    0.91    0.63
V1 MB1      0.01    0.08   -0.00   -0.10    0.73    0.98    1.15    1.15    0.96    0.91
V1 MB4      0.01   -0.01   -0.04    0.01    0.94    0.94    1.18    1.04    1.10    1.11
V1 MB8      0.03   -0.15   -0.01    0.07    0.97    0.83    0.98    0.96    0.84    1.16
Lowest frequency kept: first filter (`bandpass`) 0.0115 Hz; the same with a cutoff of 0.01 Hz 0.0103 Hz; 3dFourier, which pads a run to 960.0 s and rounds the cutoff down, 0.0104 Hz

Correlation of the whole time courses with the authors', mean over 12 subjects, by filter:
        3dFourier                 bins               bins, 0.01 Hz              
mb              1      4      8      1      4      8             1      4      8
VOI                                                                             
AIns        0.942  0.821  0.918  0.931  0.811  0.904         0.939  0.817  0.914
MPFC        0.911  0.813  0.880  0.880  0.789  0.854         0.890  0.807  0.867
NAcc        0.808  0.530  0.672  0.796  0.527  0.647         0.802  0.531  0.659
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
for c in fig4-nacc-coefficient-not-lower fig3b-single-band-responses figs3-filtering-no-effect; do awk "/^- id: $c\$/{f=1;print;next} /^- id:/{f=0} f" claims/srirangarajan-2021.yaml | sed -n '/criterion/,$p'; done
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); 
def find(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: print(k, json.dumps(b)[:1800])
            find(b,k)
    elif isinstance(o,list):
        for x in o: find(x,k)
find(s,'verifications'); find(s,'assumed'); find(s,'seed_sensitive'); find(s,'proposed')
E
sed -n 405,470p tools/entry.py
grep -n -A12 "Round 3" attempts/beinlich-2024-01.yaml attempts/asari-2009-02.yaml | cut -c1-260 | head -50
grep -l "rather\|—" attempts/srirangarajan-2021-01.yaml entries/srirangarajan-2021/*; cat schemas/question*.json | head -60; python - <<'E'
import yaml
t=open('attempts/srirangarajan-2021-01.yaml').read(); d=yaml.safe_load(t)
for w in (110,112,115,116,118,119,120):
    for ind in (None,):
        o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
        print(w,o==t, sum(a!=b for a,b in zip(o.split('\n'),t.split('\n'))))
E
```

```
criterion: M1, M8 and M9, contrasts MB4 minus MB1 and MB8 minus MB1. A claim of absence, judged on
    the voxelwise maps at p < 0.01 with a cluster size of 4 (Figure 4 legend). The Methods say that
    t maps turned to Z scores went into the group analysis, and the preregistration writes
    "activation coefficients (Z-scores)", so the Z maps decide; maps of the raw coefficients, the
    word of the Results and the figure, are a variant. Reproduced when no surviving cluster with
    lower multi-band coefficients overlaps the NAcc VOI in either contrast; not reproduced when one
    does. The VOI average difference and its test are given either way.
  criterion: M1 to M5, MB1 runs. The paper judges by eye; the code that goes with the figure
    (Figure3B_timecourse_stats.Rmd) tests it, and that test is used. Per VOI, the mean of each of
    the two conditions per subject, value ~ condition + order + (1|subject), with a likelihood ratio
    test of condition. For the MPFC the two conditions are those of the outcome contrast, with the
    readings of O3 (the code has hits and misses). Reproduced when condition has p < 0.05 with gain
    higher in all five VOIs; partially reproduced in three or four; not reproduced below three or
    when the NAcc fails. The same tests at MB4 and MB8, also in the code, are shown.
  criterion: M1 to M5 repeated with a band-pass filter with the same high-pass and a low-pass of
    0.25, 0.20 or 0.15 Hz (Methods, Data preprocessing). The model is read from the table in Figure
    S3B, per VOI, multi-band factor, low-pass filter and their product as fixed effects, subject as
    random intercept, 144 observations (12 subjects, 3 protocols, 4 filter settings). Its code is
    not in the OSF project. Open are the coding of the filter, one coefficient so a number, with (a)
    no filter as 0 and the cutoffs in Hz or (b) ordered levels 0 to 3; and the outcome, (a) the
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat
P='entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def e(i,a,b):
    assert C[i].source.count(a)==1,(i,C[i].source.count(a),a); C[i].source=C[i].source.replace(a,b)
e(90,'PLAIN = ms.judge(runs, ev, ORDER, at, seed_of, "bins, 0.01 Hz")','PLAINS = [ms.judge(ms.at_seed(runs, i), ev, ORDER, at, seed_of, "bins, 0.01 Hz") for i in range(5)]\nPLAIN = PLAINS[0]')
C[90].source+='''
print("\\nThe five outcomes that depend on the filter, with the plain filter at 0.01 Hz under the five alignment seeds:")
print(pd.DataFrame({f"seed {i + 1}": {c: short[x[c][0]] for c in CHANGED} for i, x in enumerate(PLAINS)}).to_string())
print("p of multi-band factor on the NAcc contrast, by seed:", [round(float(x["fig3a-nacc-effect-size"][1]["p"]), 3) for x in PLAINS], "; largest over the readings:", [round(float(x["fig3a-nacc-effect-size"][1]["largest p"]), 3) for x in PLAINS])
print("\\nGroup d (a) of the MPFC outcome by hits minus misses (O3 c; paper 1.44, 1.09, 0.88, tolerances 0.13, 0.15, 0.18):")
for k in mp.FILTERS:
    for o in ("run", "all"):
        d = ms.group_d(ms.summary(runs, ev, ORDER, "mpfc", outlier=o, filt=k), "c")
        print(f"  {k}, O5 {o}: {[round(float(d[mb][0]), 2) for mb in mp.MBS]}")'''
nbformat.write(nb,P)
p='entries/srirangarajan-2021/midprep.py'; s=open(p).read()
a="  `bandpass` was the main filter until the third verification round; the notebook repeats every criterion with it.\n"
assert a in s
s=s.replace(a,a+"  The check of the clock (`task_lag`) still uses it.\n"); open(p,'w').write(s)
E
python $TMPDIR/edit2.py; cd entries/srirangarajan-2021; time ../../executed/srirangarajan-2021/.venv/bin/python $TMPDIR/dev.py 2>&1 | tail; python - <<'E'
import os
t=open(os.environ['TMPDIR']+'/out.txt').read(); i=t.index('The five outcomes that depend'); print(t[i:i+2200])
E
rm -rf __pycache__; cd ../..; git status --short entries; date -u; sed -n 1,12p questions/srirangarajan-2021.yaml; grep -n "round 3\|answer" docs/protocol.md | head -5
```

```
real	1m57.527s
user	1m34.980s
sys	0m2.840s
The five outcomes that depend on the filter, with the plain filter at 0.01 Hz under the five alignment seeds:
                                seed 1      seed 2     seed 3      seed 4      seed 5
fig3a-nacc-effect-size             not         not        not         not         not
fig3a-mpfc-effect-size       partially   partially  partially   partially   partially
tables2-nacc-activity              not         not  partially         not   partially
fig5-acme                    partially   partially  partially   partially  reproduced
figs5-downsampled-mediation  partially  reproduced  partially  reproduced   partially
p of multi-band factor on the NAcc contrast, by seed: [0.072, 0.072, 0.062, 0.059, 0.063] ; largest over the readings: [0.085, 0.105, 0.084, 0.082, 0.089]

Group d (a) of the MPFC outcome by hits minus misses (O3 c; paper 1.44, 1.09, 0.88, tolerances 0.13, 0.15, 0.18):
  3dFourier, O5 run: [1.34, 0.98, 1.01]
  3dFourier, O5 all: [1.48, 0.98, 1.15]
  bins, O5 run: [1.0, 0.94, 1.11]
  bins, O5 all: [1.15, 0.85, 1.21]
  bins, 0.01 Hz, O5 run: [0.9, 0.94, 1.15]
  bins, 0.01 Hz, O5 all: [1.06, 0.92, 1.28]
[28 s]
[... 35 more lines not kept]
```

**Agent**

Under the plain 0.01 Hz filter the NAcc test fails at all five seeds and the MPFC claim stays partial at all five. Now rewriting the conclusions, summary and README.

**Agent calls Bash**

```bash
cat > $TMPDIR/text.py <<'E'
import nbformat,re
P='entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'
nb=nbformat.read(P,4); C=nb.cells
def e(i,a,b):
    assert C[i].source.count(a)==1,(i,C[i].source.count(a),a); C[i].source=C[i].source.replace(a,b)
SEC='"The choice of high-pass filter"'
e(22,'Per-run values are also compared with the authors\' published ones.','Per-run values are also compared with the authors\' published ones.\n\nThe VOI time courses and the task model use a high-pass filter written after AFNI\'s 3dFourier. It replaced the filter of the first two verification rounds after the results were known, and five outcomes depend on it. The evidence for it, and every outcome with the first filter and with a third one, are in '+SEC+', below.')
C[25].source="""The mean NAcc time courses of the two sources follow each other (r = 0.79 to 0.98). Averaging over each run's own voxels gives nearly the same means as the 3.4 mm grid, so the regridding is not what separates these results from the published ones. What remains is mostly the NAcc response to +$5 at MB8, higher here (0.174 against 0.118 percent). Left M1 contrasts are 50 to 61% of the published ones, with a larger spread of single samples in the published data, which points to another set of voxels. The other cut of the atlas (O9 b) does not lower the NAcc response at MB8 (0.176). Without a high-pass filter multi-band factor has p = 0.019 on the contrast. The Methods state the filter, so that is no reading of them, but it led to a look at how the authors' filter worked ("""+SEC+""", below). The smoothing was not varied, as that needs every run preprocessed again."""
e(26,'Two outcomes depend on it, and their sections say so.','Two outcomes depend on it, `tables2-nacc-activity` and, when every reading is counted, `figs5-downsampled-mediation`. Their sections say so.')
C[31].source="""**Result: partially reproduced, resting on the choice of high-pass filter.** Multi-band factor lowers the NAcc contrast (t = -2.06, p = 0.039; paper t = -3.00, p = 0.004), from 0.228 percent at MB1 to 0.147 at MB4 and 0.142 at MB8. Group d is 2.53, 1.73 and 1.84 by (a), where the paper has 1.98, 1.77 and 1.21, so only MB4 is within tolerance. d does not fall in order, as MB8 is above MB4. The criterion has no branch for a test that holds while d is out of order. "Not reproduced" needs the test to fail, so "partially reproduced" is the nearest, and the verifier agreed.

The result is fragile:

- Filter: with the filter used before round 3 the test fails (p = 0.19), and with a plain filter with a cutoff of 0.01 Hz it fails too (p = 0.072, and 0.059 to 0.072 over the alignment seeds). Both would be not reproduced. See """+SEC+""", below.
- Atlas: with the second cut of the NAcc (O9 b) p is 0.057 and 0.051. Over the five alignment seeds the first readings give p = 0.031 to 0.039, and the largest p of any reading is 0.051 to 0.073.
- VOI: averaged over each run's own voxels p is 0.052.
- Pairwise, MB8 differs from MB1 (p = 0.0035) and MB4 does not (p = 0.072).

The reading of the 1 mm rule (O6) makes no difference. The listed scan order (p = 0.048), the listed slice times (0.027) and an affine per run (0.040) keep the result."""
C[34].source="""**Result: reproduced, with the printed effect sizes matched by another contrast than the one tested, and resting on the choice of high-pass filter.** Multi-band factor has no significant effect on the MPFC outcome contrast of the Methods, +$5 minus +$0 (t = -0.48, p = 0.62; paper p = 0.70). The criterion judges the absence on that contrast and allows the contrasts of O3 as readings for d. With hits minus misses (O3 c), d by formula (a) is 1.34, 0.98 and 1.01, all within tolerance of 1.44, 1.09 and 0.88, and multi-band factor has no effect on that contrast either (p = 0.98). The printed values come from that contrast, as the authors' tables show above. All five alignment seeds agree.

Limits:

- +$5 minus +$0 itself shows no outcome response at any protocol (d = 0.01, -0.69 and -0.28). So its absence of a multi-band effect says little. The authors' own data give negative d with it too.
- Only one of the 12 combinations of O1, O3 and O5 has all three d values within tolerance. With the outlier rule over all subjects (O5 b), MB8 is 1.15 against a limit of 1.06.
- With the filter used before round 3, and with a plain filter with a cutoff of 0.01 Hz, no combination is within tolerance and the claim would be partially reproduced. So it would with the slice times as listed or with the VOI on each run's own voxels.

Whether hits minus misses should decide the claim is asked of a reader."""
C[37].source="""**Result: partially reproduced.** Multi-band factor has no significant effect in AIns (p = 0.23) and left M1 (p = 0.13; 0.099 to 0.18 over readings and variants), but it has one in V1 (t = -2.91, p = 0.005, and p of 0.013 or less under every reading). By formula (a) all nine d values exceed 1.5, the lowest being 1.52 in left M1 at MB8. By (b) two do. The five alignment seeds agree."""
C[40].source="""**Result: reproduced.** Scan order raises the AIns contrast under both readings of the outlier rule, taken per run (O5 a, t = 2.51, p = 0.014) and over all subjects (O5 b, t = 2.69, p = 0.009); the paper has t = 2.44, p = 0.016. The other four VOIs show no significant effect with order as a number (p = 0.106 or more). All five alignment seeds agree (p = 0.008 to 0.038). This uses the scan order of the authors' table. With the order as participants.tsv lists it the outcome is the same (p = 0.010 and 0.006). With the filter used before round 3 the effect was borderline: O5 a gave p = 0.053, and one alignment seed gave partially reproduced. With order as a category, a variant here, V1 has p = 0.039 to 0.056."""
e(43,'(p at most 0.0001; 10 to 12 of 12 subjects)','(p < 0.0001; 11 or 12 of 12 subjects)')
e(43,'(+$5 against +$0, p = 0.77; hits only, p = 0.30)','(+$5 against +$0, p = 0.99; hits only, p = 0.10)')
e(43,'(t = 3.16, p = 0.005)','(t = 3.89, p = 0.001)')
C[46].source="""**Result: partially reproduced, sensitive to the alignment and resting on the choice of high-pass filter.** Four of the six means are within tolerance on the first readings, the number needed: +$5 at MB1 (0.208, paper 0.19) and MB4 (0.176, paper 0.15), and +$0 at MB1 (-0.021, paper -0.01) and MB8 (0.032, paper 0.02). With O5 b the fifth, +$0 at MB4, is within too. The fourth passes by 0.0004 (0.1756 against a limit of 0.176).

- +$5 at MB8 (0.174, paper 0.12) is outside at every seed and under every reading, so the paper's largest loss is not matched.
- Alignment seed 2 gives three, which would be not reproduced. Seed 4 reaches four only on a reading other than the first.
- With the filter used before round 3, and with a plain filter with a cutoff of 0.01 Hz, three are within tolerance at the deciding seed."""
C[52].source="""**Result: reproduced, for the model of the paper.** The filter has no significant effect in any VOI with the first readings (|t| at most 0.22, all p above 0.82), and its product with multi-band factor has none (p at least 0.73). Two limits. In a model with the product, the filter term is the effect extrapolated to a multi-band factor of 0; taken at the mean multi-band factor the effect on the contrast is also absent (p at least 0.79 with the filter in Hz). And on per-run d the filter does have an effect at the mean multi-band factor, in the NAcc (p = 0.047 with the filter in Hz, 0.004 as levels) and as levels in the AIns (p = 0.009): less noise within a run gives a larger d."""
C[55].source="""**Result: reproduced.** The model leaves open whether the outcome is the contrast or the per-run d, and both give the claim. On the contrast multi-band factor lowers the NAcc (t = -2.24, p = 0.025) and V1 (t = -3.23, p = 0.001). On d, which the legend of Figure S3 supports ("main effects on effect size in NAcc and V1 VOIs"), it lowers the NAcc (t = -3.29, p = 0.001; paper t = -3.07, p = 0.002) and V1 (t = -2.69, p = 0.007; paper t = -2.66, p = 0.008). Both codings of the filter and all five alignment seeds agree. The model treats the four filter settings of a run as separate observations, as the paper's does, so its p values are too small.

This claim has a history. After round 1 the contrast no longer gave the NAcc effect (p = 0.15), and the deciding reading was changed to d after that was seen. With the present filter the outcome no longer depends on that change. On the contrast it is still fragile: p is 0.051 in the NAcc with the VOI on each run's own voxels, and 0.067 with a plain filter with a cutoff of 0.01 Hz. On d every variant gives the claim."""
C[69].source="""**Result: reproduced by the criterion, as weak evidence.** No cluster of voxels with significantly lower coefficients overlaps the NAcc at MB4 or MB8, for Z maps or raw coefficients, under any alignment seed. But the average Z over the NAcc falls from 1.03 to 0.63 and 0.50, and at MB8 that loss is significant (p = 0.13 and 0.013). The criterion decides on voxels and asks only that this average be given. The average raw coefficient, the word the paper uses, is not significantly lower (0.095, 0.070 and 0.068 percent, p = 0.42 and 0.25). So the data do not show that the NAcc is spared, only that the paper's voxelwise test finds no loss there. With the filter used before round 3 the average Z at MB8 had p = 0.052.

Counting the frequencies the high-pass filter removes as lost degrees of freedom (16, against 420 residual ones at MB1 and 1728 at MB4 and MB8) changes little (p = 0.14 and 0.015). The fit of single voxels is sensitive to rounding (see `remlfit`)."""
e(72,'0.44, 1.04 and 1.25 percent','0.44, 1.04 and 1.25 percent')
e(72,'54% and 65% in left M1','54% and 65% in left M1'); e(72,'(40% and 92% of the NAcc','(40% and 84% of the NAcc')
C[77].source="""**Result: reproduced.** Multi-band factor lowers per-run d (t = -3.58, p = 0.0008) and NAcc TSNR (t = -9.63, p < 0.0001), and TSNR predicts d (t = 4.75, p < 0.0001); the paper has -3.25, -7.48 and 4.25. All three hold with and without detrending, with either reading of O4, O5, O7 and O9, with the scan order as listed, and under all five alignment seeds. They need the d of the authors' table (O2 a). With d from trial averages (O2 b) multi-band factor does not significantly lower d (p = 0.12), and TSNR just misses as its predictor (p = 0.052), so the fall in d comes largely from noise within runs."""
C[80].source="""**Result: reproduced.** With TSNR in the model, the effect of multi-band factor on d falls from t = -3.58 (p = 0.0008) to t = 0.11 (p = 0.91). It is not significant under any reading, variant or alignment seed shown. With d from trial averages (O2 b) there is no significant total effect to diminish (p = 0.12)."""
C[84].source="""**Result: partially reproduced.** The average causal mediation effect is -0.075 (95% interval -0.140 to -0.013) with p = 0.017, within the tolerance around the paper's -0.046 (p = 0.017), and the direct effect is absent (p = 0.91). The share of the total effect, 104.7%, is above its limit of 97.4% (paper 88.54%). A share above 100% means that the remaining direct effect has the opposite sign; here it is close to zero.

- Readings: with the d of the authors' table (O2 a) and order as a number (O4 a), all 8 combinations of O5, O8 and O9 give partially reproduced at each of the five alignment seeds. So do the 8 with order as a category. O4 is settled by the authors' table, where only a number gives the printed t values.
- Seeds: p is 0.011 to 0.017 over five simulation seeds and 0.016 to 0.019 over the alignment seeds.
- Assumption: the calibration volumes are left out of TSNR (O7 a). With them included (O7 b) the effect is -0.038 and not significant (p = 0.12), which would be not reproduced.
- With d from trial averages (O2 b) none of 80 combinations is significant (p = 0.27 on the first readings). The authors' table follows O2 a.
- Filter: with the filter used before round 3 the effect is -0.059 with p = 0.057, not reproduced. With a plain filter with a cutoff of 0.01 Hz it is -0.064 with p = 0.036, partially reproduced.
- Alignment: with each run's own affine, a variant, both values are within tolerance (-0.063, p = 0.043, share 88.7%), which would be reproduced.

Mediation on 36 values does not show cause, as TSNR was not manipulated apart from the protocol."""
C[87].source="""**Result: partially reproduced, as the effect is larger than the printed interval, and resting on an assumption that the printed values speak against.** With detrended TSNR of 2 s averages the mediation effect is -0.089 (p < 0.001), outside the paper's interval of -0.08 to -0.001, and the direct effect is not significant (p = 0.58). This is a miss on size, not a weaker mediation. The criterion gives "partially" when only the significance of the effect holds; here the direct effect is absent as well, and this is still the nearest branch.

- Alignment seeds: on the first readings all five give partially reproduced (-0.089 to -0.082). At the deciding seed all four combinations of O5 and O9 fall outside the interval, the nearest at -0.081. At seed 2 two of the four fall inside it, which would be reproduced under the claims file's rule that one combination is enough. So the outcome is marked as sensitive to the seed.
- Detrending: without it the effect is -0.053 and not significant (p = 0.055; 0.055 to 0.107 over the alignment seeds), which would be not reproduced. Yet all four values compared with Figure S5 are closer to that result: the effect (-0.04, here -0.053 without and -0.089 with detrending), the direct effect (t = -0.62, here -0.54 and 0.55), multi-band factor on TSNR (t = -8.73, here -8.97 and -9.95) and TSNR on d (t = 4.01, here 4.20 and 5.36). So the authors may not have detrended here. The claims file assumes detrending, from the code of the main mediation.
- Filter: with the filter used before round 3 the detrended effect is -0.075, inside the interval, which would be reproduced. With a plain filter with a cutoff of 0.01 Hz it is -0.084, partially reproduced."""
C[88].source="""## The choice of high-pass filter

The Methods remove "frequencies below 1 cycle / 90 s or 0.011 Hz", in AFNI, and do not name the program. The claims file lists how the filter is made among the choices that should not change an outcome (O10). It does change five. This section compares three filters:

- **3dFourier (main)**: `fourier_afni`, written after the source of AFNI's program 3dFourier. It pads the run with zeros and rounds the cutoff down to a frequency bin, so it keeps from 0.0104 Hz. It was not checked against AFNI itself, which is not installed here.
- **First filter**: `bandpass`, which keeps the Fourier bins at or above 1/90 Hz, from 0.0115 Hz. It was the main filter in verification rounds 1 and 2.
- **Plain, 0.01 Hz**: `bandpass` with the cutoff at 0.01 Hz, which keeps from 0.0103 Hz. It was added after round 3, as the verifier noted that such a filter also fits the evidence and had not been run.

The authors' published time courses show which frequencies their filter kept."""
C[92].source="""**The authors' filter kept a frequency that the first filter removes. Which program made it is not known, and three of the five changes need the filter written after 3dFourier.**

What supports the choice:

- In every protocol, in the NAcc and V1, the authors' time courses hold almost nothing at 0.0092 Hz and below, and 0.55 to 0.97 of the signal at 0.0103 Hz. The first filter removes that frequency, so it cannot be theirs. This is the main evidence, and it uses no test of a claim.
- 3dFourier and the plain filter at 0.01 Hz both keep it. The whole time courses agree better with the authors' under 3dFourier than under the first filter in 170 of 180 cases, and than under the plain filter in 156 of 180. These courses come from 36 runs and are not independent. By the mean over the five VOIs 3dFourier is better in all 36 runs. The gains are small (in the NAcc 0.796 to 0.808, 0.527 to 0.530 and 0.647 to 0.672 against the first filter), and smaller still against the plain one.

What does not count as support: the per-run contrasts also correlate better with the published ones (0.86 against 0.64 in the NAcc), but closeness to the published contrasts favours the paper's results by construction.

The filter was examined after the results were known, and this analysis began from a variant with no filter that gave another result. The third verification round reviewed it and agreed with the five changes of outcome, so 3dFourier is now the main filter for every claim on the images. That round saw the first two filters and not the plain one.

| Claim | 3dFourier (main) | First filter | Plain, 0.01 Hz |
|---|---|---|---|
| `fig3a-nacc-effect-size` | Partially, p = 0.039 | Not, p = 0.19 | Not, p = 0.072 |
| `fig3a-mpfc-effect-size` | Reproduced, d 1.34, 0.98, 1.01 | Partially, d 1.00, 0.94, 1.11 | Partially, d 0.90, 0.94, 1.15 |
| `tables2-nacc-activity` | Partially, 4 of 6 means (5 with O5 b) | Not, 3 of 6 | Not, 3 of 6 |
| `fig5-acme` | Partially, -0.075, p = 0.017 | Not, -0.059, p = 0.057 | Partially, -0.064, p = 0.036 |
| `figs5-downsampled-mediation` | Partially, -0.089 | Reproduced, -0.075 | Partially, -0.084 |

(d by hits minus misses, formula (a). All at the deciding alignment seed.) With the plain filter the NAcc and MPFC outcomes are the same under all five alignment seeds. `tables2-nacc-activity` would be partially reproduced under two of them, `fig5-acme` reproduced under one, and `figs5-downsampled-mediation` reproduced under two. So the effect of multi-band factor on the NAcc contrast, the paper's central result, holds here only with 3dFourier, and a plain filter that keeps the same frequency leaves it just short of 0.05 at every seed.

No other outcome differs between the filters at the deciding seed. With the first filter, `order-effects` would be partially reproduced under one alignment seed. The task model was not fitted with the plain filter, so its two claims are left out of that column."""
# summary
S=C[120].source
def s(a,b):
    global S
    assert S.count(a)==1,(S.count(a),a); S=S.replace(a,b)
ROWS=[("Not reproduced (proposed: partially) |\n| `fig3a-mpfc","Partially reproduced (assumption) |\n| `fig3a-mpfc"),
 ("Partially reproduced (proposed: reproduced)","Reproduced (assumption)"),
 ("Scan order affects the AIns only | Reproduced (assumption, seed sensitive)","Scan order affects the AIns only | Reproduced (assumption)"),
 ("Not reproduced (seed sensitive; proposed: partially)","Partially reproduced (assumption, seed sensitive)"),
 ("Not reproduced (assumption, seed sensitive; proposed: partially)","Partially reproduced (assumption)"),
 ("Reproduced (assumption; proposed: partially)","Partially reproduced (assumption, seed sensitive)")]
for a,b in ROWS: s(a,b)
a=S.index("20 claims are reproduced, 4 partially"); b=S.index("A failure to reproduce here may")
S=S[:a]+"""20 claims are reproduced, 7 partially, none fails, and 1 is blocked. Of these, one is a link claim of the registry, and nine, the blocked one among them, rest on published studies and not on this dataset. Five outcomes changed in the third verification round, when the high-pass filter was replaced by one written after AFNI's 3dFourier. They rest on that choice, which was made after the results were known.

"""+S[b:]
a=S.index("The paper's account of noise holds"); b=S.index("Differences from the paper's method:")
S=S[:a]+"""The paper's account of noise holds on these data, and its account of the signal in part. Multi-band acquisition lowers TSNR in the nucleus accumbens far more than in visual or motor cortex, and raises the residual noise there. The effect size within a run falls with multi-band factor, and with TSNR in the model no direct effect of multi-band factor is left. The effect mediated by TSNR is significant (p = 0.017) and accounts for the whole fall, more than the 88.54% the paper gives. These parts do not match, or hold only under conditions:

- The NAcc gain contrast itself, in percent signal change, falls significantly with multi-band factor (p = 0.039), but this depends on the filter. With the first filter p is 0.19, and with a plain filter that keeps the same frequencies as the authors' time courses 0.072. The group effect size at MB8 (1.84) is above that at MB4 (1.73), where the paper has its largest loss at MB8 (1.21).
- The mediation with downsampled TSNR is larger than the paper's interval allows if that TSNR is detrended (-0.089), and not significant if it is not (p = 0.055). All four printed values compared are closer to the second.
- V1 falls with multi-band factor as well, so the loss of contrast is not special to the NAcc.
- The MPFC shows no response to gain outcomes with the contrast the Methods describe, here or in the authors' own table. The printed effect sizes come from hits against misses, and with that contrast they are matched here.
- In the task model no cluster of voxels in the NAcc is significantly lower in multi-band runs, as the paper says, but the average Z over the NAcc is at MB8 (p = 0.013).

"""+S[b:]
s("Per-run NAcc d correlates 0.84 with the authors' values, V1 0.95, and the MPFC 0.71 for anticipation and 0.87 for outcome","Per-run NAcc d correlates 0.89 with the authors' values, V1 0.98, and the MPFC 0.88 for anticipation and 0.93 for outcome")
s("Left M1 contrasts are about half the published ones","Left M1 contrasts are 50 to 61% of the published ones")
s("Two outcomes changed with it, both to not reproduced, and figs3-scan-effect-persists stayed reproduced only because its deciding reading was changed.","At that time, with the first filter, two outcomes changed with it, both to not reproduced (the NAcc effect size and the mediation), and figs3-scan-effect-persists stayed reproduced only because its deciding reading was changed. With the present filter that claim holds under both readings.")
s("- The high-pass filter keeps one Fourier bin less than the authors' time courses do. The five outcomes this changes are shown with the filter of 3dFourier.","- The Methods do not name the program of the high-pass filter. The one used is written after AFNI's 3dFourier and was not checked against AFNI. Every outcome is also shown with two other filters.")
s("With the slice times as listed, tables2-nacc-activity would be partially reproduced and no other outcome changes.","With the slice times as listed, fig3a-mpfc-effect-size would be partially reproduced and no other outcome changes.")
C[120].source=S
e(3+6,'and every criterion is applied to it.','and every criterion is applied to it.')
nbformat.write(nb,P)

P='entries/srirangarajan-2021/README.md'; S=open(P).read()
s("NAcc effect size falls with multi-band factor | Not reproduced (proposed: partially)","NAcc effect size falls with multi-band factor | Partially reproduced (assumption)")
for a,b in ROWS[1:]: s(a,b)
a=S.index('"Proposed" marks a change'); b=S.index('"Assumption" marks an outcome')
S=S[:a]+"""Five outcomes changed in the third verification round, when the high-pass filter was replaced: the NAcc
and MPFC effect sizes, Table S2 and the two mediation claims. The authors' published time courses show
that their filter kept one more frequency than the first one used here. The paper does not name the
program. The filter now used is written after AFNI's 3dFourier and fits those time courses best of three
tried. It was chosen after the results were known. With a plain filter that keeps the same frequency, the
NAcc effect size and Table S2 would not be reproduced (p = 0.072 for the NAcc) and the MPFC would be
partially reproduced. The notebook shows every outcome with all three.

"""+S[b:]
s("""Per-run NAcc d correlates 0.84 with the authors' values, V1 0.95, and the MPFC
  0.71 for anticipation and 0.87 for outcome.""","""Per-run NAcc d correlates 0.89 with the authors' values, V1 0.98, and the MPFC
  0.88 for anticipation and 0.93 for outcome.""")
a=S.index("Two outcomes changed with it, both to not reproduced"); b=S.index("- Scan order comes from the authors' table")
S=S[:a]+"""With the filter of that time
  two outcomes changed with it, both to not reproduced, and the multi-band effect with filtering stayed
  reproduced only because its deciding reading was changed after the first had failed. With the present
  filter that claim holds under both readings.
"""+S[b:]
s("with the slice times as listed, the Table S2 claim would be partially reproduced.","with the slice times as listed, the MPFC effect size would be partially reproduced.")
open(P,'w').write(S)
E
cp entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb $TMPDIR/nb.bak
python $TMPDIR/text.py && git diff entries/srirangarajan-2021/README.md; sed -n 50,75p entries/srirangarajan-2021/README.md; grep -n "—\|rather\|roposed" -r entries/srirangarajan-2021/*.{ipynb,py,md,yaml}
```

```
Exit code 1
diff --git a/entries/srirangarajan-2021/README.md b/entries/srirangarajan-2021/README.md
index 72720959..572a4dc5 100644
--- a/entries/srirangarajan-2021/README.md
+++ b/entries/srirangarajan-2021/README.md
@@ -18,12 +18,12 @@ are tested on its printed Table 2.
 | Effect size against publication date, sample size and flip angle | Reproduced |
 | Band is the only significant term of the ANCOVA | Reproduced |
 | Effect size against multi-band factor in nine studies | Reproduced |
-| NAcc effect size falls with multi-band factor | Not reproduced (proposed: partially) |
-| MPFC outcome effect size does not depend on multi-band factor | Partially reproduced (proposed: reproduced) |
+| NAcc effect size falls with multi-band factor | Partially reproduced (assumption) |
+| MPFC outcome effect size does not depend on multi-band factor | Reproduced (assumption) |
 | AIns, V1 and left M1 effect sizes exceed 1.5 and do not depend on multi-band factor | Partially reproduced |
-| Scan order affects the AIns only | Reproduced (assumption, seed sensitive) |
+| Scan order affects the AIns only | Reproduced (assumption) |
 | At MB1, all five VOIs respond more to large gain | Reproduced (assumption) |
-| Mean NAcc activity by condition (Table S2) | Not reproduced (seed sensitive; proposed: partially) |
+| Mean NAcc activity by condition (Table S2) | Partially reproduced (assumption, seed sensitive) |
 | Peak between 0.7 and 1 Hz in the multi-band NAcc spectrum | Partially reproduced (assumption) |
[... 81 more lines not kept]
```

**Agent**

README and notebook text are in. Fixing two small imprecisions I found on re-check, then updating the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import nbformat,yaml
P='entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'
nb=nbformat.read(P,4)
for c in nb.cells: c.source=c.source.replace("50 to 61%","50 to 60%")
a="(in the NAcc 0.796 to 0.808, 0.527 to 0.530 and 0.647 to 0.672 against the first filter), and smaller still against the plain one."
assert a in nb.cells[92].source
nb.cells[92].source=nb.cells[92].source.replace(a,"(in the NAcc at MB1, MB4 and MB8 0.808, 0.530 and 0.672, against 0.796, 0.527 and 0.647 with the first filter and 0.802, 0.531 and 0.659 with the plain one).").replace("With the first filter, `order-effects` would be partially reproduced under one alignment seed.","With the first filter, `order-effects` and `tables2-nacc-activity` would each be partially reproduced under one alignment seed.")
nbformat.write(nb,P)
P='entries/srirangarajan-2021/README.md'; S=open(P).read()
a="""With the filter of that time
  two outcomes changed with it, both to not reproduced, and the multi-band effect with filtering stayed
  reproduced only because its deciding reading was changed after the first had failed. With the present
  filter that claim holds under both readings.
"""
assert a in S
S=S.replace(a,"""With the filter of that
  time two outcomes changed with it, both to not reproduced, and the multi-band effect with filtering
  stayed reproduced only because its deciding reading was changed after the first had failed. With the
  present filter that claim holds under both readings.
"""); open(P,'w').write(S)

F='attempts/srirangarajan-2021-01.yaml'
d=yaml.safe_load(open(F)); O={o['claim']:o for o in d['outcomes']}
OLD=next(x for x in O['fig3a-nacc-effect-size']['deviations'] if x.startswith('The Methods give the cutoff'))
BASE=("The Methods give the cutoff of the high-pass filter (1/90 Hz) and AFNI, not the program. The filter here is written after AFNI's 3dFourier "
 "and was not checked against AFNI. It keeps the frequency 0.0103 Hz, as the authors' published time courses do. The program they used is not identified, "
 "and a plain filter with a cutoff of 0.01 Hz keeps that frequency too, though its time courses agree less well with theirs (in 156 of 180, from 36 runs, 3dFourier is closer). "
 "The filter replaced a plain one with a cutoff of 1/90 Hz, which removes that frequency, after the results were known, and verification round 3 agreed. ")
SAME="The outcome is the same with each of the three."
spec={
 'fig3a-nacc-effect-size':"The outcome rests on this choice. With either plain filter the test fails and the claim would be not reproduced.",
 'fig3a-mpfc-effect-size':"The outcome rests on this choice. With either plain filter the claim would be partially reproduced.",
 'tables2-nacc-activity':"The outcome rests on this choice. With either plain filter three of six means are within tolerance and the claim would be not reproduced.",
 'fig5-acme':"The outcome rests on this choice. With the earlier filter the claim would be not reproduced, and with a cutoff of 0.01 Hz partially reproduced.",
 'figs5-downsampled-mediation':"The outcome rests on this choice. With the earlier filter the claim would be reproduced, and with a cutoff of 0.01 Hz partially reproduced.",
 'order-effects':SAME+" With the earlier filter one alignment seed would give partially reproduced.",
 'fig4-nacc-coefficient-not-lower':"The outcome is the same with the earlier filter. The task model was not fitted with a cutoff of 0.01 Hz.",
 'fig4-residual-sd-larger':"The outcome is the same with the earlier filter. The task model was not fitted with a cutoff of 0.01 Hz.",
}
for c,o in O.items():
    D=o.get('deviations',[])
    if OLD in D:
        if c in ('fig4-mean-and-sd-lower','fig4-tsnr-subcortical','figs4-downsampled-tsnr'): D.remove(OLD)   # made on unfiltered data
        else: D[D.index(OLD)]=BASE+spec.get(c,SAME)
def adopt(c,out,measured,notes,assumed,seed):
    o=O[c]; assert o.pop('proposed')['outcome']==out
    o['outcome']=out; o['measured']=measured; o['notes']=notes
    for k,v in (('assumed',assumed),('seed_sensitive',seed)):
        o.pop(k,None)
        if v: o[k]=True
adopt('fig3a-nacc-effect-size','partially_reproduced',[2.53,1.73,1.84],
 "Multi-band factor t = -2.06, p = 0.039 (paper -3.00, 0.004); 0.031 to 0.039 over five alignment seeds. Group d for MB1, MB4, MB8 is 2.53, 1.73, 1.84 (O1 a), only MB4 within tolerance, and 1.83, 1.35, 1.56 (O1 b). "
 "d does not fall in order, a case for which the criterion has no branch. Not reproduced needs the test to fail, so partially reproduced is the nearest. The result is fragile. With O9 b p is 0.057 and 0.051, and the largest p of any reading is 0.051 to 0.073 over the alignment seeds. "
 "With the filter of rounds 1 and 2 p = 0.195, and with a plain filter with a cutoff of 0.01 Hz 0.072 (0.059 to 0.072 over the alignment seeds); this last was run after round 3, so the verifier has not seen it. "
 "Listed scan order 0.048, slice times as listed 0.027, an affine per run 0.040, VOI on the run's own voxels 0.052. O4 and O6 make no difference. Pairwise, MB1 with MB4 has p = 0.072 and MB1 with MB8 p = 0.0035. "
 "Run on the authors' own published table, the same code gives their t = -3.00, p = 0.004 and their d values, so the difference lies in the preprocessing or the VOI. Partially reproduced in round 1 (on images misaligned to the template), not reproduced in round 2, changed after round 3.",True,False)
adopt('fig3a-mpfc-effect-size','reproduced',[1.34,0.98,1.01],
 "Contrast of the Methods (+$5 minus +$0, all trials), which decides the absence, has multi-band factor t = -0.48, p = 0.62 (0.59 to 0.90 over five alignment seeds). The d values are those of hits minus misses (O3 c, O1 a, O5 a), 1.34, 0.98, 1.01, all within tolerance; the criterion allows the contrasts of O3 as readings for d. "
 "Multi-band factor has no effect on that contrast either (p = 0.98). Only this one of 12 combinations of O1, O3 and O5 is within tolerance; with O5 b MB8 is 1.15 against a limit of 1.06. "
 "+$5 minus +$0 shows no outcome response at any protocol (d 0.01, -0.69, -0.28), so the absence of a protocol effect on it says little. In the authors' own table the printed d values come from hits minus misses, and +$5 minus +$0 gives -0.06, -0.66, -0.17. "
 "A question on the criterion is asked in questions/srirangarajan-2021.yaml. With the filter of rounds 1 and 2 d by hits minus misses is 1.00, 0.94, 1.11, and with a cutoff of 0.01 Hz 0.90, 0.94, 1.15, which would be partially reproduced. So would the slice times as listed and the VOI on the run's own voxels.",True,False)
adopt('tables2-nacc-activity','partially_reproduced',[0.208,0.176,0.174,-0.021,0.028,0.032],
 "+$5 0.208, 0.176, 0.174; +$0 -0.021, 0.028, 0.032 at MB1, MB4, MB8. Four of six are within tolerance on the first readings, the number needed, and five with O5 b. The fourth passes by 0.0004 (+$5 at MB4 is 0.1756, limit 0.176). "
 "Alignment seed 1, 3, 4 and 5 give four or five, seed 4 only on a reading other than the first, and seed 2 gives three, which would be not reproduced. +$5 at MB8 (paper 0.12) is outside at every seed, so the paper's largest loss is not matched. "
 "With the filter of rounds 1 and 2, and with a cutoff of 0.01 Hz, three are within tolerance. Over the 36 runs, +$5 means correlate 0.83 and +$0 means 0.86 with the authors' table, and the group time courses of the NAcc 0.79 to 0.98.",True,True)
adopt('fig5-acme','partially_reproduced',[-0.0748,104.7],
 "ACME -0.0748 [-0.1400, -0.0133], p = 0.017, within tolerance; direct effect p = 0.91. The share, 104.7%, is above its limit of 97.394%. Five simulation seeds give p = 0.011 to 0.017 and five alignment seeds 0.016 to 0.019. "
 "With O2 a and O4 a all 8 combinations of O5, O8 and O9 give partially reproduced at every alignment seed, and so do the 8 with O4 b (at the first reading p = 0.006, share 124%). O2 b gives p = 0.27 and O7 b p = 0.12, both not reproduced. "
 "With each run's own affine, a variant, it would be reproduced (-0.063, p = 0.043, share 88.7%). With the filter of rounds 1 and 2 the effect is -0.059, p = 0.057, and with a cutoff of 0.01 Hz -0.064, p = 0.036. On the authors' table the same code gives -0.046 and 89 to 91%. "
 "Reproduced in round 1, not reproduced in round 2, changed after round 3. Mediation on 36 values does not show cause, as TSNR was not manipulated apart from the protocol.",True,False)
adopt('figs5-downsampled-mediation','partially_reproduced',None,
 "Detrended, ACME -0.0891 [-0.1475, -0.0341], p < 0.001, share 123%, outside the printed interval (-0.08 to -0.001); direct effect p = 0.58. This is a miss on size, not a weaker mediation. Over five alignment seeds -0.0891 to -0.0824 on the first readings. "
 "All four combinations of O5 and O9 at the deciding seed are outside the interval, the nearest at -0.0814. At seed 2 two of the four are inside, which would be reproduced, as one combination is enough. "
 "Without detrending ACME -0.053, p = 0.055 (0.055 to 0.107 over the alignment seeds), which would be not reproduced. All four values compared with Figure S5 are closer to that result. Mediated effect -0.04 (here -0.053 without and -0.089 with detrending), direct effect t = -0.62 (-0.54 and 0.55), multi-band on TSNR t = -8.73 (-8.97 and -9.95), TSNR on d 4.01 (4.20 and 5.36). "
 "With the filter of rounds 1 and 2 the detrended effect is -0.075, inside the interval, and with a cutoff of 0.01 Hz -0.084.",True,True)
O['figs5-downsampled-mediation'].pop('measured')
def dev(c,start,new):
    D=O[c]['deviations']; i=[k for k,x in enumerate(D) if x.startswith(start)]; assert len(i)==1; D[i[0]]=new
dev('fig5-acme','O4 is read as (a)',"O4 is read as (a), order as a number. On the authors' published table this gives the three printed t values (-3.25, -7.48, 4.25) and order as a category does not (-3.32, -7.30, 4.55). Both give partially reproduced.")
dev('figs5-downsampled-mediation','Whether the downsampled',"Whether the downsampled TSNR was detrended is not stated. It is assumed, as the criterion does and as the code does for the main mediator (column mean/sd_detrend), and the outcome depends on it. All four values compared with Figure S5 speak against it (see the notes).")
dev('order-effects','The paper does not say over what',"The paper does not say over what the three standard deviations are taken. Both readings give the effect. It stays marked as assumed, as with the filter of rounds 1 and 2 only reading (b) did.")
dev('figs3-scan-effect-persists','The outcome of the model',"The outcome of the model in Figure S3B is open. Both readings, the contrast and per-run d, give the claim. After round 1 the deciding reading was changed to per-run d, which the legend of Figure S3 supports (main effects on effect size in NAcc and V1 VOIs), once the contrast had failed (p = 0.151, with the filter of that time). It stays marked as assumed, as with either plain filter the claim rests on that reading.")
def note(c,t): O[c]['notes']=t
note('fig3a-control-vois',"AIns t = -1.16, p = 0.231; left M1 t = -1.50, p = 0.126; V1 t = -2.91, p = 0.005. Group d (O1 a) AIns 2.40, 2.24, 2.59; V1 1.97, 1.82, 1.56; M1 1.96, 2.30, 1.52, all nine above 1.5. The test holds in two of three VOIs, under all five alignment seeds. The paper's supplement also finds a V1 effect in its model with filters. On the authors' table the same code gives V1 p = 0.067.")
note('order-effects',"AIns O5 a t = 2.51, p = 0.014; O5 b t = 2.69, p = 0.009. The other VOIs have p of 0.106 or more. Over five alignment seeds the AIns has p = 0.008 to 0.038 and every seed gives the outcome. With the scan order as listed p is 0.010 (O5 a) and 0.006 (O5 b), so the outcome does not depend on the corrected order. With the filter of rounds 1 and 2 the effect was borderline (O5 a p = 0.053, and one seed gave partially reproduced), and the claim was then marked seed sensitive. On the authors' table the same code gives their AIns t = 2.44, p = 0.016, but NAcc t = 1.59, p = 0.107 and V1 t = 1.30, p = 0.18, where the text says below 1.26 and p > 0.20.")
O['order-effects'].pop('seed_sensitive')
note('fig3b-single-band-responses',"MB1, condition t: NAcc 6.33, AIns 5.76, V1 4.72, left M1 4.72. MPFC by O3 a p = 0.99; b p = 0.10; c t = 3.89, p = 0.001. Reading (c) compares hits with misses within +$5 trials, which is not gain against nongain as the statement words it; on that contrast the MPFC shows nothing. Under a or b four of five VOIs hold, which would be partially reproduced. The five alignment seeds agree.")
note('figs3-filtering-no-effect',"144 observations per VOI. Filter in Hz on the contrast, NAcc p = 0.826, MPFC 0.882, AIns 0.979, V1 0.911, M1 0.975. Without the product term, per-run d changes with the filter in the NAcc (p = 0.048 in Hz, 0.0036 as levels) and the AIns (p = 0.009 as levels); the paper's table has the product term, and its filter coefficient is the effect at a multi-band factor of 0. At the mean multi-band factor the contrast shows no effect either. The five alignment seeds agree.")
note('figs3-scan-effect-persists',"On per-run d, NAcc t = -3.29, p = 0.001 and V1 t = -2.69, p = 0.007 (paper -3.07, 0.002 and -2.66, 0.008). On the contrast, NAcc t = -2.24, p = 0.025 and V1 t = -3.23, p = 0.001. The five alignment seeds agree. On the contrast the NAcc effect is fragile, with p = 0.051 for the VOI on the run's own voxels, 0.151 with the filter of rounds 1 and 2 and 0.067 with a cutoff of 0.01 Hz; per-run d gives the claim in each. The model treats the four filter settings of a run as separate observations, as the paper's does, so its p values are too small; without filters the NAcc contrast gives p = 0.039.")
note('fig4-nacc-coefficient-not-lower',"No NAcc voxel in a surviving cluster, which decides the criterion; lowest voxel Z -2.43 (MB4) and -2.55 (MB8) against a threshold of -2.58. VOI average Z 1.034, 0.632, 0.502 (p = 0.13, 0.013), so the average over the NAcc is significantly lower at MB8; average coefficient 0.095, 0.070, 0.068 (p = 0.42, 0.25). This is weak evidence for the claim. With the filter of rounds 1 and 2 the average Z at MB8 had p = 0.052. With degrees of freedom that count the filtered frequencies p is 0.14 and 0.015. In most voxels at MB4 and MB8 the serial correlation parameter is at the limit of the default grid of 3dREMLfit, so those Z values may be too high.")
note('fig4-residual-sd-larger',"NAcc residual SD 0.440, 1.040, 1.249; share larger NAcc 100%, 100%; V1 65.8%, 73.5%; M1 54.2%, 65.1%. Standard error NAcc 0.101, 0.121, 0.152, share NAcc 40%, 84%. The criterion holds under both readings.")
note('fig5-mediation-paths',"t = -3.58, -9.63, 4.75. With trial averages in place of samples for d (O2 b) -1.53 (p = 0.12), -9.63, 1.93 (p = 0.052), so two of the three paths then fail.")
note('fig5-direct-effect',"Without TSNR t = -3.58, p = 0.0008, beta -0.0713; with TSNR t = 0.11, p = 0.91. Alignment seeds 0.88 to 0.98. The 36 values cannot exclude a small direct effect.")
# findings
f=d['findings']
def fr(i,a,b):
    assert f[i]['statement'].count(a)==1,(i,a,f[i]['statement']); f[i]['statement']=f[i]['statement'].replace(a,b)
fr(0,"the AIns effect of order has p = 0.027 with the corrected and 0.033 with the listed order","the AIns effect of order has p = 0.014 with the corrected and 0.010 with the listed order")
fr(1,"one outcome changes (the NAcc means of Table S2, from not to partially reproduced)","one outcome changes (the MPFC outcome effect size, from reproduced to partially reproduced)")
def last(s):
    i=[k for k,x in enumerate(f) if x['statement'].startswith(s)]; assert len(i)==1; return i[0]
i=last("Was the downsampled TSNR"); a=f[i]['statement'].index("With downsampled TSNR the mediation")
f[i]['statement']=f[i]['statement'][:a]+"With downsampled TSNR the mediation is significant here only after detrending (p < 0.001, without it 0.055), while the values printed in Figure S5 are closer to the result without. For the main mediator it is significant without the calibration volumes (p = 0.017) and not with them (p = 0.12)."
i=last("Which outcome does the model"); a=f[i]['statement'].index("Here the multi-band effect")
f[i]['statement']=f[i]['statement'][:a]+"Here the multi-band effect in the NAcc has p = 0.001 for d and 0.025 for the contrast. With other high-pass filters only d gives it (0.15 and 0.067 for the contrast)."
i=last("Which AFNI program made"); a=f[i]['statement'].index("Five outcomes here")
f[i]['statement']=f[i]['statement'][:a]+"A plain filter with a cutoff of 0.01 Hz would keep the same frequency. Five outcomes here depend on the filter, among them the effect of multi-band factor on the NAcc contrast (p = 0.039 with 3dFourier, 0.072 with a plain filter at 0.01 Hz, 0.195 with one at 1/90 Hz)."
# round 3
R=[
('fig3a-nacc-effect-size','partially_reproduced',"Yes, as a stated departure. The test holds: t = -2.06, p = 0.039, and p = 0.031 to 0.039 over alignment seeds (cells 90, 91). Group d is 2.53, 1.73, 1.84, so only MB4 is within tolerance. The criterion gives \"partially\" only when d falls in order, and \"not reproduced\" only when the test fails. Neither applies, as MB8 (1.84) is above MB4 (1.73). I judged the same case \"partially\" in round 1. Both multi-band values are below MB1, and the test holds. The result is fragile. With O9 b, p is 0.057 and 0.051 at the first seed. At every other seed at least one reading also exceeds 0.05 (largest p 0.051 to 0.073, cell 90).",
 "Changed to partially reproduced, and marked as resting on an assumption, the filter. The departure from the criterion, the O9 b results and the pairwise tests are stated in the notes and the conclusion. O6 b is now run with this filter and makes no difference. The plain filter at 0.01 Hz was run too. With it the test fails at every alignment seed (p = 0.059 to 0.072), so the outcome needs the filter written after 3dFourier. The verifier has not seen that result."),
('fig3a-mpfc-effect-size','reproduced',"The deciding test shows no effect (p = 0.62, cell 91). With O3 c, O1 a and O5 a, d is 1.341, 0.976, 1.013, all within tolerance. All five seeds agree (cell 90). The criterion explicitly allows the O3 contrasts as readings for d, so this follows it as written. O3 c is not picked to fit: it is the contrast that gives the paper's printed values on the authors' table (cell 20). Only 1 of the 12 combinations shown is within tolerance. The conclusion must keep the statement that +$5 minus +$0 shows no outcome response (d = 0.01, -0.69, -0.28).",
 "Changed to reproduced, and marked as resting on an assumption, the filter. The conclusion and the notes keep the statement on +$5 minus +$0 and say that one of 12 combinations is within tolerance. With the plain filter at 0.01 Hz, run after this round, none is, and the claim would be partially reproduced."),
('tables2-nacc-activity','partially_reproduced',"Yes, seed sensitive. Four of six means are within tolerance on the first readings and five with O5 b (cell 91). Four are needed. On the first readings the fourth value passes by 0.0004 (+$5 at MB4 is 0.1756, limit 0.176). Seed 2 gives three. Seed 4 reaches four only on a reading other than the first, which the record should say. +$5 at MB8 (0.174, paper 0.12) fails at every seed, so the paper's largest loss is not matched.",
 "Changed to partially reproduced, still marked seed sensitive, and marked as resting on an assumption, the filter. The notes and the conclusion give the margin, seeds 2 and 4, and the miss at MB8. With the plain filter at 0.01 Hz, run after this round, three are within tolerance at the deciding seed."),
('fig5-acme','partially_reproduced',"The effect is -0.075 with p = 0.017, within tolerance, and the direct effect has p = 0.91. The share, 104.7%, is above the 97.394% limit (cells 90, 91). With O2 a and O4 a, all 8 combinations give \"partially\" at each of the five alignment seeds. All five simulation seeds have p of 0.011 to 0.017. `seed_sensitive` should therefore be removed. `assumed` should stay, because of O7 a. O2 b, O4 b and O7 b were not run with this filter. O2 b and O7 b failed with the first filter (p = 0.54 and 0.12), and the record should say they were not repeated.",
 "Changed to partially reproduced. seed_sensitive is removed and assumed stays. O2 b, O4 b and O7 b are now run with this filter, as it is the main one. O4 b gives partially reproduced, and O2 b (p = 0.27) and O7 b (p = 0.12) still fail. With the plain filter at 0.01 Hz the outcome is the same (p = 0.036)."),
('figs5-downsampled-mediation','partially_reproduced',"Yes, but mark it seed sensitive. Detrended, the effect is -0.089 with p < 0.001, outside the interval of -0.08 to -0.001 (cell 91). All four detrended combinations at the deciding seed fall outside the interval, the nearest at -0.0814. At seed 2, two of four are inside. Under the claims file's rule that one combination is enough, seed 2 gives reproduced. Without detrending the claim fails at every seed (p = 0.055 at the first). That effect, -0.053, is again closer to the printed -0.04, so the caveat from round 2 stands. The change is a miss on size, not a weaker mediation. The conclusion should say so.",
 "Changed to partially reproduced and marked seed sensitive. The conclusion says that it is a miss on size and keeps the caveat on detrending. With the present filter all four values compared with Figure S5 are closer to the result without detrending."),
]
d['verifications'].append({'date':'2027-01-01','kind':'agent','by':d['verifications'][1]['by'],
 'reviewed':"Round 3. The five proposed changes of outcome and the analysis behind them, the comparison of high-pass filters (cells 88 to 92 of the notebook it received). Its report is transcripts/srirangarajan-2021/verifier-3-report.md. It agreed with all five. It accepted the filter because the authors' time courses keep the frequency 0.0103 Hz, and said that the program is not identified, that a plain filter with a cutoff of 0.01 Hz was not run, that the 180 time courses come from 36 runs, that closeness to the published contrasts is no support, and that it could not check fourier_afni against AFNI's source. In reply the changes were applied, and the filter written after 3dFourier became the main one for every claim on the images, as it advised, so the numbers of the other imaging claims changed and no other outcome did. order-effects is no longer marked seed sensitive. The plain filter at 0.01 Hz was added after the round and has not been verified. With it fig3a-nacc-effect-size and tables2-nacc-activity would be not reproduced and fig3a-mpfc-effect-size partially reproduced. The average Z over the NAcc at MB8 is now significantly lower (fig4-nacc-coefficient-not-lower), which the notes state. The points on the claims file are asked as questions.",
 'results':[{'claim':c,'agrees':True,'outcome':o,'reason':r,'response':a} for c,o,r,a in R]})
open(F,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=110))

# questions
F='questions/srirangarajan-2021.yaml'; S=open(F).read()
def q(a,b):
    global S
    assert S.count(a)==1,(S.count(a),a); S=S.replace(a,b)
q("after verifier rounds 1 and 2","after verifier rounds 1 to 3")
q("(p of 0.86 and 0.87 in the NAcc)","(p of 0.83 and 0.94 in the NAcc)")
q("d in the NAcc (p = 0.034).","d in the NAcc (p = 0.048).")
i=S.index("  why: In this attempt multi-band factor lowers d in the NAcc (p = 0.003)")
S=S[:i]+"""  why: In this attempt both readings give the effect in the NAcc with the high-pass filter now used (p = 0.001 for d, 0.025
    for the contrast). With two other filters only d does (0.15 and 0.067 for the contrast), and the order of the readings
    would then decide between reproduced and not reproduced if only the first is to count.
- claim: fig3a-nacc-effect-size
  asked: 2027-01-01
  question: The criterion has no branch for a test that holds while d does not fall in order from MB1 to MB4 to MB8. Partially
    reproduced asks for that order, and not reproduced asks for the test to fail. Which outcome should such a case get?
  passage: Results, Direct comparison of original data, paragraph 2, "significantly reduced effect sizes for multi-band scans
    (single-band, d = 1.98, SEM =0.11; MB4, d = 1.77, SEM =0.08; MB8, d = 1.21, SEM =0.05".
  why: The case occurs here (t = -2.06, p = 0.039; d 2.53, 1.73, 1.84). It was recorded as partially reproduced, the nearest
    branch, and the verifier agreed.
- claim: fig3a-nacc-effect-size
  asked: 2027-01-01
  question: O10 lists the filter implementation among the standard choices that should not change an outcome. Should the
    high-pass filter be an open reading of its own, and which readings does the paper allow?
  passage: Methods, Data preprocessing, which removes "frequencies below 1 cycle / 90 s or 0.011 Hz" in AFNI and names no program.
  why: Five outcomes of this attempt depend on it (fig3a-nacc-effect-size, fig3a-mpfc-effect-size, tables2-nacc-activity,
    fig5-acme and figs5-downsampled-mediation). The NAcc test has p = 0.039 with a filter written after 3dFourier, 0.072 with a
    plain filter with a cutoff of 0.01 Hz and 0.195 with one at 1/90 Hz.
- claim: figs5-downsampled-mediation
  asked: 2027-01-01
  question: The criterion gives partially reproduced when only the first of its three conditions holds (a significant negative
    effect). Which outcome applies when the direct effect is absent as well and only the interval is missed?
  passage: Supplement, Figure S5, which prints an average causal mediation effect of -0.04 with a 95% interval from -0.08 to
    -0.001 and a direct effect of -0.62.
  why: The case occurs here (effect -0.089, p < 0.001, direct effect p = 0.58). It was recorded as partially reproduced, the
    nearest branch, and the verifier agreed.
"""
open(F,'w').write(S); yaml.safe_load(S)
E
tail -5 questions/srirangarajan-2021.yaml; cp attempts/srirangarajan-2021-01.yaml $TMPDIR/rec.bak; cp questions/srirangarajan-2021.yaml $TMPDIR/q.bak
python $TMPDIR/rec.py && python tools/entry.py check entries/srirangarajan-2021; grep -n "—\|[Rr]ather" attempts/srirangarajan-2021-01.yaml questions/srirangarajan-2021.yaml entries/srirangarajan-2021/*.*
python - <<'E'
import yaml,os,collections
a=yaml.safe_load(open(os.environ['TMPDIR']+'/rec.bak')); b=yaml.safe_load(open('attempts/srirangarajan-2021-01.yaml'))
print(collections.Counter(o['outcome'] for o in b['outcomes']))
for x,y in zip(a['outcomes'],b['outcomes']):
    ch=[k for k in set(x)|set(y) if x.get(k)!=y.get(k)]
    if ch: print(x['claim'],x['outcome'],'->',y['outcome'],sorted(ch),y.get('assumed'),y.get('seed_sensitive'))
E
grep -rn "remove\|frequencies below" paper/* 2>/dev/null | grep -i "0.011\|90 s" | head -3 | cut -c1-400; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The questions file was already invalid YAML before this run: a quoted `single-band: d` on line 12. I'm fixing that, and also restoring the paper's exact punctuation in my own quote.

**Agent calls Bash**

```bash
git show HEAD:questions/srirangarajan-2021.yaml | python -c "import sys,yaml
try: yaml.safe_load(sys.stdin); print('ok')
except Exception as e: print('HEAD invalid:',str(e)[-120:])"
python - <<'E'
import yaml
F='questions/srirangarajan-2021.yaml'; S=open(F).read()
def q(a,b):
    global S
    assert S.count(a)==1,(S.count(a),a); S=S.replace(a,b)
q('  passage: Results, Direct comparison of original data, paragraph 2, "single-band: d = 1.44','  passage: >-\n    Results, Direct comparison of original data, paragraph 2, "single-band: d = 1.44')
q('''  passage: Results, Direct comparison of original data, paragraph 2, "significantly reduced effect sizes for multi-band scans
    (single-band, d = 1.98, SEM =0.11; MB4, d = 1.77, SEM =0.08; MB8, d = 1.21, SEM =0.05".''','''  passage: >-
    Results, Direct comparison of original data, paragraph 2, "significantly reduced effect sizes for multi-band scans
    (single-band: d = 1.98, SEM =0.11; MB4: d = 1.77, SEM =0.08; MB8: d = 1.21, SEM =0.05".''')
d=yaml.safe_load(S); open(F,'w').write(S); print(len(d['questions']),[q['claim'] for q in d['questions']]); print(d['questions'][0]['passage'])
F='attempts/srirangarajan-2021-01.yaml'; d=yaml.safe_load(open(F))
o=next(o for o in d['outcomes'] if o['claim']=='tables2-nacc-activity'); assert 'Alignment seed 1, 3' in o['notes']
o['notes']=o['notes'].replace('Alignment seed 1, 3','Alignment seeds 1, 3')
open(F,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=110))
E
grep -o ".\{60\}0.011 Hz.\{40\}" paper/10*.txt | head; grep -o "significantly reduced effect sizes.\{130\}" paper/10*.txt
python tools/entry.py check entries/srirangarajan-2021; grep -n "—\|[Rr]ather" attempts/srirangarajan-2021-01.yaml questions/srirangarajan-2021.yaml entries/srirangarajan-2021/*.*
grep -n "seed_sens\|first filter\|round 3" entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb | wc -l; sed -n 15,35p docs/protocol.md >/dev/null; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "max-minutes" tools/entry.py | head -4
sed -i 's/runtime_minutes: 30/runtime_minutes: 50/' entries/srirangarajan-2021/entry.yaml
sed -i 's/It takes about 30 minutes with four$/It takes 30 to 50 minutes with four/' entries/srirangarajan-2021/README.md; grep -n "30 to 50" -A1 entries/srirangarajan-2021/README.md
time python tools/entry.py all entries/srirangarajan-2021 2>&1 | tail -15; date -u
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
740:    parser.add_argument("--max-minutes", type=float, default=60,
91:- `reproduce_srirangarajan_2021.ipynb`: the analysis. It takes 30 to 50 minutes with four
92-  processes of about 2.6 GB each.
Installed kernelspec registry-srirangarajan-2021 in executed/srirangarajan-2021/.venv/share/jupyter/kernels/registry-srirangarajan-2021
0 error(s)
pass  reproduce_srirangarajan_2021.ipynb  (2833 s)

real	47m26.361s
user	169m34.413s
sys	4m15.295s
Fri Jan  1 13:08:14 UTC 2027
```

**Agent**

The clean run passed in 47 minutes. I'm comparing its outputs with the ones I wrote the text from, and checking the final state.

**Agent calls Bash**

```bash
python - <<'E' & 
import json,os,re
nb=json.load(open('executed/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'))
t=open(os.environ['TMPDIR']+'/out.txt').read()
d={int(m.group(1)):m.group(2) for m in re.finditer(r'\n##### (\d+) [^\n]*\n(.*?)(?=\n##### |\Z)',t,re.S)}
n=lambda s:[l.rstrip() for l in s.split('\n') if l.strip() and not re.match(r'\[\d+ s\]',l)]
diff=0
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    a=n(''.join(''.join(o.get('text',[])) for o in c['outputs'] if o.get('name')=='stdout')); b=n(d.get(i,''))
    x=[(p,q) for p,q in zip(a,b) if p!=q]
    if x or len(a)!=len(b): diff+=1; print(i,len(a),len(b),x[:2])
    if any(o['output_type']=='error' for o in c['outputs']): print('ERROR',i)
print('cells that differ:',diff)
E
python tools/entry.py check entries/srirangarajan-2021 &
python tools/entry.py hash entries/srirangarajan-2021 2>/dev/null | tail -1 & wait
grep hash executed/srirangarajan-2021/.clean-run.json
git status --short | grep -v "^??"; python - <<'E'
import json
nb=json.load(open('entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'))
print(any(c.get('outputs') for c in nb['cells'])); print(''.join(nb['cells'][120]['source'])[3000:7500])
E
```

```
2 1 1 [('36 runs preprocessed, and 33 once more with the slice times as listed, in 45.1 min; largest worker 2.6 GB', '36 runs preprocessed, and 33 once more with the slice times as listed, in 0.0 min; largest worker 2.6 GB')]
83 99 99 [('    1  a       not  a -0.0745 0.0153 104.3759 partially', '    1  a       not  a -0.0745 0.0153 104.3758 partially'), ('    4  b detrended  a -0.0728 0.0233 100.5220 partially', '    4  b detrended  a -0.0728 0.0233 100.5219 partially')]
91 75 75 [('     False  a  a -0.0745 0.0153 104.3759 partially', '     False  a  a -0.0745 0.0153 104.3758 partially'), ('     False  b  a -0.0536 0.0547  74.1747       not', '     False  b  a -0.0536 0.0547  74.1746       not')]
cells that differ: 3
d3a0943cd81250bc95a4bb50b163911b5286e99df69660824882bde2255aed34
0 error(s)
 "hash": "d3a0943cd81250bc95a4bb50b163911b5286e99df69660824882bde2255aed34",
 M attempts/srirangarajan-2021-01.yaml
 M entries/srirangarajan-2021/README.md
 M entries/srirangarajan-2021/entry.yaml
 M entries/srirangarajan-2021/midprep.py
 M entries/srirangarajan-2021/midstats.py
 M entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb
 M questions/srirangarajan-2021.yaml
False
ially reproduced |

20 claims are reproduced, 7 partially, none fails, and 1 is blocked. Of these, one is a link claim of the registry, and nine, the blocked one among them, rest on published studies and not on this dataset. Five outcomes changed in the third verification round, when the high-pass filter was replaced by one written after AFNI's 3dFourier. They rest on that choice, which was made after the results were known.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/^partially reproduced. The notebook shows every outcome with all three\.$/partially reproduced. The notebook shows every outcome with all three, except that the two claims on the\ntask model were not run with the plain filter./' entries/srirangarajan-2021/README.md; sed -n 44,54p entries/srirangarajan-2021/README.md
python tools/entry.py hash entries/srirangarajan-2021 | tail -1; python tools/entry.py check entries/srirangarajan-2021; rm -f $TMPDIR/runs.pkl
```

```
Five outcomes changed in the third verification round, when the high-pass filter was replaced: the NAcc
and MPFC effect sizes, Table S2 and the two mediation claims. The authors' published time courses show
that their filter kept one more frequency than the first one used here. The paper does not name the
program. The filter now used is written after AFNI's 3dFourier and fits those time courses best of three
tried. It was chosen after the results were known. With a plain filter that keeps the same frequency, the
NAcc effect size and Table S2 would not be reproduced (p = 0.072 for the NAcc) and the MPFC would be
partially reproduced. The notebook shows every outcome with all three, except that the two claims on the
task model were not run with the plain filter.

"Assumption" marks an outcome that rests on a choice the paper does not state, and "seed
sensitive" one that is not the same under all five random seeds. The reasons, and the differences
3c8feee8d71c23cf13afd19081042079eebb843863cc42dfdc9d9179390f1981
0 error(s)
```

**Agent calls Bash**

```bash
python - <<'E'
import nbformat
P='entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'; nb=nbformat.read(P,4); s=nb.cells[120].source
a="Every outcome is also shown with two other filters."; assert s.count(a)==1
nb.cells[120].source=s.replace(a,"Every outcome is also shown with two other filters, except that the two claims on the task model were run with one of them only.")
nbformat.write(nb,P)
E
python tools/entry.py all entries/srirangarajan-2021 2>&1 | tail -3; python tools/entry.py hash entries/srirangarajan-2021 | tail -1; grep '"hash"' executed/srirangarajan-2021/.clean-run.json
python - <<'E'
import json,os,re
nb=json.load(open('executed/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb'))
t=open(os.environ['TMPDIR']+'/out.txt').read()
d={int(m.group(1)):m.group(2) for m in re.finditer(r'\n##### (\d+) [^\n]*\n(.*?)(?=\n##### |\Z)',t,re.S)}
n=lambda s:[l.rstrip() for l in s.split('\n') if l.strip() and not re.match(r'\[\d+ s\]',l)]
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        a=n(''.join(''.join(o.get('text',[])) for o in c['outputs'] if o.get('name')=='stdout')); b=n(d.get(i,''))
        if a!=b: print('differs',i,sum(p!=q for p,q in zip(a,b)),len(a)-len(b))
E
git status --short | grep -v "^??"; date -u
```

```
Installed kernelspec registry-srirangarajan-2021 in executed/srirangarajan-2021/.venv/share/jupyter/kernels/registry-srirangarajan-2021
0 error(s)
pass  reproduce_srirangarajan_2021.ipynb  (2846 s)
f89d26e443eb9ee6b99112257170e0801aaa90a47098330d7eb8c0d54c17b68e
 "hash": "f89d26e443eb9ee6b99112257170e0801aaa90a47098330d7eb8c0d54c17b68e",
differs 2 1 0
differs 83 3 0
differs 91 1 0
 M attempts/srirangarajan-2021-01.yaml
 M entries/srirangarajan-2021/README.md
 M entries/srirangarajan-2021/entry.yaml
 M entries/srirangarajan-2021/midprep.py
 M entries/srirangarajan-2021/midstats.py
 M entries/srirangarajan-2021/reproduce_srirangarajan_2021.ipynb
 M questions/srirangarajan-2021.yaml
Fri Jan  1 13:56:42 UTC 2027
```

**Agent**

The verifier agreed with all five proposed changes, so I applied them all and no proposals stand. `python tools/entry.py all entries/srirangarajan-2021` passed on the final files (47 min, 0 errors). Nothing is committed.

## Outcomes that changed

| Claim | Was | Now |
|---|---|---|
| `fig3a-nacc-effect-size` | not reproduced | partially reproduced |
| `fig3a-mpfc-effect-size` | partially reproduced | reproduced |
| `tables2-nacc-activity` | not reproduced | partially reproduced |
| `fig5-acme` | not reproduced | partially reproduced |
| `figs5-downsampled-mediation` | reproduced | partially reproduced |

The record now has 20 claims reproduced, 7 partially reproduced, 0 not reproduced and 1 blocked.

## Results the verifier has not seen
- **Three of the five changes depend on the exact filter.** The verifier noted that a plain high-pass filter with a 0.01 Hz cutoff also fits its evidence and had not been run, so I ran it.
    - The NAcc test then fails at all five alignment seeds (p = 0.059 to 0.072; it is 0.039 with the filter now used).
    - At the main seed, Table S2 would be not reproduced and the MPFC claim partially reproduced.
    - The authors' time courses fit the filter now used better, but the program they used is still unknown.
- **`fig4-nacc-coefficient-not-lower` is weaker than before.** It still meets its criterion, but the average Z over the NAcc is now significantly lower at MB8 (p = 0.013).

The notebook and the record state both points.

## Other changes
- **Main filter:** as the verifier advised, the new filter is now the main one for every imaging claim. Their numbers changed, but no other outcome did.
- **Flags:** the three Figure 3A and Table S2 claims above are now marked as resting on an assumption (the filter). `figs5-downsampled-mediation` is now marked seed sensitive, and `fig5-acme` and `order-effects` no longer are.
- **Record:** round 3 is under `verifications`, with a result and response for each of the five claims. I also updated the numbers in several findings.
- **Questions:** I added three on gaps in the claims file that the verifier reported. The questions file was not valid YAML before this run, and I fixed that.
- **Runtime:** the stated runtime is now 50 minutes, to match the actual runs.

## End of run

39 turns, 150 minutes, $3.75 at API prices, result: success.
