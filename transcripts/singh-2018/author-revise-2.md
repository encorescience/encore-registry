# singh-2018 · author-revise-2 · run 53035906756

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; cat transcripts/singh-2018/verifier-2-report.md; ls -R entries/singh-2018 questions transcripts/singh-2018 paper | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Thu Dec 31 21:06:25 UTC 2026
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
## 1. Outcomes and assumptions

The claims file has 55 claims and the attempt record has 55 outcomes: 43 reproduced, 7 partially_reproduced, 5 not_reproduced and 0 blocked. They match cell 207, the Summary (cell 206) and the README table, claim by claim.

**I agree with all 55 outcomes.** For 54 of them this is the outcome I gave in round 1.

**fig4m-response-conflict-topography:** I now agree with not_reproduced.
- In round 1 I gave partially_reproduced, because my copy had more electrodes on the right.
- Cell 120 now prints five electrodes on each side, so only part 2 holds under the adopted reading.
[... 185 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae30f68f-af0f-4874-a92b-fb0f735b46f7/tool-results/b5k7o40ad.txt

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
sed -n 40,330p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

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
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,600p docs/protocol.md
```

**Agent calls Bash**

```bash
sed -n 600,819p docs/protocol.md
```

```
passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

  A `critical` rating is a public statement about someone's data, so the
  verifier reviews each one in round 2. The revision records what it said
  under that round's `findings`: the finding's number in the record (from 1),
  `agrees`, the `severity` the verifier would give where it differs, and its
  `reason`. Where the verifier did not agree, the revision changes the rating
  to the verifier's, or keeps it and says why under `response`. Findings keep
  their order from then on, and a new one goes at the end. The site presents
  a critical finding as one only when a verifier agreed.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
[... 200 more lines not kept]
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
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/singh-2018/entry.yaml entries/singh-2018/README.md; ls questions | grep singh; ls -la transcripts/singh-2018; ls; find . -name '*singh*' -not -path './.git/*'; wc entries/singh-2018/*; git log --oneline | head
```

```
schema_version: 1
name: singh-2018
type: reproduction
title: Mid-frontal theta during cognitive control in Parkinson's disease (Singh et al. 2018)
description: Tests the findings of Singh, Richardson, Narayanan and Cavanagh (2018) on OpenNeuro
  ds003509, which holds the EEG of 28 patients with Parkinson's disease, ON and OFF medication, and 28
  controls in a Simon conflict task. It covers reaction times and errors, theta power and
  event-related potentials after cues, around responses, on errors and after errors, the effect of
  medication, correlations with disease duration, and the classification of patients. Resting EEG and
  demographics of the same people come from ds003490.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_singh_2018.ipynb
  title: Reproducing Singh et al. (2018) from OpenNeuro ds003509
  runtime_minutes: 40
- path: variant_script_epochs.ipynb
  title: Singh et al. (2018), cleaning with the script's wider set of epochs
  runtime_minutes: 30
helpers:
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/singh-2018-01.yaml; ls -la executed/singh-2018 executed/singh-2018/handover 2>/dev/null; sed -n 1,420p attempts/singh-2018-01.yaml | cut -c1-900
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae30f68f-af0f-4874-a92b-fb0f735b46f7/tool-results/bzdr59ajs.txt

Preview (first 2KB):
  1735  18935 121127 attempts/singh-2018-01.yaml
executed/singh-2018:
total 1672
drwxr-xr-x 3 runner runner    4096 Dec 31 20:28 .
drwxr-xr-x 3 runner runner    4096 Dec 31 21:06 ..
-rw-r--r-- 1 runner runner     484 Dec 31 20:28 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 19:56 .venv
-rw-r--r-- 1 runner runner 1656752 Dec 31 20:13 reproduce_singh_2018.ipynb
-rw-r--r-- 1 runner runner     275 Dec 31 20:28 result.json
-rw-r--r-- 1 runner runner   32259 Dec 31 20:28 variant_script_epochs.ipynb
schema_version: 3
id: singh-2018-01
datasets:
- archive: openneuro
  id: ds003509
  version: 1.1.0
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; echo $TMPDIR; python3 - <<'E'
import json,os
T=os.environ['TMPDIR']+'/w/'
for n in ['reproduce_singh_2018','variant_script_epochs']:
    p=f'executed/singh-2018/{n}.ipynb'
    if not os.path.exists(p): print('missing',p); continue
    nb=json.load(open(p)); out=open(T+n+'.txt','w')
    for i,c in enumerate(nb['cells']):
        out.write(f"\n##### CELL {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}\n"+''.join(c['source'])+'\n')
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            out.write('--- OUT\n'+''.join(t)+'\n')
E
wc $TMPDIR/w/*; sed -n 1,420p $TMPDIR/w/reproduce_singh_2018.txt | head -c 45000
```

```
/tmp/claude-1001
  4454  47319 407094 /tmp/claude-1001/w/reproduce_singh_2018.txt
   294   3359  25939 /tmp/claude-1001/w/variant_script_epochs.txt
  4748  50678 433033 total

##### CELL 0 markdown  id=c000
# Reproducing Singh et al. (2018) from OpenNeuro ds003509

**Paper.** Singh A, Richardson SP, Narayanan N, Cavanagh JF (2018). Mid-frontal theta activity is diminished during
cognitive control in Parkinson's disease. *Neuropsychologia*.
[doi:10.1016/j.neuropsychologia.2018.05.020](https://doi.org/10.1016/j.neuropsychologia.2018.05.020). The claims file was
written from the full text in PubMed Central (PMC6524769) and the authors' scripts; the supplement was not available.

**Dataset.** [ds003509](https://openneuro.org/datasets/ds003509/versions/1.1.0), version 1.1.0
(10.18112/openneuro.ds003509.v1.1.0): EEG of 28 patients with Parkinson's disease (PD), each with one session ON and one
OFF medication, and 28 controls, during a Simon conflict task. The paper cites no OpenNeuro version, so the most recent
one is used. The only earlier version, 1.0.0, has the same files except `dataset_description.json` and `CHANGES`, by the
archive's checksums.

**Second dataset.** [ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), version 1.1.0
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/singh-2018/simon.py
```

```
"""Loading, cleaning and measures for the Simon conflict EEG of OPENNEURO:ds003509.

Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
doi:10.1016/j.neuropsychologia.2018.05.020. Resting EEG and demographics of the same participants are
in OPENNEURO:ds003490 (same laboratory, same original participant numbers).

Recordings are streamed at their pinned snapshot into memory and reduced to condition averages.
Nothing is written to disk.

Where the parameters come from. "Criterion" is the claims file (claims/singh-2018.yaml), chiefly
fig3j-cue-conflict-theta, which cites the paper's Methods ("EEG Recording and Preprocessing") and the
authors' scripts. Those scripts are also in the dataset, under code/Scripts used in manuscript/.

- Channels, epochs (-2 to 2 s around training cues), CPz re-created, FASTER and pop_rejchan for bad
  channels, FASTER for bad epochs, blink components after ICA, average reference: criterion. The data
  are taken on to 5 s after the cue once cleaned, as fig4f-response-theta-alpha-attenuated says.
- pop_rejchan is called with the electrodes only (APPLE_PDDys_CC.m, "pop_rejchan( EEG, 'elec', eeg_chans)"),
  so its defaults apply.
- FASTER measures (Nolan et al. 2010, which the Methods cite), written from the published algorithm:
  channels by variance corrected for the distance to the reference (FCz) with a quadratic, and by the
[... 464 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/singh-2018/study.py; sed -n 420,760p $TMPDIR/w/reproduce_singh_2018.txt | cut -c1-1500 | head -c 28000
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/variant_script_epochs.txt; cat transcripts/singh-2018/author-revise-1-report.md
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae30f68f-af0f-4874-a92b-fb0f735b46f7/tool-results/bd63idhwc.txt

Preview (first 2KB):
"""Study-level tables for the Singh et al. (2018) entry: who was in which state, and each measure as a
participants x conditions array under a chosen reading.

A `Reading` is one combination of the choices the claims file leaves open for every EEG claim
(fig3j-cue-conflict-theta, "Groups" and "Preprocessing"), plus one found in the dataset:

- rule: blink components by correlation with the VEOG ('veog') or with a frontopolar map ('template').
- p824: participant 824 has no usable ON recording. 'fill' replaces their values by the group's mean
  (scripts; in maps and electrode tests they are left out, as the scripts leave NaN there),
  'first' uses their session 1 (OFF) for both states. Variants: 'drop', and 'late', session 2 from
  the trial at which electrode Cz settles. A control without a usable recording, which happens only
  in the variant with the script's epochs, is treated as under 'fill' throughout.
- p820: the order of participant 820's sessions, from participants.tsv ('tsv', ON first) or from the
  scripts' ONOFF.mat and PD_CONFLICT_VARS.xlsx ('script', OFF first).

`ADOPTED` is the assumption used when readings disagree: the VEOG rule is the first the criterion
[... 30 more lines not kept]
```

```
##### CELL 0 markdown  id=c000
# Variant: cleaning with the script's wider set of epochs

The main notebook, `reproduce_singh_2018.ipynb`, cleans the epochs around the training cues, as the Methods say. The
script `APPLE_PDDys_CC.m` cleans them together with the epochs around feedback and the stimuli of the test phase, from
-1.5 to 5 s, and the claims file names this as a variant (fig3j-cue-conflict-theta, "Preprocessing"), as the z-scores
that flag channels and epochs, and the ICA, depend on the set. This notebook repeats the four ANOVAs of region theta and
the group cluster tests with that set, the test of Figure 5E under every reading and seed, and the spectra before the cue
averaged over all these epochs (a variant fig2b-baseline-theta-no-difference names), for the 28 controls and the patients ON medication. No outcome is decided here.

Data: OpenNeuro ds003509, version 1.1.0 (10.18112/openneuro.ds003509.v1.1.0). The choice of the version, the readings
and the measures are explained in the main notebook and in `simon.py` and `study.py`.

##### CELL 1 code ['sanity'] id=c001
import simon as S     # first, as it fixes the numerics before numpy loads
import time
import warnings

import numpy as np
import pandas as pd
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,204p entries/singh-2018/study.py; cat > $TMPDIR/w/cells.py <<'E'
import json,sys
nb=json.load(open('executed/singh-2018/reproduce_singh_2018.ipynb'))
L=int(sys.argv[1])
for a in sys.argv[2:]:
    lo,hi=(map(int,a.split('-')) if '-' in a else (int(a),int(a)))
    for i in range(lo,hi+1):
        c=nb['cells'][i]
        print(f"\n##### {i} {c['cell_type']} {c['metadata'].get('tags','')} id={c['id']}\n"+''.join(c['source']))
        for o in c.get('outputs',[]):
            t=''.join(o.get('text') or o.get('data',{}).get('text/plain',''))
            print('--- OUT\n'+'\n'.join(l[:400] for l in t[:L].split('\n')))
E
echo; date -u
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 5000 16-23
```

```
ADOPTED = Reading()
READINGS = [Reading(*r) for r in product(("veog", "template"), ("fill", "first"), ("tsv", "script"))]
CONTRASTS = dict(cue=("cue_con", "cue_inc"), response=("rc_con", "rc_inc"),
                 error=("correct", "error"), post_error=("pc_a", "pe_a"), post_error_b=("pc_b", "pe_b"))
CUE_ROI, RESP_ROI = (400, 500), (-200, 50)


def window(cond):
    lo, hi = CUE_ROI if cond.startswith("cue") else RESP_ROI
    return (S.TMS >= lo) & (S.TMS <= hi)


def db_map(m, cond, cycles=8, base=0):
    """dB map (frequency x time) at Cz. base 0: -300 to -200 ms, all cues. 1: -500 to -200 ms, cues
    answered correctly (the scripts' post-error baseline, a variant)."""
    return 10 * np.log10(m[f"power{cycles}"][cond] / m[f"base{cycles}"][base][:, None])


class Study:
    def __init__(self, people, recordings, late=None):
[... 145 more lines not kept]
```

```
##### 16 markdown  id=c014
**What the checks show.** Every recording was read at 500 Hz, the rate of the Methods, and holds the training trials
that its event file describes, with 320 correct responses in a full session (80 trials in each of four blocks, each
trial repeated until it is answered correctly). The exceptions are named under "Problems in the data", and sub-004
session 1, with 301. Signals have the size expected of EEG in microvolts, though the files state no unit.

The event times share the clock of the EEG in the recordings where the difference between C3 and C4 before a press
separates left from right presses (t above 2), and labels shifted by one trial do not. That holds for most recordings.
For those listed as "below 2" the contrast is too weak to show it, and they are taken as they are.

##### 17 code  id=c302
# What the blink step removed, per recording and rule: the electrode where the removed component is strongest, the correlation
# of its map with the frontopolar template and of its course with the VEOG, and the share of variance removed at Fp1/Fp2 and Cz
rows = []
for o in recs:
    if "unusable" in o: continue
    i = o["info"]; q = dict(recording=o["stem"].split("/")[-1][:14], VEOG_sd=round(i["veog_sd"]))
    for k in ("veog", "template"):
        b = i["blink"][k]; q.update({f"{k}: n": len(i["ic_" + k]), "at" + " " * (k == "template"): o["labels"][b["top"]], f"r map{' ' * (k == 'template')}": round(b["r_map"], 2),
                  f"r VEOG{' ' * (k == 'template')}": round(b["r_veog"], 2), f"Fp %{' ' * (k == 'template')}": round(100 * b["frontal"]), f"Cz %{' ' * (k == 'template')}": round(100 * b["cz"], 1)})
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 3500 58-65 106-121
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae30f68f-af0f-4874-a92b-fb0f735b46f7/tool-results/b00l0kat3.txt

Preview (first 2KB):
##### 58 markdown  id=c050
### fig2a-rest-theta-no-difference

> At rest, theta power (4 to 8 Hz) at Cz did not differ between PD and controls.

Results, EEG at Rest; Figure 2A. *"there was no difference in theta activity (4–8 Hz) at electrode Cz at rest"*

##### 59 code ['claim:fig2a-rest-theta-no-difference'] id=c051
FR = np.fft.rfftfreq(256, 1 / S.FS); FR = FR[FR < 51]
band = lambda P, lo, hi: P[(FR >= lo) & (FR <= hi)].mean()
RST = {}
for o in rest:
    sub, ses = o["stem"].split("/")[:2]
    RST[(rest_people.index[rest_people.participant_id == sub][0], ses)] = o
def rest_values(state, rule, spec, f, p820="tsv"):
    """Per participant with a resting recording in that state (a control's only session)."""
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 3000 122-142
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 3000 156-175
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 6000 188-209
```

```
##### 122 markdown  id=c114
## Figure 5: errors

##### 123 markdown  id=c115
### fig5f-error-theta

> Theta power at Cz from -200 to 50 ms around the response differed between error and correct responses, a main effect of errors.

Results, Error-related EEG; Figure 5F. *"revealed main effects of errors and group"*

##### 124 code ['claim:fig5f-error-theta'] id=c116
AN["error", "ON"] = R = roi("error")
settle("fig5f-error-theta", {r: yes(a["condition"][1] < .05) for r, a in R.items()})
n = {s: np.array([study.record(i, s)["veog"]["n"]["error"] for i in study.ids(s) if study.record(i, s)]) for s in ("CTL", "ON", "OFF")}
print("Error trials kept, fewest and median:", {s: (int(x.min()), float(np.median(x))) for s, x in n.items()})
c, p = study.theta("CTL", "error"), study.theta("ON", "error")
print("More theta on errors:", int((c[:, 1] > c[:, 0]).sum()), "of 28 controls,", int((p[:, 1] > p[:, 0]).sum()), "of 28 PD (824 filled)")
--- OUT
error: correct and error, controls first, then PD ON
blinks   824   820    
[... 232 more lines not kept]
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ae30f68f-af0f-4874-a92b-fb0f735b46f7/tool-results/b0p5u6igc.txt

Preview (first 2KB):
##### 156 markdown  id=c148
**Result: partially reproduced.** Six of the nine central electrodes differ between groups (Cz p = 0.018), under a test that finds 18 of 60. The largest difference is at AFz, not at a central electrode, under all 16 readings. As in Figure 4, that value comes from control 895; without this participant the largest differences are spread over O1, F1, FC1, PO3 and C1 (0.72 to 0.74 dB), so the topography is broad. The outcome without 895 is the same under all 8 readings with (a), and reproduced under two of the 8 with (b).

##### 157 markdown  id=c149
### fig6g-post-error-theta-disease-duration

> In PD patients ON medication, the difference in theta power between post-error and post-correct trials correlated positively with disease duration (rho = 0.4).

Results, Post-error EEG; Figure 6G. *"These differences in post-error theta power were significantly correlated with disease duration"*

##### 158 code ['claim:fig6g-post-error-theta-disease-duration'] id=c150
YRS = patients["Yrs Dx"].astype(float).loc[study.pd].values
def diffs(state, contrast, r=ADOPTED, base=0, fill=True):
    """Condition minus comparison per participant, NaN where a value is missing; fill: the mean of the others,
    which is how the two filled-in values of the script's list were made."""
    a, b = Y.CONTRASTS[contrast]; x = []
[... 15 more lines not kept]
```

```
Exit code 1

##### 188 code ['claim:visit-number-no-effect'] id=c180
def visit(ctl, pat, on_first):
    """Visit order (PD ON first against PD OFF first) on participants x 2 tables: F of the main effect and of its
    interaction with condition. Error pooled over the three groups (df 53), as when the factor joins the ANOVA; and
    from patients alone (df 26)."""
    out = {}
    for e, f in (("visit", lambda x: x.mean(1)), ("visit x condition", lambda x: x[:, 1] - x[:, 0])):
        a, b, c = f(pat[on_first]), f(pat[~on_first]), f(ctl); ss = lambda *g: sum(((x - x.mean()) ** 2).sum() for x in g)
        for nm, g in (("pooled", (a, b, c)), ("PD only", (a, b))):
            df = sum(map(len, g)) - len(g); F = (a.mean() - b.mean()) ** 2 / (ss(*g) / df * (1 / len(a) + 1 / len(b))); out[e, nm] = (F, float(stats.f.sf(F, 1, df)))
    return out
v = {}
order1 = lambda r: np.array([study.session(i, "ON", r.p820) == "ses-01" for i in study.pd])
for r in READINGS:
    for nm in ("post_error", "post_error_b"):
        q = {c: visit(study.theta("CTL", c, r), study.theta("ON", c, r), order1(r)) for c in ("cue", "response", "error", nm)}
        for m in ("pooled", "PD only"): v[r, nm, m] = yes(all(not ST.found(x[1]) for t in q.values() for (e, k), x in t.items() if k == m))
        print(nm, r, f"ON first n={order1(r).sum()}; p of visit, visit x condition (pooled error):", "  ".join(f"{c} {t['visit', 'pooled'][1]:.3f}, {t['visit x condition', 'pooled'][1]:.3f}" for c, t in q.items()))
[... 111 more lines not kept]
```

**Agent**

The report leaves every outcome as it is. What remains is text corrections and a few added outputs. I'm reading the remaining cells it names before editing.

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 2500 106-121 | head -c 29000
```

```
##### 106 markdown  id=c098
**Result: partially reproduced.** Controls have a significant cluster of higher theta on incongruent trials (mass 16289). Patients have a smaller one (9215). Whether it is significant depends on how labels are permuted. Swapping conditions within participants, the exchange a paired test allows, makes it significant (p = 0.010, and under all readings and seeds), so the contrast is not confined to controls. Shuffling labels as the script does leaves it just short (p = 0.055), which gives the paper's result under 7 of 8 readings.

##### 107 markdown  id=c099
### fig4i-response-conflict-no-cluster

> In the full time-frequency map, the difference between groups in response conflict did not reach cluster-corrected significance.

Results, Response-related EEG; Figure 4I. *"the difference between groups did not reach cluster-corrected significance"*

##### 108 code ['claim:fig4i-response-conflict-no-cluster'] id=c100
none = lambda rows, tot: yes(not any(q["significant"] for q in rows))
CT["response_diff"], v = tests("fig4i-response-conflict-no-cluster", Y.diff_map("rc_con", "rc_inc"), none)
record_cluster("fig4i-response-conflict-no-cluster", v)
print(CT["response_diff"][(ADOPTED, "all", 0)][0])
map_figure([("Controls minus PD, response", CT["response"]["maps"][(ADOPTED, "all", 0)]), ("Controls, incongruent minus congruent", W4["CTL"]["maps"][(ADOPTED, "swap", 0)]),
            ("PD ON, incongruent minus congruent", W4["ON"]["maps"][(ADOPTED, "swap", 0)]), ("Controls minus PD, conflict effect", CT["response_diff"]["maps"][(ADOPTED, "all", 0)])])
--- OUT
*veog     fill  tsv    all    seed+0    n=28,27 points theta +0/-0 alpha +0/-0; largest: mass 1691.6 (95% 5996) p=0.350 (1.0, 1.5) Hz (128, 514) ms, 0% positive ; significant clusters: 0
 veog     fill  script all    seed+0    n=28,27 points theta +0/-0 alpha +0/-0; largest: mass 1477.7 (95% 5900) p=0.420 (1.0, 1.4) Hz (134, 510) ms, 0% positive ; significant clusters: 0
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 3000 60-65 158-166 | head -c 29500
```

```
##### 60 markdown  id=c052
**Result: reproduced.** Resting theta at Cz does not differ between 25 controls and 25 patients (t(48) = -0.95, p = 0.35; paper t(54) = -1.2, p = 0.24), under all 4 readings. The recordings of three patients and their three matched controls are not in ds003490.

##### 61 markdown  id=c053
### fig2a-rest-alpha-higher-in-pd

> At rest, alpha power (9 to 12 Hz) at Cz was higher in PD than in controls.

Results, EEG at Rest; Figure 2A and its legend. *"there were no differences in theta activity but significant increases in alpha activity in the PD group"*

##### 62 code ['claim:fig2a-rest-alpha-higher-in-pd'] id=c054
RT_A = rest_tests(9, 12)
v = {k: x[0] < 0 and ST.found(x[1]) for k, x in RT_A.items() if k[0] == "spec_avg"}
OUT["fig2a-rest-alpha-higher-in-pd"] = "reproduced" if v["spec_avg", "veog", "tsv"] else "not_reproduced"
print("-> PD higher with p <= 0.05 under", sum(v.values()), "of", len(v), "readings:", OUT["fig2a-rest-alpha-higher-in-pd"])
al = Y.read_xlsx(files, roi_xlsx, "Alpha").iloc[:28, :3].astype(float)
al = {"CTL": pd.Series(al.iloc[:, 0].values, order["Control"].values), "ON": pd.Series(al.iloc[:, 1].values, order["PD"].values)}
f = lambda P: band(P, 9, 12)
mine = pd.concat([rest_values("CTL", "veog", "spec_avg", f), rest_values("ON", "veog", "spec_avg", f)]); th = pd.concat([al["CTL"], al["ON"]]).loc[mine.index]
print(f"Check on the authors' sheet: correlation with these values r={np.corrcoef(mine, th)[0, 1]:.3f}.")
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 3000 167-172 197-199 204-205 | head -c 29500
```

```
##### 167 markdown  id=c159
### fig7-off-interactions

> OFF medication, the group by condition interaction was significant for cue conflict and for response conflict, and not for errors or post-error trials.

Figure 7 legend. *"Significant interactions were only observed in cue- and response-related conflict tasks"*

##### 168 code ['claim:fig7-off-interactions'] id=c160
def rule(c, a):
    f = a["interaction"][1] < .05
    return f and np.diff(a["means"][1])[0] < np.diff(a["means"][0])[0] if c in ("cue", "response") else not ST.found(a["interaction"][1])
q = four(rule)
for k, x in q.items(): print(k[1], k[0], "agree with the legend:", x, "p =", [round(OFF[c][k[0]]["interaction"][1], 4) for c in ("cue", "response", "error", k[1])])
settle("fig7-off-interactions", {k: grade(x, (3,)) for k, x in q.items()}, PA)
--- OUT
post_error veog     fill  tsv    agree with the legend: [True, True, True, True] p = [0.0083, 0.0031, 0.1581, 0.6017]
post_error_b veog     fill  tsv    agree with the legend: [True, True, True, True] p = [0.0083, 0.0031, 0.1581, 0.365]
post_error veog     fill  script agree with the legend: [True, True, True, True] p = [0.0175, 0.0075, 0.2157, 0.6104]
post_error_b veog     fill  script agree with the legend: [True, True, True, True] p = [0.0175, 0.0075, 0.2157, 0.378]
post_error veog     first tsv    agree with the legend: [True, True, True, True] p = [0.0083, 0.0031, 0.1581, 0.6017]
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 4000 206-208; python3 -c "
import json
nb=json.load(open('entries/singh-2018/reproduce_singh_2018.ipynb'));e=json.load(open('executed/singh-2018/reproduce_singh_2018.ipynb'))
print(len(nb['cells']),len(e['cells']),all(a['source']==b['source'] for a,b in zip(nb['cells'],e['cells'])))"; cat executed/singh-2018/result.json
```

```
##### 206 markdown  id=c198
## Summary

| Claim | Outcome |
|---|---|
| link-rest-participants | Reproduced |
| table1-groups-matched | Reproduced |
| table1-bdi-higher-in-pd | Reproduced |
| fig1b-rt-conflict | Reproduced |
| fig1b-rt-no-group-effect | Reproduced |
| fig1c-error-rates-similar | Reproduced |
| fig1d-post-error-slowing | Reproduced |
| fig1d-post-error-no-group-effect | Reproduced |
| rt-no-prior-congruency-effect | Partially reproduced |
| fig2a-rest-theta-no-difference | Reproduced |
| fig2a-rest-alpha-higher-in-pd | Not reproduced |
| fig2b-baseline-theta-no-difference | Reproduced |
| fig2b-baseline-alpha-differs | Reproduced |
| fig3c-cue-erp-no-effects | Reproduced |
| fig3f-cue-theta-alpha-attenuated | Reproduced |
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^verifications\|^findings\|^- round\|^  - about\|^outcomes" attempts/singh-2018-01.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/singh-2018-01.yaml'))
print(d.keys())
for i,f in enumerate(d['findings'],1): print(i,f)
v=d['verifications'];print(len(v));
for k,x in v[0].items(): print(k, x if k!='claims' else x[:3])
import re
for o in d['outcomes']:
    if re.search('827|only session table|at best 0.058|VEOG',str(o)): print(o['claim'])
E
```

```
28:outcomes:
1212:findings:
1362:verifications:
dict_keys(['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications'])
1 {'kind': 'metadata_insufficient', 'statement': "The ON recording of participant 824 (sub-026, ses-02) has an unusable Cz for the first 92 of its trials. The median SD within one second is 404 uV, against 2.6 uV in the participant's other session, and it settles afterwards. Cz is the electrode of the paper's analyses. The authors' scripts call the session bad, and nothing in the dataset's metadata does.", 'severity': 'major', 'notebook': 'reproduce_singh_2018.ipynb', 'output': 'finding-824-cz', 'versions': ['1.0.0', '1.1.0']}
2 {'kind': 'metadata_error', 'statement': "The medication state of participant 820 (sub-022) is given two ways. participants.tsv says ON in session 1 and OFF in session 2; ONOFF.mat and PD_CONFLICT_VARS.xlsx, in the same dataset, say the reverse. The authors' values per participant fit the reverse order for the cue and the response, and the two sources split for errors. With participants.tsv 14 patients were ON first, as in the Methods. The data cannot settle which is right.", 'severity': 'major', 'notebook': 'reproduce_singh_2018.ipynb', 'output': 'finding-820-medication', 'versions': ['1.0.0', '1.1.0']}
3 {'kind': 'data_missing', 'statement': 'Two recordings hold two of the four training blocks, participant 814 OFF (sub-016, ses-02) and control 896 (sub-038), with 160 correct responses in place of 320. The behaviour files of both have four blocks. The metadata do not say so.', 'severity': 'major', 'notebook': 'reproduce_singh_2018.ipynb', 'output': 'finding-half-sessions', 'versions': ['1.0.0', '1.1.0']}
4 {'kind': 'data_missing', 'statement': "The paper's resting EEG is not in ds003509. It is in ds003490 of the same laboratory for 50 of the 56 participants; patients 801, 802 and 803 and controls 894, 908 and 8010 are missing there. Neither the paper nor ds0
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | wc -l; grep -ln "round: 2" attempts/*.yaml | head; F=$(grep -ln "round: 2" attempts/*.yaml | head -1); [ -n "$F" ] && grep -n -A25 "round: 2" $F | head -60; grep -n "verifications" -A60 schemas/attempt*.json | head -130
```

```
854
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
415-          },
416-          "kind": {
417-            "enum": [
418-              "agent",
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,glob
d=yaml.safe_load(open('attempts/singh-2018-01.yaml'))
from collections import defaultdict
D=defaultdict(list)
for o in d['outcomes']:
    for x in o.get('deviations',[]): D[x].append(o['claim'])
for k,v in D.items(): print(len(v),v if len(v)<14 else v[:3]+['...'],'\n   ',k)
n=0
for f in sorted(glob.glob('attempts/*.yaml'),reverse=True)[:120]:
    e=yaml.safe_load(open(f))
    if len(e.get('verifications',[]))>=2 and 'findings' in e['verifications'][1]:
        v=e['verifications'][1]; print(f,{k:(x if k!='results' else x[:2]) for k,x in v.items()}); n+=1
        if n==2:break
E
```

```
1 ['table1-groups-matched'] 
    Parents' education is the mean of the known values of mother and father, missing for one patient and two controls. The paper does not say how the two are combined.
3 ['fig1b-rt-conflict', 'fig1b-rt-no-group-effect', 'rt-no-prior-congruency-effect'] 
    How reaction times are summarised and which trials enter is not said; mean and median, correct and all responses are all run.
1 ['fig1c-error-rates-similar'] 
    The denominator, and whether repeated trials count, is not said. All four readings are run, and trials with a response, repeats included, are given as measured.
2 ['fig1d-post-error-slowing', 'fig1d-post-error-no-group-effect'] 
    The summary (mean or median) and the trial before (shown just before, or last with a response) are not said; all four are run. The first trial of a block is left out.
5 ['fig2a-rest-theta-no-difference', 'fig2a-rest-alpha-higher-in-pd', 'fig9-combined-classification', 'fig9-alpha-classification', 'figs2-classification-robust'] 
    25 patients and 25 controls, where the paper has 28 and 28. The resting recordings of 801, 802, 803, 894, 908 and 8010 are not public.
46 ['fig2a-rest-theta-no-difference', 'fig2a-rest-alpha-higher-in-pd', 'fig2b-baseline-theta-no-difference', '...'] 
    Blink components are chosen by the two automatic rules of APPLE_PDDys_CC.m, correlation with the VEOG or with a frontopolar map, as the authors' hand-made list refers to their own ICA. When the two differ the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones to the authors' own per person, although the VEOG channel is a poor record of the eyes.
45 ['fig2a-rest-theta-no-difference', 'fig2a-rest-alpha-higher-in-pd', 'fig2b-baseline-theta-no-difference', '...'] 
    FASTER and the kurtosis rule are written in Python from their published descriptions, and the ICA is Picard in place of runica.
43 ['fig2b-baseline-theta-no-difference', 'fig2b-baseline-alpha-differs', 'fig3c-cue-e
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/probe.py <<'E'
import sys; sys.path.insert(0,'entries/singh-2018')
import simon as S, study as Y, io, numpy as np, pandas as pd
from scipy.io import loadmat
files=S.list_files()
stem="sub-004/ses-01/eeg/sub-004_ses-01_task-SimonConflict"
ev=S.read_events(files,stem); tr=S.training_trials(ev)
print(tr.groupby('block').agg(n=('code','size'),correct=('resp',lambda r:(r==1).sum()),t0=('sample',lambda s:s.min()/500),t1=('sample',lambda s:s.max()/500)))
test=ev['sample'][ev.code.isin(S.TEST_STIM)]/500
print('test stim',len(test),test.min(),test.max()); print(np.diff(test)[np.diff(test)>30])
print('largest gaps between events', sorted(np.diff(ev['sample'])/500)[-8:], 'first event codes',ev.code.head(15).tolist(), 'end',ev['sample'].max()/500, files[stem+'_eeg.fdt']['size'])
g=np.flatnonzero(np.diff(ev['sample'])/500>8)
for i in g: print(ev.iloc[i:i+2].values.tolist())
beh=[k for k in files if k.startswith('code/BEH/803')]; print(beh)
k='code/BEH/803_B1_Session1_CC_train.mat'
m=loadmat(io.BytesIO(S.fetch(files[k]['url']))); print({a:getattr(b,'shape',b) for a,b in m.items()})
for a,b in m.items():
    if hasattr(b,'shape'): print(a,b[:3])
E
executed/singh-2018/.venv/bin/python $TMPDIR/w/probe.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ver.py <<'E'
import sys; sys.path.insert(0,'entries/singh-2018')
import simon as S
for ds in ('ds003509','ds003490'):
    a,b=S.list_files(ds,'1.0.0'),S.list_files(ds,'1.1.0')
    print(ds,len(a),len(b),'only 1.0.0',sorted(set(a)-set(b)),'only 1.1.0',sorted(set(b)-set(a)),'differ',[k for k in a if k in b and a[k]['id']!=b[k]['id']])
E
executed/singh-2018/.venv/bin/python $TMPDIR/w/ver.py
```

```
n  correct        t0       t1
block                                 
0       87       80   246.236   480.70
1      269      141   832.502  1998.68
2       83       80  2138.936  2369.48
test stim 144 530.332 2500.83
[1366.708  247.906]
largest gaps between events [np.float64(5.538), np.float64(6.014), np.float64(9.574), np.float64(17.54), np.float64(48.998), np.float64(181.488), np.float64(246.236), np.float64(386.004)] first event codes [-1, 114, 101, 9, 123, 101, 8, 212, 102, 8, 212, 102, 8, 124, 101] end 2501.666 337083700
[[-1, 0], [114, 123118]]
[[9, 240667], [42, 265166]]
[[1, 325507], [213, 416251]]
[[105, 647040], [224, 840042]]
[[9, 999757], [34, 1008527]]
[[9, 1185107], [32, 1189894]]
['code/BEH/8032_B1_Session1_CC_test.mat', 'code/BEH/8032_B1_Session1_CC_train.mat', 'code/BEH/8032_B2_Session1_CC_test.mat', 'code/BEH/8032_B2_Session1_CC_train.mat', 'code/BEH/803_B1_Session1_CC_test.mat', 'code/BEH/803_B1_Session1_CC_train.mat', 'code/BEH/803_B1_Session2_CC_test.mat', 'code/BEH/803_B1_Session2_CC_train.mat', 'code/BEH/803_B2_Session1_CC_test.mat', 'code/BEH/803_B2_Session1_CC_train.mat', 'code/BEH/803_B2_Session2_CC_test.mat', 'code/BEH/803_B2_Session2_CC_train.mat', 'code/BEH/803_B3_Session1_CC_test.mat', 'code/BEH/803_B3_Session1_CC_train.mat', 'code/BEH/803_B3_Session2_CC_test.mat', 'code/BEH/803_B3_Session2_CC_train.mat', 'code/BEH/803_B4_Session1_CC_test.mat', 'code/BEH/803_B4_Session1_CC_train.mat', 'code/BEH/803_B4_Session2_CC_test.mat', 'code/BEH/803_B4_Session2_CC_train.mat']
{'__header__': b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Wed May 06 09:55:29 2015', '__version__': '1.0', '__globals__': [], 'data_block': (87, 11), 'randx_i': (1, 4)}
data_block [[1.         1.         4.         1.         1.         0.
  1.         1.         0.50059269 1.         0.        ]
 [1.         2.         3.         1.         2.         1.
  1.         1.         0.68704211 1.         1.        ]
[... 3 more lines not kept]
```

```
ds003509 1806 1807 only 1.0.0 [] only 1.1.0 ['CHANGES'] differ ['dataset_description.json']
ds003490 631 632 only 1.0.0 [] only 1.1.0 ['CHANGES'] differ ['dataset_description.json']
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/probe2.py <<'E'
import sys; sys.path.insert(0,'entries/singh-2018')
import simon as S, io, numpy as np, pandas as pd
from scipy.io import loadmat
files=S.list_files()
def beh(n): return loadmat(io.BytesIO(S.fetch(files['code/BEH/'+n]['url'])))['data_block']
stem="sub-004/ses-01/eeg/sub-004_ses-01_task-SimonConflict"
ev=S.read_events(files,stem); tr=S.training_trials(ev)
np.set_printoptions(suppress=True,linewidth=160,precision=3)
print(beh('803_B1_Session1_CC_train.mat')[:8]); print(tr.head(8))
s=tr['sample'].values/500; cut=np.r_[0,np.flatnonzero((np.diff(s)>60)|(np.diff(tr.block)>0))+1,len(tr)]
segs=[tr.iloc[a:b] for a,b in zip(cut,cut[1:])]
for g in segs: print('EEG run',round(g['sample'].iloc[0]/500),round(g['sample'].iloc[-1]/500),len(g),'correct',(g.resp==1).sum(),'none',(g.resp==0).sum(),'last trials',g.resp.tail(12).tolist())
for n in ['803_B%d_Session1_CC_train.mat'%b for b in (1,2,3,4)]+['8032_B%d_Session1_CC_train.mat'%b for b in (1,2)]+['803_B%d_Session2_CC_train.mat'%b for b in (1,2,3,4)]:
    b=beh(n); rt=b[:,8]*1000; res=[]
    for g in segs:
        # best alignment by RT, equal to 25 ms
        e=np.nan_to_num(g.rt.values,nan=-9); best=(0,0)
        for lag in range(-len(e)+5,len(rt)-5):
            i=np.arange(len(e)); j=i+lag; ok=(j>=0)&(j<len(rt)); m=(np.abs(rt[j[ok]]-e[ok])<25)&(e[ok]>0)
            if m.sum()>best[0]: best=(int(m.sum()),lag)
        res.append(best)
    print(n,b.shape,'correct',(b[:,7]==1).sum(),res)
E
executed/singh-2018/.venv/bin/python $TMPDIR/w/probe2.py; sed -n 1362,1375p attempts/singh-2018-01.yaml | cut -c1-200; date -u
```

```
[[1.    1.    4.    1.    1.    0.    1.    1.    0.501 1.    0.   ]
 [1.    2.    3.    1.    2.    1.    1.    1.    0.687 1.    1.   ]
 [1.    3.    2.    2.    1.    1.    1.    1.    0.559 1.    1.   ]
 [1.    4.    2.    2.    1.    1.    1.    1.    0.437 1.    1.   ]
 [1.    5.    4.    1.    2.    0.    1.    1.    0.768 1.    0.   ]
 [1.    6.    3.    2.    1.    0.    1.    1.    0.773 1.    0.   ]
 [1.    7.    4.    2.    2.    0.    1.    1.    0.542 1.    0.   ]
 [1.    8.    4.    1.    1.    0.    1.    1.    0.753 1.    0.   ]]
   sample  code  con  resp     rt  block  trial
0  123118   114    1     1  500.0      0      0
1  124444   123    2     1  688.0      0      1
2  125862   212    1     1  560.0      0      2
3  127213   212    1     1  438.0      0      3
4  128506   124    2     1  768.0      0      4
5  129965   213    1     1  774.0      0      5
6  131425   224    2     1  542.0      0      6
7  132767   114    1     1  754.0      0      7
EEG run 246 481 87 correct 80 none 5 last trials [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1]
EEG run 833 1293 164 correct 61 none 85 last trials [2, 2, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0]
EEG run 1680 1999 105 correct 80 none 6 last trials [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1]
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "0\.002 dB\|first run\|nearer\|only one that\|only session table\|827\|nearest" -r entries/singh-2018/*.py attempts/singh-2018-01.yaml | cut -c1-330; echo; python3 - <<'E'
import json
nb=json.load(open('entries/singh-2018/reproduce_singh_2018.ipynb'))
import re
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    for m in re.finditer(r'0\.002 dB|first run|nearer|827|40 min|only one that',s): print(i,c['id'],c['cell_type'],s[max(0,m.start()-80):m.end()+60].replace('\n',' '))
e=json.load(open('executed/singh-2018/reproduce_singh_2018.ipynb'))
def out(i): return ''.join(''.join(o.get('text','')) for o in e['cells'][i].get('outputs',[]))
print(out(120)[-2600:]); print(out(17)[-3300:]); t=out(15); print('\n'.join(l for l in t.split('\n') if 'sub-029' in l or 'sub-051' in l or 'sub-034' in l or 'sub-036' in l or 'sub-040' in l or 'sub-002' in l)); print(t[-900:])
E
```

```
entries/singh-2018/simon.py:36:  into differences of about 0.002 dB in region theta, enough to move a p-value across 0.05 when it lies
entries/singh-2018/study.py:18:the dataset's own label, and the only one that gives the 14 patients ON first of the Methods.
attempts/singh-2018-01.yaml:65:    The authors' own reaction times per person are nearest to the mean over all responses (r = 0.998,
attempts/singh-2018-01.yaml:89:    nearest to these (r = 0.97, median difference 0.19 points).
attempts/singh-2018-01.yaml:138:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
attempts/singh-2018-01.yaml:157:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
attempts/singh-2018-01.yaml:171:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
attempts/singh-2018-01.yaml:177:    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
attempts/singh-2018-01.yaml:192:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
attempts/singh-2018-01.yaml:198:    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
attempts/singh-2018-01.yaml:212:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
attempts/singh-2018-01.yaml:218:    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
attempts/singh-2018-01.yaml:233:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
attempts/singh-2018-01.yaml:239:    is assumed, the only session table that also gives the 14 patients ON first of the Methods. The authors'
attempts/singh-2018-01.yaml:254:    the VEOG rule is assumed, being the first the criterion names; its values are also the nearer ones
att
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "findings\|critical\|verif" tools/entry.py | head -60; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/singh-2018-01.yaml'))
W='fig2a-rest-alpha-higher-in-pd fig2a-rest-theta-no-difference fig3j-cue-theta-lower-in-pd fig4i-response-conflict-no-cluster fig4m-response-conflict-topography fig5c-error-erp fig5f-error-theta fig5f-error-theta-lower-in-pd fig5ef-error-no-interaction fig5d-error-correct-theta-alpha-attenuated fig5g-error-topography fig7-off-condition-effects fig8abc-no-medication-effect fig8abc-condition-effects fig9-single-theta-classification figs2-classification-robust fig9-combined-classification'.split()
for o in d['outcomes']:
    if o['claim'] in W: print(o['claim'],{k:v for k,v in o.items() if k in('outcome','assumed','seed_sensitive','measured')},'\n   ',o['notes'])
print([o['claim'] for o in d['outcomes'] if any('827' in x for x in o.get('deviations',[]))])
c=yaml.safe_load(open('claims/singh-2018.yaml'))
for q in c['claims']:
    if q['id'] in ('fig7-off-condition-effects','figs1-itpc-reduced-to-responses','no-correlation-updrs','visit-number-no-effect','fig9-single-theta-classification'): print(q['id'],q['criterion'])
E
lscpu | grep -i "model name\|avx512f" | cut -c1-100; lscpu | grep -o avx512f
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
35:`handover` builds what a verifier is given in its first round
284:        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
291:                n_then, n_now = len(earlier.get("findings") or []), len(attempt.get("findings") or [])
292:                numbers = [f.get("finding") for f in rec.get("findings") or []]
294:                    report.error(where, f"reconciliation: give each of the {n_then} findings of "
296:                for f in rec.get("findings") or []:
309:            kinds = {f.get("kind") for f in attempt.get("findings") or []}
355:        for n, f in enumerate(attempt.get("findings") or [], 1):
366:                report.error(where, f"finding {n}: it is about the data; give its `severity` (critical, major, minor "
375:                                    f"to the notebook and the README, and remove it from `findings`")
388:            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
393:            if (version and int(version[1]) >= 19 and about == "data" and f.get("severity") in ("critical", "major")
405:        # A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
406:        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
408:        for item in (attempt.get("findings_review") or {}).get("findings") or []:
409:            number, its = item["finding"], attempt.get("findings") or []
411:                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
412:                                    f"and the record has {len(its)} findings"))
414:                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/num.py <<'E'
import sys,os,time; sys.path.insert(0,'entries/singh-2018')
import simon as S, study as Y, numpy as np
if __name__=="__main__":
    files=S.list_files()
    st=[f"sub-0{k}/ses-01/eeg/sub-0{k}_ses-01_task-SimonConflict" for k in ("37","38","44","52")]
    jobs=[(s,{k:v for k,v in files.items() if k.startswith(s)},False,0) for s in st]
    R={}
    for ct in ("Haswell","Sandybridge","Zen","SkylakeX","Haswell"):
        os.environ["OPENBLAS_CORETYPE"]=ct; t=time.time(); r=S.run_all(S.process_task,jobs)
        v=np.array([[Y.db_map(o['veog'],c)[S.THETA][:,Y.window(c)].mean() for c in o['veog']['power8']] for o in r]); tp=np.array([[o['veog']['topo'][c] for c in o['veog']['topo']] for o in r])
        if not R: base=(v,tp)
        R[ct]=1; print(ct,round(time.time()-t),'s; region theta max diff',np.nanmax(abs(v-base[0])),'topo max',np.nanmax(abs(tp-base[1])),'per rec',np.nanmax(abs(v-base[0]),1))
E
executed/singh-2018/.venv/bin/python $TMPDIR/w/num.py
```

```
Haswell 42 s; region theta max diff 0.0 topo max 0.0 per rec [0. 0. 0. 0.]
Sandybridge 43 s; region theta max diff 0.05385834406064349 topo max 0.5653479702887125 per rec [0.05385834 0.01240098 0.00045646 0.01674166]
Zen 41 s; region theta max diff 0.0 topo max 0.0 per rec [0. 0. 0. 0.]
SkylakeX 41 s; region theta max diff 0.0470080939012667 topo max 0.38783410005271435 per rec [0.00062445 0.04700809 0.00059027 0.01725331]
Haswell 41 s; region theta max diff 0.0 topo max 0.0 per rec [0. 0. 0. 0.]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
nb=json.load(open('entries/singh-2018/reproduce_singh_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='code' and re.search(r'^def (topo|erp|roi|settle|yes|run|features|record_cluster|tests)\b|^(yes|L|P6|PA) *=|^L,',s,re.M): print('#####',i,c['id'],c['metadata'].get('tags'));print(s[:3800])
E
```

```
##### 71 c063 None
def roi(contrast, state="ON", variants=True):
    """ANOVAs of region theta for one contrast: printed for all readings; returns {reading: ANOVA}."""
    print(f"{contrast}: {' and '.join(Y.CONTRASTS[contrast])}, controls first, then PD {state}")
    res = study.anovas(lambda s, r: study.theta(s, contrast, r), state); Y.show(res)
    if variants:
        for nm, kw, r in (("3 to 10 cycles", dict(cycles=10), ADOPTED), ("baseline -500 to -200 ms", dict(base=1), ADOPTED),
                          ("missing left out", {}, ADOPTED._replace(p824="drop")), ("824 from trial 93 on", {}, ADOPTED._replace(p824="late"))):
            if state == "OFF" and "824" in nm: continue
            print(f"  variant, {nm:24s}", ST.fmt(ST.anova(study.theta("CTL", contrast, r, **kw), study.theta(state, contrast, r, **kw))))
    return res
def settle(claim, votes, adopted=ADOPTED):
    """Outcome under the adopted reading, and how the readings divide."""
    OUT[claim] = votes[adopted]
    print(f"-> {claim}: adopted reading {votes[adopted]}; over {len(votes)} readings {pd.Series(list(votes.values())).value_counts().to_dict()}")
    odd = [str(k) for k, x in votes.items() if x != votes[adopted]]
    if odd: print("   differing:", odd)
yes = lambda b: "reproduced" if b else "not_reproduced"
AN = {}
##### 80 c072 ['claim:fig3c-cue-erp-no-effects']
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/w/cells.py 1500 143-144 151-153 189-196 | head -c 24000; sed -n 1,30p $TMPDIR/w/variant_script_epochs.txt >/dev/null; nproc; free -g | head -2; grep -n "def cmd_run\|def run\|jobs\|parallel" tools/entry.py | head
```

```
##### 143 code ['claim:fig6e-post-error-theta'] id=c135
P6 = {}
for nm in ("post_error", "post_error_b"):
    print("(a) previous kept response" if nm == "post_error" else "(b) previous trial shown"); AN[nm, "ON"] = roi(nm)
    P6.update({(r, nm): a for r, a in AN[nm, "ON"].items()})
PA = (ADOPTED, "post_error")
settle("fig6e-post-error-theta", {k: yes(a["condition"][1] < .05) for k, a in P6.items()}, PA)
for s in ("CTL", "ON", "OFF"):
    n = pd.Series({i: study.record(i, s)["veog"]["n"]["pe_a"] for i in study.ids(s) if study.record(i, s)}); print(s, "post-error trials, reading (a): median", n.median(), "; participants with none:", n.index[n == 0].tolist())
--- OUT
(a) previous kept response
post_error: pc_a and pe_a, controls first, then PD ON
blinks   824   820    
*veog     fill  tsv    condition F=6.16 p=0.0162  group F=13.69 p=0.0005  interaction F=7.25 p=0.0094  means [1.75 1.78] [0.89 0.21] (df 1,54)
 veog     fill  script condition F=6.24 p=0.0156  group F=14.25 p=0.0004  interaction F=7.34 p=0.0090  means [1.75 1.78] [0.87 0.18] (df 1,54)
 veog     first tsv    condition F=5.50 p=0.0227  group F=12.84 p=0.0007  interaction F=6.53 p=0.0134  means [1.75 1.78] [0.9  0.26] (df 1,54)
 veog     first script condition F=5.57 p=0.0219  group F=13.36 p=0.0006  interaction F=6.61 p=0.0129  means [1.75 1.78] [0.89 0.23] (df 1,54)
 template fill  tsv    condition F=5.13 p=0.0275  group F=11.52 p=0.0013  interaction F=8.67 p=0.0048  means [1.7  1.79] [0.91 0.22] (df 1,54)
 template fill  script condition F=5.21 p=0.0265  group F=11.99 p=0.0011  interaction F=8.77 p=0.0045  means [1.7  1.79] [0.89 0.2 ] (df 1,54)
 template first tsv    condition F=4.54 p=0.0377  group F=10.81 p=0.0018  interaction F=7.87 p=0.0070  means [1.7  1.79] [0.92 0.27] (df 1,54)
[... 248 more lines not kept]
```

**Agent**

I'll put the code changes in first. Then one dev run, with the recordings cached, will give every number the text needs before the single clean run.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_code.py <<'E'
import json
P='entries/singh-2018/reproduce_singh_2018.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def after(i,new,kind,s,tags=None):
    c=dict(cell_type=kind,id=new,metadata=({'tags':tags} if tags else {}),source=s.strip('\n').splitlines(keepends=True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(i); nb['cells'].insert(k+1,c); C[new]=c

after('c001','c400','code','''
# The two published versions of each dataset, compared by the archive's checksums
for ds, now in ((S.DATASET, files), (S.REST_DATASET, rest_files)):
    old = S.list_files(ds, "1.0.0")
    print(f"{ds} 1.0.0 against 1.1.0: {len(old)} and {len(now)} files; only in one:", sorted(set(old) ^ set(now)), "; content differs:", [k for k in old if k in now and old[k]["id"] != now[k]["id"]])
''')
after('c008','c401','code','''
# Patient 803 (sub-004), session 1: the runs of training trials in the EEG, and the behaviour file whose reaction times each one holds
tr = S.training_trials(S.read_events(files, "sub-004/ses-01/eeg/sub-004_ses-01_task-SimonConflict")); s = tr["sample"].values / S.FS
cut = np.r_[0, np.flatnonzero((np.diff(s) > 60) | (np.diff(tr.block) > 0)) + 1, len(tr)]      # a test phase, or a pause of over a minute
beh = {f"803_B{b}": loadmat(io.BytesIO(S.fetch(files[f"code/BEH/803_B{b}_Session1_CC_train.mat"]["url"])))["data_block"][:, 8] * 1000 for b in (1, 2, 3, 4)}
for a, b in zip(cut, cut[1:]):
    g = tr.iloc[a:b]; hit = {}
    for n, rt in beh.items():
        k = min(len(g), len(rt)); e = g.rt.values[:k]; ok = ~np.isnan(e); hit[n] = f"{(abs(e - rt[:k])[ok] < 25).sum()} of {ok.sum()}"
    print(f"{s[a]:.0f} to {s[b - 1]:.0f} s: {len(g)} trials, {(g.resp == 1).sum()} correct, {(g.resp == 0).sum()} without a response; reaction times within 25 ms of the file:", hit)
''',['finding-803-blocks'])
rep('c013','''print("  below 2:", qc.loc''','''both2 = (qc.clock_t > 2) & (qc.shifted_t > 2)
print("  above 2 with the true labels and not with the shifted ones:", int(((qc.clock_t > 2) & ~(qc.shifted_t > 2)).sum()), "; with both:", qc.loc[both2, ["sub", "ses", "clock_t", "shifted_t"]].values.tolist())
print("  below 2:", qc.loc''')
rep('c302','''print("\\nThe call in''','''print("VEOG SD over the whole recording (cleaned epochs, 4 s each): above 1000 uV in", int((bl.VEOG_sd > 1000).sum()), "of", len(bl), "; the others:", bl.loc[bl.VEOG_sd <= 1000, ["recording", "VEOG_sd"]].values.tolist())
print("\\nThe call in''')
s=src('c054').rstrip('\n')+'''
o7 = RST[(8070, "ses-01")]; print(f"Control 8070 has {o7['n_open']} eyes open and {o7['n_closed']} eyes closed markers, over {o7['span']:.0f} s; the others", sorted({(o["n_open"], o["n_closed"]) for k, o in RST.items() if k[0] != 8070}), f"over {min(o['span'] for k, o in RST.items() if k[0] != 8070):.0f} s or more")
for nm, lo, hi in (("theta", 4, 8), ("alpha", 9, 12)):
    c, p = (rest_values(s, "veog", "spec_avg", lambda P: band(P, lo, hi)) for s in ("CTL", "ON")); print(f"  variant without control 8070, {nm}: t=%.2f p=%.4f" % stats.ttest_ind(c.drop(8070), p)[:2])
'''
put('c054',s)
rep('c116','''c, p = study.theta("CTL", "error")''','''for s in ("ON", "OFF"):
    for i in study.ids(s):
        o = study.record(i, s)
        if o and o["veog"]["n"]["error"] == 0: print(f"PD {s} without a usable error trial: {i}, who made {(o['trials'].resp == 2).sum()} errors, {((o['trials'].resp == 2) & o['trials'].keep).sum()} in kept epochs")
c, p = study.theta("CTL", "error")''')
rep('c164','''settle("fig8abc-no''','''drop = ADOPTED._replace(p824="drop"); print("Variant, patients without a value (824, and 827 for errors and trials after errors) left out, ON first, then OFF:")
for c in FOUR: print(f"  {c:11s}", ST.fmt(ST.anova(study.theta("ON", c, drop), study.theta("OFF", c, drop))))
settle("fig8abc-no''')
rep('c190','''settle(cid, v, PA + ("binomial",));''','''print("Over 16 readings, with each limit for chance:", {nm: pd.Series([x for k, x in v.items() if k[2] == nm]).value_counts().to_dict() for nm in CH})
settle(cid, v, PA + ("binomial",));''')
rep('c196','kw="fig9' if False else 'seed=seed, **f)); n = 0','seed=seed, **f)); n = 0; miss = []')
rep('c196','n += fit\n','n += fit\n        if not fit: miss.append(f"{nm} {m:.1f} against {base:.1f}")\n')
rep('c196','else "not_reproduced", int(n)','else "not_reproduced", int(n), miss')
rep('c196','outcome and variants of 7 that meet it:','outcome, variants of 7 that meet it, and those that do not:')
after('c197','c402','markdown','''
## How much the processor's routines matter

`simon.py` fixes the linear algebra to one set of routines (OpenBLAS, Haswell), as rounding differences between sets grow in the
ICA. This cell cleans the recordings of the controls and of the patients ON medication again with another set (Sandybridge), and
repeats the tests that lie near a limit. No outcome is decided here.
''')
after('c402','c403','code','''
import os
use = sorted({f"{people.loc[i, 'participant_id']}/{study.session(i, s)}/eeg/{people.loc[i, 'participant_id']}_{study.session(i, s)}_task-SimonConflict" for s in ("CTL", "ON") for i in study.ids(s)} - {bad})
os.environ["OPENBLAS_CORETYPE"] = "Sandybridge"        # read by the workers as they start
other = Y.Study(people, S.run_all(S.process_task, [job(s) for s in use]), late); os.environ["OPENBLAS_CORETYPE"] = "Haswell"
d = np.array([[np.diff([Y.db_map(st.rec[tuple(s.split("/")[:2])]["veog"], c)[S.THETA][:, Y.window(c)].mean() for st in (study, other)])[0] for c in ("cue_con", "cue_inc", "rc_con", "rc_inc", "correct", "error", "pc_a", "pe_a")] for s in use]); d = abs(d[np.isfinite(d)])
print(f"{len(use)} recordings, region theta at Cz in 8 conditions, difference between the two sets: median {np.median(d):.4f} dB, 95th percentile {np.quantile(d, .95):.3f}, largest {d.max():.3f}")
def near():
    """p and outcome of the tests near a limit, adopted reading, from the current `study`."""
    a = {c: ST.anova(study.theta("CTL", c), study.theta("ON", c)) for c in FOUR}; q = {}
    q["fig3j-cue-theta-lower-in-pd"] = a["cue"]["group"][1], low(a["cue"])
    q["fig4j-response-conflict-interaction"] = a["response"]["interaction"][1], less(a["response"])
    q["fig5f-error-theta-lower-in-pd"] = a["error"]["group"][1], low(a["error"])
    for n, cs, l in (("fig5c-error-erp", ("correct", "error"), (-55, 25)), ("fig6c-post-error-erp", ("pc_a", "pe_a"), (-25, 25))):
        e = ST.anova(*(study.erp(s, cs, *l) for s in ("CTL", "ON"))); q[n] = e["group"][1], main_only(e)
    c, p, t, pv = topo("response"); q["fig4m-response-conflict-topography"] = pv[list(L).index("CP1")], mid_frontal(ADOPTED, (), False)
    q["fig6g-post-error-theta-disease-duration"] = (x := rho("ON", ADOPTED, "post_error", YRS))[1], cor(x)
    return q
first = near(); kept = study; study = other; second = near(); study = kept
print("p that decides (group effect; interaction for fig4j; CP1 between groups for fig4m; correlation for fig6g) and outcome:")
print(pd.DataFrame([(k, round(first[k][0], 4), first[k][1], round(second[k][0], 4), second[k][1]) for k in first], columns=["claim", "p Haswell", "outcome", "p Sandybridge", "outcome "]).to_string(index=False))
''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/singh-2018/reproduce_singh_2018.ipynb $TMPDIR/w/orig.ipynb
python3 $TMPDIR/w/edit_code.py && git diff --stat
cat > $TMPDIR/w/dev.py <<'E'
import sys,os,json,pickle,hashlib,io,contextlib,time,traceback
sys.path.insert(0,'entries/singh-2018')
T=os.environ['TMPDIR']+'/w/cache/'
if __name__=="__main__":
    os.makedirs(T,exist_ok=True); os.environ['MPLBACKEND']='agg'
    import simon as S
    real=S.run_all
    def cached(f,jobs,workers=4):
        ct=os.environ.get("OPENBLAS_CORETYPE"); key=lambda j:T+hashlib.md5(repr((f.__name__,j[0],j[2:],ct)).encode()).hexdigest()
        t=time.time()
        for k in range(0,len(jobs),8):
            todo=[j for j in jobs[k:k+8] if not os.path.exists(key(j))]
            if todo:
                for j,r in zip(todo,real(f,todo,workers)): pickle.dump(r,open(key(j),'wb'))
        print('cached',f.__name__,ct,len(jobs),round(time.time()-t),'s',file=sys.stderr,flush=True)
        return [pickle.load(open(key(j),'rb')) for j in jobs]
    S.run_all=cached
    if len(sys.argv)>1 and sys.argv[1]=='fill':
        files=S.list_files(); rf=S.list_files(S.REST_DATASET,S.REST_TAG)
        J=lambda s,k=0:(s,{a:b for a,b in files.items() if a.startswith(s)},False,k)
        st=sorted(k[:-8] for k in files if k.endswith("_eeg.fdt")); bad="sub-026/ses-02/eeg/sub-026_ses-02_task-SimonConflict"
        S.run_all(S.process_task,[J(s) for s in st]+[J(bad,92)])
        S.run_all(S.process_rest,[(s,{k:v for k,v in rf.items() if k.startswith(s)}) for s in sorted(k[:-8] for k in rf if k.endswith("_eeg.fdt"))],3); sys.exit()
    nb=json.load(open('entries/singh-2018/reproduce_singh_2018.ipynb')); g=dict(__name__="__main__"); out=open(T+'../dev.txt','w')
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code': continue
        b=io.StringIO(); t=time.time()
        try:
            with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),c['id'],'exec'),g)
        except Exception: b.write('ERROR '+traceback.format_exc()); print('ERROR',c['id'],traceback.format_exc()[-600:])
        out.write(f"\n##### {i} {c['id']} {time.time()-t:.0f}s\n{b.getvalue()}"); out.flush()
E
date -u; executed/singh-2018/.venv/bin/python $TMPDIR/w/dev.py fill; date -u
```

```
entries/singh-2018/reproduce_singh_2018.ipynb | 98 +++++++++++++++++++++++++--
 1 file changed, 94 insertions(+), 4 deletions(-)
Thu Dec 31 21:13:33 UTC 2026
cached process_task Haswell 85 961 s
cached process_rest Haswell 75 142 s
Thu Dec 31 21:31:57 UTC 2026
```

**Agent**

Both halves of the rest don't depend on each other, so I'll run them side by side: the second-routine cleaning, and the rest of the notebook from the cache.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('dev.py').read()
s=s.replace("    if len(sys.argv)>1 and sys.argv[1]=='fill':","""    if len(sys.argv)>1 and sys.argv[1]=='sandy':
        import study as Y
        files=S.list_files(); people=S.read_tsv(files,"participants.tsv").set_index("Original_ID"); st=Y.Study(people,[]); bad="sub-026/ses-02/eeg/sub-026_ses-02_task-SimonConflict"
        use=sorted({f"{people.loc[i,'participant_id']}/{st.session(i,s)}/eeg/{people.loc[i,'participant_id']}_{st.session(i,s)}_task-SimonConflict" for s in ("CTL","ON") for i in st.ids(s)}-{bad})
        os.environ["OPENBLAS_CORETYPE"]="Sandybridge"
        S.run_all(S.process_task,[(s,{a:b for a,b in files.items() if a.startswith(s)},False,0) for s in use],3); open(T+'../sandy.done','w'); sys.exit()
    if len(sys.argv)>1 and sys.argv[1]=='fill':""")
s=s.replace("        b=io.StringIO(); t=time.time()\n","        while c['id']=='c403' and not os.path.exists(T+'../sandy.done') and time.time()<T0+1500: time.sleep(2)\n        b=io.StringIO(); t=time.time()\n",1)
s=s.replace('if __name__=="__main__":','if __name__=="__main__":\n    T0=time.time()',1)
open('dev.py','w').write(s)
E
cd  V=executed/singh-2018/.venv/bin/python
date -u; ($V $TMPDIR/w/dev.py sandy > $TMPDIR/w/s.log 2>&1 &  $V $TMPDIR/w/dev.py; wait); date -u; tail -3 $TMPDIR/w/s.log
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/w/dev.txt').read()
B={m.split()[1]:m for m in t.split('\n##### ')[1:]}
for k in ('c400','c401','c054','c403'): print('#####',B[k][:3500])
for k,p in (('c013','above 2|below 2'),('c302','VEOG SD over|the others'),('c116','without a usable|Error trials'),('c164','Variant|^  [a-z_]+ +cond'),('c190','Over 16|adopted'),('c196','five seeds'),('c199','reprod')):
    print('#####',k); print('\n'.join(l[:700] for l in B[k].split('\n') if re.search(p,l))[:3500])
E
```

```
Thu Dec 31 21:32:13 UTC 2026
cached process_task Haswell 85 0 s
cached process_rest Haswell 75 0 s
cached process_task Sandybridge 55 0 s
Thu Dec 31 21:47:09 UTC 2026
cached process_task Sandybridge 55 894 s
##### 3 c400 0s
ds003509 1.0.0 against 1.1.0: 1806 and 1807 files; only in one: ['CHANGES'] ; content differs: ['dataset_description.json']
ds003490 1.0.0 against 1.1.0: 631 and 632 files; only in one: ['CHANGES'] ; content differs: ['dataset_description.json']

##### 11 c401 1s
246 to 481 s: 87 trials, 80 correct, 5 without a response; reaction times within 25 ms of the file: {'803_B1': '82 of 82', '803_B2': '2 of 82', '803_B3': '9 of 78', '803_B4': '82 of 82'}
833 to 1293 s: 164 trials, 61 correct, 85 without a response; reaction times within 25 ms of the file: {'803_B1': '12 of 43', '803_B2': '1 of 51', '803_B3': '9 of 40', '803_B4': '12 of 43'}
1680 to 1999 s: 105 trials, 80 correct, 6 without a response; reaction times within 25 ms of the file: {'803_B1': '2 of 81', '803_B2': '99 of 99', '803_B3': '10 of 77', '803_B4': '2 of 81'}
2139 to 2369 s: 83 trials, 80 correct, 1 without a response; reaction times within 25 ms of the file: {'803_B1': '10 of 82', '803_B2': '9 of 82', '803_B3': '82 of 82', '803_B4': '10 of 82'}

##### 64 c054 0s
spectrum of the average  veog     820 tsv    controls 138 (n=25) PD 307 (n=25)  t(48)=-1.88 p=0.066
spectrum of the average  veog     820 script controls 138 (n=25) PD 288 (n=25)  t(48)=-1.74 p=0.088
spectrum of the average  template 820 tsv    controls 139 (n=25) PD 307 (n=25)  t(48)=-1.88 p=0.066
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit_text.py <<'E'
import json
P='entries/singh-2018/reproduce_singh_2018.ipynb'
nb=json.load(open(P)); C={c['id']:c for c in nb['cells']}
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def add(i,t): put(i,src(i).rstrip('\n')+' '+t)
rep('c000',"by the\narchive's checksums.","by the\narchive's checksums (compared below the setup cell).")
rep('c300',"Its values are nearer the authors' own per person than those of the `template` rule, mostly in controls (shown under \"Data check\").","In controls its values are nearer the authors' own per person than those of the `template` rule. In patients the two rules are equally near (shown under \"Data check\"). It decides fig3j-cue-theta-lower-in-pd.")
rep('c300',"The dataset's own label, and the only one that gives the 14 patients ON first of the Methods.","The dataset's own label. It gives the 14 patients ON first of the Methods, and the laboratory's table in ds003490 (`PDDys_4BIDS.xlsx`) agrees with it. The two script files in ds003509 give 13.")
s=src('c014'); a=s.index('The exceptions are named'); b=s.index('Signals have the size')
put('c014',s[:a]+"The exceptions are the two half\nsessions under \"Problems in the data\", and session 1 of sub-004 (803). It has 301 correct responses, from three full blocks of 80 and one\nthat was broken off after 61. The table counts 3 blocks, as no test phase follows the broken one.\n"+s[b:])
s=src('c014'); a=s.index('The event times share')
put('c014',s[:a]+"""The event times share the clock of the EEG in the recordings where the difference between C3 and C4 before a press
separates left from right presses (t above 2), and labels shifted by one trial do not. That holds for 65 of 83 recordings. In
three more (sub-034, sub-036 and sub-040) the shifted labels separate them too, so the contrast does not settle it there.
For the 15 listed as "below 2" it is too weak to show it. These 18 are taken as they are.""")
s=src('c305'); a=s.index('Still, its values')
put('c305',s[:a]+"""In
controls its values are still the nearer ones to the authors' own (cue r = 0.988 against 0.872). In patients the two rules are equal within
0.002 in r and 0.01 dB, and the template rule is slightly the nearer one for the cue and the response ON. The difference in controls comes
mainly from 898, 900 and 906, in whom the VEOG rule removes two components and the template rule one, where the authors' list has two to
four. Where the VEOG rule misses a frontopolar component, region theta at Cz hardly changes.""")
add('c052',"Control 8070 has only 2 of 30 eyes closed epochs there; without this person p is 0.39.")
rep('c055',"The test is therefore inconclusive here","Log-transformed power, which is not the paper's test, gives p = 0.026 with patients higher. Without control 8070, whose recording has 2 of 30 eyes closed markers, p is 0.073. The test is therefore inconclusive here")
rep('c101',"(largest p = 0.35)","(the largest cluster has p = 0.35)")
rep('c113',"with p = 0.0495.","with p = 0.0495. Leaving out any one of 13 of the 28 controls changes the outcome, to partially reproduced for 12 of them, so it is very weak evidence against the paper.")
F="Participant 827, all of whose ON errors are lost in cleaning, and 824 have no error value and are filled in with the group mean; "
add('c117',F+"without them p is 0.0011.")
add('c120',F+"without them p is 0.031.")
add('c123',F+"without them the group effect has p = 0.032 and the outcome is the same.")
M="Participants 824 and 827, who have no error value ON, are left out of the maps (28 controls and 26 patients)."
add('c126',M)
add('c129',M+" In the region ANOVA they are filled in.")
add('c132',M)
rep('c158',"p = 0.084, and at best 0.058)","p = 0.084)")
rep('c158',"Three of four agree under all 16 readings.","The lowest p is 0.0511, with the template rule and the script's order for 820 (4 of 16 readings). By the rounding rule of the claims file's header that would count as found, but this criterion asks for p < 0.05. Three of four agree under all 16 readings.")
rep('c191',"With a range of 45 to 55% the claim is not reproduced.","Even with that range only 6 of 16 readings reproduce it, 9 do so partially and one does not. With a range of 45 to 55% none of the 16 does. The 27% of patients for errors lies below the binomial range, and only the mean of the two groups, 38%, which the criterion uses, is inside it.")
rep('c197',"Under four of five seeds the count is the same, and under one all seven meet it.","Under four of five seeds LASSO alone fails (59.4 to 61.8%), and under one all seven variants meet it.")
s=src('c198')
def r2(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r2("Participant 824 has no usable ON recording, and 827 no usable trial after an error ON medication.","Participant 824 has no usable ON recording, and 827 no usable error trial and no usable trial after an error ON medication.")
a=s.index("**Outcomes that rest on little.**"); b=s.index("**What was found about the data.**")
s=s[:a]+"""**Outcomes that rest on little.** One bad electrode of control 895 decides Figure 4M, and one that is at p = 0.0495 separates
it from a partial result; leaving out any one of 13 controls changes it. The way labels are permuted decides Figure 4G and 4H, the set
of epochs that is cleaned Figure 5E, the trial before Figure 6G, and the blink rule the group effect of Figure 3J. The single classifiers
of Figure 9 need the wider definition of chance, and then only 6 of 16 readings reproduce the claim; the combined classifier does so under 4 of 16. Figures 5C and
6C have a group effect at p = 0.048 and 0.0498. The numerics of the ICA are fixed to one set of processor routines. Another set moves
region theta by 0.0005 dB in the median and by up to 0.052 dB, and changes none of the seven outcomes near a limit that were repeated.

"""+s[b:]
r2("behaviour files are copies of another participant's or block's;","behaviour files are copies of others, one of them standing in for a block of patient 803 that the EEG shows was broken off;")
put('c198',s)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

def f(p,*prs):
    t=open(p).read()
    for a,b in prs: assert t.count(a)==1,(p,a,t.count(a)); t=t.replace(a,b)
    open(p,'w').write(t)
E='entries/singh-2018/'
f(E+'simon.py',("""  into differences of about 0.002 dB in region theta, enough to move a p-value across 0.05 when it lies
  there. The routines""","""  into differences in region theta of 0.0005 dB in the median and up to 0.05 dB in a condition of one
  recording (shown in the notebook), which can move a p-value that lies at 0.05. The routines"""))
f(E+'study.py',("""`ADOPTED` is the assumption used when readings disagree: the VEOG rule is the first the criterion
names and uses the recorded eye channel; 'fill' is what the paper's statistics scripts do; 'tsv' is
the dataset's own label, and the only one that gives the 14 patients ON first of the Methods.""","""`ADOPTED` is the assumption used when readings disagree: the VEOG rule is the first the criterion
names and uses the recorded eye channel; 'fill' is what the paper's statistics scripts do; 'tsv' is
the dataset's own label, gives the 14 patients ON first of the Methods, and agrees with the table
PDDys_4BIDS.xlsx of ds003490."""))
f(E+'entry.yaml',('runtime_minutes: 40','runtime_minutes: 25'),('runtime_minutes: 30','runtime_minutes: 15'))
t=open(E+'README.md').read(); a=t.index('Many outcomes rest on choices'); b=t.index('- `simon.py`: streaming')
t=t[:a]+"""Many outcomes rest on choices the paper leaves open, above all which ICA components are blinks and
how the unusable ON recording of participant 824 is replaced. Every reading is run. These outcomes rest on little:

- `fig4m-response-conflict-topography`: one bad electrode of one control, and one electrode at p = 0.0495.
- `fig4gh-response-conflict-controls-only`: the way labels are permuted.
- `fig5ef-error-no-interaction`: the set of epochs that is cleaned.
- `fig9-single-theta-classification`: a wide definition of chance, chosen after the results were seen. Even with it
  only 6 of 16 readings reproduce the claim.
- `fig9-combined-classification`: 4 of 16 readings reproduce it.
- `fig6g-post-error-theta-disease-duration`: which trial counts as the one before.
- `fig3j-cue-theta-lower-in-pd`: the blink rule.
- `fig5c-error-erp` and `fig6c-post-error-erp`: a group effect at p = 0.048 and 0.0498.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/singh-2018-01.yaml`](../../attempts/singh-2018-01.yaml).

Checks made on the data that passed: in 65 of 83 recordings the C3 minus C4 difference before the press
separates left from right presses and labels shifted by a trial do not, so the events share the EEG's clock. In
three more the shifted labels separate them too, and in 15 the contrast is too weak to tell; the notebook names both.
Region theta agrees with the authors' own values per person, which the dataset also holds. Group, sex, age and
medication agree between the two datasets.

- `reproduce_singh_2018.ipynb`: the analysis, about 25 minutes, most of it streaming and cleaning 84
  task and 75 resting recordings, and cleaning 55 of them again with other processor routines.
- `variant_script_epochs.ipynb`: the main tests again after cleaning with the script's wider set of
  epochs, about 15 minutes. It decides no outcome.
"""+t[b:]
open(E+'README.md','w').write(t)
E
python3 $TMPDIR/w/edit_text.py && git diff --stat
grep -n "—\|–\|\brather\b" entries/singh-2018/README.md entries/singh-2018/*.py | head
python3 - <<'E'
import json,re
o=json.load(open('entries/singh-2018/reproduce_singh_2018.ipynb'))
for c in o['cells']:
    s=''.join(c['source'])
    if c['id']>='c300' and '—' in s: print(c['id'],'dash')
    if re.search(r'\brather\b',s): print(c['id'],'rather')
E
python3 $TMPDIR/w/cells.py 100 202-204 >/dev/null; date -u
```

```
entries/singh-2018/README.md                  |  34 +++---
 entries/singh-2018/entry.yaml                 |   4 +-
 entries/singh-2018/reproduce_singh_2018.ipynb | 162 ++++++++++++++++++++------
 entries/singh-2018/simon.py                   |   4 +-
 entries/singh-2018/study.py                   |   3 +-
 5 files changed, 156 insertions(+), 51 deletions(-)
Thu Dec 31 21:47:53 UTC 2026
```

**Agent calls Bash**

```bash
sed -n 1212,1262p attempts/singh-2018-01.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/singh-2018-01.yaml'))
for o in d['outcomes']:
  if o['claim'] in ('fig6c-post-error-erp','fig6g-post-error-theta-disease-duration','visit-number-no-effect','no-correlation-updrs','figs1-itpc-reduced-to-responses'): print(o['claim'],o['notes'],o['deviations'][-3:])"; grep -n "ruamel\|safe_dump\|width" -r tools/*.py | head; python3 -c "import ruamel.yaml" ; python3 - <<'E'
import json,os,re
t=open(os.environ['TMPDIR']+'/w/dev.txt').read()
B={m.split()[1]:m for m in t.split('\n##### ')[1:]}
print(B['c197'] if 'c197' in B else '', [l for l in t.split('\n') if 'ERROR' in l]); print(B['c144'][-900:])
E
```

```
findings:
- kind: metadata_insufficient
  statement: The ON recording of participant 824 (sub-026, ses-02) has an unusable Cz for the first 92
    of its trials. The median SD within one second is 404 uV, against 2.6 uV in the participant's other
    session, and it settles afterwards. Cz is the electrode of the paper's analyses. The authors' scripts
    call the session bad, and nothing in the dataset's metadata does.
  severity: major
  notebook: reproduce_singh_2018.ipynb
  output: finding-824-cz
  versions:
  - 1.0.0
  - 1.1.0
- kind: metadata_error
  statement: The medication state of participant 820 (sub-022) is given two ways. participants.tsv says
    ON in session 1 and OFF in session 2; ONOFF.mat and PD_CONFLICT_VARS.xlsx, in the same dataset, say
    the reverse. The authors' values per participant fit the reverse order for the cue and the response,
    and the two sources split for errors. With participants.tsv 14 patients were ON first, as in the Methods.
    The data cannot settle which is right.
  severity: major
  notebook: reproduce_singh_2018.ipynb
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/record.py <<'E'
import yaml,re
P='attempts/singh-2018-01.yaml'
raw=open(P).read(); d=yaml.safe_load(raw)
assert yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True)==raw or print('format differs from safe_dump')
O={o['claim']:o for o in d['outcomes']}
def n(c,a,b): assert O[c]['notes'].count(a)==1,(c,a); O[c]['notes']=O[c]['notes'].replace(a,b)
def add(c,t): O[c]['notes']=O[c]['notes'].rstrip()+' '+t
def after(c,a,t): n(c,a,a+' '+t)
A='fig2a-rest-alpha-higher-in-pd'
add('fig2a-rest-theta-no-difference','Control 8070 has only 2 of 30 eyes closed epochs there; without this person p is 0.39.')
n(A,'The test is therefore inconclusive here',"Log-transformed power, which is not the paper's test, gives p = 0.026 with patients higher. Without control 8070, whose recording has 2 of 30 eyes closed markers, p is 0.073. The test is therefore inconclusive here")
n('fig4i-response-conflict-no-cluster','(largest p = 0.35)','(the largest cluster has p = 0.35)')
n('fig4m-response-conflict-topography','with p = 0.0495.','with p = 0.0495. Leaving out any one of 13 of the 28 controls changes the outcome, to partially reproduced for 12 of them, so it is very weak evidence against the paper.')
s=O['fig4m-response-conflict-topography']['notes']; k=s.index("The verifier's copy, computed")
O['fig4m-response-conflict-topography']['notes']=s[:k]+"With a second set of processor routines (Sandybridge) CP1 has p = 0.0470 and the outcome is the same. In round 1 the verifier gave partially reproduced, as its copy had more electrodes on the right, and in round 2 it agreed with this outcome."
F="Participant 827, all of whose ON errors are lost in cleaning, and 824 have no error value and are filled in with the group mean; "
M="Participants 824 and 827, who have no error value ON, are left out of the maps (28 controls and 26 patients)."
add('fig5f-error-theta',F+'without them p is 0.0011.')
add('fig5f-error-theta-lower-in-pd',F+'without them p is 0.031.')
add('fig5c-error-erp',F+'without them the group effect has p = 0.032 and the outcome is the same.')
add('fig5d-error-correct-theta-alpha-attenuated',M); add('fig5g-error-topography',M)
add('fig5ef-error-no-interaction',M+' In the region ANOVA they are filled in.')
n('fig7-off-condition-effects','p = 0.084, and at best 0.058)','p = 0.084)')
n('fig7-off-condition-effects','Three of four agree under all 16 readings.',"The lowest p is 0.0511, with the template rule and the script's order for 820 (4 of 16 readings). By the rounding rule of the claims file's header that would count as found, but this criterion asks for p < 0.05. Three of four agree under all 16 readings.")
add('fig8abc-no-medication-effect','Participants without a value ON (824, and 827 for errors) are filled in with the group mean. Without them the smallest p of the six effects is 0.13.')
add('fig8abc-condition-effects','Participants without a value ON (824, and 827 for errors) are filled in with the group mean. Without them the effect of errors has p = 0.070 and those of cue and response conflict p of 0.0002 or less.')
S='fig9-single-theta-classification'
n(S,'With a range of 45 to 55% the claim is not reproduced.','Even with that range only 6 of 16 readings reproduce it, 9 do so partially and one does not. With a range of 45 to 55% none of the 16 does. The 27% of patients for errors lies below the binomial range, and only the mean of the two groups, 38%, which the criterion uses, is inside it.')
R='figs2-classification-robust'
n(R,'Under four of five seeds the count is the same, and under one all seven meet it. LASSO reaches a mean within 10% only under one of the five seeds.','Under four of five seeds LASSO alone fails (59.4 to 61.8%), and under one all seven variants meet it.')
add('fig3j-cue-theta-lower-in-pd',"The VEOG rule is adopted as the first the criterion names. Its values are nearer the authors' own in controls only, and in patients the two rules are equally near.")

for o in d['outcomes']:
    out=[]
    for x in o.get('deviations',[]):
        a="its values are also the nearer ones to the authors' own per person, although"
        if a in x: x=x.replace(a,"in controls its values are also the nearer ones to the authors' own per person, while in patients the two rules are equally near, and")
        a='the only session table that also gives the 14 patients ON first of the Methods.'
        if a in x: x=x.replace(a,'which gives the 14 patients ON first of the Methods and agrees with the table PDDys_4BIDS.xlsx of ds003490.')
        out.append(x)
    if out: o['deviations']=out
OLD='Participant 827 has no usable trial after an error ON medication and is filled in with the group mean, as in the scripts.'
BOTH='Participant 827 has no usable error trial and no usable trial after an error ON medication. Both values are filled in with the group mean, as the scripts do for the trials after errors.'
ERR='Participant 827 has no usable error trial ON medication (four errors, none in a kept epoch) and is filled in with the group mean.'
MAP='Participant 827 has no usable error trial ON medication (four errors, none in a kept epoch) and is left out of the maps and electrode tests.'
def put(c,t):
    D=O[c]['deviations']
    if OLD in D: D[D.index(OLD)]=t
    else: D.append(t)
for c in ('fig7-off-group-effects','fig7-off-condition-effects','fig7-off-interactions','off-no-correlation-disease-duration'): O[c]['deviations'].remove(OLD)
for c in ('no-correlation-updrs','visit-number-no-effect','fig9-combined-classification',S,R): put(c,BOTH)
for c in ('fig5f-error-theta','fig5f-error-theta-lower-in-pd','fig5c-error-erp','fig8abc-no-medication-effect','fig8abc-condition-effects'): put(c,ERR)
for c in ('fig5d-error-correct-theta-alpha-attenuated','fig5g-error-topography'): put(c,MAP)
put('fig5ef-error-no-interaction',MAP+' In the ANOVA of region theta the group mean is filled in.')
put('figs1-itpc-reduced-to-responses','Participant 827 has no usable error trial and no usable trial after an error ON medication and is left out of those maps.')
for c in ('fig2a-rest-theta-no-difference',A,'fig9-combined-classification','fig9-alpha-classification',R):
    O[c]['deviations'].append('The resting recording of control 8070 in ds003490 has 2 eyes closed markers where the others have 30 or 60, and is used with the epochs it has.')

f=d['findings']
def g(i,a,b): assert f[i-1]['statement'].count(a)==1,(i,a); f[i-1]['statement']=f[i-1]['statement'].replace(a,b)
g(2,'With participants.tsv 14 patients were ON first, as in the Methods.','With participants.tsv 14 patients were ON first, as in the Methods, and the table PDDys_4BIDS.xlsx of ds003490 agrees with it.')
f[3]['statement']+=' In ds003490 the recording of control 8070 has 2 eyes closed markers where the others have 30 or 60.'
f[3]['versions']=['1.0.0','1.1.0']
g(5,'The EEG event files are not affected.',"The EEG events of the session match the reaction times of B1, B2 and B3 and hold no fourth full block, so 803_B4 is not a block of its own. One block of one person is affected, and the EEG events show it.")
g(17,'had no usable post-error trial ON','had no usable post-error trial ON (nor, in the cleaning used here, a usable error trial)')
g(20,'Its median SD within one second is above','In the first 10 s of the task its median SD within one second is above')
g(20,'Only the two recordings of sub-006 are lower, at 163 uV.','Over the whole recording the SD is above 1000 uV in 80 of the 83 recordings used, and lower in the two of sub-006 (166 and 165 uV) and in sub-051 (20 uV).')
f.append(dict(kind='data_missing',statement='Session 1 of patient 803 (sub-004, OFF) does not hold the four training blocks of the task. Its EEG has three full blocks of 80 correct responses and one that was broken off after 61, with 85 trials without a response, so 301 correct responses in place of 320. The metadata do not say so, and a fourth behaviour file, a copy of the first, makes the session look complete.',severity='minor',notebook='reproduce_singh_2018.ipynb',output='finding-803-blocks',versions=['1.0.0','1.1.0']))

SAME='Agrees. "For 54 of them this is the outcome I gave in round 1."'
q={}
q['fig4m-response-conflict-topography']=('"I now agree with not_reproduced." In round 1 it gave partially_reproduced, because its copy had more electrodes on the right. Cell 120 now prints five electrodes on each side, so only part 2 holds under the adopted reading. "The outcome is very weak evidence against the paper": CP1 decides it, at p=0.0495, the other 7 readings give partially_reproduced, without control 895 all 8 readings give reproduced, and leaving out any one of 13 of the 28 controls changes the outcome, which the Result does not say. It rests on the reader\'s readings of words, and says so. The 0.002 dB difference between processors is not printed anywhere, and the statements about the first run cannot be checked.','No change of outcome. The result and the notes now say that leaving out any one of 13 controls changes the outcome and that it is very weak evidence against the paper. The cleaning was repeated with a second set of processor routines and the difference is printed: a median of 0.0005 dB and at most 0.052 dB in region theta. It changes neither this outcome nor six others near a limit. The statement that processor differences had changed an outcome is not shown by any output and was removed from the notebook; the explanation given in the response of round 1 is therefore not established.')
q[S]=('The binomial range is justified and is disclosed as chosen after seeing the results. However, only 6 of 16 readings reproduce the claim even with that range, and 6 of 32 overall (cell 198). Neither the Result nor the notes say so. Error theta classifies 27% of patients correctly, which is below the binomial range. Only the mean of the two groups (38%) is at chance.','No change of outcome. The count per range is printed, and the result, the notes, the summary and the README give 6 of 16. The result says that the 27% lies below the range. The deviation on participant 827 now names the error value too.')
q['fig3j-cue-theta-lower-in-pd']=("The VEOG rule is reasonable as the first rule named. The second reason given is too general. In cell 22 the advantage is found in controls only. In patients the two rules are equal within 0.002 in r and 0.01 dB, and the template rule is slightly nearer for cue and response ON.","No change of outcome. The reason now says controls only, in the table of choices, after the comparison, in the notes and in the deviation of every claim that names the rule.")
q['fig4gh-response-conflict-controls-only']=('The swap within participants is stated and is the right choice for a paired test.','No change.')
W="They rest on the reader's readings of words, and say so."
q['fig3m-cue-conflict-topography']=(W,'No change.'); q['fig6f-post-error-topography']=(W,'No change.')
q['fig5g-error-topography']=(W+' Participant 827 also has no usable error trial ON and is left out of the maps of this claim, which does not list it as a deviation.','No change of outcome. The deviation is listed, and the result gives the numbers of people in the maps.')
q[R]=(W+' The notes say that LASSO reaches a mean within 10% only under one of the five seeds. Cell 204 prints only how many variants pass per seed, and does not say which one fails under the other seeds.','No change of outcome. The variants that fail are now printed for each seed. It is LASSO alone under four seeds (59.4 to 61.8%) and none under the fifth, so the statement holds.')
ST='Stated and reasonable.'
for c in ('fig6c-post-error-erp','fig6e-post-error-theta','fig6g-post-error-theta-disease-duration','no-correlation-updrs'): q[c]=(ST,'No change.')
q['fig6c-post-error-erp']=(ST+' The README should not say that three outcomes rest on less, as cell 206 lists more, among them p=0.0498 for this claim.','No change of outcome. The README now lists every outcome that rests on little.')
q['fig6g-post-error-theta-disease-duration']=(ST+' The README should name this claim among those that rest on less, for the trial before.','No change of outcome. The README names it.')
q['no-correlation-updrs']=(ST,'No change of outcome. The deviation on participant 827 now names the error value too.')
q['fig9-combined-classification']=(ST+' It gives its own count of readings.','No change of outcome. The deviation on participant 827 now names the error value too, and one on the resting markers of control 8070 was added.')
E8="Participant 827 also has no usable error trial ON. Cell 124 shows a fewest-kept count of 0. The error value is therefore filled in for this claim, which does not list it as a deviation."
q['fig5c-error-erp']=(ST+' '+E8+' The variants without missing participants keep the outcome (cell 130).','No change of outcome. The deviation is listed. The result gives the variant without participants 824 and 827 (group effect p = 0.032).')
for c,p in (('fig5f-error-theta','0.0011'),('fig5f-error-theta-lower-in-pd','0.031')): q[c]=(E8+' The variants without missing participants keep the outcome (cell 124).',f'No change of outcome. The deviation is listed, the errors made and kept are printed, and the result gives the variant without participants 824 and 827 (p = {p}).')
q['fig5d-error-correct-theta-alpha-attenuated']=('Participant 827 also has no usable error trial ON and is left out of the maps of this claim, which does not list it as a deviation. The error maps have n=26 (cell 133).','No change of outcome. The deviation is listed, and the result gives the numbers of people in the maps.')
q['fig5ef-error-no-interaction']=('The point of round 1 on the cleaning set is resolved: all readings and seeds are run, with matched samples, and "the epochs that are cleaned decide it, not the sample". Participant 827 has no usable error trial ON, is filled in for the ANOVA and is left out of the maps, which this claim does not list as a deviation.','No change of outcome. The deviation is listed, and the result says how the participant enters each test.')
for c in ('fig8abc-no-medication-effect','fig8abc-condition-effects'): q[c]=(E8,'No change of outcome. The deviation is listed. The ANOVAs without participants 824 and 827 are now printed, and the outcome stays the same.')
q['fig7-off-condition-effects']=('The Result says "at best 0.058" for errors. The lowest p is 0.0511, with the template rule and the script\'s order for 820 (cells 162 and 165), in 4 of the 16 readings; 0.058 is the lowest with the VEOG rule only. By the header\'s rounding rule, 0.0511 would count as found. The code uses the criterion\'s "p < 0.05", so the outcome stands, but the text should say this.',"No change of outcome. The result and the notes give 0.0511, its readings, and why the criterion's limit decides. The deviation on participant 827 was removed here and from the other claims on patients OFF medication, as this person has values OFF.")
for c in ('fig7-off-group-effects','fig7-off-interactions','off-no-correlation-disease-duration'): q[c]=(SAME,'No change of outcome. The deviation on participant 827 was removed, as this person has values OFF medication.')
q['fig4i-response-conflict-no-cluster']=('"(largest p = 0.35)" should read "the largest cluster has p = 0.35". Other readings run from 0.27 to 0.57.','No change of outcome. The wording is corrected.')
q[A]=("Resting alpha is now called inconclusive (point 6 resolved). Log-transformed power gives p=0.026 with PD higher (cell 62). It is not the paper's test, but it supports calling the result inconclusive.",'No change of outcome. The result and the notes give the log-transformed test. The test without control 8070, whose recording has 2 eyes closed markers, was added (p = 0.073).')
q['fig2a-rest-theta-no-difference']=('The resting recording of control 8070 has 2 eyes-closed markers where others have 30 (cell 8). This appears in no note, deviation or finding.','No change of outcome. It is now a deviation of every claim that uses resting data and is part of finding 4. Without this person p is 0.39.')
q['fig2b-baseline-alpha-differs']=('The baseline over all cleaned epochs is resolved. Alpha is not significant there (p=0.10) and the notes say so.','No change.')
q['fig9-alpha-classification']=('The orientation of sensitivity is resolved. Under (b), all three classifier claims keep their outcomes with the main seed.','No change of outcome. A deviation on the resting markers of control 8070 was added.')
q['visit-number-no-effect']=('The reason for pooling the error is resolved.','No change of outcome. The deviation on participant 827 now names the error value too.')
res=[]
for o in d['outcomes']:
    a,b=q.pop(o['claim'],(SAME,'No change.')); res.append(dict(claim=o['claim'],agrees=True,outcome=o['outcome'],reason=a,response=b))
assert not q,q
assert len(res)==55
rnd=dict(date='2026-12-31',kind='agent',by=d['verifications'][0]['by'],reviewed="""Round 2. The full executed notebooks of the first revision with their conclusions and summary, the helper modules, the claims file, the attempt record and the README, with the paper. Report in transcripts/singh-2018/verifier-2-report.md. Cell numbers in the reasons are those of the notebooks it read, and cells were added since. It agreed with all 55 outcomes and found no misreading in the claims file that changes an outcome, so no question to a reader was added and no change of outcome is proposed. It found that no finding is rated critical. Points on single claims are answered under each. On the others, participants.tsv is no longer called the only table that gives 14 patients ON first, as PDDys_4BIDS.xlsx of ds003490 does too and is now cited. The finding on the VEOG says that its survey covers 10 s per recording, and gives the SD over whole recordings, which is also low in sub-051. The README says that shifted labels also separate left from right presses in some recordings; 65 of 83 recordings pass the clock check in full, three pass it with both labels and 15 do not reach the limit. The run times in the README were corrected. The comparison of versions 1.0.0 and 1.1.0 by checksum is printed. That the EEG events are not affected by the copied behaviour files is now shown. The events of patient 803's session 1 match the reaction times of B1, B2 and B3 and hold a block broken off after 61 correct responses, which explains the 301 correct responses and is the last finding. The event timing of the recordings that do not pass the clock check stays open, as the files hold nothing else to test it with.""",results=res,
 findings=[dict(finding=5,agrees=True,reason='Not rated critical, but reconsidered. The output shows that 803_B4 is byte-identical to 803_B1. "That is one block deposited as two, with nothing in the files to say so, which fits the definition of critical for anyone using the BEH files." The effect is limited to one block of one person, and the EEG events are a separate source, so "major is defensible. The record should give that reason."',response='Kept as major. The statement now gives the reason. One block of one person is affected, and the EEG events of the session, which hold no fourth full block, show it.')])
d['verifications'].append(rnd)
t=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True); assert '—' not in t
print(re.findall(r'.{30}\brather\b.{20}',t)); open(P,'w').write(t)
E
cp attempts/singh-2018-01.yaml $TMPDIR/w/rec_orig.yaml
python3 $TMPDIR/w/record.py && git diff --stat && python3 tools/entry.py check entries/singh-2018 | tail -15
grep -n "without a value and filled in" $TMPDIR/w/dev.txt; date -u
```

```
[]
 attempts/singh-2018-01.yaml                   | 1001 +++++++++++++++++++------
 entries/singh-2018/README.md                  |   34 +-
 entries/singh-2018/entry.yaml                 |    4 +-
 entries/singh-2018/reproduce_singh_2018.ipynb |  162 +++-
 entries/singh-2018/simon.py                   |    4 +-
 entries/singh-2018/study.py                   |    3 +-
 6 files changed, 915 insertions(+), 293 deletions(-)
0 error(s)
1198:  without a value and filled in: [824, 827]; variant without them, n = 26: rho=0.377 p=0.0579 ; script's baseline: rho=0.344 p=0.0726
1425:  without a value and filled in: []; variant without them, n = 28: rho=-0.257 p=0.1859 ; script's baseline: rho=-0.257 p=0.1859
Thu Dec 31 21:49:18 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
P='entries/singh-2018/reproduce_singh_2018.ipynb'
nb=json.load(open(P)); L=nb['cells']
k=[i for i,c in enumerate(L) if c['metadata'].get('tags')==['claim:fig8abc-no-medication-effect']][0]
j=[i for i,c in enumerate(L) if c['metadata'].get('tags')==['claim:fig8abc-condition-effects']][0]
T="Participants without a value ON (824, and 827 for errors) are filled in with the group mean. "
for i,t in ((k+1,T+"Without them the smallest p of the six effects is 0.13."),(j+1,T+"Without them (table under the claim before) the effect of errors has p = 0.070 and those of cue and response conflict p of 0.0002 or less.")):
    s=''.join(L[i]['source']); assert s.startswith('**Result'),s[:60]; L[i]['source']=(s.rstrip('\n')+' '+t).splitlines(keepends=True); print(s[-200:])
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
date -u; python3 tools/entry.py all entries/singh-2018 2>&1 | tail -25; date -u; cat executed/singh-2018/result.json
```

```
ith medication within participants, the sounder test, the interaction of medication and cue conflict has p = 0.032, a larger conflict effect ON than OFF, so the absence is less sure for that contrast.
is higher on incongruent trials after the cue and around the response (p of 0.0001 or less for both under the adopted reading), and the effect of errors is not found (p = 0.091), under all 8 readings.
Thu Dec 31 21:49:28 UTC 2026
Installed kernelspec registry-singh-2018 in executed/singh-2018/.venv/share/jupyter/kernels/registry-singh-2018
0 error(s)
pass  reproduce_singh_2018.ipynb  (1893 s)
pass  variant_script_epochs.ipynb  (987 s)
Thu Dec 31 22:37:47 UTC 2026
{
 "entry": "singh-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_singh_2018.ipynb",
   "ok": true,
   "seconds": 1893,
   "error": null
  },
  {
   "notebook": "variant_script_epochs.ipynb",
[... 6 more lines not kept]
```

**Agent**

Both notebooks pass. Next I check the clean run's numbers against the dev run and the text, and see whether the stamp covers the README, since the run took 32 and 16 minutes.

**Agent calls Bash**

```bash
grep -n "stamp\|README" tools/entry.py | head -30; python3 - <<'E'
import json,os,re,yaml
e=json.load(open('executed/singh-2018/reproduce_singh_2018.ipynb'))
t=open(os.environ['TMPDIR']+'/w/dev.txt').read()
B={m.split()[1]:m.split('\n',1)[1] for m in t.split('\n##### ')[1:]}
for i,c in enumerate(e['cells']):
    if c['cell_type']!='code': continue
    o=''.join(''.join(x.get('text','')) for x in c['outputs'])
    a=[l.rstrip() for l in o.split('\n') if l.strip()]; b=[l.rstrip() for l in B[c['id']].split('\n') if l.strip()]
    if a!=b: print(i,c['id'],[ (x[:260],y[:260]) for x,y in zip(a,b) if x!=y][:2],len(a),len(b))
    if c['id'] in ('c403',): print(o)
    if c['id']=='c199': S=dict(re.findall(r'^(\S+) +(reproduced|partially_reproduced|not_reproduced)$',o,re.M))
d=yaml.safe_load(open('attempts/singh-2018-01.yaml'))
print(len(S),all(S[o['claim']]==o['outcome'] for o in d['outcomes']))
v0=yaml.safe_load(open(os.environ['TMPDIR']+'/w/rec_orig.yaml'))
print('outcomes unchanged',[o['outcome'] for o in d['outcomes']]==[o['outcome'] for o in v0['outcomes']])
# every Result sentence in the notes
N={o['claim']:' '.join(o['notes'].split()) for o in d['outcomes']}; tag=None
for c in e['cells']:
    g=[x[6:] for x in c['metadata'].get('tags',[]) if x.startswith('claim:')]
    if g: tag=g[0]
    s=' '.join(''.join(c['source']).split())
    if s.startswith('**Result'):
        body=s.split('** ',1)[1]
        for q in re.split(r'(?<=[.)]) (?=[A-Z])',body):
            if q not in N[tag]: print('NOT IN NOTES',tag,q[:200])
w=json.load(open('executed/singh-2018/variant_script_epochs.ipynb')); o=''.join(''.join(''.join(x.get('text','')) for x in c.get('outputs',[])) for c in w['cells'])
old=open(os.environ['TMPDIR']+'/w/variant_script_epochs.txt').read()
print('variant lines new:',[l for l in o.split('\n') if l.strip() and l not in old])
E
```

```
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
375:                                    f"to the notebook and the README, and remove it from `findings`")
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
15 c011 [('Simon task: 84 recordings in 13.5 min', 'Simon task: 84 recordings in 0.0 min'), ('Rest: 75 recordings in 2.0 min', 'Rest: 75 recordings in 0.0 min')] 2 2
55 recordings, region theta at Cz in 8 conditions, difference between the two sets: median 0.0005 dB, 95th percentile 0.020, largest 0.052
p that decides (group effect; interaction for fig4j; CP1 between groups for fig4m; correlation for fig6g) and outcome:
                                  claim  p Haswell              outcome  p Sandybridge             outcome 
            fig3j-cue-theta-lower-in-pd     0.0410           reproduced         0.0403           reproduced
    fig4j-response-conflict-interaction     0.0438           reproduced         0.0434           reproduced
          fig5f-error-theta-lower-in-pd     0.0298           reproduced         0.0296           reproduced
[... 10 more lines not kept]
```

**Agent**

Every printed number matches the text, and all 55 outcomes are unchanged. Only the stated run times are off, so I'm checking whether correcting them would invalidate the stamp.

**Agent calls Bash**

```bash
grep -n -A22 "def entry_hash" -r tools/*.py | head -45; sed -i 's/about 25 minutes, most/about 30 minutes, most/' entries/singh-2018/README.md; grep -n "about 30 min\|about 15 min" entries/singh-2018/README.md; python3 - <<'E'
import sys; sys.path.insert(0,'tools')
import entry, json, pathlib
h=entry.entry_hash(pathlib.Path('entries/singh-2018')); print(h==json.load(open('executed/singh-2018/.clean-run.json'))['hash'])
E
python3 tools/entry.py check entries/singh-2018 | tail -3; python3 tools/claims_check.py 2>&1 | tail -2; python3 -c "
import json;print(sum(bool(c.get('outputs')) for p in ('reproduce_singh_2018','variant_script_epochs') for c in json.load(open(f'entries/singh-2018/{p}.ipynb'))['cells']),'cells with outputs in the entry')"; git status --short | grep -v '^??'; git diff --stat -- claims questions
```

```
tools/entry.py:601:def entry_hash(entry_dir: Path) -> str:
tools/entry.py-602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
tools/entry.py-603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
tools/entry.py-604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
tools/entry.py-605-    import hashlib
tools/entry.py-606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
tools/entry.py-607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
tools/entry.py-608-        rel = path.relative_to(entry_dir)
tools/entry.py-609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
tools/entry.py-610-            continue
tools/entry.py-611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
tools/entry.py-612-    return h.hexdigest()
tools/entry.py-613-
tools/entry.py-614-
tools/entry.py-615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
tools/entry.py-616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
tools/entry.py-617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
tools/entry.py-618-    try:
tools/entry.py-619-        stamp = json.loads((output_dir / STAMP).read_text())
tools/entry.py-620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 25/runtime_minutes: 30/' entries/singh-2018/entry.yaml; git diff entries/singh-2018/entry.yaml | grep '^[+-]'; python3 tools/entry.py check entries/singh-2018 | tail -2; python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/singh-2018-01.yaml')); r=d['verifications'][1]
print(len(d['verifications']),len(r['results']),all(x['agrees'] for x in r['results']),len(d['findings']),any('proposed' in o for o in d['outcomes']))
E
date -u
```

```
--- a/entries/singh-2018/entry.yaml
+++ b/entries/singh-2018/entry.yaml
-  runtime_minutes: 40
+  runtime_minutes: 30
-  runtime_minutes: 30
+  runtime_minutes: 15
0 error(s)
2 55 True 21 False
Thu Dec 31 22:38:38 UTC 2026
```

**Agent**

The round-2 revision is done. No outcome changed: 43 claims are reproduced, 7 partially reproduced, 5 not reproduced and 0 blocked. The verifier agreed with all 55, so nothing is under `proposed`, and it found no misreading in the claims file that needed a question to a reader.

I re-ran both notebooks in full from a clean environment and they passed (32 and 16 minutes). The conclusions match the new numbers, and `entry.py check` gives 0 errors. Nothing is committed.

## Corrected
- **`fig7-off-condition-effects`:** the lowest p for errors is 0.0511, not 0.058. The text now says why the criterion's limit still decides.
- **`fig9-single-theta-classification`:** the result now says that only 6 of 16 readings reproduce it, even with the wide definition of chance.
- **`fig4m-response-conflict-topography`:** the result now says that leaving out any one of 13 controls changes the outcome.
- **Blink rule:** its advantage over the other rule is now stated for controls only.
- **Participant 827:** the missing error value ON medication is now listed for the Figure 5 and Figure 8A to 8C claims. I removed this deviation from four claims about patients OFF medication, where it did not apply.
- **Smaller points:** I also fixed the wording on participant 820, the VEOG finding, the `fig4i` result, and the README's timing check, run times and list of fragile outcomes.

## Added
- **Processor routines:** cleaning 55 recordings with a second set of routines moves region theta by at most 0.052 dB. None of the seven near-limit outcomes I repeated changes. My earlier statement that such differences had flipped an outcome is not supported, so I removed it, and the record says so.
- **Patient 803, session 1:** the EEG holds three full blocks and one broken off after 61 correct responses. This explains the count of 301 and is a new minor finding.
- **Finding 5 (copied behaviour files):** it stays `major`, now with the reason.
- **Other outputs:** the notebook now prints the version comparison by checksum, resting tests without control 8070, Figure 8 tests without the filled-in participants, and which classifier variants fail per seed.

## Not done
- **Event timing:** it stays unconfirmed in 18 of 83 recordings: the 15 already named, plus three where shifted labels also separate the presses. The files offer no other test.
- **Run times:** I corrected them in `README.md` and `entry.yaml` after the final run. The notebooks and helpers are unchanged since then, but the next `entry.py run` will execute everything again.

## End of run

42 turns, 92 minutes, $3.47 at API prices, result: success.
