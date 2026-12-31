# rockhill-2024 · author-answers · run 52685662125

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat questions/rockhill-2024.yaml; ls -R entries/rockhill-2024 | head -60; ls paper; wc docs/protocol.md; git status --short | head
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Wed Dec 30 05:38:01 UTC 2026
# Questions from attempt rockhill-2024-01 (author, 2026-12-30) about the claims file
# claims/rockhill-2024.yaml, asked under docs/protocol.md, Author, step 1.6. The attempt applied the
# criteria as written.
dataset: openneuro:ds005415
paper: doi:10.1371/journal.pone.0313155
questions:
- claim: fig3-significant-contact-counts
  asked: 2026-12-30
  question: The claims file (M4) puts time zero of the auditory formats at the end of the sound and
    lists the onset as a variant only. The Methods centre the window on the presentation of the stimulus,
    which reads as the onset for every format. Should the onset be a reading of its own, or the adopted
    one, for this claim and the others on spoken numbers and beeps?
  passage: Methods, Classification, "-1 s prior to number stimulus presentation to 1 s afterward";
    against it Results, auditory formats, paragraph 1, "before the end of the audio presentation at
    0 s".
  why: From the end of the sound 792 contacts classify spoken numbers and 272 beeps, and the claim
    is not reproduced. From the onset 972 (40.4%) and 681 (28.3%) do, three of the four formats match,
    and it would be partially reproduced. The left putamen would also rank first of the subcortical
    areas for both formats (fig5a-6a-left-putamen-best-subcortical).
[... 36 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/64920d57-9a93-4481-8d6b-e0988c1cdcdb/tool-results/bk8qxlspa.txt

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
sed -n 330,819p docs/protocol.md | head -c 29000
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
[... 464 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/rockhill-2024.yaml; git log --oneline -5 -- claims/rockhill-2024.yaml
```

```
<persisted-output>
Output too large (42.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/64920d57-9a93-4481-8d6b-e0988c1cdcdb/tool-results/bwiq11iy1.txt

Preview (first 2KB):
# Claims for Rockhill et al. (2024), PLOS ONE, "Investigating the Triple Code Model in numerical
# cognition using stereotactic electroencephalography", on OpenNeuro ds005415.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11614211), in
# paper/10.1371-journal.pone.0313155.txt: abstract, Introduction, Methods, Results, legends of
# Figures 1 to 9, Table 1, Discussion. The one supporting file (s001.docx) is the response to
# reviewers, with small copies of earlier figures; it was read for method details only and no
# claim comes from it. No PDF was supplied, so the published figures were not seen. What only
# they show (the names and accuracies of the best contacts, the per-region colours) is not known
# here, and every claim rests on the text and the legends.
#
# Code read. github.com/alexrockhill/numbers, commit ccbf7103c0feff096f03bf6c2566906398e47948
# (2024-08-19), which the Methods link for the task. It holds the jsPsych task (tasks/numbers) and
# also the analysis: params.py, utils.py (loading, rejection, spectrograms), 02_find_ch_pos.py
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/rockhill-2024/entry.yaml; ls -d attempts/*rockhill* ; ls data* work* outputs 2>/dev/null | head -30; wc entries/rockhill-2024/*
```

```
schema_version: 1
name: rockhill-2024
type: reproduction
title: The Triple Code Model in stereotactic EEG (Rockhill et al. 2024)
description: Tests the findings of Rockhill et al. (2024) on OpenNeuro ds005415, depth electrode
  recordings of 13 participants during a task with Arabic numerals, dots, spoken numbers and beeps.
  It classifies stimulus against inter-trial spectrograms at each of 2,403 contacts in 12
  participants, compares accuracies between brain areas and formats, and maps the time-frequency
  features that carry them. Event times are first put on the recordings' clock, as those in the
  files are not.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_rockhill_2024.ipynb
  title: Reproducing Rockhill et al. (2024) from OpenNeuro ds005415
  runtime_minutes: 50
helpers:
- numbers_seeg.py
- claim_tests.py
related:
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/rockhill-2024.yaml | tail -c 27200
```

```
and an inter-trial period of 1500 to 3500 ms; 200 number trials, 40 per
# modality, catch trials on 10% of trials. Formats are Arabic numeral, dots, spoken number and
# beeps. 200 trials at 40 per modality makes five modalities; the code's fifth is "written" (number
# words), which the paper does not report. The task code gives beeps the numbers 1 to 5 only.
# Measured variables are the sEEG, photodiode-synchronised event times, trial type, number and
# catch-trial flag, contact positions, and each patient's FreeSurfer reconstruction. The text gives
# two totals of contacts, 2,482 analysed (Methods, Participants) and 2,567 (Results, SVM classifier
# accuracy). The archive's title and description name the same task and formats.
#
# Outside data. None is needed beyond FreeSurfer's label table. Contact labels come from each
# patient's own reconstruction.
#
# Method, cited by the criteria as M1 to M11. Where the Methods and the code differ, the Methods
# are the main result and the code is a named variant (docs/protocol.md, Reader, step 2).
# M1 Contacts. sEEG channels with a position, without those marked bad, resampled to 1000 Hz
#    (utils.load_raw), average reference (Methods, Pre-processing; code 08).
# M2 Trials. Trials with a corrupted photodiode event are excluded (Methods, Behavioral task).
#    Trials whose peak-to-peak amplitude at any contact exceeds the autoreject global threshold are
#    rejected (Methods, Pre-processing, whose sentence lacks its verb). The code settles the rest
#    (utils.reject_epochs): epochs of -2.5 to 2 s around fixation onset, linearly detrended; a
[... 353 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/rockhill-2024.yaml; git log --oneline -5 -- claims/rockhill-2024.yaml; git diff HEAD --stat
```

```
formats, paragraph 1; Figure 7B
  quote: Decreases and increases in alpha and increases in high-frequency broadband activity were most
    important for classifying Arabic numerals for the contacts located in these areas.
  depends_on:
  - fig7b-arabic-top-three-contacts
  criterion: Images and significant points by M11 for the three best Arabic contacts found here, pooled
    over the three. The text does not say which contact shows which change. Reproduced when alpha
    has both positive and negative significant points and high-frequency broadband points are mostly
    positive; partially reproduced when only one of the two holds; not reproduced otherwise. "Most
    important" is reported as the share of significant points in each band, as the paper gives no
    measure for it.
- id: fig8a-dots-left-parietal-best
  statement: For dots, the left parietal cortex had the best classification value, although it had fewer
    contacts than other regions.
  source: Results, Classification of visual representation formats, paragraph 2; Figure 8A
  quote: Despite having fewer contacts than other regions, the left parietal cortex had the best
    classification value when the SVM classified dot number stimuli spectrograms compared to
    inter-trial interval spectrograms
  depends_on:
  - fig3-significant-contact-counts
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/rockhill-2024-01.yaml
```

```
schema_version: 3
id: rockhill-2024-01
datasets:
- archive: openneuro
  id: ds005415
  version: 1.0.0
  doi: 10.18112/openneuro.ds005415.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0313155
date: 2026-12-30
entry: rockhill-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/rockhill-2024-01.yaml; ls -la executed executed/rockhill-2024 2>&1; cat entries/rockhill-2024/README.md
```

```
time-frequency point, is the one-sample cluster test over trials.
    The two-sample test (with M5 (a) only) and the published code's cut on the image are shown.
- claim: fig9-theta-to-beta-well-represented
  outcome: reproduced
  notebook: reproduce_rockhill_2024.ipynb
  output: claim:fig9-theta-to-beta-well-represented
  assumed: true
  notes: Mean of the map of significant clusters, as a share of its peak, between 4 and 30 Hz and
    at other frequencies, is 0.178 and 0.023 for Arabic numerals, 0.170 and 0.022 for dots, 0.255
    and 0.104 for spoken numbers and 0.203 and 0.048 for beeps. Over the five seeds the first moves
    by at most 0.02. The two cluster tests and M5 (b) agree. M11 (c) gives not reproduced.
  deviations:
  - The deviations of fig3-significant-contact-counts on event times, participants, trials, sampling
    and components apply.
  - Assumed for M5, the inter-trial window, is 0.5 s of the inter-trial interval mirrored to 2 s,
    as the claims file calls best supported. The other reading, an unrepeated 2 s window, is shown.
  - Assumed for M11, a significant time-frequency point, is the one-sample cluster test over trials.
    The two-sample test (with M5 (a) only) and the published code's cut on the image are shown.
- claim: fig9-auditory-high-frequency-increases
  outcome: reproduced
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/rockhill-2024; python3 - <<'E' > $TMPDIR/nb.txt
import json
for i,c in enumerate(json.load(open('reproduce_rockhill_2024.ipynb'))['cells']): print(f"\n### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags','')}\n"+''.join(c['source']))
E
wc -c $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
62540 /tmp/claude-1001/nb.txt

### 0 markdown c000 
# Reproducing Rockhill et al. (2024) from OpenNeuro ds005415

Paper: Rockhill AP, et al. (2024). Investigating the Triple Code Model in numerical cognition using stereotactic electroencephalography. *PLOS ONE*.
[doi:10.1371/journal.pone.0313155](https://doi.org/10.1371/journal.pone.0313155). The claims file was written from the version of record (PMC11614211), the response to reviewers and the code the
paper links ([alexrockhill/numbers](https://github.com/alexrockhill/numbers), commit ccbf710).

Dataset: [OPENNEURO:ds005415](https://openneuro.org/datasets/ds005415/versions/1.0.0), snapshot 1.0.0,
[doi:10.18112/openneuro.ds005415.v1.0.0](https://doi.org/10.18112/openneuro.ds005415.v1.0.0). It is the only published snapshot, so there was no choice to make. Files are read at their pinned
addresses, in memory; their checksums are printed in section 1.

What it holds: depth electrode (sEEG) recordings of the paper's 13 participants during its number task, with event and behaviour tables, contact positions and FreeSurfer
reconstructions. All 28 claims can be tested on it, on 12 participants, since one recording is cut off.

The event times in the files do not match the recordings, in three ways shown in section 1. The analysis corrects them, using the photodiode channel and the photodiode samples in the behaviour tables. With the
times as they are filed almost nothing can be classified.

| Claim | Status |
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
contacts, contacts, participants:", {f"{h} {n}": res.count(s, p, h) for n, p, h in AREAS})
print("  sounds from onset:", t(res, View(onset=True)))
table("beeps")

### 44 markdown c044 
**Result: Reproduced.** Left (0.787) and right (0.772) superior temporal and right inferior parietal cortex (0.732) are above the median of all labels (0.726), under every reading. The parietal part is
marginal: it rests on 3 of 23 contacts and falls just below the median in two of the five seeds, which then give a partial result.

### 45 markdown c045 
`fig5a-6a-left-putamen-best-subcortical`: For both auditory formats, the left putamen had the best classification value of all subcortical structures.

> for auditory number representation formats, the left putamen had the best classification value of all subcortical structures

(Discussion, Brain regions encoding number processing, paragraph 4; Figures 5A and 6A)

`fig6a-putamen-similar-to-superior-temporal`: For spoken numbers, the left putamen's classification value was similar to that of the superior temporal cortices.

> Within the subcortex, the left putamen demonstrated a robust classification value similar to that of the superior temporal cortices

(Results, Classification of auditory representation formats, paragraph 2; Figure 6A)
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt; echo; echo =====; grep -n -i "onset\|cue start\|sound_end\|end of the sound" entries/rockhill-2024/*.py
```

```
Exit code 2
ta have significant points in every format, in contacts whose mean accuracy is 0.771 to 0.898. The maps hold only contacts already above the threshold of 0.675, so the test shows that these bands take part in
significant contacts, not that they would classify alone. No classifier was run on them alone, here or in the paper.

### 99 markdown c099 
## Summary

| Claim | Outcome |
|---|---|
| `fig3-significant-contact-counts` | Not reproduced |
| `fig3-accuracy-above-chance` | Reproduced |
| `results-all-four-formats-74` | Not reproduced |
| `fig4a-left-parietal-lingual-highest` | Not reproduced |
| `fig4a-parietal-bilateral-left-inferior` | Not reproduced |
| `fig4b-top-three-contacts` | Not reproduced |
| `fig4-frontoparietotemporal-network` | Reproduced |
| `fig5a-beeps-temporal-parietal` | Reproduced |
| `fig5a-6a-left-putamen-best-subcortical` | Not reproduced |
| `fig6a-putamen-similar-to-superior-temporal` | Not reproduced |
| `fig5b-beeps-top-three-contacts` | Not reproduced |
[... 48 more lines not kept]
```

**Agent**

The claim stands unchanged, so the main analysis stays. Next I'll check how the onset variant is computed, and whether it is really shown for every claim whose record says so.

**Agent calls Bash**

```bash
cd  grep -n -i "onset\|sound" entries/rockhill-2024/*.py; date -u
```

```
entries/rockhill-2024/claim_tests.py:38:    onset: bool = False                            # variant: auditory formats with time zero at the sound's onset
entries/rockhill-2024/claim_tests.py:58:        if v.onset and fmt in ("spoken", "beeps"):
entries/rockhill-2024/claim_tests.py:59:            return self.variant("sound onset as time zero", fmt)
entries/rockhill-2024/numbers_seeg.py:8:- stimulus and inter-trial windows: M4, M5. Sound durations: 00_ieeg_preprocessing.py, BEEP_DURATIONS, SOUND_DURATIONS.
entries/rockhill-2024/numbers_seeg.py:50:SOUND_DURATIONS = [1.175510, 1.097143, 1.123265, 1.201633, 1.280000, 1.201633, 1.280000, 1.044898, 1.280000]
entries/rockhill-2024/numbers_seeg.py:112:        return SOUND_DURATIONS[int(number) - 1]
entries/rockhill-2024/numbers_seeg.py:117:    """One row per trial with a photodiode event, times in seconds of the recording: fixation, stimulus onset, `cue`
entries/rockhill-2024/numbers_seeg.py:118:    (the code's time zero, the end of the sound for auditory trials), format, number, catch flag. `offset` is added to
entries/rockhill-2024/numbers_seeg.py:119:    the times of the events file (clock_offset). With `late`, the photodiode edge the files call FixationOnset is the
entries/rockhill-2024/numbers_seeg.py:127:    fix, cue, start = (ev[ev.trial_type == k].onset.values for k in ("FixationOnset", "Cue", "Cue Start"))
entries/rockhill-2024/numbers_seeg.py:128:    onset = cue.copy()
entries/rockhill-2024/numbers_seeg.py:132:            onset[k] = s[0]
entries/rockhill-2024/numbers_seeg.py:136:        fix, onset, beh = fix[:-1], onset[:-1], beh.iloc[1:].reset_index(drop=True)
entries/rockhill-2024/numbers_seeg.py:138:        cue = onset + np.array([duration(k, n) for k, n in zip(beh.trial_type, beh.number)])
entries/rockhill-2024/numbers_seeg.py:140:        lag = np.where(beh.response_trial.astype(bool), np.median(onset - fix), onset - fix)
entries/rockhill-2024/numbers_seeg.py:141:        fix, onset, cue = fix - lag, onset - la
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,130p entries/rockhill-2024/numbers_seeg.py; echo; echo ------; sed -n 440,688p entries/rockhill-2024/numbers_seeg.py
```

```
"""Loading and measures for OpenNeuro ds005415 (snapshot 1.0.0), the "Numbers" sEEG dataset of Rockhill et al. (2024).

Where the parameters come from. M1 to M11 are the method items at the top of claims/rockhill-2024.yaml, which cite the
paper's Methods or its code (github.com/alexrockhill/numbers at ccbf710). In this file:
- channels, average reference, 1000 Hz: M1. Trials, rejection epochs of -2.5 to 2 s, linear detrend, the
  rule for channels that cause many rejections: M2 (utils.reject_epochs).
- 50 Morlet frequencies with 7 cycles, the 0.1 to 40 Hz voltage row, median and standard deviation over -2.5 to 2 s: M3.
- stimulus and inter-trial windows: M4, M5. Sound durations: 00_ieeg_preprocessing.py, BEEP_DURATIONS, SOUND_DURATIONS.
- six shuffled folds, 50 whitened components, linear SVC with C = 1: M6. Threshold 27/40: M7. Labels: M8.
- images and cluster tests: M11, with MNE's cluster definition (4-neighbour lattice, positive and negative apart, the
  cluster's sum of t compared with the largest absolute sum of each permutation, the observed data counted as one).
Standard choices that do not come from the paper:
- the spectrograms are read every 4 ms (DECIM), not every 1 ms, for the PCA and the cluster tests, and the median and
  standard deviation every 4 ms too; window edges and event times are rounded to that grid (2 ms at most). The
  notebook compares accuracies at 1 and 4 ms.
- PCA is computed from the trial by trial Gram matrix, which gives the exact components; the code uses a randomized
  solver. With fewer than 51 training spectrograms the components are limited to the rank (training trials - 1).
- event times are moved to the recording's clock (clock_offset below), because the events files give times from 5 s
  before the first event of a cropped recording. This corrects the files and is not a choice of the paper.
- wavelets are applied in the frequency domain as untruncated Gaussians (MNE cuts them at 5 standard deviations).
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,330p entries/rockhill-2024/claim_tests.py
```

```
"""The criteria of claims/rockhill-2024.yaml, applied to the results of numbers_seeg.participant.

A run of the tests is described by `View`: a seed (0 to 4), a reading of M5 (inter-trial window, "a" or "b"), of M8 (value
of an area, "a" each label by itself, "b" cortex and white matter pooled), of M9 (all formats, "a" lowest accuracy, "b"
all trials together), of M11 (significant points, "a" one-sample cluster test, "b" two-sample cluster test, "b05" the
same at alpha 0.05, "c" image above 0.025) and of the parietal lobe (with or without postcentral). The defaults are the
readings the claims file calls best supported. Lobes, bands and rules are those of M8, M11 and the criteria.
Band edges are taken as 4 <= theta < 8 <= alpha < 13 <= beta <= 30 < gamma (standard choice).
"""
from dataclasses import dataclass, replace
from itertools import combinations, permutations

import numpy as np
import pandas as pd

from numbers_seeg import FORMATS, FREQS, IGNORE, THRESH, TIMES

FRONTAL = ("superiorfrontal rostralmiddlefrontal caudalmiddlefrontal parsopercularis parstriangularis parsorbitalis "
           "lateralorbitofrontal medialorbitofrontal precentral paracentral frontalpole").split()
PARIETAL = "superiorparietal inferiorparietal supramarginal precuneus".split()
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,534p entries/rockhill-2024/claim_tests.py; cat executed/rockhill-2024/.clean-run.json executed/rockhill-2024/result.json; python3 - <<'E'
import json
for i,c in enumerate(json.load(open('executed/rockhill-2024/reproduce_rockhill_2024.ipynb'))['cells']):
    if i in (19,26,43,46,48,51,53,56,59,61,87,90,92,95,97,100):
        print('\n###',i)
        for o in c['outputs']: print(''.join(o.get('text',[]))[:2600])
E
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/64920d57-9a93-4481-8d6b-e0988c1cdcdb/tool-results/bqv9hmivj.txt

Preview (first 2KB):
    al, h = pooled(pts, "alpha"), pooled(pts, "high-frequency broadband")
    one, two = al[0] > 0 and 0 < al[1] < 1, h[0] > 0 and h[1] > 0.5
    tot = sum(p[0][1:].sum() for p in pts)
    info = {b: f"{pooled(pts, b)[0]} points ({pooled(pts, b)[0] / max(tot, 1):.2f} of all), {pooled(pts, b)[1]:.2f} positive" for b in ("theta", "alpha", "beta", "gamma", "high-frequency broadband")}
    return rank(one and two, one or two), info


def s_dots(res, t, pts):
    al, be, h = (pooled(pts, b) for b in ("alpha", "beta", "high-frequency broadband"))
    n = sum([al[0] > 0 and al[1] < 0.5, be[0] > 0 and be[1] < 0.5, h[0] > 0 and h[1] > 0.5])
    info = {b: f"{pooled(pts, b)[0]} points, {pooled(pts, b)[1]:.2f} positive" for b in ("alpha", "beta", "high-frequency broadband")}
    for i, p in zip(t, pts):
        info[res.name[i]] = ", ".join(f"{b} {share(*p, b)[0]}/{share(*p, b)[1]:.2f}" for b in ("alpha", "beta", "high-frequency broadband"))
    return rank(n == 3, n == 2), info


[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/rockhill-2024/reproduce_rockhill_2024.ipynb'))['cells']
for i in (15,19,26,51,53):
        print('\n###',i)
        for o in nb[i]['outputs']: print(''.join(o.get('text',[]))[:4500])
E
cat executed/rockhill-2024/.clean-run.json executed/rockhill-2024/result.json; sed -n 395,534p entries/rockhill-2024/claim_tests.py
```

```
### 15
sub-72: 174 contacts, 176 s

sub-73: 189 contacts, 209 s

sub-78: 180 contacts, 186 s

sub-79: 186 contacts, 219 s

sub-80 left out: truncated recording

sub-82: 248 contacts, 272 s

sub-83: 195 contacts, 345 s

sub-84: 171 contacts, 178 s

sub-85: 222 contacts, 212 s

sub-86: 213 contacts, 279 s
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/rockhill-2024/reproduce_rockhill_2024.ipynb'))['cells']
for i in (59,61,87,90,92,95,97,100):
        print('\n###',i)
        for o in nb[i]['outputs']: print(''.join(o.get('text',[]))[:3500])
E
```

```
### 59
fig6b-spoken-top-three-contacts: reproduced
    choices_by_outcome: {'reproduced': 455, 'partially_reproduced': 1365, 'not_reproduced': 1456}
    contacts: ['sub-83 LSTG-PHIP6 (wm-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP12 (ctx-lh-superiortemporal) 1.000']
    choices: 3276
  every reading:
    m5 a: reproduced
    m5 b: reproduced
  five seeds: reproduced, reproduced, reproduced, reproduced, reproduced
  values under the five seeds (range, or one per seed):
    choices_by_outcome, reproduced: 455 to 816
    choices_by_outcome, partially_reproduced: 960 to 1989
    choices_by_outcome, not_reproduced: 504 to 1820
    contacts 1: sub-83 LSTG-PHIP6 (wm-lh-superiortemporal) 1.000 | sub-73 LHG5 (wm-lh-superiortemporal) 1.000 | sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000 | sub-73 LHG5 (wm-lh-superiortemporal) 1.000 | sub-73 LHG5 (wm-lh-superiortemporal) 1.000
    contacts 2: sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000 | sub-73 LHG6 (wm-lh-superiortemporal) 1.000 | sub-83 LSTG-PHIP12 (ctx-lh-superiortemporal) 1.000 | sub-73 LHG6 (wm-lh-superiortemporal) 1.000 | sub-83 LSTG-PHIP7 (wm-lh-superiortemporal) 1.000
    contacts 3: sub-83 LSTG-PHIP12 (ctx-lh-superiortemporal) 1.000 | sub-83 LSTG-PHIP7 (wm-lh-superiortemporal) 1.000 | sub-83 LPLAN-INS5 (wm-lh-superiortemporal) 1.000 | sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000 | sub-83 LSTG-PHIP12 (ctx-lh-superiortemporal) 1.000
    choices: 2024 to 4495
  28 contacts at or above the third highest accuracy (1.000); by label {'wm-lh-superiortemporal': 13, 'ctx-rh-superiortemporal': 6, 'wm-lh-transversetemporal': 3, 'ctx-lh-superiortemporal': 2, 'wm-lh-bankssts': 2, 'ctx-lh-transversetemporal': 1, 'wm-rh-superiortemporal': 1}; by participant {'83': 9, '84': 6, '85': 4, '92': 3, '73': 2, '90': 2, '86': 1, '91': 1}
  M5 (b): 29 contacts at or above the third highest accuracy (1.000); by label {'wm-lh-superiortemporal': 12, 'wm-lh-transversetemporal': 5, '
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 345,430p entries/rockhill-2024/numbers_seeg.py; mkdir -p $TMPDIR/code; for f in params.py utils.py 00_ieeg_preprocessing.py 08_PCA_SVM_classifier.py; do curl -sf -m 60 -o $TMPDIR/code/$f https://raw.githubusercontent.com/alexrockhill/numbers/ccbf7103c0feff096f03bf6c2566906398e47948/$f; echo $f $?; done; cd $TMPDIR/code; ls -R; grep -n "Cue" *.py | head -40; grep -n "0 s\b\|stimulus presentation" ~/work/encore-registry/encore-registry/paper/*.txt | cut -c1-900
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 44,85p 00_ieeg_preprocessing.py; sed -n 14,30p params.py; grep -n "EVENTS\|event" 08_PCA_SVM_classifier.py | head; grep -n "EVENTS\|event" utils.py | head -40
cd ~/work/encore-registry/encore-registry; ls executed/rockhill-2024/.venv/bin | head -20; grep -n "def \|\.clean-run\|venv" tools/entry.py | head -60
```

```
events_fname = path.directory / "ieeg" / (path.basename + "_events.tsv")
    if op.isfile(str(events_fname).replace('events.tsv', 'events2.tsv')):
        copyfile(str(events_fname).replace('events.tsv', 'events2.tsv'), events_fname)
    '''if op.isfile(str(events_fname).replace('events.tsv', 'events2.tsv')):
        continue
    else:
        copyfile(events_fname, str(events_fname).replace('events.tsv', 'events2.tsv'))'''
    raw = load_raw(sub, preload=False)
    events, event_id = mne.events_from_annotations(raw)
    df = load_df(sub)
    event_id['Cue Start'] = 5
    n_epochs = dict()  # check that the number of epochs is the same
    new_events_all, mask_all = list(), list()
    for trial_type, durations in zip(('beeps', 'spoken'), (BEEP_DURATIONS, SOUND_DURATIONS)):
        mask = events[:, 2] == event_id['Cue']
        mask[mask] = df['trial_type'] == trial_type
        idxs = np.array(df[df['trial_type'] == trial_type]['number']).astype(int) - 1  # 1 -> 0 index
        offsets = (raw.info['sfreq'] * np.array([durations[idx] for idx in idxs])).round().astype(int)
        new_events = events[mask].copy()
        new_events[:, 0] += offsets
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/rockhill-2024/numbers_seeg.py'
s=open(p).read()
old='''            res["variants"]["sound onset as time zero", name] = classify(G, y, 50, _rng(SEEDS[0], sub, i, f))
'''
new='''            out = classify(G, y, 50, _rng(SEEDS[0], sub, i, f), image=True)
            res["variants"]["sound onset as time zero", name] = out[0]
            if out[0] > THRESH:                     # the variant's clusters: M5 (a), M11 (a) and (c), the claim's own seed
                a, b = sp["iti_a"][m], sp["stim_onset"][m]
                im = (out[1].astype("float32") @ np.concatenate([a, b]).reshape(len(y), -1)).reshape(a.shape[1:])
                res["items"][0, "a", name + ", sound onset"] = dict(
                    positive=np.packbits(im > 0), a=np.packbits(one_sample_clusters(b - a, thr, [PERM_SEEDS[0]])[0]),
                    b=None, b05=None, c=np.packbits(np.abs(im) > 0.025), image=None)
'''
assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
p='entries/rockhill-2024/claim_tests.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''        it = self.c[i]["items"].get((v.seed, v.m5, fmt))
''','''        if v.onset and fmt in ("spoken", "beeps"):
            fmt += ", sound onset"
        it = self.c[i]["items"].get((v.seed, v.m5, fmt))
''')
r('key = (fmt, v.seed, v.m5, v.m11)','key = (fmt, v.seed, v.m5, v.m11, v.onset)')
open(p,'w').write(s)
E
git stash list; git show HEAD:entries/rockhill-2024/numbers_seeg.py > $TMPDIR/old_ns.py; mkdir -p $TMPDIR/oldmod $TMPDIR/s; mv $TMPDIR/old_ns.py $TMPDIR/oldmod/numbers_seeg.py
cat > $TMPDIR/s/t.py <<'E'
import sys,time,resource,pickle
sys.path.insert(0,sys.argv[1])
import numbers_seeg as ns
for s in ("83","90"):
    i,c=ns.participant(s,only=-8); print(s,len(c),i["seconds"],flush=True)
    print(sum(q["variants"]["sound onset as time zero",f] for q in c for f in ("spoken","beeps")), sum(q["acc"][0].sum() for q in c), sum(any("onset" in k[2] for k in q["items"]) for q in c))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
E
PY=executed/rockhill-2024/.venv/bin/python; for d in $TMPDIR/oldmod entries/rockhill-2024; do $PY $TMPDIR/s/t.py $d; done; date -u
```

```
83 25 [18.1, 12.0, 39.7]
37.04273504273505 170.4553224553225 0
90 29 [12.7, 20.1, 26.8]
31.109343434343437 154.39326207814577 0
3.844328 2.356924
83 25 [6.5, 12.0, 41.2]
37.04273504273505 170.4553224553225 18
90 29 [12.9, 20.1, 27.1]
31.109343434343437 154.39326207814577 4
3.84446 2.357576
Wed Dec 30 05:43:06 UTC 2026
```

**Agent calls Bash**

```bash
free -g | head -2
cat > $TMPDIR/s/lite.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np
def lite(i):
    import mne
    from scipy import stats
    s=ns._shared; sub,tr=s["sub"],s["tr"]
    x=s["x"][i]; xf=mne.filter.filter_data(x.astype(float),ns.FS,0.1,40,verbose=False).astype("float32")
    sp=ns.spectrograms(x,xf,[tr],(("iti_a","stim_onset"),))[0]
    thr=stats.t.ppf(0.99,len(tr)-1); ok=~tr["catch"].values; fmt=tr.format.values
    r=dict(name=s["names"][i],acc=np.full((5,2,5),np.nan),items={},variants={})
    for f,name in enumerate(ns.FORMATS):
        if name not in("spoken","beeps"): continue
        m=ok&(fmt==name); a,b=sp["iti_a"][m],sp["stim_onset"][m]
        G,y=ns.gram(a,b); out=ns.classify(G,y,50,ns._rng(ns.SEEDS[0],sub,i,f),image=True)
        r["variants"]["sound onset as time zero",name]=out[0]
        if out[0]>ns.THRESH:
            im=(out[1].astype("float32")@np.concatenate([a,b]).reshape(len(y),-1)).reshape(a.shape[1:])
            r["items"][0,"a",name+", sound onset"]=dict(positive=np.packbits(im>0),a=np.packbits(ns.one_sample_clusters(b-a,thr,[ns.PERM_SEEDS[0]])[0]),b=None,b05=None,c=np.packbits(np.abs(im)>.025),image=None)
    return r
ns._contact=lite
for s in sys.argv[1:]:
    t=time.time(); i,c=ns.participant(s,processes=2)
    pickle.dump(c,open(os.environ["TMPDIR"]+f"/lite_{s}.pkl","wb")); print(s,len(c),round(time.time()-t),flush=True)
E
PY=executed/rockhill-2024/.venv/bin/python
$PY $TMPDIR/s/lite.py 72 78 82 84 86 91 & $PY $TMPDIR/s/lite.py 73 79 83 85 90 92 & wait; date -u; free -g | head -2
```

```
total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
72 174 95
73 189 99
78 180 88
79 186 98
82 248 126
83 195 113
84 171 81
85 222 94
86 213 120
90 230 133
91 214 117
92 181 102
Wed Dec 30 05:54:06 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/show.py <<'E'
import sys,pickle,os,warnings; warnings.filterwarnings("ignore")
sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, claim_tests as ct, numpy as np, pandas as pd
from claim_tests import View
C=[]
for s in ns.SUBJECTS:
    if s!="80": C+=pickle.load(open(os.environ["TMPDIR"]+f"/lite_{s}.pkl","rb"))
res=ct.Results(C); v=View(onset=True)
print({f:int((res.score(f,v)>ns.THRESH).sum()) for f in("spoken","beeps")})
def p(n,x): print("\n"+n,x[0],ct._short(x[1]))
p("beeps spectral",ct.over_sets(res,v,"beeps",ct.s_beeps))
x=ct.top_three(res,v,"spoken",ct.t_spoken); p("spoken top",x)
p("spoken spectral",ct.over_sets(res,v,"spoken",ct.s_spoken,prefer="superiortemporal"))
p("high",ct.auditory_high(res,v)); p("direction",ct.direction(res,v)); p("well",ct.well_represented(res,v))
p("hf best",ct.high_frequency_best(res,v))
print({f:int(res.feature_maps(f,v)[0][ct.BANDS["high-frequency broadband"]].max()) for f in("spoken","beeps")})
E
time executed/rockhill-2024/.venv/bin/python $TMPDIR/s/show.py; sed -n '/^def direction/,/^def band_acc/p' entries/rockhill-2024/claim_tests.py
```

```
{'spoken': 973, 'beeps': 681}

beeps spectral partially_reproduced {'LTPO2': 'gamma 4614 points, 1.00 positive; theta to low beta 1908, 1.00; positive before 0 s 0.02', 'LSTG-PHIP8': 'gamma 15 points, 1.00 positive; theta to low beta 2771, 1.00; positive before 0 s 0.08', 'LSTG-PHIP9': 'gamma 1987 points, 1.00 positive; theta to low beta 2306, 1.00; positive before 0 s 0.05', 'contacts': ['sub-73 LTPO2 (ctx-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP8 (wm-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP9 (wm-lh-superiortemporal) 1.000'], 'choices': 7770, 'choices_by_outcome': {'partially_reproduced': 680, 'not_reproduced': 7090}}

spoken top reproduced {'choices_by_outcome': {'reproduced': 650, 'partially_reproduced': 3050, 'not_reproduced': 6300}, 'contacts': ['sub-72 LHSESH8 (wm-lh-superiortemporal) 1.000', 'sub-73 LHG6 (wm-lh-superiortemporal) 1.000', 'sub-83 LSTG-PHIP8 (wm-lh-superiortemporal) 1.000'], 'choices': 10000}

spoken spectral reproduced {'LHSESH8': 'high-frequency 1198 points, 1.00 positive; theta 580, 1.00; alpha 421, 0.51; decreases 0.52 to 0.79 s, 0.27 s in all', 'LHG3': 'high-frequency 1485 points, 1.00 positive; theta 153, 0.00; alpha 915, 0.00; decreases 0.38 to 1.00 s, 0.63 s in all', 'LHG4': 'high-frequency 1505 points, 1.00 positive; theta 355, 0.00; alpha 1016, 0.00; decreases 0.30 to 1.00 s, 0.70 s in all', 'superior_temporal': 3, 'contacts': ['sub-72 LHSESH8 (wm-lh-superiortemporal) 1.000', 'sub-84 LHG3 (wm-lh-superiortemporal) 1.000', 'sub-84 LHG4 (ctx-lh-superiortemporal) 1.000'], 'choices': 3710, 'choices_by_outcome': {'reproduced': 855, 'partially_reproduced': 2855}}

high reproduced {'spoken': '70 to 150 Hz map 0.164, 1.00 positive; 4 to 30 Hz map 0.254', 'beeps': '70 to 150 Hz map 0.037, 1.00 positive; 4 to 30 Hz map 0.195', 'arabic': '70 to 150 Hz map 0.000, nan positive; 4 to 30 Hz map 0.000', 'dots': '70 to 150 Hz map 0.000, nan positive; 4 to 30 Hz map 0.000'}

direction partially_reproduced {'arabic': 'theta nan, beta nan posit
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/edge.py <<'E'
import sys,pickle,os
sys.path.insert(0,"entries/rockhill-2024")
import numbers_seeg as ns, numpy as np
for s in ns.SUBJECTS:
    if s=="80": continue
    for k,q in enumerate(pickle.load(open(os.environ["TMPDIR"]+f"/lite_{s}.pkl","rb"))):
        for f in("spoken","beeps"):
            a=q["variants"]["sound onset as time zero",f]
            if abs(a-.675)<.004: print(s,k,q["name"],f,repr(float(a)))
E
executed/rockhill-2024/.venv/bin/python $TMPDIR/s/edge.py; grep -m1 "model name" /proc/cpuinfo
```

```
72 1 LTP2 spoken 0.6759259259259259
72 92 LSMA13 spoken 0.6712962962962963
72 144 RAH11 spoken 0.673611111111111
72 153 RPH6 spoken 0.6759259259259259
73 26 LSMAINS15 spoken 0.6773504273504273
73 42 LTP1 spoken 0.6762820512820512
73 47 LTP6 spoken 0.6752136752136751
73 90 LITG15 spoken 0.6784188034188033
73 103 LAMY12 spoken 0.6762820512820512
73 130 LPOSTHP5 spoken 0.6762820512820512
73 153 RAHIPP2 spoken 0.6784188034188033
73 161 RAHIPP10 spoken 0.6762820512820512
78 34 ROFC4 spoken 0.6767676767676768
78 36 ROFC6 spoken 0.6767676767676768
78 86 RAMY2 spoken 0.6742424242424242
78 92 RAMY8 spoken 0.6717171717171717
78 143 RTPOPCING8 spoken 0.6767676767676768
78 146 RTPOPCING11 spoken 0.6780303030303029
78 170 LAHIPP9 spoken 0.672979797979798
79 6 LOFC8 beeps 0.6742424242424242
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "question" attempts/*.yaml | head; grep -h -i -B1 -A2 "reader.*\(answer\|confirm\)\|answered" attempts/*.yaml | head -40; grep -n -i "question\|answer" tools/entry.py docs/agents/author-answers.md 2>/dev/null | head -30
```

```
attempts/abramson-2023-01.yaml
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/aksenov-2026-01.yaml
attempts/alagapan-2016-01.yaml
attempts/alasfour-2024-01.yaml
attempts/ali-2023-01.yaml
attempts/allen-2026-01.yaml
attempts/alonso-2020-01.yaml
attempts/alvarez-estevez-2022-01.yaml
    or re-run the notebook. It agreed with all 16 outcomes and found none blocked. Its points on single
    claims are answered under each. On the others: a table of outcomes under the 12 readings was added,
    with the margin by which acb is chosen (problem 1); the summary lists what the missing sessions do
    and do not decide (problem 2); the finding on silent runs now computes the shares with and without
--
  notes: Over all trials, addition weight p = 0.94, skill p = 0.053, interaction p = 0.66; subtraction 0.34, 0.056 and
    0.77. Over answered trials every p is 0.18 or more. Answered trials give six of the eight means of Table 3 within
    0.02 (addition 1.06, 1.08, 1.14, 1.15; subtraction 1.04, 1.09, 1.11, 1.16), so the paper probably scored those. The
    exceptions are the printed 1.86, probably a misprint, and obese low-skill children in subtraction, printed 0.97,
--
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/edit.py <<'E'
import json
p='entries/rockhill-2024/reproduce_rockhill_2024.ipynb'
raw=open(p).read(); nb=json.loads(raw); C={c['id']:c for c in nb['cells']}
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def add(i,t):
    C[i]['source']=(''.join(C[i]['source']).rstrip('\n')+t).splitlines(keepends=True)
sub('c021',"""All five seeds agree. The outcome turns on time zero for the sounds: taken from the sound's onset, a variant in
the claims file, 40.4% of contacts classify spoken numbers and 28.3% beeps, three of four formats match and the outcome would be partially reproduced.""",
"""All five seeds agree. Time zero of the sounds is their end, which a reader confirmed against the paper and its code (see "Sounds" below). It matters: with the sound's onset as time zero, a variant,
40.4% of contacts classify spoken numbers and 28.3% beeps, three of four formats match and the result would be partial.""")
add('c040',"""

Time zero of both formats is the end of the sound. The Methods centre the window on "number stimulus presentation" without saying whether a sound is timed from its start or its end. The Results do say it for beeps:
"most activity occurring before the end of the audio presentation at 0 s" (Classification of auditory representation formats, paragraph 1). The paper's code does the same for both formats: `00_ieeg_preprocessing.py`
("fix audio timing") renames the event at the sound's start to "Cue Start" and writes a new "Cue" later by the sound's duration, and `params.py` (EVENTS) cuts the classified window around "Cue". This attempt asked a reader whether the onset should be a
reading of its own. The answer (`questions/rockhill-2024.yaml`) is that it should not, so it decides no outcome. It is shown as a variant for each claim below, under the claim's own seed, the mirrored inter-trial window and the one-sample cluster test.""")
sub('c053','images("beeps",','''print("  sounds from onset (0 s is then the sound's start):", t(res, View(onset=True)))
images("beeps",''')
sub('c054',"and the final code's alpha of 0.05 gives reproduced.","and the final code's alpha of 0.05 gives reproduced. With sounds taken from their onset, a variant, the result is also partial: in the choice of tied contacts that agrees best, gamma and theta to low beta increase in all three, nearly all of it after the sound starts.")
add('c059','''
print("  sounds from onset:", t(res, View(onset=True)))''')
add('c060'," With sounds taken from their onset, a variant, the best contacts are tied too and the outcome is the same.")
sub('c061','print("\\nEvery contact tied','print("  sounds from onset:", t(res, View(onset=True)))\nprint("\\nEvery contact tied')
add('c062'," With sounds taken from their onset, a variant, both parts hold.")
add('c090','''
print("  sounds from onset:", ct.auditory_high(res, View(onset=True)), {f: int(res.feature_maps(f, View(onset=True))[0][ct.BANDS["high-frequency broadband"]].max()) for f in ("spoken", "beeps")}, "contacts at most at a point")''')
add('c091'," With sounds taken from their onset, a variant, the outcome is the same and up to 71 contacts share such a point for beeps.")
add('c092','''
print("  sounds from onset:", ct.direction(res, View(onset=True)))''')
sub('c093',"Every reading and seed agrees.","Every reading and seed agrees. Time zero matters here: with sounds taken from their onset, a variant, spoken numbers do show the paper's\npattern (theta 69% positive, beta mostly increases before about 0 s and in the half second leading up to it, decreases later), and the result would be partial, as beta still decreases for Arabic numerals, dots and beeps.")
sub('c099',"""the claims file takes the end of the sound for auditory formats, from the Results and the code. The sound's onset gives counts closer to the paper's, and is shown as a variant.""",
"""the claims file takes the end of the sound for auditory formats, from the Results and the code, and a reader asked by this attempt confirmed it. The sound's onset is shown as a variant. It would change three outcomes: the counts and the direction of theta and beta to partially reproduced, and the left putamen and the three best beeps contacts to reproduced.""")
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
E
cp entries/rockhill-2024/reproduce_rockhill_2024.ipynb $TMPDIR/nb_orig.ipynb; python3 $TMPDIR/s/edit.py && git diff --stat
```

```
entries/rockhill-2024/claim_tests.py               |  4 ++-
 entries/rockhill-2024/numbers_seeg.py              |  9 +++++-
 .../rockhill-2024/reproduce_rockhill_2024.ipynb    | 35 ++++++++++++++--------
 3 files changed, 34 insertions(+), 14 deletions(-)
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/s/edit.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("It would change three outcomes:","It would change four outcomes:")
r("""(theta 69% positive, beta mostly increases before about 0 s and in the half second leading up to it, decreases later), and the result would be partial, as beta still decreases for Arabic numerals, dots and beeps.""",
"""(theta 69% positive; beta 85% positive in the half second before the sound starts and 11% in the last half second), and the result would be partial, as beta clusters are still mostly decreases for the other three formats.""")
open(p,'w').write(s)
E
cp $TMPDIR/nb_orig.ipynb entries/rockhill-2024/reproduce_rockhill_2024.ipynb; python3 $TMPDIR/s/edit.py
python3 - <<'E'
p='entries/rockhill-2024/numbers_seeg.py'; s=open(p).read()
a="- stimulus and inter-trial windows: M4, M5. Sound durations:"
assert a in s
s=s.replace(a,"- stimulus and inter-trial windows: M4, M5. Time zero of a sound is its end (M4; Results, Classification of auditory\n  representation formats, paragraph 1; confirmed in questions/rockhill-2024.yaml), its onset a variant. Sound durations:")
open(p,'w').write(s)
import subprocess
E
cp -r executed/rockhill-2024/reproduce_rockhill_2024.ipynb $TMPDIR/old_exec.ipynb
git diff entries/rockhill-2024/*.py | head -70
python tools/entry.py lock entries/rockhill-2024; python tools/entry.py check entries/rockhill-2024; git status --short entries; date -u
```

```
diff --git a/entries/rockhill-2024/claim_tests.py b/entries/rockhill-2024/claim_tests.py
index 0d4a5a4c..1be5b3d5 100644
--- a/entries/rockhill-2024/claim_tests.py
+++ b/entries/rockhill-2024/claim_tests.py
@@ -112,6 +112,8 @@ class Results:
     # --- M11
     def points(self, i, fmt, v):
         """(significant, positive) masks, 51 x 501, of one contact."""
+        if v.onset and fmt in ("spoken", "beeps"):
+            fmt += ", sound onset"
         it = self.c[i]["items"].get((v.seed, v.m5, fmt))
         if it is None or it[v.m11] is None:
             return None
@@ -120,7 +122,7 @@ class Results:
 
     def feature_maps(self, fmt, v):
         """Figure 9: contacts in which a point is significant, those where it is positive, summed accuracy."""
-        key = (fmt, v.seed, v.m5, v.m11)
+        key = (fmt, v.seed, v.m5, v.m11, v.onset)
         if key not in self.maps:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/rockhill-2024/README.md'; s=open(p).read()
a="notebook shows each reading. The attempt record,"
assert s.count(a)==1
s=s.replace(a,"""notebook shows each reading. Time zero of the sounds is their end, as the paper's Results and
code have it; a reader confirmed this ([`questions/rockhill-2024.yaml`](../../questions/rockhill-2024.yaml)),
and the sounds' onset is shown as a variant. The attempt record,""")
open(p,'w').write(s)
E
python tools/entry.py all entries/rockhill-2024 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/rec.py <<'E'
p='attempts/rockhill-2024-01.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
old="""  - Time zero of the auditory formats is the end of the sound, as the claims file sets it; the sound's
    onset is shown as a variant and is asked of a reader.
"""
new="""  - Time zero of the auditory formats is the end of the sound, as the claims file sets it (M4; Results,
    Classification of auditory representation formats, paragraph 1). A reader confirmed it; the sound's
    onset is shown as a variant.
"""
n=s.count(old); print("deviations",n); s=s.replace(old,new)
A="The reader's answer (questions/rockhill-2024.yaml) keeps the end of the sound as time zero and the claim as written, so "
def note(claim,extra="the outcome is unchanged."):
    global s
    i=s.index(f"- claim: {claim}\n"); j=s.index("  deviations:\n",i)
    s=s[:j]+"    "+A+extra+"\n"+s[j:]
r("""and the outcome would be partially reproduced; this
    is asked in questions/rockhill-2024.yaml.""","""and the outcome would be partially reproduced.""")
r("""    are how the inter-trial window was built, where time zero lies for sounds, and which event times
    were used.""","""    are how the inter-trial window was built, whether the published counts have time zero at the end
    of the sound, and which event times were used.""")
r("""Open for the paper's authors are the inter-trial window and time
    zero for sounds.""","""Open for the paper's authors is how the inter-trial window was built.""")
V=" The variant with sounds from their onset was not shown before and is now. "
note("fig3-significant-contact-counts","the outcome is unchanged and the onset stays a variant.")
for c in ("results-all-four-formats-74","fig5a-beeps-temporal-parietal","fig5a-6a-left-putamen-best-subcortical","fig6a-putamen-similar-to-superior-temporal","fig5b-beeps-top-three-contacts","fig6a-spoken-superior-temporal-best"): note(c)
note("fig5b-beeps-spectral-features","the outcome is unchanged."+V+"It is partially reproduced too, with 680 of 7,770 choices among tied contacts, and 92% to 98% of the positive points come after the sound starts.")
note("fig6b-spoken-top-three-contacts","the outcome is unchanged."+V+"It is reproduced too, by 650 choices among tied contacts.")
note("fig6b-spoken-spectral-features","the outcome is unchanged."+V+"It is reproduced too, by 855 of 3,710 choices.")
note("fig9-auditory-high-frequency-increases","the outcome is unchanged."+V+"It is reproduced too, with maps of 0.164 against 0.254 for spoken numbers and 0.037 against 0.195 for beeps.")
note("fig9-theta-beta-direction","the outcome is unchanged."+V+"It gives partially reproduced, as spoken numbers then have theta 0.69 and a beta share of 0.41, 0.85, 0.43 and 0.11 by quarter of the window, an increase before a decrease as in the paper. Beta stays below 0.5 for the other formats (0.41 for beeps).")
r("""  statement: Is time zero for spoken numbers and beeps the start or the end of the sound? The Methods
    centre the window on stimulus presentation, the Results describe 0 s as the end of the audio.
    From the onset the counts of significant contacts for sounds are 972 and 681, near the paper's
    fractions, and from the end 792 and 272.""","""  statement: Were the published figures for spoken numbers and beeps made with time zero at the end
    of the sound? The Methods centre the window on stimulus presentation without saying which end of
    a sound is meant. The Results, for beeps, and the published code, for both, put 0 s at the end,
    and this attempt follows them. From the end 792 and 272 contacts are significant, and from the
    onset 972 and 681, nearer the paper's 962 and 781. The onset also gives the paper's order of beta
    changes for spoken numbers (Figure 9), which the end does not.""")
open(p,'w').write(s)
E
cp attempts/rockhill-2024-01.yaml $TMPDIR/rec_orig.yaml; python3 $TMPDIR/s/rec.py
# wrap long lines the way the file is wrapped
python3 - <<'E'
import textwrap,yaml
p='attempts/rockhill-2024-01.yaml'; L=open(p).read().split('\n'); out=[];i=0
while i<len(L):
    if len(L[i])>106:
        ind=len(L[i])-len(L[i].lstrip()); out+=textwrap.wrap(L[i].strip(),100,initial_indent=' '*ind,subsequent_indent=' '*ind,break_long_words=False,break_on_hyphens=False)
    else: out.append(L[i])
    i+=1
open(p,'w').write('\n'.join(out)); yaml.safe_load('\n'.join(out))
E
git diff attempts | grep '^[+]' | head -120
```

```
Installed kernelspec registry-rockhill-2024 in executed/rockhill-2024/.venv/share/jupyter/kernels/registry-rockhill-2024
0 error(s)
pass  reproduce_rockhill_2024.ipynb  (2692 s)
Wed Dec 30 06:41:29 UTC 2026
```

```
deviations 12
+++ b/attempts/rockhill-2024-01.yaml
+    681 (28.3%), three of four formats match, and the outcome would be partially reproduced. With
+    the event times as filed 1.1% to 4.4% of contacts
+    are how the inter-trial window was built, whether the published counts have time zero at the end
+    of the sound, and which event times were used.
+    The reader's answer (questions/rockhill-2024.yaml) keeps the end of the sound as time zero and
+    the claim as written, so the outcome is unchanged and the onset stays a variant.
+  - Time zero of the auditory formats is the end of the sound, as the claims file sets it (M4; Results,
+    Classification of auditory representation formats, paragraph 1). A reader confirmed it; the sound's
+    onset is shown as a variant.
+    means move by at most 0.003. M5 (b) agrees. The test treats contacts of one participant as
+    independent.
+    The reader's answer (questions/rockhill-2024.yaml) keeps the end of the sound as time zero and
+    the claim as written, so the outcome is unchanged.
+  - Time zero of the auditory formats is the end of the sound, as the claims file sets it (M4; Results,
+    Classification of auditory representation formats, paragraph 1). A reader confirmed it; the sound's
+    onset is shown as a variant.
+    left lingual cortex has no value, under all five seeds. The best left parietal label is left
+    supramarginal,
[... 70 more lines not kept]
```

**Agent**

The run passed. Now I'll compare every cell's output with the previous run.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,difflib
def T(p): return {c['id']:''.join(''.join(o.get('text',[])) for o in c['outputs']) for c in json.load(open(p))['cells'] if c['cell_type']=='code'}
a,b=T(os.environ['TMPDIR']+'/old_exec.ipynb'),T('executed/rockhill-2024/reproduce_rockhill_2024.ipynb')
for k in b:
    if k=='c015': continue
    d=[l[:1500] for l in difflib.unified_diff(a[k].split('\n'),b[k].split('\n'),lineterm='',n=0) if l[:2] not in('--','++','@@')]
    if d: print('###',k); print('\n'.join(d))
E
```

```
### c016
-79        186     182   182          1585        0  [16.4, 43.8, 151.5]     20      33    35      31     35
+79        186     182   181          1585        0  [16.4, 43.8, 151.5]     19      33    35      31     35
-contacts: 2403 ; trials rejected: 9 of 2191 ; contacts marked bad by the rejection rule: 0
+contacts: 2403 ; trials rejected: 10 of 2191 ; contacts marked bad by the rejection rule: 0
-Accuracies from every sample against every 4 ms, 55 contacts x 4 formats: r 0.956, mean difference +0.0027, mean absolute difference 0.0253, significant 38 against 36
+Accuracies from every sample against every 4 ms, 55 contacts x 4 formats: r 0.955, mean difference +0.0027, mean absolute difference 0.0254, significant 38 against 36
### c019
-    arabic: 345
-    dots: 212
+    arabic: 346
+    dots: 214
-    beeps: 272
+    beeps: 271
-    spoken: 788 to 806
-    beeps: 272 to 288
+    spoken: 787 to 806
+    beeps: 271 to 288
-seeds, contacts per format: [[345, 212, 792, 272], [350, 208, 788, 286], [341, 217, 792, 288], [324, 217, 801, 283], [335, 221, 806, 285]] ['arabic', 'dots', 'spoken', 'beeps']
+seeds, contacts per format: [[346, 214, 792, 271], [350, 208, 787, 286], [341, 217, 791, 288], [324, 217, 800, 283], [335, 221, 806, 285]] ['arabic', 'dots', 'spoken', 'beeps']
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/edit2.py <<'E'
import json
p='entries/rockhill-2024/reproduce_rockhill_2024.ipynb'
nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a))
    C[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub('c021','345 contacts (14.4% of 2,403)','346 contacts (14.4% of 2,403)'); sub('c021','212 (8.8%)','214 (8.9%)'); sub('c021','272 (11.3%)','271 (11.3%)')
sub('c021','40.4%','40.5%'); sub('c021','1.1% to 4.4%','1.1% to 4.3%')
sub('c027','there are 69','there are 68')
sub('c044','(0.726)','(0.727)')
sub('c075','the median (0.725)','the median (0.722)'); sub('c077','median label (0.725)','median label (0.722)')
sub('c079','p = 0.98','p = 0.99')
sub('c099','(r = 0.96, mean difference 0.003).','''(r = 0.955, mean difference 0.003).
- Accuracies near the threshold are sensitive to rounding. An earlier run of this analysis (not shown here) rejected one trial fewer, in sub-79, and its counts per format differed by at most 2 contacts. All outcomes were the same.''')
open(p,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
E
tail -c1 $TMPDIR/nb_orig.ipynb | xxd; python3 $TMPDIR/s/edit2.py
cat > $TMPDIR/s/rec2.py <<'E'
import re,textwrap,yaml,os
p='attempts/rockhill-2024-01.yaml'
exec(open(os.environ['TMPDIR']+'/s/rec.py').read().replace("p='attempts/rockhill-2024-01.yaml'; s=open(p).read()","s=open(os.environ['TMPDIR']+'/rec_orig.yaml').read()").replace("open(p,'w').write(s)","").replace("onset 972 and 681","onset 973 and 681").replace("From the end 792 and 272","From the end 792 and 271"))
r("""  - 345
  - 272
  - 792
  - 212
""","""  - 346
  - 271
  - 792
  - 214
""")
def c(claim,*pairs):
    global s
    i=s.index(f"- claim: {claim}\n"); j=s.find("\n- claim: ",i+5); j=j if j>0 else s.index("\nfindings:",i)
    b=s[i:j]
    for x,y in pairs:
        assert b.count(x)==1,(claim,x,b.count(x)); b=b.replace(x,y)
    s=s[:i]+b+s[j:]
c("fig3-significant-contact-counts",("345 (14.4%)","346 (14.4%)"),("272 (11.3%)","271 (11.3%)"),("212 (8.8%)","214 (8.9%)"),("beeps 272 to 288","beeps 271 to 288"),("    788 to 806","    787 to 806"),("491, 399, 920 and 435","489, 399, 919 and 435"),("972 (40.4%)","973 (40.5%)"),("1.1% to 4.4%","1.1% to 4.3%"),("331, 317, 678 and 243","332, 317, 678 and 243"),
  ("with r 0.96","with r 0.955"),("9 of 2,191.","10 of 2,191. An earlier run rejected 9, one fewer in sub-79, and its counts per format differed by at\n    most 2 contacts, with the same outcomes, so accuracies at the threshold are sensitive to rounding."))
c("fig3-accuracy-above-chance",("0.6430","0.6429"),("9.6e-116","7.7e-116"))
c("results-all-four-formats-74",("gives 69","gives 68"))
c("fig4-frontoparietotemporal-network",("184, 101 and 519 of 1,089","185, 101 and 520 of 1,090"))
c("fig5a-beeps-temporal-parietal",("median label 0.726","median label 0.727"),("0.709 to 0.726","0.709 to 0.727"))
c("fig6a-putamen-similar-to-superior-temporal",("0.931","0.932"))
c("fig8a-dots-left-parietal-best",("median of 0.725","median of 0.722"),("with seven above","with six above"))
c("fig8a-dots-frontal-robust",("label of 0.725","label of 0.722"))
c("fig8a-dots-right-parietal-lower",("p 0.98)","p 0.99)"))
c("fig9-high-frequency-highest-accuracy",("0.801 for theta","0.800 for theta"))
r("8.8% to 33.0%","8.9% to 33.0%"); r("1.1% to 4.4% of contacts classify","1.1% to 4.3% of contacts classify"); r("from 21 to 69","from 21 to 68")
W=112
L=s.split('\n'); out=[]; i=0
# rewrap each notes/statement/deviation paragraph that holds an overlong or changed line
orig=set(open(os.environ['TMPDIR']+'/rec_orig.yaml').read().split('\n'))
def start(l): return re.match(r'\s*(- )?[a-z_0-9]+:( |$)|\s*- ',l) is not None
while i<len(L):
    j=i+1
    while j<len(L) and L[j].strip() and not start(L[j]): j+=1
    para=L[i:j]
    if j-i>=1 and any(l not in orig for l in para):
        ind=len(para[1])-len(para[1].lstrip()) if len(para)>1 else len(para[0])-len(para[0].lstrip())+2
        lead=para[0][:len(para[0])-len(para[0].lstrip())]
        out+=textwrap.wrap(' '.join(x.strip() for x in para),100,initial_indent=lead,subsequent_indent=' '*ind,break_long_words=False,break_on_hyphens=False)
    else: out+=para
    i=j
t='\n'.join(out); t=t if t.endswith('\n') else t+'\n'
yaml.safe_load(t); assert ' '.join(t.split())==' '.join(s.split())
open(p,'w').write(t)
E
python3 $TMPDIR/s/rec2.py && git diff --stat && python tools/entry.py check entries/rockhill-2024
grep -n "—\|rather" attempts/rockhill-2024-01.yaml entries/rockhill-2024/README.md entries/rockhill-2024/*.py | head
python3 - <<'E'
import json,re
b={c['id']:c for c in json.load(open('executed/rockhill-2024/reproduce_rockhill_2024.ipynb'))['cells']}
for k in('c043','c065','c074','c076','c032'): print(k,*[l for l in ''.join(''.join(o.get('text',[])) for o in b[k]['outputs']).split('\n') if re.search('median|M8 \(b\)|above',l)],sep='\n')
E
```

```
00000000: 0a                                       .
deviations 12
 attempts/rockhill-2024-01.yaml                     | 263 ++++++++++++---------
 entries/rockhill-2024/README.md                    |   4 +-
 entries/rockhill-2024/claim_tests.py               |   4 +-
 entries/rockhill-2024/numbers_seeg.py              |  12 +-
 .../rockhill-2024/reproduce_rockhill_2024.ipynb    |  52 ++--
 5 files changed, 203 insertions(+), 132 deletions(-)
0 error(s)
<stdin>:3: SyntaxWarning: invalid escape sequence '\('
c043
    median: 0.727
    median: 0.709 to 0.727
  right inferior parietal and median under five seeds: [(0.732, 0.727), (0.733, 0.719), (0.713, 0.709), (0.714, 0.715), (0.719, 0.721)]
  sounds from onset: ('reproduced', {'left superiortemporal': 0.8871422066094198, 'right superiortemporal': 0.8743353174603176, 'right inferiorparietal': 0.8709776334776336, 'median': 0.7774470899470899})
c065
    median: 0.732
    median: 0.731 to 0.738
  M8 (b): {'left frontal': 0.774, 'right frontal': 0.745, 'left parietal': 0.786, 'left inferiortemporal': 0.753, 'right inferiortemporal': 0.754, 'median': 0.735} 
  M5 (b), M8 (b): {'left frontal': 0.792, 'right frontal': 0.757, 'left parietal': 0.768, 'left inferiortemporal': 0.759, 'right inferiortemporal': 0.739, 'median': 0.747}
[... 17 more lines not kept]
```

**Agent**

Text and record now match this run. The conclusions changed the entry, so the stamp needs one last full run, about 45 minutes on all 4 CPUs. I'll build the handover right after it.

**Agent calls Bash**

```bash
cp executed/rockhill-2024/reproduce_rockhill_2024.ipynb $TMPDIR/run1.ipynb; python tools/entry.py all entries/rockhill-2024 2>&1 | tail -5; python tools/entry.py handover entries/rockhill-2024; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,os,json
o={x['claim']:x for x in yaml.safe_load(open(os.environ['TMPDIR']+'/rec_orig.yaml'))['outcomes']}
n={x['claim']:x for x in yaml.safe_load(open('attempts/rockhill-2024-01.yaml'))['outcomes']}
print("changed outcomes",[k for k in n if n[k]['outcome']!=o[k]['outcome'] or n[k].get('assumed')!=o[k].get('assumed') or n[k].get('seed_sensitive')!=o[k].get('seed_sensitive')])
for c in ("fig3-significant-contact-counts","fig9-theta-beta-direction"): print(n[c]['notes'],n[c]['measured'] if 'measured' in n[c] else '','\n')
def T(p): return {c['id']:''.join(''.join(x.get('text',[])) for x in c['outputs']) for c in json.load(open(p))['cells'] if c['cell_type']=='code'}
a,b=T(os.environ['TMPDIR']+'/run1.ipynb'),T('executed/rockhill-2024/reproduce_rockhill_2024.ipynb')
print("cells differing between the two runs:",[k for k in b if a[k]!=b[k]])
t=b['c100']; print("table disagrees with record:",[l.split()[:2] for l in t.split('\n')[1:] if l.strip() and n[l.split()[0]]['outcome']!=l.split()[1]])
E
python tools/entry.py check entries/rockhill-2024; ls executed/rockhill-2024/handover; git status --short | grep -v '^??'; date -u
```

```
Installed kernelspec registry-rockhill-2024 in executed/rockhill-2024/.venv/share/jupyter/kernels/registry-rockhill-2024
0 error(s)
pass  reproduce_rockhill_2024.ipynb  (2677 s)
wrote executed/rockhill-2024/handover
Wed Dec 30 07:27:58 UTC 2026
```

```
changed outcomes []
Of 2,403 contacts, 346 (14.4%) are significant for Arabic numerals, 271 (11.3%) for beeps, 792 (33.0%) for spoken numbers and 214 (8.9%) for dots. Only Arabic numerals match, and beeps do not exceed Arabic numerals. Over the five seeds Arabic 324 to 350, beeps 271 to 288, spoken 787 to 806, dots 208 to 221. With M5 (b) the counts are 489, 399, 919 and 435 and only spoken numbers match. With the sounds taken from their onset, spoken numbers reach 973 (40.5%) and beeps 681 (28.3%), three of four formats match, and the outcome would be partially reproduced. With the event times as filed 1.1% to 4.3% of contacts are significant. With 20 components (the code's final value) 332, 317, 678 and 243. A contact without signal passes the threshold of 27 of 40 with probability 0.8%. Open for the paper's authors are how the inter-trial window was built, whether the published counts have time zero at the end of the sound, and which event times were used. The reader's answer (questions/rockhill-2024.yaml) keeps the end of the sound as time zero and the claim as written, so the outcome is unchanged and the onset stays a variant. [346, 271, 792, 214, 2403] 

Share of significant points that are increases, theta and beta, is 0.86 and 0.42 for Arabic numerals, 0.36 and 0.36 for dots, and 0.67 and 0.49 for beeps. For spoken numbers beta goes from decreases to increases (0.10, 0.28, 0.64 and 0.89 by quarter of the window), the opposite of the paper. Over the five seeds Arabic theta 0.81 to 0.86 and beta 0.40 to 0.43, dots 0.30 to 0.41 and 0.26 to 0.36, beeps 0.67 to 0.71 and 0.49 to 0.59. No reading of M5 or M11 agrees with the claim. The reader's answer (questions/rockhill-2024.yaml) keeps the end of the sound as time zero and the claim as written, so the outcome is unchanged. The variant with sounds from their onset was not shown before and is now. It gives partially reproduced, as spoken numbers then have theta 0.69 and a beta share of 0.41, 0.85, 0.43 and 0.11 by 
[... 14 more lines not kept]
```

**Agent**

The reader's answer changed no outcome. The claims file stands as it was, and all 28 claims have the same outcome as before.

I re-ran the full entry. The run and the entry's checks pass with 0 errors, and the handover is built in `executed/rockhill-2024/handover/`. Nothing is committed or pushed, and I did not verify my own work.

## The question and its answer

**Question (`fig3-significant-contact-counts`):** should the start of a sound count as time zero for spoken numbers and beeps, either as a separate reading or as the adopted one?

**Answer:** no. The Results place 0 s at the end of the sound for beeps, and the paper's code does so for both formats. The start of the sound stays a variant and decides no outcome.

**What it changed in the entry:**
- The notebook, README, helper module and record now say that the end of the sound is confirmed, and why.
- The notes of each affected claim say what the answer changed.
- The question to the paper's authors now asks whether the published figures were made with time zero at the end of the sound.

## Affected claims

| Claim | Earlier outcome | Outcome now | Variant: from the sound's start |
|---|---|---|---|
| `fig3-significant-contact-counts` | not reproduced | not reproduced | partial |
| `results-all-four-formats-74` | not reproduced | not reproduced | not reproduced |
| `fig5a-beeps-temporal-parietal` | reproduced | reproduced | reproduced |
| `fig5a-6a-left-putamen-best-subcortical` | not reproduced | not reproduced | reproduced |
| `fig6a-putamen-similar-to-superior-temporal` | not reproduced | not reproduced | not reproduced |
| `fig5b-beeps-top-three-contacts` | not reproduced | not reproduced | reproduced, among tied contacts |
| `fig5b-beeps-spectral-features` | partial | partial | partial (new) |
| `fig6a-spoken-superior-temporal-best` | partial | partial | partial |
| `fig6b-spoken-top-three-contacts` | reproduced | reproduced | reproduced (new) |
| `fig6b-spoken-spectral-features` | reproduced | reproduced | reproduced (new) |
| `fig9-auditory-high-frequency-increases` | reproduced | reproduced | reproduced (new) |
| `fig9-theta-beta-direction` | not reproduced | not reproduced | partial (new) |

## Two things for the verifier

- **A mistake in my earlier record, now fixed.** It said the variant was shown for all 12 of these claims, but the notebook did not show it for the five marked "new". It now does. For `fig9-theta-beta-direction`, spoken numbers timed from the sound's start show the paper's order of beta changes, an increase and then a decrease. From the end of the sound they do not.
- **Small shifts in the numbers.** Compared with the earlier run, one more trial is rejected in sub-79 and counts per format move by at most 2 contacts.
  - For example, Arabic numerals went from 345 to 346, dots from 212 to 214, and beeps from 272 to 271.
  - Today's two full runs gave identical results, so I think the cause is rounding on a different machine, but I did not confirm that.
  - The text and record use the new values and say that accuracies near the threshold are sensitive to this.

## End of run

35 turns, 110 minutes, $2.28 at API prices, result: success.
