# chang-2023 · reconcile · run 52411620504

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "^#" docs/protocol.md; ls . entries/chang-2023 earlier-entry attempts tools; git log --oneline | head -5; wc attempts/chang-2023-0*.yaml
```

```
Tue Dec 29 00:09:40 UTC 2026
1:# Protocol for an attempt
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
[... 887 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/Repeat attempts/,/^## /p' docs/protocol.md; tools/blind.sh audit chang-2023 | cut -c1-1500
```

**Agent calls Bash**

```bash
cat attempts/chang-2023-01.yaml
```

```
## Repeat attempts

When a dataset changes after an attempt, for example after its owners fix
what an attempt found, or when the protocol changes, a new attempt tests the
dataset again. It is made blind: it is an attempt in its own right, not a
check of the one before it.

- **Blind.** The author's runs (author, author-answers and each
  author-revise) see no earlier attempt on the dataset: not its record, entry,
  questions, transcripts or notes, and not the repository's history.
  `tools/blind.sh` takes them out of the checkout before each run and puts
  them back after it, and the run may not fetch the registry's website. The
  author keeps the claims file, unless the earlier attempt is deprecated and
  a reader wrote it again, and writes a new entry under the same name, a new
  notebook from scratch, and the record under the next number (`-02`). The
  verifiers see only this attempt, as always. Each finding is recorded as the
  attempt found it, with nothing about earlier attempts in its statement.
- **Reconcile.** Once the attempt is verified, a separate run, `reconcile`
  (`docs/agents/reconcile.md`), compares it with the attempt before it and
  writes a `reconciliation` block in the new record. It first checks, with
[... 57 more lines not kept]
```

```
<persisted-output>
Output too large (45.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32eef329-26d4-469f-8dc0-d1f4c631b9e1/tool-results/b059wk2oz.txt

Preview (first 2KB):
schema_version: 3
id: chang-2023-01
datasets:
- archive: dandi
  id: "000232"
  version: 0.240510.2038
  doi: 10.48324/dandi.000232/0.240510.2038
  relation: primary
paper: doi:10.1101/2023.08.21.554194
date: 2026-10-17
entry: chang-2023
deprecated:
  date: 2026-10-21
  reason: "Its claims were read from the bioRxiv preprint (doi:10.1101/2023.08.21.554194). The paper has since been published in eLife (doi:10.7554/elife.92620), which is now the paper behind the data, so the claims are to be read again from the publication and the attempt done again."
provenance:
  kind: agent
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/chang-2023-02.yaml
```

```
<persisted-output>
Output too large (106.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32eef329-26d4-469f-8dc0-d1f4c631b9e1/tool-results/bmd4ulap9.txt

Preview (first 2KB):
schema_version: 3
id: chang-2023-02
datasets:
  - archive: dandi
    id: '000232'
    version: 0.240510.2038
    doi: 10.48324/dandi.000232/0.240510.2038
    relation: primary
paper: doi:10.7554/elife.92620
date: 2026-12-28
entry: chang-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,420p attempts/chang-2023-01.yaml | cut -c1-900
```

```
url: https://github.com/catalystneuro/reproduction-registry/actions/runs/39004641583
inputs:
- what: The paper's MATLAB analysis code, read for method choices the Methods leave open (bin sizes,
    smoothing kernel, bootstrap and Bonferroni rule, diagonal LDA, transition definitions, lick windows
    and laser timing of the optogenetic analysis, performance criteria). No data were taken from it.
  source: https://github.com/YitingChang/cross_modal_task at commit 227631ee133709df979b9914c9031cfa992c3736
outcomes:
- claim: fig1e-recording-counts
  outcome: reproduced
  notebook: reproduce_chang_2023.ipynb
  output: claim:fig1e-recording-counts
  notes: Sessions, mice and units per area match exactly; S1 10, 6, 177; S2 8, 5, 162; MM 9, 7, 140; ALM
    13, 8, 256; AMM 110 units in 9 sessions from 7 mice. The units are those left after the paper's
    quality filter.
- claim: fig6-session-counts
  outcome: reproduced
  notebook: reproduce_chang_2023.ipynb
  output: claim:fig6-session-counts
  notes: All 24 counts of sessions and mice per optogenetic condition match the Figure 6 legend. The
    code's performance check, ported here, passes 27 of the 28 cross-modal sham sessions and all other
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,813p attempts/chang-2023-01.yaml
```

```
agrees: true
    outcome: reproduced
    reason: 0, 0, 0 and 0.8%, all within one neuron.
    response: No change.
  - claim: fig2e-stimulus-poststim-units
    agrees: true
    outcome: reproduced
    reason: 36.2, 35.8, 13.6 and 14.5%, all within tolerance.
    response: No change.
  - claim: fig2f-prestim-predicts-touch-response
    agrees: true
    outcome: reproduced
    reason: Cell 27. MM r = 0.958 (28 neurons) and ALM r = 0.841 (25 neurons), both p < 1e-4.
    response: No change.
  - claim: fig3b-rule-decoding
    agrees: true
    outcome: reproduced
    reason: Cell 29. True medians 0.606, 0.617, 0.708 and 0.682 are all within tolerance and above
      shuffled. The S1 shuffled median is 0.564 against the paper's 0.50. Problem 7, that the notebook's
      shuffled medians (0.53 to 0.56) are above the paper's, from a single permutation per session, which
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^[a-z_]*:" attempts/chang-2023-02.yaml; python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/chang-2023-01.yaml'));b=yaml.safe_load(open('attempts/chang-2023-02.yaml'))
A={o['claim']:o for o in a['outcomes']};B={o['claim']:o for o in b['outcomes']}
print(len(A),len(B))
for k in B: print(k,'|',A.get(k,{}).get('outcome'),'|',B[k]['outcome'],'' if k in A else 'NEW')
print('only earlier',[ (k,A[k]['outcome']) for k in A if k not in B])
print(set(a)|set(b), len(a['findings']),len(b['findings']))
for i,f in enumerate(b['findings'],1): print(i,{k:v for k,v in f.items()})
E
```

```
1:schema_version: 3
2:id: chang-2023-02
3:datasets:
9:paper: doi:10.7554/elife.92620
10:date: 2026-12-28
11:entry: chang-2023
12:provenance:
23:inputs:
32:outcomes:
771:findings:
928:verifications:
29 49
fig1d-trial-outcomes | None | reproduced NEW
fig1d-performance-equal | None | reproduced NEW
fig1-lick-onsets-after-stimulus | None | reproduced NEW
fig1g-alm-gating | None | partially_reproduced NEW
fig1s1k-amm-visual | None | reproduced NEW
fig1s2b-rates-span-orders | None | reproduced NEW
fig1h-thit-tcr-discriminability | None | partially_reproduced NEW
fig1h-enhanced-when-relevant | None | reproduced NEW
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 125,145p transcripts/chang-2023/author-revise-1.md | cut -c1-1500; sed -n 2700,2730p transcripts/chang-2023/author.md | cut -c1-2500; sed -n 1,40p transcripts/chang-2023/author-revise-1.md|cut -c1-400; ls transcripts/chang-2023; cat tools/blind.sh; cat docs/agents/reconcile.md | head -80
```

````
**Agent calls Bash**

```bash
ls -la attempts | grep chang; ls executed summaries claims transcripts/chang-2023 | grep -i chang; ls -la executed/chang-2023* ; cat entries/chang-2023/entry.yaml entries/chang-2023/README.md questions/chang-2023.yaml; nproc; free -g
```

```
-rw-r--r--  1 runner runner  49512 Dec 28 20:59 chang-2023-02.yaml
chang-2023.yaml
chang-2023
chang-2023-01.md
transcripts/chang-2023:
total 1188
drwxr-xr-x 3 runner runner   4096 Dec 28 20:35 .
drwxr-xr-x 3 runner runner   4096 Dec 28 21:08 ..
-rw-r--r-- 1 runner runner    643 Dec 28 20:35 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 28 20:26 .venv
-rw-r--r-- 1 runner runner 368628 Dec 28 20:29 1_behavior_and_single_neurons.ipynb
-rw-r--r-- 1 runner runner 493894 Dec 28 20:34 2_populations.ipynb
-rw-r--r-- 1 runner runner 329159 Dec 28 20:35 3_inhibition.ipynb
[... 200 more lines not kept]
````

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
def f(o,k):
    if isinstance(o,dict):
        if k in o: print(json.dumps(o[k],indent=1))
        for v in o.values(): f(v,k)
f(s,'reconciliation'); f(s,'findings')
E
grep -ln "^reconciliation" attempts/*.yaml; grep -n "^#" docs/pilot-notes.md
```

```
{
 "description": "A repeat attempt's comparison with the attempt before it, written by the reconcile step once this attempt, made blind, has been verified (docs/protocol.md, \"Repeat attempts\"). A finding of this attempt that no item of `findings` points at is new.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "earlier",
  "date",
  "blind",
  "findings"
 ],
 "properties": {
  "earlier": {
   "description": "The id of the attempt compared with.",
   "type": "string"
  },
  "date": {
   "type": "string",
   "format": "date"
  },
  "blind": {
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "chang-2023-01|earlier attempt|summaries/|first attempt|earlier-entry|xmodal|reproduce_chang" transcripts/chang-2023/author*.md | cut -c1-400; ls summaries | grep chang; ls -a transcripts/chang-2023/attempt-01; git log --format='%h %ad %s' -- summaries/chang-2023-01.md attempts/chang-2023-01.yaml | head; sed -n 120,175p transcripts/chang-2023/author-revise-1.md | cut -c1-600
```

```
transcripts/chang-2023/author-report.md:1:The blind attempt on `chang-2023` is finished: all 49 claims were tested, with 40 reproduced, 8 partially reproduced, 1 not reproduced and none blocked. The final check has 0 errors, and the handover package is in `executed/chang-2023/handover`. I came across no earlier attempt's results. Nothing was committed, and I did not verify my own work.
transcripts/chang-2023/author-revise-1.md:135:chang-2023-01.md
transcripts/chang-2023/author.md:2718:- "it is blind... Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone... If you come across an earlier attempt's results by accident, say so in your report." (None
transcripts/chang-2023/author.md:2788:2. Build notebook `entries/chang-2023/reproduce_chang_2023.ipynb` (possibly generated from a script in $TMPDIR; no outputs), `entry.yaml`, `requirements.in`, `README.md`.
transcripts/chang-2023/author.md:5910:The blind attempt on `chang-2023` is finished: all 49 claims were tested, with 40 reproduced, 8 partially reproduced, 1 not reproduced and none blocked. The final check has 0 errors, and the handover package is in `executed/chang-2023/handover`. I came across no earlier attempt's results. Nothing was committed, and I did not verify my own work.
chang-2023-01.md
.
..
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
recorder-report.md
recorder.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 summaries/chang-2023-01.md; grep -rn "summaries" tools/blind.sh .github/workflows/*.y*ml docs/protocol.md docs/agents/*.md | head; cat entries/chang-2023/entry.yaml entries/chang-2023/README.md earlier-entry/entry.yaml
```

```
Most main findings held up: MM and ALM carry the rule before the stimulus more strongly than S1 and S2, this state predicts the touch response and follows rule switches, and inhibiting MM or ALM before the stimulus lowers tactile sensitivity. The ALM inhibition result sits at the edge of significance and shifts with the bootstrap draw. Trajectory distance and subspace overlap held in direction but not in strength, and the paper does not state the normalization units. Block switches did not reproduce against the reported 88 and 91, probably because the paper counts every block including each session's first. Probe locations could not be tested because the dataset lacks electrode coordinates and histology.
docs/agents/recorder.md:9:2. Write the attempt's summary in a new file, `summaries/{attempt}.md`: one paragraph of at most five short sentences and under 120 words, with no heading, shown at the top of the dataset's page on the site. Its reader knows the field but not this paper, and wants to know at a glance whether the paper's main findings hold up in this data. From the same sources as the notes:
schema_version: 1
name: chang-2023
type: reproduction
title: Rule-based modulation of a sensorimotor transformation across cortical areas (Chang et al. 2024)
description: Tests the findings of Chang, Finkel, Xu and O'Connor (2024) on dandiset 000232, which holds
  silicon probe recordings from S1, S2, MM, ALM and AMM of mice that switch between responding to
  touch and to light, and the behavior of mice with optogenetic inhibition of six sites in that task and
  in a simple tactile detection task. One notebook each for behavior and single neurons, for population
  decoding, trajectories and block transitions, and for the inhibition experiments.
license: Apache-2.0
python: "3.13"
notebooks:
- path: 1_behavior_and_single_neurons.ipynb
  title: Behavior and single neurons (Figures 1 and 2, and the Discussion)
  runtime_minutes: 4
- path: 2_populations.ipynb
  title: Decodi
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 156,700p docs/pilot-notes.md; ls docs docs/pilot-notes | head -60; git log --format='%h %ad %s' -- docs/protocol.md 2>/dev/null | head; grep -n "pilot-1[5-9]\|pilot-20" docs/*.md | cut -c1-300 | head -60
```

```
## Protocol pilot-7 (2026-10-15): data in other archives

001933 showed that a blocked claim can mean two different things. Eight of
its claims rest on imaging, proteomics and blots that the paper deposited
in the BioImage Archive, PRIDE and Zenodo; they were blocked with
`data_missing`, the same reason as data that are public nowhere. pilot-7
adds a fourth data kind, `elsewhere`, for a claim whose data the dandiset
does not hold because the paper put them in another public archive. The
claim names the archive and a pinned identifier under `where`, is tested on
those data like any other claim, and is counted on its own, apart from the
dandiset's claims and from `with_inputs` claims. It is never blocked with
`data_missing`; if it cannot be tested here, the reason is the one that
applies, such as `too_large` or `not_runnable`. `data_missing` now means
public nowhere. The README table leaves these claims out, and each
dandiset's page shows them in a line of their own.

Attempts recorded under pilot-6 keep their claims as they are.

- [000004, Chandravadia et al. 2020](pilot-notes/chandravadia-2020-01.md)
- [002013, Amjad et al. 2025](pilot-notes/amjad-2025-01.md)
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
for f in churchland-2012-02 watson-2016-03 hires-2015-02 wang-2025-02; do echo "=== $f"; grep -n deprecated attempts/${f%-0*}-0*.yaml; sed -n '/^reconciliation/,/^[a-qs-z]/p' attempts/$f.yaml | cut -c1-700| head -130; done; grep -l "found: on_prompt" attempts/*.yaml | wc -l
```

```
=== churchland-2012-02
reconciliation:
  earlier: churchland-2012-01
  date: '2026-11-25'
  blind: false
  blind_note: The author saw no record, entry, notebook, question or transcript of churchland-2012-01, and
    tools/blind.sh audit finds only links to the pilot notes and the site in the protocol and README it was
    given, and its own record. It did read the header of the claims file, which churchland-2012-01's author
    wrote and which the protocol lets it keep. That header names two faults that attempt found in the files
    (the wrapped first entry of spike_times_index and the clock resets of the 2010 file) and says that sub-Nitschke
    ses-20090910 is consistent with the N-9-10-2010 dataset; the author said in its report that it could not
    check either fault against that attempt and tested the clock itself. It saw none of the earlier outcomes
    or numbers.
  findings:
  - finding: 1
    status: still_present
    now: 1
    note: Both report that the Units tables hold 192 units per session, one per electrode, and not the paper's
      146 and 218 sorted isolations. The rest of the earlier finding (the single-electrode datasets, the EMG,
      the leech and the walking-monkey data are not in the dandiset) is reported in finding 2.
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^### 5. Record/,/^### 6/p' docs/protocol.md; sed -n '/^### 3. Write the entry/,/^### 5/p' docs/protocol.md; sed -n 771,800p attempts/chang-2023-02.yaml; tail -15 attempts/chang-2023-02.yaml
```

```
### 5. Record the attempt

Write `attempts/<paper>-<nn>.yaml`, numbered after the paper's earlier attempts.

- **`datasets`**: every dataset the attempt used, each with `archive`, `id`,
  the pinned `version`, its `doi` where the archive gives one, and
  `relation` as `papers/datasets/<paper>.yaml` gives it (`primary` or
  `reuses`). Use as many of the paper's datasets as can be loaded.
- **`missing_datasets`**: each dataset the paper's claims rest on that this
  attempt could not use, with `archive` and `id` where it has them, and
  `why` (not in any open archive, not yet converted, unreadable). A missing
  dataset does not stop the attempt: test what the others allow, and block
  each claim that needs a missing one with `dataset_missing`. The site flags
  the attempt, so that a later one can add the dataset.

- **One outcome per claim**, including blocked ones. The outcome describes the
  result, not the method:
  - `reproduced`: the result matches the claim.
  - `partially_reproduced`: the effect is present but weaker, or holds only in
    part.
[... 268 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,glob
for f in sorted(glob.glob('entries/chang-2023/*.ipynb'))+['earlier-entry/reproduce_chang_2023.ipynb']:
    nb=json.load(open(f)); print('=====',f,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source']); t=c['metadata'].get('tags',[])
        if (i<14 or any('finding' in x or 'sanity' in x for x in t)) : print('---',i,c['cell_type'],t); print(s[:2600])
E
```

```
<persisted-output>
Output too large (54.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32eef329-26d4-469f-8dc0-d1f4c631b9e1/tool-results/b7fjw7570.txt

Preview (first 2KB):
===== entries/chang-2023/1_behavior_and_single_neurons.ipynb 66
--- 0 markdown []
# Chang et al. (2024) from dandiset 000232, part 1. Behavior and single neurons

**Paper.** Chang YT, Finkel EA, Xu D, O'Connor DH (2024). Rule-based modulation of a sensorimotor transformation
across cortical areas. *eLife* 12:RP92620. [doi:10.7554/eLife.92620](https://doi.org/10.7554/eLife.92620). The claims
were written from the full text of the version of record.

**Dataset.** [DANDI:000232](https://dandiarchive.org/dandiset/000232/0.240510.2038), version 0.240510.2038, the
version the paper cites and the only published one. The files are streamed, not downloaded.

**Other inputs.** The paper's code, [cross_modal_task](https://github.com/YitingChang/cross_modal_task) at commit
227631e, for method details (cited where used), and the authors' processed data at Zenodo,
[10.5281/zenodo.11176244](https://doi.org/10.5281/zenodo.11176244), to check that the trials are theirs.

All claims are tested, none is blocked. Each random result is computed under the claim's seed and four more
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/chang-2023/cross_modal.py; cat entries/chang-2023/requirements.in
```

```
<persisted-output>
Output too large (47.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32eef329-26d4-469f-8dc0-d1f4c631b9e1/tool-results/buap3kf9k.txt

Preview (first 2KB):
"""Loading and measures for DANDI:000232 (Chang, Finkel, Xu & O'Connor 2024, "chang-2023").

Where each choice comes from. "Criterion" is claims/chang-2023.yaml, which cites the paper's Methods and
its code (github.com/YitingChang/cross_modal_task at commit 227631e). "Code" is that repository.

- Trials. The deposited tables already lack the trials the paper removes (last 20 of a session, licks from
  -1 to 0.1 s in the recordings), which the notebook's data check shows, so none is removed again.
- Bins: 10 ms from -1 to 2.5 s (CM_data_array.m), smoothed over 5 bins with a Gaussian of s.d. one bin,
  which is what MATLAB's smoothdata(x, 'gaussian', 5) does; its edges are renormalised. 100 ms bins raw.
- Trial types: block (touch, light) x stimulus (tactile, visual) x response (right, left, none), as in the
  code. Index b*6 + s*3 + d. Trials of block type "Change" (the free drop) belong to none.
- Early and late transition, and trials from the first hit on: +CM/Process.m, GetTransitionInfo.
- Laser-only trials of the simple task: the change plotted by the code for Figure 6j is line 219 of
  Figure_6/photoinhibition_analysis_tactileDetection.m, lick_prob(2,2) - lick_prob(4,1) ("iti vs. window after laser
  offset"). `inhibition_counts` gives both terms as T_split_after and T_split_before.
- Spike times are binned with a 1 microsecond guard against floating point error at bin edges (a standard
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cat earlier-entry/xmodal.py | head -420; ls executed 2>/dev/null
```

```
Exit code 2
"""Loading and measures for dandiset 000232 (Chang, Finkel, Xu & O'Connor, cross-modal selection task).

Chang Y-T, Finkel EA, Xu D, O'Connor DH. Rule-based modulation of a sensorimotor transformation
across cortical areas. bioRxiv doi:10.1101/2023.08.21.554194 (version 2, March 2024).

The dandiset holds three kinds of NWB file, all streamed here from the archive at the pinned
version; nothing is written to disk:

- 49 silicon-probe sessions (`*_behavior+ecephys.nwb`) of the cross-modal selection task, one
  cortical area per session (S1, S2, MM, ALM, AMM; named in `experiment_description` and in the
  electrode group's `location`). Each holds a trials table and a Units table of spike times.
- 112 optogenetic sessions of the cross-modal task and 29 of a tactile detection task
  (`*_behavior.nwb`), with a trials table that includes laser onsets and offsets.

Trial coding (checked against the data in the notebook): `blockType` "Whisker" is the
respond-to-touch block, "Visual" the respond-to-light block and "Change" the cue trial (water on
the 9th trial of a block), which the paper's code leaves out of every analysis. `response` is 1
for a right lick, 2 for a left lick and 0 for no lick (3 appears only on trials without a
stimulus). A tactile trial has `somOnset_times`, a visual trial `visOnset_times`. In the
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/chang-2023.yaml | cut -c1-900; grep -nE "WebFetch|WebSearch|curl |git (log|show|fetch)|github.com" transcripts/chang-2023/author*.md | cut -c1-220 | head -60; grep -n -i "clock\|performance check\|behavioral filter\|z-score\|0\.01\b" attempts/chang-2023-02.yaml | cut -c1-260 | head -50; cat questions/chang-2023.yaml 2>/dev/null | head -20
```

```
# Claims for Chang, Finkel, Xu & O'Connor (2024), "Rule-based modulation of a sensorimotor
# transformation across cortical areas", eLife 12:RP92620, on DANDI:000232.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record (eLife, 6 June 2024, doi 10.7554/eLife.92620.3), full text as in
# paper/10.7554-elife.92620.txt: Abstract, Introduction, Results, Discussion, Materials and methods,
# Table 1, the legends of Figures 1 to 6, Data availability. No PDF was supplied. The paper's
# supplement is its figure supplements (Figure 1 S1 and S2, Figure 3 S1, Figure 4 S1, Figure 5 S1,
# Figure 6 S1 and S2). Their legends are NOT in the text supplied. Every number used here from a
# figure supplement is printed in the Results, which is quoted; what the panels show was read from
# the README files of the paper's code. Figures 1, 5 and 6 were looked at as the images in
# the code repository.
#
# Code read: https://github.com/YitingChang/cross_modal_task at commit
# 227631ee133709df979b9914c9031cfa992c3736 (2024-05-31). The paper archives commit
# 278d6db031bbbed1da53d58f824fd29fffe09e63 (Software Heritage); the later commits add only a licence
# and a README reference. MATLAB scripts, one folder per figure; CM_data_array.m builds the firing
# rate arrays, +CM/Process.m the trial outcomes, session filter and transitions, +CM/Inhibition.m the
# lick data of the inhibition sessions, +CM/Statistics.m the bootstrap and shuffle. The code reads
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "earlier\|previous attempt\|attempt" claims/chang-2023.yaml | head; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/32eef329-26d4-469f-8dc0-d1f4c631b9e1/tool-results/b7fjw7570.txt; grep -n "^=====\|^---" $F | head -90
```

```
760:    The paper prints intervals and no point value; the attempt reports both. The code leaves the
1:===== entries/chang-2023/1_behavior_and_single_neurons.ipynb 66
2:--- 0 markdown []
37:--- 1 code []
57:--- 2 markdown []
61:--- 3 code ['sanity']
79:--- 4 markdown []
83:--- 5 code ['sanity']
103:--- 6 code ['sanity']
111:--- 7 markdown []
119:--- 8 markdown []
123:--- 9 code ['finding-removed-trials']
128:--- 10 code ['finding-undocumented-columns']
132:--- 11 code ['finding-electrode-location']
136:--- 12 code ['finding-isi-violations']
143:--- 13 markdown []
156:===== entries/chang-2023/2_populations.ipynb 69
157:--- 0 markdown []
188:--- 1 code []
208:--- 2 markdown []
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p entries/chang-2023/cross_modal.py
```

```
CORRECT = [THIT, VCR, TCR, VHIT]                                # order of the code's `tts`
SEED_STEPS = [0, 1000, 2000, 3000, 4000]


def seed_of(claim, step=0, extra=0):
    """The protocol's seed for a claim (plus 1000 to 4000 for the repeats, plus 1, 2.. for more generators)."""
    return (zlib.crc32(f"chang-2023/{claim}".encode()) + step + extra) % (2 ** 32)


# ---------------------------------------------------------------- loading

def _retry(f, n=5):
    for k in range(n):
        try:
            return f()
        except Exception:
            if k == n - 1:
                raise
            time.sleep(3 * (k + 1))

[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^def \|^class " entries/chang-2023/cross_modal.py earlier-entry/xmodal.py; sed -n '/^def load_file/,/^def _split/p' earlier-entry/xmodal.py | head -150
```

```
entries/chang-2023/cross_modal.py:49:def seed_of(claim, step=0, extra=0):
entries/chang-2023/cross_modal.py:56:def _retry(f, n=5):
entries/chang-2023/cross_modal.py:66:def list_assets():
entries/chang-2023/cross_modal.py:75:def _open(asset_id):
entries/chang-2023/cross_modal.py:81:def _ragged(t, key, n):
entries/chang-2023/cross_modal.py:87:def smooth(x):
entries/chang-2023/cross_modal.py:95:def _load(item):
entries/chang-2023/cross_modal.py:148:def blocks_of(s):
entries/chang-2023/cross_modal.py:159:def _label(s):
entries/chang-2023/cross_modal.py:181:def load_all():
entries/chang-2023/cross_modal.py:193:def without_units(s, bad):
entries/chang-2023/cross_modal.py:201:def zenodo_table(name):
entries/chang-2023/cross_modal.py:224:def _auc_boot(pos, neg, npos, nneg, nk, nboot, seed):
entries/chang-2023/cross_modal.py:251:def auc_boot(sessions, value, pos_types, neg_types, seed, nboot=1000):
entries/chang-2023/cross_modal.py:273:def three_in_a_row(sig):
entries/chang-2023/cross_modal.py:277:def zscored(s, types):
entries/chang-2023/cross_modal.py:287:def boot_mean_ci(x, rng, nboot=1000):
entries/chang-2023/cross_modal.py:293:def ci(x):
entries/chang-2023/cross_modal.py:299:def psth_permutation(s, type_a, type_b, rng, nshuffle):
entries/chang-2023/cross_modal.py:328:def pack(sessions, key, types=CORRECT, mask=None):
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json,glob,re
for f in sorted(glob.glob('entries/chang-2023/*.ipynb'))+['earlier-entry/reproduce_chang_2023.ipynb']:
    nb=json.load(open(f)); 
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if c['cell_type']=='code' and re.search(r'clock|performance_check|session_filter|passes|laser.*(1\.6|2\.7|dur)|electrode|ISI|shank',s): print('---',f[-30:],i,c['metadata'].get('tags',[])); print(s[:3500])
E
```

```
--- avior_and_single_neurons.ipynb 5 ['sanity']
def outcome_table(sessions, drop=0):
    v = []
    for s in sessions:
        t = dict(s, type=np.where(np.arange(s["n"]) < s["n"] - drop, s["type"], -1))
        c = cm.outcome_counts(t)
        v.append(c / c.sum(1, keepdims=True))
    return 100 * cm.mouse_mean(sessions, v)
for d in (0, 20):
    m = outcome_table(four, d)
    print(f"last {d} trials removed: touch {m[:, 0].mean(0).round(1)}, light {m[:, 1].mean(0).round(1)} ({', '.join(cm.OUTCOMES)})")
print("Figure 1d: touch 36, 38, 13, 13; light 35, 40, 14, 12")

# Clock: the units of a session should tell the stimulus just after onset, and licking later on.
rng = np.random.default_rng(cm.seed_of("fig2e-stimulus-discriminability-after", 0, 9))
clock = pd.DataFrame([(s["name"], a, s["n_units"], *cm.stimulus_and_lick_p(s, rng)) for a in rec for s in rec[a]],
                     columns=["session", "area", "units", "stimulus", "p_stimulus", "lick", "p_lick"])
print(clock.round(3).to_string(index=False))
bad = clock[(clock.p_stimulus > 0.05) & (clock.p_lick > 0.05)]
print("sessions where neither is decoded at p < 0.05:", list(bad.session))
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^def opto_licks/,/^def hierarchical/p' earlier-entry/xmodal.py; mkdir -p $TMPDIR/code; B=https://raw.githubusercontent.com/YitingChang/cross_modal_task/227631ee133709df979b9914c9031cfa992c3736; curl -s "https://api.github.com/repos/YitingChang/cross_modal_task/git/trees/227631ee133709df979b9914c9031cfa992c3736?recursive=1" | python3 -I -c "import json,sys
for f in json.load(sys.stdin)['tree']: print(f['path'],f.get('size'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/^def stimulus_and_lick_p/,/^def within/p;/^def inhibition_counts/,/^def _draw/p' entries/chang-2023/cross_modal.py; grep -n -B2 -A3 -i "YT085_200322\|YT084\|YT086" attempts/chang-2023-02.yaml | cut -c1-500; grep -n -i "60%\|55%\|session filter\|behavioral filter\|performance" attempts/chang-2023-02.yaml | head -20; grep -n -A12 "fig2f" attempts/chang-2023-02.yaml | sed -n 1,40p
```

```
def stimulus_and_lick_p(s, rng, nperm=200):
    """Clock check: accuracy of decoding the stimulus (0 to 100 ms) and lick against no lick (300 to 600 ms) from
    the session's units, and the share of label permutations that do at least as well."""
    k = s["type"] >= 0
    out = []
    for X, y in ((s["post"][:, k].T, s["som"][k].astype(int)),
                 (s["raw"][:, k, 130:160].mean(-1).T.astype(float), (s["resp"][k] > 0).astype(int))):
        seed = int(rng.integers(2 ** 31))
        a = cv_accuracy(diagonal_lda, X, y, seed)
        null = [cv_accuracy(diagonal_lda, X, rng.permutation(y), seed) for _ in range(nperm)]
        out += [a, (1 + np.sum(np.array(null) >= a)) / (nperm + 1)]
    return out


def within(value, expected, tolerance):
def inhibition_counts(s):
    """Lick outcomes per condition (Inhibition.m, GetBehavInfo and GetBehavInfo_tDetection): {name: bool array}.

    Conditions end in 0 (no light), 1 (light before onset) or 2 (light from onset). Cross-modal task: Hit and FA in
    the touch block (T, right licks) and the light block (V, left licks) from the scored response. Simple task: right
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/chang-2023/3_inhibition.ipynb'))
for i in list(range(1,14)): print('---',i,nb['cells'][i]['metadata'].get('tags')); print(''.join(nb['cells'][i]['source']))
nb=json.load(open('entries/chang-2023/1_behavior_and_single_neurons.ipynb'))
for i in [1,2,3,4,6,7,8,9,10,12,13]: print('--- A',i,nb['cells'][i]['metadata'].get('tags')); print(''.join(nb['cells'][i]['source']))
E
```

```
--- 1 None
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import cross_modal as cm

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
np.set_printoptions(legacy="1.25", linewidth=180)
cm.style()
started = time.time()
files = cm.load_all()
inh = [s for s in files if not s["recording"]]
for s in inh:
    s["counts"] = cm.inhibition_counts(s)
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rhn -A3 "status: fixed" attempts/*.yaml | grep -i "same version\|not confirmed\|no problem\|does not hold\|was never" | cut -c1-400 | head -12; grep -h -A4 "status: not_checked" attempts/*.yaml | head -40; python - <<'E'
import yaml,glob
for f in glob.glob('attempts/*.yaml'):
    d=yaml.safe_load(open(f)); r=d.get('reconciliation')
    if not r: continue
    e=yaml.safe_load(open(f'attempts/{r["earlier"]}.yaml'))
    if [x['version'] for x in d['datasets']]==[x['version'] for x in e['datasets']]:
        for x in r['findings']:
            if x['status']=='fixed': print(f,x)
E
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/chang-2023-02.yaml'))
for o in a['outcomes']:
    if o['claim'].startswith(('fig2f','fig5b','fig6s1b','fig6i','fig6j','fig6c-motor','fig1h-thit','fig2c','fig4s1h','fig5e','fig2e','fig3s1b')): print(yaml.safe_dump(o,width=150,sort_keys=False))
c=yaml.safe_load(open('claims/chang-2023.yaml'))
for x in c['claims']:
    if x['id'].startswith(('fig2f','fig5b','fig6s1b','fig6i','fig6j')): print(yaml.safe_dump(x,width=150,sort_keys=False))
E
```

```
status: not_checked
    note: This finding records no problem (severity none) but checks that passed, a shared clock of
      spikes and events, the photostimulation onsets against the laser traces, and the same 158 assets
      in the draft; pilot-20 no longer records such checks as findings. The blind attempt repeated the
      clock check in its notebook and could not establish the clock in sub-210862 ses-20130626, where
--
    status: not_checked
    note: The questions are on the Krausz et al. hexLevelDf table on Mendeley Data, not on DANDI:001552, and the
      table could not be read; the earlier attempt's link and the file list's link both answer HTTP 403 with a
      Cloudflare challenge (earlier_findings.ipynb, earlier-finding-9).
  - finding: 10
--
    status: not_checked
    note: The values of the nom_rwd columns can be read only from hexLevelDf, whose download was refused (HTTP 403,
      Cloudflare challenge, earlier_findings.ipynb, earlier-finding-11).
  outcomes:
  - claim: krausz-included-observations
--
    status: not_checked
    note: The finding is about the paper's text (the Methods and Results against Appendix 1, table 1d), not the files, so no
[... 20 more lines not kept]
```

```
claim: fig1h-thit-tcr-discriminability
outcome: partially_reproduced
notebook: 1_behavior_and_single_neurons.ipynb
output: claim:fig1h-thit-tcr-discriminability
measured:
- 29.9
- 18.5
- 37.1
- 22.3
seed_sensitive: true
notes: 29.9% in S1, 18.5% in S2, 37.1% in MM and 22.3% in ALM; three of four are within tolerance, MM is above it (32.9 plus or minus 3.3). Over the five
  seeds S1 is 29.9, 28.2, 30.5, 28.2, 29.4; S2 18.5, 17.9, 19.8, 16.7, 19.1; MM 37.1, 34.3, 34.3, 34.3, 34.3; ALM 22.3, 22.3, 22.3, 21.9, 22.7. Seeds +1000,
  +3000 and +4000 put all four within tolerance (reproduced), +2000 three. With permuted labels at most 0.7% are significant.
deviations:
- The Bonferroni bounds are the smallest and largest of 1000 bootstrap samples (CM_ROC_block_stimulus.m and CM_ROC_tHit_tCR.m), which makes counts near
  the threshold depend on the draw.
- The files already lack the trials the paper removes (Methods, last 20 trials and early licks), so none is removed again.

claim: fig2c-rule-discriminability
outcome: reproduced
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls executed; python -c "import h5py,remfile,numba,sklearn,matio,scipy;print('ok')"; which uv; python tools/entry.py --help | head -30; grep -n '"""' tools/entry.py | head -4; for f in attempts/arbabi-2023-02 attempts/yang-2025-02; do e=$(sed -n 's/^entry: //p' $f.yaml); ls entries/$e; grep -n -A3 earlier_findings entries/$e/entry.yaml; done
cd $TMPDIR/code; B=https://raw.githubusercontent.com/YitingChang/cross_modal_task/227631ee133709df979b9914c9031cfa992c3736
for p in Figure_4/CM_PCA_distnace.m Figure_4/CM_Subspace_overlap.m "Figure_4%E2%80%93figure_supplement_1/CM_coding_dimension_bootstrapping.m" "Figure_4%E2%80%93figure_supplement_1/CM_coding_dimension.m" Figure_3/CM_Classification_correctTrials.m %2BCM/Inhibition.m photoinhibition_processing.m photoinhibition_preprocessing.m; do curl -sfO "$B/$p" || echo fail $p; done; ls -la
grep -n -i "range\|0\.01\|zscore\|normaliz\|> *10\|>= *10\|soft" CM_PCA_distnace.m CM_Subspace_overlap.m CM_coding*.m CM_Class*.m | cut -c1-220; grep -n -i -A60 "PerfControl" Inhibition.m | head -120
```

**Agent calls Bash**

```bash
grep -n -i "soft normal\|soft-normal\|normaliz\|fewer than ten\|more than ten\|at least 10\|ten units" paper/*.txt | grep -i "" | cut -c1-900 | head -20; ls paper | head; grep -n -i "unit 127\|YT084" paper/10.7554-elife.92620.txt | cut -c1-300 | head
```

```
Tue Dec 29 00:11:33 UTC 2026
ls: cannot access 'executed': No such file or directory
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py,remfile,numba,sklearn,matio,scipy;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
[... 237 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o -i ".\{250\}soft.normaliz.\{250\}" paper/10.7554-elife.92620.txt; echo; grep -o -i ".\{200\}\(fewer than ten\|fewer than 10\|less than ten\|at least ten\|ten units\|10 units\|10 neurons\|ten neurons\).\{200\}" paper/10.7554-elife.92620.txt; echo; grep -o -i ".\{120\}\(unit 127\|#127\|YT084\).\{160\}" paper/10.7554-elife.92620.txt|head -5; grep -o -i ".\{200\}laser.\{0,40\}catch.\{200\}\|.\{200\}35%.\{300\}" paper/10.7554-elife.92620.txt | head -5; sed -n 1,60p $TMPDIR/code/CM_Subspace_overlap.m; sed -n 38,60p $TMPDIR/code/CM_PCA_distnace.m; sed -n 36,56p $TMPDIR/code/CM_Classification_correctTrials.m
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r entries/chang-2023/requirements.lock.txt && v/bin/python -c "import h5py,remfile,numba,sklearn,matio;print('ok')"
curl -s https://zenodo.org/api/records/11176244 | python3 -I -c "import json,sys; [print(f['key'],f['size']) for f in json.load(sys.stdin)['files']]"
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/ex.py <<'E'
import sys,time; sys.path[:0]=['entries/chang-2023','earlier-entry']
import numpy as np, cross_modal as cm
from concurrent.futures import ThreadPoolExecutor
t0=time.time()
assets=cm.list_assets(); print(len(assets))
def meta(it):
    with cm._open(it[1]) as f:
        r=dict(path=it[0],desc=f["general/experiment_description"][()].decode(),name=f["session_description"][()].decode())
        t=f["intervals/trials"]; on=t["stimOnset_times"][()]
        if "units" in f:
            u=f["units"]; r.update(ucols=list(u),desc_u={k:str(u[k].attrs.get("description")) for k in u},ids=u["id"][()],el={k:sorted(set(map(str,f["general/extracellular_ephys/electrodes"][k][()].astype(str))))[:4] for k in f["general/extracellular_ephys/electrodes"]},n_el=len(f["general/extracellular_ephys/electrodes/id"]),groups=list(f["general/extracellular_ephys"]))
        else:
            a,b=t["optoOnset_times"][()]-on,t["optoOffset_times"][()]-on
            k=~np.isnan(a); r["odd"]=[(round(x,2),round(y-x,2)) for x,y in zip(a[k],b[k]) if (round(x,1),round(y-x,1)) not in ((-.8,.8),(0.,2.))]
        return r
with ThreadPoolExecutor(12) as ex: M=list(ex.map(meta,assets))
rec=[m for m in M if 'ids' in m]
print(time.time()-t0)
print({tuple(m['ucols']) for m in rec}); print(rec[0]['desc_u']); print(rec[0]['el'],{m['n_el'] for m in rec},rec[0]['groups'])
print(all((m['ids']==np.arange(len(m['ids']))).all() for m in rec))
print([(m['path'],len(m['ids'])) for m in rec if 'YT084' in m['name']])
for m in M:
    if m.get('odd'): print(m['name'],m['desc'][:80],len(m['odd']),m['odd'][:4])
E
$TMPDIR/v/bin/python $TMPDIR/ex.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ex2.py <<'E'
import sys,time; sys.path[:0]=['entries/chang-2023']
import numpy as np, cross_modal as cm, re
from concurrent.futures import ProcessPoolExecutor
t0=time.time()
A=cm.list_assets()
sham=[a for a in A if 'ecephys' not in a[0]]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: S=[s for s in ex.map(cm._load,sham) if s['task']=='cross-modal']
    print(len(S),time.time()-t0)
    def check(s,realign):
        on,dur=np.round(s['opto_on'],1),np.round(s['opto_off']-s['opto_on'],1)
        nos=~s['som']&~s['vis']; sh=np.where(realign&nos&(on==0)&(dur==.8),.8,0)
        rl=[x-d for x,d in zip(s['rlick'],sh)]; ll=[x-d for x,d in zip(s['llick'],sh)]; on=np.round(on-sh,1)
        ok=~(cm.licked(rl,-.2,0)|cm.licked(rl,0,.1)|cm.licked(ll,-.2,0)|cm.licked(ll,0,.1))
        free=np.isnan(on); T,V=s['block']=='Whisker',s['block']=='Visual'; r=s['resp']
        m=lambda x: round(float(np.mean(x)),2) if len(x) else np.nan
        th=r[T&s['som']&free&ok]==1; vh=r[V&s['vis']&free&ok]==2; tc=r[T&s['vis']&free&ok]==0; vc=r[V&s['som']&free&ok]==0
        c=[(m(cm.licked(p,0,2)[B&nos&o&ok]),(B&nos&o&ok).sum()) for B,p in ((T,rl),(V,ll)) for o in (on<0,on==0)]
        h=[m(th),m(th),m(vh),m(vh)]
        res=[m(th)>=.35,m(vh)>=.35,m(np.r_[th,tc])>=.55,m(np.r_[vh,vc])>=.55,m(np.r_[th,tc,vh,vc])>=.6]+[a[0]<b and a[0]<=.75 for a,b in zip(c,h)]
        return res,(m(th),m(vh),m(np.r_[th,tc]),m(np.r_[vh,vc]),m(np.r_[th,tc,vh,vc]),c)
    for re_ in (False,True):
        for s in S:
            a,b=check(s,re_)
            if not all(a): print('realign',re_,s['name'],s['site'],[i+1 for i,x in enumerate(a) if not x],b)
E
$TMPDIR/v/bin/python $TMPDIR/ex2.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ex3.py <<'E'
import sys,time; sys.path[:0]=['entries/chang-2023']
import numpy as np, cross_modal as cm
from concurrent.futures import ProcessPoolExecutor
A=[a for a in cm.list_assets() if any(k in a[0] for k in ('YT084','YT086','YT085')) and 'ecephys' in a[0]]
if __name__=='__main__':
    t0=time.time()
    z=cm.zenodo_table("cm_ephy_100msBin.mat"); print(list(z),{k:getattr(v,'shape',None) for k,v in z.items()})
    for k,v in z.items(): print(k, type(v.ravel()[0]), getattr(v.ravel()[0],'shape',None), getattr(v.ravel()[0],'dtype',None))
    with ProcessPoolExecutor(4) as ex: S=list(ex.map(cm._load,A))
    print(time.time()-t0)
    np.random.seed(0)
    for s in S:
        rng=np.random.default_rng(1); print(s['name'],s['site'],s['n_units'],np.round(cm.stimulus_and_lick_p(s,rng),3), round(s['spikes_in_trials'],4))
E
$TMPDIR/v/bin/python $TMPDIR/ex3.py
```

```
179
255.4821264743805
{('id', 'obs_intervals', 'obs_intervals_index', 'spike_times', 'spike_times_index')}
{'id': 'None', 'obs_intervals': 'the observation intervals for each unit', 'obs_intervals_index': "Index for VectorData 'obs_intervals'", 'spike_times': 'the spike times for each unit', 'spike_times_index': "Index for VectorData 'spike_times'"}
{'filtering': ['unknown'], 'group': ['<HDF5 object reference>'], 'group_name': ['electrode_group'], 'id': ['1', '10', '11', '12'], 'imp': ['nan'], 'location': ['unknown'], 'rel_x': ['0.0'], 'rel_y': ['0.0', '100.0', '1000.0', '1020.0'], 'x': ['nan'], 'y': ['nan'], 'z': ['nan']} {64} ['electrode_group', 'electrodes']
True
[('sub-YT084/sub-YT084_ses-20200124T170120_behavior+ecephys.nwb', 39), ('sub-YT084/sub-YT084_ses-20200129T164212_behavior+ecephys.nwb', 22), ('sub-YT084/sub-YT084_ses-20200201T173759_behavior+ecephys.nwb', 27), ('sub-YT084/sub-YT084_ses-20200202T162019_behavior+ecephys.nwb', 2), ('sub-YT084/sub-YT084_ses-20200203T174908_behavior+ecephys.nwb', 5), ('sub-YT084/sub-YT084_ses-20200206T153648_behavior+ecephys.nwb', 31), ('sub-YT084/sub-YT084_ses-20200207T153525_behavior+ecephys.nwb', 19), ('sub-YT084/sub-YT084_ses-20200210T162740_behavior+ecephys.nwb', 25)]
YT053_181121 sham experiment for optogentic inhibition during the cross-modal sensory selecti 2 [(np.float64(-0.03), np.float64(0.79)), (np.float64(0.0), np.float64(9.53))]
YT080_190503 sham experiment for optogentic inhibition during the cross-modal sensory selecti 31 [(np.float64(0.0), np.float64(0.79)), (np.float64(0.0), np.float64(0.79)), (np.float64(0.0), np.float64(0.79)), (np.float64(0.0), np.float64(0.79))]
YT083_191219 optogenetic inhibition of AMM during the cross-modal sensory selection task 1 [(np.float64(-2.71), np.float64(1.99))]
YT092_201209 optogenetic inhibition of S1/S2 during the tactile detection task 1 [(np.float64(-1.6), np.float64(0.79))]
```

```
101 54.446855545043945
realign False YT080_190503 sham [6, 8] (0.67, 0.5, 0.76, 0.68, 0.72, [(nan, np.int64(0)), (0.08, np.int64(39)), (nan, np.int64(0)), (0.09, np.int64(22))])
```

```
Exit code 1
['MouseName', 'seshDate', 'recSite', 'firingRate', 'trialNum', 'earlyTrans', 'lateTrans', 'notTrans', 'beforeCue', 'afterCue', 'behavPerformance', 'firstHit'] {'MouseName': (49,), 'seshDate': (49,), 'recSite': (49,), 'firingRate': (49,), 'trialNum': (49,), 'earlyTrans': (49,), 'lateTrans': (49,), 'notTrans': (49,), 'beforeCue': (49,), 'afterCue': (49,), 'behavPerformance': None, 'firstHit': (49,)}
MouseName <class 'numpy.ndarray'> (1,) <U6
seshDate <class 'numpy.ndarray'> (1,) <U6
recSite <class 'numpy.ndarray'> (1,) <U3
firingRate <class 'numpy.ndarray'> (12, 2, 2, 3, 35, 58) float64
trialNum <class 'numpy.ndarray'> (12, 2, 2, 3) float64
earlyTrans <class 'numpy.ndarray'> (12, 2, 2, 3, 58) float64
lateTrans <class 'numpy.ndarray'> (12, 2, 2, 3, 58) float64
notTrans <class 'numpy.ndarray'> (12, 2, 2, 3, 58) float64
beforeCue <class 'numpy.ndarray'> (12, 2, 2, 3, 58) float64
afterCue <class 'numpy.ndarray'> (12, 2, 2, 3, 58) float64
Traceback (most recent call last):
  File "/tmp/claude-1001/ex3.py", line 8, in <module>
    for k,v in z.items(): print(k, type(v.ravel()[0]), getattr(v.ravel()[0],'shape',None), getattr(v.ravel()[0],'dtype',None))
                                        ^^^^^^^
AttributeError: 'MatlabOpaque' object has no attribute 'ravel'
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^    for k,v in z.items(): print(k, type.*$//' ex3.py && cat >> ex3.py <<'E'
    word=lambda k:[str(np.ravel(v)[0]) for v in z[k].ravel()]
    key={f"{m}_{d}":i for i,(m,d) in enumerate(zip(word('MouseName'),word('seshDate')))}
    for s in S:
        F=z['firingRate'][key[s['name']]]; X=s['raw'].reshape(s['n_units'],s['n'],35,10).mean(-1)
        d=[];n=0; tot=0
        for t in range(12):
            k=np.flatnonzero(s['type']==t)
            if not len(k): continue
            b,q,r=t//6,t//3%2,t%3
            Y=F[:,b,q,r][:,:,:len(k)].transpose(0,2,1)*1.0
            d.append(np.abs(Y-X[:,k])); n+=(Y>0).sum(); tot+=Y.size
        d=np.concatenate([x.ravel() for x in d])
        print(s['name'],s['site'],F.shape,s['n_units'],'max diff',d.max(),'share of bins differing by over 0.5 spike',(d>5).mean(),'nonzero bins',n,'of',tot)
E
cd - >/dev/null; $TMPDIR/v/bin/python $TMPDIR/ex3.py
```

```
Exit code 1
['MouseName', 'seshDate', 'recSite', 'firingRate', 'trialNum', 'earlyTrans', 'lateTrans', 'notTrans', 'beforeCue', 'afterCue', 'behavPerformance', 'firstHit'] {'MouseName': (49,), 'seshDate': (49,), 'recSite': (49,), 'firingRate': (49,), 'trialNum': (49,), 'earlyTrans': (49,), 'lateTrans': (49,), 'notTrans': (49,), 'beforeCue': (49,), 'afterCue': (49,), 'behavPerformance': None, 'firstHit': (49,)}
21.268636465072632
Traceback (most recent call last):
  File "/tmp/claude-1001/ex3.py", line 13, in <module>
    rng=np.random.default_rng(1); print(s['name'],s['site'],s['n_units'],np.round(cm.stimulus_and_lick_p(s,rng),3), round(s['spikes_in_trials'],4))
                                                                                  ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "entries/chang-2023/cross_modal.py", line 867, in stimulus_and_lick_p
    for X, y in ((s["post"][:, k].T, s["som"][k].astype(int)),
                  ~^^^^^^^^
KeyError: 'post'
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^        rng=np.random.default_rng(1)/        s["post"]=s["raw"][:,:,100:110].mean(-1).astype(float); rng=np.random.default_rng(1)/' ex3.py; cd - >/dev/null; time $TMPDIR/v/bin/python $TMPDIR/ex3.py | tail -n +2
```

```
20.66396975517273
YT084_200124 MM 39 [0.784 0.005 0.892 0.005] 1.0
YT084_200129 S1 22 [0.899 0.005 0.849 0.005] 1.0
YT084_200201 S1 27 [0.898 0.005 0.862 0.005] 1.0
YT084_200202 AMM 2 [0.513 0.602 0.674 0.005] 1.0
YT084_200203 AMM 5 [0.52  0.418 0.593 0.005] 1.0
YT084_200206 ALM 31 [0.794 0.005 0.841 0.005] 1.0
YT084_200207 ALM 19 [0.739 0.005 0.812 0.005] 1.0
YT084_200210 S2 25 [0.891 0.005 0.857 0.005] 1.0
YT085_200308 MM 9 [0.624 0.005 0.887 0.005] 1.0
YT085_200310 MM 4 [0.554 0.114 0.608 0.005] 1.0
YT085_200311 S1 11 [0.865 0.005 0.874 0.005] 1.0
YT085_200312 S1 15 [0.785 0.005 0.881 0.005] 1.0
YT085_200313 S1 4 [0.797 0.005 0.899 0.005] 1.0
YT085_200315 S2 27 [0.664 0.005 0.897 0.005] 1.0
YT085_200316 S2 30 [0.62  0.005 0.878 0.005] 1.0
YT085_200320 ALM 17 [0.766 0.005 0.846 0.005] 1.0
YT085_200322 AMM 2 [0.531 0.577 0.477 0.985] 1.0
YT086_200314 S1 13 [0.852 0.005 0.924 0.005] 1.0
YT086_200320 MM 5 [0.589 0.015 0.816 0.005] 1.0
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; B=https://raw.githubusercontent.com/YitingChang/cross_modal_task/227631ee133709df979b9914c9031cfa992c3736; curl -sf "$B/Figure_1/CM_RasterPlot_response.m" | grep -n -i "unit\|cluster\|YT0\|sesh" | head -20; curl -sf "$B/Figure_2/CM_RasterPlot_prestim.m" | grep -n -i "unit\|cluster\|YT0" | head; cd - >/dev/null
grep -o -i ".\{100\}\(cluster\|unit [0-9]\+\|example neuron\).\{150\}" paper/10.7554-elife.92620.txt | head -8
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/chang-2023-02.yaml'))
for o in a['outcomes']:
    if o['claim'].startswith(('fig4','fig3b')): print(o['claim'],o['outcome'],'\n N:',o.get('notes'),'\n D:',*[ '\n  - '+x for x in o.get('deviations',[])])
c=yaml.safe_load(open('claims/chang-2023.yaml'))
for x in c['claims']:
    if x['id'].startswith(('fig4e','fig3b')): print(x['criterion'],[s.get('n') for s in x.get('statistics',[])])
E
grep -n -i "example\|earlier_findings" -r docs/protocol.md | head; python - <<'E'
import json
nb=json.load(open('entries/%s/earlier_findings.ipynb'%__import__('re').search(r'^entry: (\S+)',open('attempts/yang-2025-02.yaml').read(),8).group(1)))
print(nb['metadata'],nb['nbformat_minor'])
for c in nb['cells'][:7]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:900])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/mk.py <<'E'
import json
C=[]
def md(s): C.append(dict(cell_type="markdown",metadata={},source=s.strip("\n").splitlines(True)))
def code(s,*tags): C.append(dict(cell_type="code",execution_count=None,metadata={"tags":list(tags)} if tags else {},outputs=[],source=s.strip("\n").splitlines(True)))
md("""
# Earlier findings on dandiset 000232, checked again

The reconcile step of attempt `chang-2023-02` (docs/protocol.md, "Repeat attempts") checks here, on
[DANDI:000232](https://dandiarchive.org/dandiset/000232/0.240510.2038) version 0.240510.2038, the findings of the
earlier attempt `chang-2023-01` that `chang-2023-02`, made blind, did not report or reported in part. These are the
earlier findings 2, 9, 12 and 13. The others are reported by `chang-2023-02` itself and are not repeated. Both attempts
read the same version, so the files are the same.

The files are streamed with the helpers of `cross_modal.py`. Finding 9 is about the paper's code, read from
[cross_modal_task](https://github.com/YitingChang/cross_modal_task) at commit 227631e, and finding 12 also uses the
authors' processed data at Zenodo, [10.5281/zenodo.11176244](https://doi.org/10.5281/zenodo.11176244). No claim is
tested here.
""")
code("""
import multiprocessing
import time
from concurrent.futures import ProcessPoolExecutor
from urllib.parse import quote

import numpy as np
import pandas as pd
import requests

import cross_modal as cm

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
files = cm.load_all()
rec = [s for s in files if s["recording"]]
inh = [s for s in files if not s["recording"]]
cross = [s for s in inh if s["task"] == "cross-modal"]
print(f"{len(files)} files of dandiset {cm.DANDISET_ID} version {cm.DANDISET_VERSION} in {time.time() - started:.0f} s")
print(f"recordings {len(rec)}, inhibition sessions {len(cross)} (cross-modal) and {len(inh) - len(cross)} (simple task)")
print(pd.Series([s["site"] for s in rec]).value_counts().to_dict(), "recordings;", sum(s["n_units"] for s in rec), "units")
print(pd.Series([s["site"] for s in cross]).value_counts().to_dict(), "cross-modal inhibition sessions")
""","sanity")
md("""
## Earlier finding 2

> Units carry only spike times and observation intervals; there are no quality metrics, waveforms, channel or depth, and
> unit ids run from 0, so units the paper names by cluster number (for example unit 127 of YT084, 2020-02-01) cannot be
> identified.

The units table of every recording is read, with the electrode table that could give a unit its depth.
""")
code("""
def unit_table(item):
    with cm._open(item[1]) as f:
        u, e = f["units"], f["general/extracellular_ephys/electrodes"]
        return dict(columns=tuple(sorted(u)), ids=u["id"][()], links_electrodes="electrodes" in u,
                    xyz_nan=bool(np.isnan(np.r_[e["x"][()], e["y"][()], e["z"][()]]).all()))


items = [(s["path"], s["asset"]) for s in rec]
with ProcessPoolExecutor(8, mp_context=multiprocessing.get_context("fork")) as ex:
    units = list(ex.map(unit_table, items))
print("columns of the units tables:", {u["columns"] for u in units})
print("recordings whose unit ids are 0, 1, 2 and on:", sum(np.array_equal(u["ids"], np.arange(len(u["ids"]))) for u in units), "of", len(units))
print("recordings whose units point at an electrode:", sum(u["links_electrodes"] for u in units), "; electrode x, y and z all NaN:", sum(u["xyz_nan"] for u in units))
k = [s["name"] for s in rec].index("YT084_200201")
print("YT084_200201: unit ids", units[k]["ids"].min(), "to", units[k]["ids"].max())
""","earlier-finding-2")
md("""
**Still present.** Each unit has spike times and observation intervals only, and its id is its row number, so it cannot
be matched to the authors' cluster numbers, to a channel or to a depth.
""")
md("""
## Earlier finding 9

> The Methods describe soft normalization (x - mean) / (range + 5) for population analyses; the code's trajectory
> distance divides by the range alone, its subspace overlap uses offset 5 for the reference and 0.01 for compared data,
> the coding dimensions use 0.01, and decoding uses a z-score. The Methods exclude sessions with fewer than ten units
> from the subspace analysis; the code requires more than ten.

The lines of the four scripts that normalize the rates or select sessions are printed from the pinned commit.
`chang-2023-02` reports the trajectory distance (its finding 10).
""")
code("""
RAW = "https://raw.githubusercontent.com/YitingChang/cross_modal_task/227631ee133709df979b9914c9031cfa992c3736/"
scripts = {"trajectory distance": "Figure_4/CM_PCA_distnace.m", "subspace overlap": "Figure_4/CM_Subspace_overlap.m",
           "coding dimensions": "Figure_4\\u2013figure_supplement_1/CM_coding_dimension_bootstrapping.m",
           "decoding": "Figure_3/CM_Classification_correctTrials.m"}
for name, path in scripts.items():
    r = requests.get(RAW + quote(path), timeout=60)
    r.raise_for_status()
    print(f"{name} ({path})")
    for i, line in enumerate(r.text.splitlines(), 1):
        if "X_range" in line.split("=")[-1] or "./(X_std" in line or "size(x,1)>" in line:
            print(f"  {i}: {line.strip()}")
n = pd.DataFrame([(s["site"], s["n_units"]) for s in rec if s["site"] in cm.AREAS], columns=["area", "units"])
print(n.groupby("area").units.agg(sessions="size", ten_or_more=lambda x: (x >= 10).sum(), more_than_ten=lambda x: (x > 10).sum()).loc[cm.AREAS].to_string())
""","earlier-finding-9")
md("""
**Still present.** The code is as the earlier finding says. One ALM session has exactly ten units, so the two rules for
the subspace analysis differ by that session.
""")
md("""
## Earlier finding 12

> The shared clock of spike times and trial times could not be established by the stimulus-decoding check for three
> sessions, YT084 2020-02-02 and 2020-02-03 (AMM, 2 and 5 units) and YT086 2020-03-20 (MM, 5 units, accuracy 0.63 before
> and 0.65 after the onset). They are kept.

Three checks. The first is the earlier one, the accuracy of telling touch from light on correct trials from the 100 ms
before and after stimulus onset, over five seeds. The second is that of `chang-2023-02`, which also decodes lick
against no lick from 300 to 600 ms and compares both with 200 label permutations. The third compares the spike counts in
100 ms bins from -1 to 2.5 s of the onset with the authors' own array at Zenodo (`cm_ephy_100msBin.mat`), trial by trial
in the order of the rows.
""")
code("""
three = ["YT084_200202", "YT084_200203", "YT086_200320"]
rows = []
for s in rec:
    if s["name"] in three + ["YT085_200322"]:
        k, y = np.isin(s["type"], cm.CORRECT), s["som"].astype(int)
        seeds = [cm.seed_of("earlier-finding-12", step) for step in cm.SEED_STEPS]
        before = [cm.cv_accuracy(cm.diagonal_lda, s["pre"][:, k].T, y[k], q) for q in seeds]
        after = [cm.cv_accuracy(cm.diagonal_lda, s["post"][:, k].T, y[k], q) for q in seeds]
        p = np.array([cm.stimulus_and_lick_p(s, np.random.default_rng(q)) for q in seeds])
        rows.append((s["name"], s["site"], s["n_units"], f"{min(before):.2f} to {max(before):.2f}", f"{min(after):.2f} to {max(after):.2f}",
                     p[:, 0].mean(), p[:, 1].max(), p[:, 2].mean(), p[:, 3].max()))
print(pd.DataFrame(rows, columns=["session", "area", "units", "stimulus, -100 to 0 ms", "0 to 100 ms", "stimulus, all trials",
                                  "largest p", "lick", "largest p of lick"]).round(3).to_string(index=False))
""","earlier-finding-12")
code("""
z = cm.zenodo_table("cm_ephy_100msBin.mat")
word = lambda k: [str(np.ravel(v)[0]) for v in z[k].ravel()]
theirs = {f"{m}_{d}": r for m, d, r in zip(word("MouseName"), word("seshDate"), z["firingRate"])}   # units x block x stimulus x lick x bin x trial


def difference(s, shift=0):
    \"\"\"Spike counts per 100 ms bin here less the authors', with the bins here moved by `shift` bins.\"\"\"
    here = s["raw"].reshape(s["n_units"], s["n"], 35, 10).mean(-1) / 10
    out = []
    for t in range(12):
        k = np.flatnonzero(s["type"] == t)
        if len(k):
            a = theirs[s["name"]][:, t // 6, t // 3 % 2, t % 3][:, :, :len(k)].transpose(0, 2, 1) / 10
            b = here[:, k]
            out.append((b[..., 1:] - a[..., :-1] if shift else b - a).ravel())
    return np.concatenate(out)


rows = []
for s in rec:
    d = difference(s)
    rows.append((s["name"], s["site"], len(d), np.mean(np.abs(d) > 0.5), np.abs(d).max(), np.mean(np.abs(difference(s, 1)) > 0.5)))
d = pd.DataFrame(rows, columns=["session", "area", "unit-trial-bins", "share that differs", "largest difference (spikes)", "share, one bin off"])
print(d[d.session.isin(three)].round(4).to_string(index=False))
print(f"all {len(d)} recordings: share of bins that differs {d['share that differs'].min():.4f} to {d['share that differs'].max():.4f}, "
      f"largest difference {d['largest difference (spikes)'].max():.0f}; with the bins one off, {d['share, one bin off'].min():.4f} to {d['share, one bin off'].max():.4f}")
""","earlier-finding-12")
md("""
**No longer a problem, though the files are unchanged.** Stimulus decoding still fails in the two AMM sessions, but the
units of all three sessions tell licking from no licking, and the spike counts around the stimulus are those of the
authors' own arrays. The earlier check was too weak for these sessions; nothing is shown to be wrong with their clocks.
""")
md("""
## Earlier finding 13

> The cross-modal sham session set includes one session (of 28) that fails the code's own performance check as ported
> here; it is kept, as deposited.

The check is `PerfControl` in `+CM/Inhibition.m`. It asks for hit rates of at least 0.35, block performance of at least
0.55 and overall performance of at least 0.60 without light, and laser-only lick rates (short and long trains, each
block) below the hit rate and at most 0.75. A rate without trials is NaN and fails. It is run on the files as they are, and with
the short laser-only trials of YT080_190503 aligned to the laser's offset as in all other sessions (finding 6 of
`chang-2023-02`).
""")
code("""
CHECKS = ["touch hit rate", "light hit rate", "touch block", "light block", "overall", "short laser-only, touch block",
          "long laser-only, touch block", "short laser-only, light block", "long laser-only, light block"]


def performance_check(s, realign):
    on, dur = np.round(s["opto_on"], 1), np.round(s["opto_off"] - s["opto_on"], 1)
    only = ~s["som"] & ~s["vis"]
    shift = np.where(realign & only & (on == 0) & (dur == 0.8), 0.8, 0.0)
    right, left = [[x - d for x, d in zip(s[q], shift)] for q in ("rlick", "llick")]
    on = np.round(on - shift, 1)
    ok = ~(cm.licked(right, -0.2, 0) | cm.licked(right, 0, 0.1) | cm.licked(left, -0.2, 0) | cm.licked(left, 0, 0.1))
    free, touch, light = np.isnan(on) & ok, s["block"] == "Whisker", s["block"] == "Visual"
    rate = lambda x: round(float(np.mean(x)), 2) if len(x) else np.nan
    t_hit, v_cr = s["resp"][touch & s["som"] & free] == 1, s["resp"][touch & s["vis"] & free] == 0
    v_hit, t_cr = s["resp"][light & s["vis"] & free] == 2, s["resp"][light & s["som"] & free] == 0
    v = [rate(t_hit), rate(v_hit), rate(np.r_[t_hit, v_cr]), rate(np.r_[v_hit, t_cr]), rate(np.r_[t_hit, v_cr, v_hit, t_cr])]
    v += [rate(cm.licked(port, 0, 2)[block & only & laser & ok]) for block, port in ((touch, right), (light, left)) for laser in (on < 0, on == 0)]
    limits = [0.35, 0.35, 0.55, 0.55, 0.60]
    good = [a >= b for a, b in zip(v, limits)] + [a < h and a <= 0.75 for a, h in zip(v[5:], (v[0], v[0], v[1], v[1]))]
    return v, good


for realign, label in ((False, "files as they are"), (True, "short laser-only trials of YT080_190503 realigned")):
    result = {s["name"]: performance_check(s, realign) for s in cross}
    failed = {n: [c for c, g in zip(CHECKS, good) if not g] for n, (v, good) in result.items() if not all(good)}
    print(f"{label}: {len(cross) - len(failed)} of {len(cross)} cross-modal sessions pass; failing: {failed}")
    print("  YT080_190503:", dict(zip(CHECKS, result["YT080_190503"][0])))
print("site of YT080_190503:", next(s["site"] for s in cross if s["name"] == "YT080_190503"))
""","earlier-finding-13")
md("""
**Still present, and explained.** The sham session that fails is YT080_190503. It fails only because its short laser-only
trials are given relative to the laser's onset, so the check finds no short train before the reference time. With those
trials realigned every session passes. This is finding 6 of `chang-2023-02`.
""")
nb=dict(cells=C,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},nbformat=4,nbformat_minor=5)
for i,c in enumerate(C): c["id"]=f"c{i:02d}"
json.dump(nb,open("entries/chang-2023/earlier_findings.ipynb","w"),indent=1,ensure_ascii=False); open("entries/chang-2023/earlier_findings.ipynb","a").write("\n")
p="entries/chang-2023/entry.yaml"; s=open(p).read()
if "earlier_findings" not in s:
    s=s.replace("helpers:\n","- path: earlier_findings.ipynb\n  title: Findings of the earlier attempt chang-2023-01, checked again on version 0.240510.2038\n  runtime_minutes: 2\nhelpers:\n"); open(p,"w").write(s)
E
python $TMPDIR/mk.py
cp -r entries/chang-2023 $TMPDIR/try && cd $TMPDIR/try && uv pip install -q --python ../v/bin/python nbconvert ipykernel && time ../v/bin/python -m nbconvert --to notebook --execute earlier_findings.ipynb --output out.ipynb 2>&1 | tail -15; python3 - <<'E'
import json
for c in json.load(open('out.ipynb'))['cells']:
    for o in c.get('outputs',[]): print(o.get('text') and ''.join(o['text']) or o)
    print('-----')
E
```

```
[NbConvertApp] Converting notebook earlier_findings.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 22999 bytes to out.ipynb

real	1m21.318s
user	0m31.401s
sys	0m3.037s
-----
179 files of dandiset 000232 version 0.240510.2038 in 45 s
recordings 49, inhibition sessions 101 (cross-modal) and 29 (simple task)
{'ALM': 13, 'S1': 10, 'AMM': 9, 'MM': 9, 'S2': 8} recordings; 845 units
{'sham': 28, 'AMM': 21, 'PPC': 21, 'MM': 11, 'S1/S2': 10, 'ALM': 10} cross-modal inhibition sessions

-----
-----
columns of the units tables: {('id', 'obs_intervals', 'obs_intervals_index', 'spike_times', 'spike_times_index')}
recordings whose unit ids are 0, 1, 2 and on: 49 of 49
recordings whose units point at an electrode: 0 ; electrode x, y and z all NaN: 49
YT084_200201: unit ids 0 to 26

[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='/tmp/claude-1001/mk.py'
import os; p=os.environ.get('TMPDIR','/tmp/claude-1001')+'/mk.py'
s=open(p).read()
a="""Stimulus decoding still fails in the two AMM sessions, but the
units of all three sessions tell licking from no licking, and the spike counts around the stimulus are those of the
authors' own arrays."""
assert a in s
s=s.replace(a,"""Stimulus decoding does not reach p < 0.05 under every seed
in any of the three, but their units tell licking from no licking under every seed, and the spike counts around the
stimulus are those of the authors' own arrays, apart from single spikes at bin edges.""")
open(p,'w').write(s)
r='entries/chang-2023/README.md'; t=open(r).read()
o="- `cross_modal.py`: loading"
assert o in t
t=t.replace(o,"- `earlier_findings.ipynb`: written by the reconcile step, not by the author. It checks four findings of\n  the earlier attempt `chang-2023-01` that this one, made blind, did not report or reported in part. It tests no claim.\n"+o); open(r,'w').write(t)
E
python $TMPDIR/mk.py; cp entries/chang-2023/requirements.lock.txt $TMPDIR/lock.bak; python tools/entry.py lock entries/chang-2023 | tail -3; git status --short; git diff --stat; python tools/entry.py check entries/chang-2023; date -u
sed -n '/^def transition_taus/,/^def /p' earlier-entry/xmodal.py | head -60; grep -n -o "RandomForest[^\\\\]*" earlier-entry/reproduce_chang_2023.ipynb | head
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/chang-2023.yaml'))
for x in c['claims']:
    if x['id'].startswith(('fig4s1h','fig5e','fig3s1b','fig2c','fig2e','fig6c-m')): print(x['id'],x['criterion'],'\n')
E
```

```
wrote chang-2023/requirements.lock.txt (Python 3.13, with hashes)
 M entries/chang-2023/README.md
 M entries/chang-2023/entry.yaml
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
?? earlier-entry/
?? entries/chang-2023/earlier_findings.ipynb
?? scripts
?? tools/run_entry.py
 entries/chang-2023/README.md  | 2 ++
 entries/chang-2023/entry.yaml | 3 +++
 2 files changed, 5 insertions(+)
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "pilot-1[1-9]\|pilot-20" tools/*.py docs/agents docs/*.md schemas claims/README* README.md 2>/dev/null | grep -v "^docs/pilot-notes" | cut -c1-330 | head -50; cat protocol.lock | head; cat docs/pilot-notes/chang-2023-01.md | head -40; sed -n '/^- date/,/results:/p' attempts/chang-2023-02.yaml | head -30; sed -n 20,40p docs/agents/author-again.md
```

```
tools/build_site.py:189:    someone other than the attempt's author. The rating is the attempt's own (from pilot-18), checked by the verifier
tools/build_site.py:6010:                       f'author then ran the claim as answered. Attempts before protocol pilot-11 also asked here '
tools/entry.py:334:        # The rule is the protocol's from pilot-15. An attempt made under an earlier version is not held to it: its
tools/entry.py:339:        # From pilot-17, an attempt on a paper whose authors had sent notes says which it used, or that it used none
tools/entry.py:363:            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
tools/entry.py:371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
tools/entry.py:388:            # pilot-19 a critical or major finding about the data names its cell; an earlier attempt was not asked.
tools/entry.py:406:        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
docs/protocol.md:3:Version: `pilot-20`. Record this version in the attempt's provenance.
docs/protocol.md:618:  Attempts made before `pilot-20` could also record a check that passed, as
docs/protocol.md:622:  Attempts made before `pilot-19` were not asked for a finding's code or
docs/protocol.md:626:  Attempts made before `pilot-18` did not rate their findings. A later review
schemas/attempt.schema.json:467:            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
schemas/attempt.schema.json:552:            "description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the us
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
(time python tools/entry.py run entries/chang-2023) 2>&1 | tail -40; date -u
```

```
Installed kernelspec registry-chang-2023 in executed/chang-2023/.venv/share/jupyter/kernels/registry-chang-2023
pass  1_behavior_and_single_neurons.ipynb  (202 s)
pass  2_populations.ipynb  (722 s)
pass  3_inhibition.ipynb  (90 s)
pass  earlier_findings.ipynb  (101 s)

real	18m41.122s
user	43m3.694s
sys	0m16.332s
Tue Dec 29 00:40:18 UTC 2026
```

**Agent**

All four notebooks run clean. I'll confirm the executed outputs, including the cells that the overlapping findings rest on.

**Agent calls Bash**

```bash
python - <<'E'
import json
def show(f,pred):
    for c in json.load(open(f'executed/chang-2023/{f}'))['cells']:
        t=c['metadata'].get('tags',[])
        if any(pred(x) for x in t): print('##',t); print(*[''.join(o.get('text',[str(o)[:200]])) for o in c['outputs']])
show('earlier_findings.ipynb',lambda x:True)
show('3_inhibition.ipynb',lambda x:x.startswith('finding'))
show('1_behavior_and_single_neurons.ipynb',lambda x:x.startswith('finding'))
E
git status --short | grep -v "^?? \."; git diff --stat
```

```
## ['sanity']
179 files of dandiset 000232 version 0.240510.2038 in 62 s
recordings 49, inhibition sessions 101 (cross-modal) and 29 (simple task)
{'ALM': 13, 'S1': 10, 'AMM': 9, 'MM': 9, 'S2': 8} recordings; 845 units
{'sham': 28, 'AMM': 21, 'PPC': 21, 'MM': 11, 'S1/S2': 10, 'ALM': 10} cross-modal inhibition sessions

## ['earlier-finding-2']
columns of the units tables: {('id', 'obs_intervals', 'obs_intervals_index', 'spike_times', 'spike_times_index')}
recordings whose unit ids are 0, 1, 2 and on: 49 of 49
recordings whose units point at an electrode: 0 ; electrode x, y and z all NaN: 49
YT084_200201: unit ids 0 to 26

## ['earlier-finding-9']
trajectory distance (Figure_4/CM_PCA_distnace.m)
  49: Z = (X - X_mean)./ X_range;
  50: Ztrial = (Xtrial - X_mean)./ X_range;
subspace overlap (Figure_4/CM_Subspace_overlap.m)
  55: isSession = cell2mat(cellfun(@(x) size(x,1)>10, u(:,4), 'UniformOutput',false)); % sessions with more than 10 units are included
  91: Z_E_ref = (X_E_ref- X_mean)./(X_range + 5);
  106: Z_F = (X_E_comp- X_mean)./(X_range + 0.01);
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
p='attempts/chang-2023-02.yaml'; s=open(p).read(); assert 'reconciliation:' not in s
new='''  - kind: metadata_insufficient
    about: data
    severity: minor
    found: on_prompt
    statement: The units cannot be traced to the authors' sorting. In all 49 recordings the units table
      holds only spike times and observation intervals, the unit ids are row numbers from 0, and no unit
      points at an electrode. A unit therefore has no cluster number, waveform, channel or depth, and a
      unit named by the authors' cluster number cannot be found.
    notebook: earlier_findings.ipynb
    output: earlier-finding-2
  - kind: code_mismatch
    about: paper
    found: on_prompt
    statement: The Methods normalize all population analyses as (response - mean) / (range + 5), and the
      code does this only for the reference half in the subspace overlap (CM_Subspace_overlap.m). The
      trials projected there and the coding dimensions use range + 0.01, the decoders divide by the standard
      deviation + 0.01, and the trajectory distance is finding 10. The Methods also leave out sessions
      with less than 10 units from the subspace analysis, and the code keeps those with more than 10,
      which drops one more ALM session (11, not 12). Which constants and which rule were used?
    notebook: earlier_findings.ipynb
    output: earlier-finding-9
'''
assert s.count('\nverifications:\n')==1
s=s.replace('\nverifications:\n','\n'+new+'verifications:\n')
s=s.rstrip('\n')+'\n'+'''reconciliation:
  earlier: chang-2023-01
  date: '2026-12-29'
  blind: true
  findings:
  - finding: 1
    status: still_present
    now: 1
    note: Finding 1 reports the same removed trials, with nothing in the files saying so, and the same 8 to 64 gaps
      per session (1419 in all). That the units are also a filtered set is not repeated there; its finding 5 adds that
      12 of the 845 units exceed the paper's limit of interval violations.
  - finding: 2
    status: still_present
    now: 21
    note: In earlier_findings.ipynb the units tables of all 49 recordings hold only spike times and observation intervals,
      with ids from 0 (0 to 26 in YT084_200201) and no link to an electrode. Finding 5 reports the missing quality measures,
      so finding 21 is added for the units that cannot be identified.
  - finding: 3
    status: still_present
    now: 4
    note: Finding 4 reports the unknown location of every electrode in the same 49 files. Electrode x, y and z are still
      NaN in all 49 (earlier_findings.ipynb, earlier-finding-2).
  - finding: 4
    status: still_present
    now: 3
    note: Finding 3 reports the same columns without a description (response, blockType, trialType and TTT to VVN) and
      counts 6 of 22 or 36 columns that have one. Response 3 is not mentioned there.
  - finding: 5
    status: still_present
    now: 7
    note: Finding 7 reports the same start_time equal to the stimulus onset in all 130 behavior files, with 57178 lick onsets
      before the start of their own trial and overlapping trials in 18410 of 39211 rows.
  - finding: 6
    status: still_present
    now: 2
    note: Finding 2 reports the same labels in the simple tactile detection task, Stim_Vis_NoCue in 1943 trials and Stim_Vis
      in 816, with no visual stimulus given.
  - finding: 7
    status: still_present
    now: 6
    note: The same three trains are among the four that finding 6 places in YT053_181121 (9.5 s long), YT083_191219 (onset
      2.7 s before the reference time) and YT092_201209 (1.6 s before).
  - finding: 8
    status: still_present
    now: 17
    note: Finding 17 reports that the printed 88 and 91 equal the number of all blocks, a session's first included. It counts
      64 and 75 blocks after a switch, of which 63 and 75 have a hit, the earlier counts.
  - finding: 9
    status: still_present
    now: 10
    note: Finding 10 reports the trajectory distance, whose code adds nothing to the range. The other parts are unchanged
      in the code at commit 227631e (earlier_findings.ipynb, earlier-finding-9) and are added as finding 22.
  - finding: 10
    status: still_present
    now: 13
    note: Finding 13 reports the same false alarm trials left without resampling in the code's bootstrap for Figure 6, and
      adds that the code runs 10000 bootstraps where the Methods say 1000.
  - finding: 11
    status: still_present
    now: 12
    note: Finding 12 reports the mismatch for MM, 9 sessions in the paper and 5 with more than 10 units, and finding 20 gives
      the code's counts for all four areas (8, 7, 5 and 11).
  - finding: 12
    status: fixed
    note: The files are the same, and it was the earlier check that was too weak. In earlier_findings.ipynb the units of all
      three sessions tell lick from no lick (largest p 0.015 over five seeds), and their spike counts around the stimulus differ
      from the authors' own arrays at Zenodo in at most 0.12% of bins, by one spike. Decoding the stimulus still does not reach
      p < 0.05 under every seed in any of the three.
  - finding: 13
    status: still_present
    now: 6
    note: The failing sham session is YT080_190503, and it fails only because its short laser-only trials are timed from the
      laser's onset, the problem finding 6 reports. With them realigned all 101 cross-modal sessions pass the check
      (earlier_findings.ipynb, earlier-finding-13).
  outcomes: []
  protocol: >-
    The earlier attempt followed pilot-7 and the blind one pilot-20. docs/pilot-notes.md has sections for pilot-8, 9, 10, 12,
    13 and 14 and none for pilot-11 or pilot-15 to 20. The largest effect is on the claims. The earlier attempt wrote its own
    29 from the preprint and is deprecated for that, and under pilot-10 a reader wrote 49 new ones from the eLife version, each
    with the paper's words (pilot-8) and with methods taken from the paper or its code (pilot-9). Only
    fig2f-prestim-predicts-touch-response has the same id in both, and it is reproduced in both, so no outcome could be compared
    by id and an empty list does not mean that the attempts agree on everything. The switch counts of Figure 5b show the effect.
    Both attempts count 88 and 91 blocks in all, and 63 and 75 blocks after a switch with a hit. The earlier criterion took only the
    latter and gave not reproduced, and the new one also allows all blocks and gives reproduced. pilot-9 has every open reading
    run, and the blind attempt reports such variants and asks the paper's authors about them in findings 8 to 20. pilot-12 made this attempt blind and added this block. pilot-13 raised the notebook limit to 60 minutes and
    pilot-14 files records by paper, and neither affects the comparison. From docs/protocol.md, pilot-18 has the attempt rate
    its findings about the data, where the earlier ones were rated in a later review, pilot-19 has it name the cell that shows
    them, and pilot-20 no longer records checks that passed. The rules now also take each seed from the claim's id and repeat random
    results under four more seeds, which marks the outcomes that depend on the draw.
'''
open(p,'w').write(s)
E
python $TMPDIR/rec.py; python tools/entry.py check entries/chang-2023; git diff --stat; git diff attempts | grep "^-" ; git diff attempts | grep "^+" | grep -n "—\|rather\|\*\*"; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/chang-2023-02.yaml')); print(len(d['findings']),len(d['reconciliation']['findings'])); print(sum(1 for o in d['outcomes'] if o.get('seed_sensitive')), [ (o['claim']) for o in d['outcomes'] if 'assumed' in o])
E
git show HEAD:claims/chang-2023.yaml | head -0; grep -n "response.*3\|= 3" attempts/chang-2023-02.yaml | head -4; date -u
```

```
0 error(s)
 attempts/chang-2023-02.yaml   | 110 ++++++++++++++++++++++++++++++++++++++++++
 entries/chang-2023/README.md  |   2 +
 entries/chang-2023/entry.yaml |   3 ++
 3 files changed, 115 insertions(+)
--- a/attempts/chang-2023-02.yaml
22 13
10 []
176:    notes: By scored response the unrewarded port gets 0.121 (touch) and 0.113 (light) of licks pooled,
1033:        reason: Scored responses give 0.121 and 0.113 pooled, and 0.126 and 0.117 by session. Lick onsets
1478:        response: Corrected in the conclusion and the notes, which now name MM (19.3%).
1676:        response: The README and the summary of part 3 now give both bounds and say that both parts fail.
Tue Dec 29 00:40:57 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'E'
p='attempts/chang-2023-02.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""29 from the preprint and is deprecated for that, and under pilot-10 a reader""","""29 from the preprint, which is why it is deprecated, and under pilot-10 a reader""")
r("""    run, and the blind attempt reports such variants and asks the paper's authors about them in findings 8 to 20. pilot-12 made this attempt blind and added this block. pilot-13 raised the notebook limit to 60 minutes and
""","""    run, and the blind attempt reports such variants in its notes and asks the paper's authors about them in its findings about
    the paper. pilot-12 made this attempt blind and added this block. pilot-13 raised the notebook limit to 60 minutes and
""")
open(p,'w').write(s)
E
python tools/entry.py check entries/chang-2023; sed -n '/^  protocol: >-/,$p' attempts/chang-2023-02.yaml; git status --short | grep -v "^?? \."
```

```
0 error(s)
  protocol: >-
    The earlier attempt followed pilot-7 and the blind one pilot-20. docs/pilot-notes.md has sections for pilot-8, 9, 10, 12,
    13 and 14 and none for pilot-11 or pilot-15 to 20. The largest effect is on the claims. The earlier attempt wrote its own
    29 from the preprint, which is why it is deprecated, and under pilot-10 a reader wrote 49 new ones from the eLife version, each
    with the paper's words (pilot-8) and with methods taken from the paper or its code (pilot-9). Only
    fig2f-prestim-predicts-touch-response has the same id in both, and it is reproduced in both, so no outcome could be compared
    by id and an empty list does not mean that the attempts agree on everything. The switch counts of Figure 5b show the effect.
    Both attempts count 88 and 91 blocks in all, and 63 and 75 blocks after a switch with a hit. The earlier criterion took only the
    latter and gave not reproduced, and the new one also allows all blocks and gives reproduced. pilot-9 has every open reading
    run, and the blind attempt reports such variants in its notes and asks the paper's authors about them in its findings about
    the paper. pilot-12 made this attempt blind and added this block. pilot-13 raised the notebook limit to 60 minutes and
    pilot-14 files records by paper, and neither affects the comparison. From docs/protocol.md, pilot-18 has the attempt rate
    its findings about the data, where the earlier ones were rated in a later review, pilot-19 has it name the cell that shows
    them, and pilot-20 no longer records checks that passed. The rules now also take each seed from the claim's id and repeat random
    results under four more seeds, which marks the outcomes that depend on the draw.
 M attempts/chang-2023-02.yaml
 M entries/chang-2023/README.md
 M entries/chang-2023/entry.yaml
?? earlier-entry/
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
p='attempts/chang-2023-02.yaml'; s=open(p).read()
a="so no outcome could be compared\n    by id and an empty list"; assert s.count(a)==1
s=s.replace(a,"so it is the only outcome\n    compared by id, and an empty list"); open(p,'w').write(s)
E
python tools/entry.py check entries/chang-2023; ls -la scripts | head -4; git diff --stat; date -u
```

```
0 error(s)
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 28 23:49 scripts
 attempts/chang-2023-02.yaml   | 111 ++++++++++++++++++++++++++++++++++++++++++
 entries/chang-2023/README.md  |   2 +
 entries/chang-2023/entry.yaml |   3 ++
 3 files changed, 116 insertions(+)
Tue Dec 29 00:41:32 UTC 2026
```

**Agent**

The `reconciliation` block is written in `attempts/chang-2023-02.yaml`, along with two added findings, and the entry's check gives 0 errors. The new notebook, `earlier_findings.ipynb`, checks four earlier findings directly. All four notebooks ran clean from a fresh environment in 18 min 41 s. I also added the new notebook to `entry.yaml` and one bullet to the README. No blind outcome, statement, note, claim or notebook was changed, and nothing was committed.

## 1. Was the author blind?
Yes (`blind: true`). The audit lines are links in the protocol text, the run's own provenance, and one directory listing. That listing showed the filename `summaries/chang-2023-01.md`, and the transcripts show no sign that it was opened.

## 2. Earlier findings

| Earlier | About | Status | Now |
|---|---|---|---|
| 1 | Removed trials not documented | still present | 1 |
| 2 | Units cannot be identified | still present | 21 (added) |
| 3 | No electrode locations | still present | 4 |
| 4 | Undescribed trial columns | still present | 3 |
| 5 | `start_time` equals stimulus onset | still present | 7 |
| 6 | Trials without light labelled `Stim_Vis` | still present | 2 |
| 7 | Three odd laser trains | still present | 6 |
| 8 | 88 and 91 count blocks, not switches | still present | 17 |
| 9 | Normalization in code and Methods differ | still present | 10, rest added as 22 |
| 10 | False alarm trials not resampled | still present | 13 |
| 11 | Coding-dimension session counts | still present | 12 |
| 12 | Clock not established in three sessions | fixed (see section 5) | none |
| 13 | One sham session fails the performance check | still present | 6 |

- **Finding 12:** the files did not change; the earlier check was too weak. The units of all three sessions tell licking from no licking. Their spike counts match the authors' own arrays in all but at most 0.12% of bins.
- **Finding 13:** the session is `YT080_190503`. It fails only because its short laser-only trials are timed from the laser's onset. With those realigned, all 101 cross-modal sessions pass.

## 3. New findings
Findings 5, 8, 9, 11, 14, 15, 16, 18, 19 and 20 are new. Findings 21 and 22 are marked `found: on_prompt`.

## 4. Outcomes that changed
None can be listed, so `outcomes` is empty. The claims were rewritten from the eLife version, and only `fig2f-prestim-predicts-touch-response` has the same id in both attempts. It is reproduced in both.

Several claims on the same results have new ids and different outcomes. These are my readings from the records and code. Only Figure 5b is in the block, in its `protocol` text.

| Result | Earlier | Now | Likely reason |
|---|---|---|---|
| Figure 5b switch counts | not reproduced | reproduced | Same counts; the new criterion also accepts all blocks |
| Laser-only licks | not reproduced | reproduced | Different lick windows and trial removal |
| Choice dimension, right against left licks | partial | reproduced | The new criterion has no tolerance on the value |
| ALM hit rate before the stimulus | reproduced | not reproduced | Random draw, with a bound at 0 |
| ALM tactile sensitivity before the stimulus | partial | reproduced | Random draw, with a bound near 0 |
| Rule-selective units (Figure 2c) | partial | reproduced | Mostly the random draw |
| Stimulus-selective units (Figure 2e) | reproduced | partial | Mostly the random draw |
| Random forest decoding | reproduced | partial | Out-of-bag scoring instead of ten-fold, and the draw |
| ALM light-to-touch transition | reproduced | partial | Fraction of trials ranked instead of the posterior |

## 5. What did not fit in the protocol
- **No status for a mistaken finding:** `fixed` is the closest for finding 12, but it suggests that the files were corrected. The note says they were not.
- **One `now` per finding:** earlier findings 2 and 9 are each covered by more than one new finding, so the rest is in the notes.
- **Matching by claim id:** when the claims are rewritten, this misses nearly every difference in outcome. A field linking old and new claim ids would help.
- **Missing pilot notes:** `docs/pilot-notes.md` has no section for pilot-11 or pilot-15 to 20. I took what I could of those changes from `docs/protocol.md`.

## End of run

46 turns, 32 minutes, $2.96 at API prices, result: success.
