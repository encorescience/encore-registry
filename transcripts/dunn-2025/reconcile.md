# dunn-2025 · reconcile · run 52365910340

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; grep -n "^#" docs/protocol.md; awk '/^#+ .*Repeat attempts/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -R entries/dunn-2025 earlier-entry attempts | head -120; wc attempts/dunn-2025-0*.yaml
```

```
Mon Dec 28 19:26:13 UTC 2026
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
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/dunn-2025-02.yaml
```

**Agent calls Bash**

```bash
cat attempts/dunn-2025-01.yaml; tools/blind.sh audit dunn-2025
```

```
<persisted-output>
Output too large (85.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4afea38d-8064-4827-8aeb-c9a358cd1605/tool-results/bmce108r4.txt

Preview (first 2KB):
schema_version: 3
id: dunn-2025-02
datasets:
- archive: dandi
  id: '001623'
  version: 0.251015.0312
  doi: 10.48324/dandi.001623/0.251015.0312
  relation: primary
paper: doi:10.1016/j.cub.2025.10.018
date: 2026-12-28
entry: dunn-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4afea38d-8064-4827-8aeb-c9a358cd1605/tool-results/bker2r5m1.txt

Preview (first 2KB):
schema_version: 3
id: dunn-2025-01
datasets:
- archive: dandi
  id: '001623'
  version: 0.251015.0312
  doi: 10.48324/dandi.001623/0.251015.0312
  relation: primary
paper: doi:10.1016/j.cub.2025.10.018
date: '2026-12-09'
entry: dunn-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p attempts/dunn-2025-01.yaml
```

```
outcome: reproduced
  notebook: reproduce_dunn_2025.ipynb
  output: claim:awa-recording-sample
  measured:
  - 39
  notes: Worms of Figure 3E-F, 39 (all FC134 recordings, 50, outside the tolerance). In those 39 all recordings
    last 16.0 to 24.0 min, 92% have 9 to 33 FWD-REV-TURN sequences (8 to 38, median 16), and the 95 recordings have
    45 to 140 neurons. Over all 50 FC134 recordings 86% have 9 to 33 sequences.
  deviations:
  - Counted on the processed recordings of Zenodo 17353307, since the dandiset holds raw images only.
  - The 39 worms are those of the fig3ef trial set, which rests on the FWD-window assumption of that claim.
- claim: fig1b-directed-turns
  outcome: blocked
  blocked_by: data_missing
  notes: The freely crawling recordings are not in DANDI:001623 (95 whole-brain imaging recordings), not in Zenodo
    17353307 (processed imaging recordings and intermediate tables), and the paper's code holds only binned counts
    typed into figure_1.ipynb.
- claim: figs1-ventral-turn-bias
  outcome: reproduced
  notebook: reproduce_dunn_2025.ipynb
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,538p attempts/dunn-2025-01.yaml
```

```
outcome: not_reproduced
  notebook: reproduce_dunn_2025.ipynb
  output: claim:fig4fgh-early-late-rev
  measured:
  - 0.161
  - 0.337
  - 0.319
  assumed: true
  notes: Amplitude early against late r = 0.161, p = 0.12 (96 REVs; 0.124 per-segment scaling); frequency r = 0.337,
    p = 0.024 (45 REVs, cell 8 filters); phase r = 0.319, p = 0.0075 after the 100 by 100 rotation search (69 REVs,
    cell 9 filters; -0.089 without it). None is within tolerance of 0.43, 0.45 and 0.52.
  deviations:
  - 'The sine-fitting code is not published; fits are rebuilt from the Methods (helper fit_sine and sine_trials):
    amplitudes solved by least squares inside a Nelder-Mead search over frequency and phase, traces scaled to a
    maximum absolute value of 1 per segment (per recording for amplitudes, an assumption), the 9 s triangular smoothing
    and FWD window of the code''s diagram, and the dorsal-positive sign convention of Figure 4A.'
  - Trial filters are the code's per panel (figure_4.ipynb cells 4 to 11) applied to the rebuilt fits; the variance-explained
    measures are read as the R squared of the sine and of a straight line for the target trace, an assumption. The
    'bad activity' recordings the code removes come from 20240917_rev_code_labeling.csv, which is not deposited;
    none is removed.
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 38,330p attempts/dunn-2025-02.yaml
```

```
the neurons'' positions follows the deposited dF/F at r = 0.990 to 0.999; with the other reading of
    the z axis the half-brain files give -0.17 to 0.22. One neuron was compared in every recording: the
    median r is 0.997, r is above 0.9 in 92 of 95, and the recording of the same name is the best match
    of all 95 in 93 cases. The lowest is 20230903-15-10-21 with 0.773.'
  deviations:
  - Pixels were compared for two neurons in four recordings, at 40 time points of the DANDI array, and
    for one neuron in each of the 95, at 24 time points, or 32 in the half-brain files (384 volumes, as
    each holds 12). The other neurons are matched by name and frame count only.
- claim: awa-recording-sample
  outcome: reproduced
  notebook: reproduce_dunn_2025.ipynb
  output: claim:awa-recording-sample
  measured:
  - 39
  notes: 39 of the 50 FC134 recordings have trials in the curated table. Among these 39, all last 16.0
    to 24.0 min and 92% have 9 to 33 sequences (range 8 to 38). Over all 50 FC134 recordings 86% have
    9 to 33 sequences, below the 90% the criterion asks. The 95 recordings have 45 to 140 neurons.
  deviations:
  - The 39 worms are read as those with curated trials (Figures 3E to 3H); with all 50 FC134 recordings
    the worm count and the share of sequences miss the criterion.
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,640p attempts/dunn-2025-02.yaml
```

```
notebook: reproduce_dunn_2025.ipynb
  output: claim:figs4a-reversal-delay
  measured:
  - 0.247
  - 0.299
  notes: No reading puts both shares within tolerance. With the paper's list of correct trials, 24.7%
    of reversals start within 5 s of the last stimulation and 29.9% after more than 20 s (n 97). Reading
    (b) gives 25% to 35% and 24% to 40%. Counting every onset gives 15.9% and 55.0%. The delay is broad
    in all of them.
  deviations:
  - The code of Figure S4A is not in the repository, so the trials it used are not known.
  - The recordings, traces, identities, command states and stimulation times are the authors' own processed
    files on Zenodo (17353307); the dandiset has only the images.
- claim: fig4bc-fwd-rev-amplitude-frequency
  outcome: partially_reproduced
  notebook: reproduce_dunn_2025.ipynb
  output: claim:fig4bc-fwd-rev-amplitude-frequency
  measured:
  - 0.283
  - 0.252
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,960p attempts/dunn-2025-02.yaml
```

```
ratios lie near an integer, which is where the published peaks come from. Coupling does cluster the
    durations, but halfway between integers. Under the five seeds D is 0.343 to 0.387 with the shift and
    0.188 to 0.237 without it, and the near-integer share 0.33 to 0.35.'
  deviations:
  - The +0.5 of the code is not described in the paper; the test is shown with and without it, and the
    near-integer share also with 0.5 added to both sets, as the code plots them.
findings:
- kind: data_missing
  severity: major
  statement: The 95 NWB files hold only images (CalciumImageSeries, and NeuroPALImageRaw in 87). There
    are no segmented traces, neuron identities, command states or stimulation times, although 1443 stimulations
    were delivered in 95 recordings, so none of the paper's analyses can be run from the dandiset alone.
    The authors' processed files are on Zenodo (17353307), which the dandiset could link or include.
  notebook: reproduce_dunn_2025.ipynb
  output: finding-dandi-images-only
- kind: metadata_error
  severity: critical
  statement: In the 27 half-brain recordings the last axis of CalciumImageSeries, which should be z, has
    12 entries that are 12 consecutive volumes in time. The time axis is 12 times too short (250 or 375
    points for 3000 or 4500 volumes), so at the stored rate of 3.125 Hz a recording of 960 or 1440 s appears
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 960,1340p attempts/dunn-2025-02.yaml
```

```
outcome: partially_reproduced
    reason: Frequency r is 0.252, p 0.026 (criterion, methods). Amplitude is at best 0.407, below 0.423
      (cell 59). This rests on one reading. (B1) Figure 4C and 4D results under "table settings" are invalid,
      as the frequency was frozen at its start value. The other settings also often miss the optimum.
      (B13) The "recovered" table settings are asserted without showing how they were recovered.
    response: Fixed the frozen start in dunn.sine_fit (no fit stays at exactly 0.18 now), added fits from
      the best start of a grid, the spread of the fitted frequencies and a table of agreement with the
      deposited fits. No change to the outcome. Amplitude is now within tolerance with the code's projection
      (0.446), where frequency is not. A cell (fit-settings) now shows how the table settings were recovered.
  - claim: rev-headswing-internalized
    agrees: true
    outcome: reproduced
    reason: All three measures hold for criterion/methods, filtered and unfiltered, and criterion/code
      filtered (cell 68). Attenuation fails in the paper's own fits (p 0.27).
    response: No change to the outcome; the conclusion says where the attenuation fails.
  - claim: fig4d-fwd-rev-phase-uncorrelated
    agrees: false
    outcome: not_reproduced
    reason: Fragile. The criterion's fits give r +0.36 (p 3.5e-06) and +0.27 (p 3.3e-04) (cell 61). The
      passing "table settings" fits are invalid (B1). The no-smoothing and cropped variants pass at p
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
tools/blind.sh audit dunn-2025 | cut -c1-600; ls -la entries/dunn-2025 earlier-entry; cat docs/agents/reconcile.md | head -50; ls runs transcripts 2>/dev/null | head; git status --short | head -20
```

```
transcripts/dunn-2025/author-revise-1.md:28:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/dunn-2025/author-revise-2.md:30:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/dunn-2025/author.md:61:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
transcripts/dunn-2025/author.md:148:Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
transcripts/dunn-2025/author.md:161:**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
transcripts/dunn-2025/author.md:2044:- "This is a repeat attempt on paper `dunn-2025` ... and it is blind... The earlier attempts have been taken out of this checkout, and the repository's history with them. Do not look for them anywhere else either: not on the registry's website (encorescience.org), not in its GitHub repository, and not in the archive's or the conversion's issues and pull requests. Work from the paper, the claims file and the data alone, as a first attempt does... If you come across an earlier attempt's results by accident, say so in your report."
transcripts/dunn-2025/author.md:2048:- Provenance: "kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", 
[... 74 more lines not kept]
```

**Agent**

`earlier-entry/` is empty, so I'll try to recover the earlier entry from git history as the task describes.

**Agent calls Bash**

```bash
git rev-parse --is-shallow-repository; git log --oneline | head -5; c=$(git log -1 --format=%H -- attempts/dunn-2025-01.yaml); echo $c; git show --stat $c | tail -3; git ls-tree -r $c --name-only | grep dunn-2025; git branch -a; git remote -v | sed 's#//.*@#//#'; diff <(git show $c:entries/dunn-2025/dunn.py) entries/dunn-2025/dunn.py && echo same; ls transcripts/dunn-2025; cat tools/blind.sh; grep -rn "earlier-entry" tools .github docs | head; cat entries/dunn-2025/entry.yaml
```

```
true
6999a500 Agent run on dunn-2025: author-revise-2 (success)
6999a5003433388dcaa0dcda8458b4343d710b82
 transcripts/zynudheen-2026/claims-report.md        |    37 +
 transcripts/zynudheen-2026/claims.md               |   535 +
 14062 files changed, 7345257 insertions(+)
attempts/dunn-2025-01.yaml
attempts/dunn-2025-02.yaml
claims/dunn-2025.yaml
entries/dunn-2025/README.md
entries/dunn-2025/dandi_link.py
entries/dunn-2025/dunn.py
entries/dunn-2025/entry.yaml
entries/dunn-2025/reproduce_dunn_2025.ipynb
entries/dunn-2025/requirements.in
entries/dunn-2025/requirements.lock.txt
entries/dunn-2025/zenodo_recs.py
papers/datasets/dunn-2025.yaml
questions/dunn-2025.yaml
transcripts/dunn-2025/author-report.md
[... 152 more lines not kept]
```

**Agent**

The clone is shallow, so the documented git route returns the new entry instead of the earlier one. I'll see how an earlier reconciliation handled this.

**Agent calls Bash**

```bash
cat docs/pilot-notes/yang-2025-02.md | sed -n 35,80p; sed -n 40,60p docs/pilot-notes/zhai-2025-03.md; grep -n "shallow\|fetch-depth\|unshallow\|deepen" -r docs tools .github 2>/dev/null| head -20; python - <<'E'
import yaml
print(yaml.safe_dump(yaml.safe_load(open('attempts/yang-2025-02.yaml')).get('reconciliation'),width=150,sort_keys=False))
E
```

```
with seizure frequency and interictal HFOs are blocked. The attempt was not
blind: in the author-revise-1 run the author read the first 3000 characters of
the earlier attempt's `author-revise-1-report.md`, still in the transcripts
folder, after every outcome had been set, and said so. Two outcomes differ from
`yang-2025-01`, `fig2-r1-target-shifts` (partially reproduced there) and
`fig3a-some-nontarget-shorten` (partially reproduced there, not reproduced
here), both traced with high confidence to the rule for marking seizure onset.
Round 1 found that the train detector missed trains, that R3-07 is dated before
the baseline group it was normalized to, that the post window could hold the
next train, that the clock check was circular, and that the Table S1, Figure 5B
and HFO outcomes rested on one reading or unchecked parameters; in reply the
detector was fixed (R3-07 from 0 of 8 seizures with trains to 8, R7-01 from 1
of 12 to 7), the post window was cut at the next train (48 of 228 seizures), the
clock check redone (0.989 of trains overlap, 0.47 with a 30 s shift) and the
HFO App's own detector used, and no outcome changed. Round 2 found sentences the
outputs did not support, on R6's pairs, the gamma reading, the R7 spectrograms
and an R5-07 remark, which were corrected, and VAR residuals not white in 83% of
channel-windows; a fixed order of 40 was added as a variant, under which the
network outcomes hold. The author's run took about 50 minutes, ending at 01:07
UTC; the notebook ran in about 4.5 minutes at first, with a worker peak of 0.44
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties'].get('reconciliation'),indent=1))
print(json.dumps(s['properties'].get('findings'),indent=1)[:5000])
E
cat claims/dunn-2025.yaml
```

```
<persisted-output>
Output too large (70.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4afea38d-8064-4827-8aeb-c9a358cd1605/tool-results/blkbrz544.txt

Preview (first 2KB):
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
[... 63 more lines not kept]
```

**Agent**

Fetching more history from the repo's own remote is the established route, and it only reads.

**Agent calls Bash**

```bash
git fetch --deepen=200 origin attempt/dunn-2025 2>&1 | tail -5; git log --oneline -5 -- attempts/dunn-2025-01.yaml; git log --oneline -8 -- entries/dunn-2025; cat .git/shallow | head -3
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']['items']
print(json.dumps(f,indent=1)[:6000])
E
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/dunn-2025.yaml'))
want="fig2j-period-nesting fig4bc-fwd-rev-amplitude-frequency rev-headswing-internalized fig4jk-phase-stratifies-turn fig5i-termination-loading fig5ij-command-neurons-predict-halt fig5m-headswing-predicts-turn fig6c-model-nesting".split()
for x in c['claims']:
    if x['id'] in want: print(yaml.safe_dump(x,width=160,sort_keys=False))
a,b=[{o['claim']:o['outcome'] for o in yaml.safe_load(open(f'attempts/dunn-2025-0{i}.yaml'))['outcomes']} for i in (1,2)]
for k in a: print(k,a[k],b.get(k),'<<<' if a[k]!=b.get(k) else '')
print(set(b)-set(a))
E
```

```
From https://github.com/encorescience/encore-registry
 * branch                attempt/dunn-2025 -> FETCH_HEAD
dcc341acc Agent run on dunn-2025: author (failure)
6999a5003 Agent run on dunn-2025: author-revise-2 (success)
1928b267c Agent run on dunn-2025: author-revise-1 (success)
5c84e9a18 Agent run on dunn-2025: author (success)
dcc341acc Agent run on dunn-2025: author (failure)
63502ed907945fc9feb1597e6155c0f1c3de9e2f
```

```
{
 "type": "object",
 "additionalProperties": false,
 "required": [
  "kind",
  "statement"
 ],
 "properties": {
  "kind": {
   "enum": [
    "metadata_error",
    "data_missing",
    "identifier_missing",
    "metadata_insufficient",
    "selection_undocumented",
    "methods_unavailable",
    "format_error",
    "code_mismatch",
    "paper_inconsistency",
    "other"
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cat .git/shallow; git log --format='%h %ad %s' --date=iso -12; echo; git log --format='%h %ad %p %s' --date=iso -3 dcc341acc; git show --stat dcc341acc | head -30; git ls-tree -r dcc341acc --name-only | grep dunn-2025
```

```
63502ed907945fc9feb1597e6155c0f1c3de9e2f
6999a5003 2026-12-28 19:11:53 +0000 Agent run on dunn-2025: author-revise-2 (success)
571e2ea2e 2026-12-28 17:04:53 +0000 Agent run on dunn-2025: verifier-2 (success)
1928b267c 2026-12-28 16:08:13 +0000 Agent run on dunn-2025: author-revise-1 (success)
d86df7383 2026-12-28 14:29:04 +0000 Agent run on dunn-2025: verifier-1 (success)
5c84e9a18 2026-12-28 12:52:51 +0000 Agent run on dunn-2025: author (success)
dcc341acc 2026-12-10 00:30:00 +0000 Agent run on dunn-2025: author (failure)
d7992c83c 2026-12-09 12:13:56 -0500 Claims for rauscher-2026, checked
681390a04 2026-12-09 11:26:19 -0500 Paper match for DANDI:001543: matched
00603eea2 2026-12-09 10:09:09 -0500 Claims for garcia-2025, checked
441acd4a8 2026-12-09 08:26:19 -0500 Claims for barzo-2025, checked
9cbfcb9d3 2026-12-09 07:55:12 -0500 Paper match for DANDI:001281: matched
58601ecbc 2026-12-09 06:22:44 -0500 Claims for gou-2024, checked

dcc341acc 2026-12-10 00:30:00 +0000 d7992c83c Agent run on dunn-2025: author (failure)
d7992c83c 2026-12-09 12:13:56 -0500 681390a04 Claims for rauscher-2026, checked
681390a04 2026-12-09 11:26:19 -0500 00603eea2 Paper match for DANDI:001543: matched
commit dcc341acc81ea0bde46981115fa64793ff7e0b82
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Thu Dec 10 00:30:00 2026 +0000
[... 32 more lines not kept]
```

**Agent**

Found a mismatch with the brief: the earlier attempt's commit is `author (failure)`, and its record has no verification rounds. I'll extract its entry and check the audit lines.

**Agent calls Bash**

```bash
git check-ignore -v earlier-entry earlier-entry/x; E=$TMPDIR/earlier; mkdir -p $E; for f in README.md dunn.py entry.yaml reproduce_dunn_2025.ipynb requirements.in; do git show dcc341acc:entries/dunn-2025/$f > $E/$f; done; echo $E; grep -c verif attempts/dunn-2025-01.yaml; git show dcc341acc:transcripts/dunn-2025/author-report.md; cat > $TMPDIR/nb.py <<'P'
import json,sys
nb=json.load(open(sys.argv[1]));w=sys.argv[2:]
for i,c in enumerate(nb['cells']):
    t=c.get('metadata',{}).get('tags',[]); s=''.join(c['source'])
    if not w: print(i,c['cell_type'],t,s[:70].replace('\n',' | ')); continue
    if any(x in t or x==str(i) for x in w):
        print(f'=== {i} {c["cell_type"]} {t}\n{s}\n--- out')
        for o in c.get('outputs',[]):
            print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:7000])
P
python $TMPDIR/nb.py $E/reproduce_dunn_2025.ipynb; echo; python $TMPDIR/nb.py entries/dunn-2025/reproduce_dunn_2025.ipynb
```

```
/tmp/claude-1001/earlier
0
I finished steps 1 to 6 of the Author section. The entry passes `tools/entry.py check` and a clean `all` run, and the verifier's package is built in `executed/dunn-2025/handover/`. Of 29 claims, 12 are reproduced, 6 partially reproduced, 10 not reproduced and 1 blocked. Nothing is committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| awa-recording-sample | reproduced |
| fig1b-directed-turns | blocked: data missing (freely crawling data are in neither dataset) |
| figs1-ventral-turn-bias | reproduced |
| fig2c-command-projection | reproduced |
| fig2d-command-complex | reproduced |
| fig2f-headswing-complex | partially reproduced (3 classes above 0.45, paper 6) |
| fig2h-turn-split | reproduced |
| fig2j-period-nesting | partially reproduced, rests on an assumption |
| figs1d-nesting-correct-trials | not reproduced, rests on an assumption |
| fig3c-awa-response | reproduced (t = −8.118, p = 1.82e-09, exactly as reported) |
| fig3ef-awa-shifts-rev-timing | partially reproduced (D 0.233 against 0.29), rests on an assumption |
| fig3g-turn-delay | reproduced |
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/dunn-2025; grep -n "dunn-2025-01\|earlier attempt\|author (failure)\|48407943575\|pilot-notes\|git fetch\|github.com/encore" author*.md | cut -c1-260 | head -60; cat author-report.md author-revise-1-report.md author-revise-2-report.md | grep -n -i "blind\|earlier\|accident" ; sed -n 140,165p author.md | cut -c1-400
```

```
author-report.md:1:The blind repeat attempt on `dunn-2025` is finished. Of 30 claims, 15 are reproduced, 7 partially reproduced, 7 not reproduced and 1 blocked. The entry, the record `attempts/dunn-2025-02.yaml` and the handover are written, and `entry.py chec
author-revise-1.md:28:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
author-revise-2.md:30:([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
author-revise-2.md:804:# A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
author.md:61:9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
author.md:148:Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same che
author.md:2044:- "This is a repeat attempt on paper `dunn-2025` ... and it is blind... The earlier attempts have been taken out of this checkout, and the repository's history with them. Do not look for them anywhere else either: not on the registry's website (
author.md:2048:- Provenance: "kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-regist
author.md:2187:- Nothing from an earlier attempt was encountered. `git` history is absent. No file I did not create has been modified.
author.md:6296:- "This is a repeat attempt on paper `dunn-2025` ... and it is blind... The earlier attempts have been taken out of this checkout, and the repository's history with them. Do not look for them anywhere else eithe
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 2180,2190p transcripts/dunn-2025/author.md; grep -nE "transcripts/|attempts/dunn|questions/dunn|pilot-notes/" transcripts/dunn-2025/author.md transcripts/dunn-2025/author-revise-*.md | grep -v "^[^:]*:[0-9]*:[0-9]*	" | cut -c1-230 | head -60; echo; grep -nE "WebFetch|WebSearch|gh (api|issue|pr|search)|curl |web tool" transcripts/dunn-2025/author.md transcripts/dunn-2025/author-revise-*.md | cut -c1-250 | head -40
```

```
## 5. Problem Solving: checks run and what they showed

- **DANDI survey (all 95 files)**: `processing`, `stimulus/presentation`, `stimulus/templates` and `analysis` are empty in all 95. Only `CalciumImageSeries` (95) and `NeuroPALImageRaw` (87; 8 lack it). No traces, identities, command states, stimulation times or targets. Placeholder metadata in all: strain "Unknown", date_of_birth 2000-01-01, session_description "Add a description...", subject description placeholder, sex "O". Shapes: [1500,2000,480,12] x46, [375,2000,480,12] x22, [1500,1000,240,12] x12, [1000,1000,240,12] x6, [250,2000,480,12] x5, [3000,1000,240,12] x4. Rates 1.042 (64), 3.125 (27), 3.285 (4).
- **Zenodo recordings**: 95 pickles, one per DANDI session with the same identifiers. 13 to 15 FC111 (recount), 15 FC121, 15 to 17 FC128 (recount), 50 FC134. T matches the DANDI frame count except in the 27 half-brain FC134 recordings (zsize 4; T 3000 or 4500 against 250 or 375 frames). Durations 15.2 to 24.0 min. Neurons 45 to 140. No NaN traces. Three FC111 recordings (20220302-11-45-51, 20220316-15-34-20, 20220426-11-26-14) have no command states, two of them no neuron labels. Stored derivatives (alph 0.01, itern 20, unsmoothed) exist for most; missing for the FC121 recordings and a few FC111 ones, where the planned analyses need only states.
- **Pixel link test, 20240724-15-07-00**: treating the DANDI z axis as time (volume index = t*12 + z), ROI brightness (brightest 40 px, radius 8) correlates with Zenodo dF/F at r = 0.991 (SMDVR) and 0.997 (AVAR). Read as labelled, r is 0.03 to 0.07 on every plane. So the 27 half-brain recordings (5 of 250 frames, 22 of 375) are stored with 12 consecutive z-projected volumes in the z axis. At the stated 3.125 Hz they look like 80 to 120 s, not 16 to 24 min. Candidate **critical** data finding, and confirmation of the link. 20240426-22-49-55 with wrong positions still gave 0.42 and -0.65 for z-as-time; needs a rerun with correct positions.
- **Extraction timing**: 9
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd  E=$TMPDIR/earlier; python $TMPDIR/nb.py $E/reproduce_dunn_2025.ipynb 6 7 9 10 11 34 35 ; cat $E/dunn.py
```

```
<persisted-output>
Output too large (49KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4afea38d-8064-4827-8aeb-c9a358cd1605/tool-results/bu3k5hxo8.txt

Preview (first 2KB):
=== 6 code ['sanity']
rows = []
for r in recs:
    d = D[r]
    rows.append(dict(rec=r, strain_code=dunn.strain_of(r), notes=d['notes'], frames=d['T'], fps=round(d['fps'], 3),
                     zsize=d['zsize'], minutes=round(d['T'] / d['fps'] / 60, 1), neurons=d['dff'].shape[1],
                     labelled=sum(i is not None for i in d['ids']), states=d['states'] is not None,
                     state_codes=('' if d['states'] is None else ''.join(str(c) for c in np.unique(d['states']))),
                     derivs=d['derivs'] is not None, stims=len(d['stims']),
                     dandi_T=dandi.loc[r, 'shape'][0], dandi_z=dandi.loc[r, 'shape'][3], dandi_dim_z=dandi.loc[r, 'dimension'][2]))
S = pd.DataFrame(rows).set_index('rec')
pd.set_option('display.width', 250, 'display.max_rows', 200, 'display.max_columns', 30)
print(S.groupby('strain_code').agg(recordings=('frames', 'size'), minutes_min=('minutes', 'min'), minutes_max=('minutes', 'max'),
                                     neurons_min=('neurons', 'min'), neurons_max=('neurons', 'max'), with_states=('states', 'sum'),
                                     with_derivs=('derivs', 'sum'), stims=('stims', 'sum')))
print('frame rates (Hz):', S.fps.value_counts().to_dict(), '| z planes per volume:', S.zsize.value_counts().to_dict())
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/dunn-2025/dunn.py
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4afea38d-8064-4827-8aeb-c9a358cd1605/tool-results/b6iicfwlx.txt

Preview (first 2KB):
"""Analysis helpers for the reproduction of Dunn et al. (2025), doi:10.1016/j.cub.2025.10.018.

"Code" below is github.com/focolab/2025-dunn-et-al-curr-biol at COMMIT; "Methods" is the STAR
Methods of the paper. Recordings are read by zenodo_recs.py. Times are in volumes (frames) unless a
name ends in _s. Command state codes (stored per recording): 1 low (FWD), 2 rise and 3 high (REV),
4 fall1 (ventral TURN), 5 fall2 (dorsal TURN).
"""
import ast
import json

import numpy as np
import requests
import scipy.signal
import scipy.stats
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python $TMPDIR/nb.py entries/dunn-2025/reproduce_dunn_2025.ipynb setup load sanity finding-dandi-images-only finding-z-axis-holds-time finding-fc121-turn-direction finding-tables-not-deposited projections claim:fig2j-period-nesting
```

```
=== 1 code ['setup']
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")  # many small fits run in parallel
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st
import statsmodels.api as sm
from joblib import Parallel, delayed
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import curve_fit
from scipy.signal import find_peaks

import dandi_link
import dunn as d
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
E=$TMPDIR/earlier; sed -n 1,420p $E/dunn.py
```

```
"""Loading and measures for Dunn et al. (2025), Curr Biol, on DANDI:001623 and Zenodo 17353307.

DANDI:001623 holds the raw volumetric GCaMP and NeuroPAL images only (no traces, identities,
command states or stimulation times). The paper's processed recordings (dF/F, NeuroPAL
identities, the AVA command states and the stimulation events) are the pickled data-class
objects the authors deposited for this paper on Zenodo, record 17353307, one file per
recording, named by the same recording id as the dandiset's subjects. They are read here in
memory, without the authors' class: the pickle's state is restored onto a plain object.

Where parameters come from:
- Frame rate, z size, stimulation frames and the side of the worm near the objective follow the
  authors' data class (lib/wbliveDataClass.py at commit 98016334: get_fps, get_zsize,
  get_stim_dataframe, get_worm_side_near_objective, get_state_matched_onsets_offsets), which the
  claims' criteria cite through the figure notebooks.
- Command states are the AVA trace state of the AVA neuron on the side near the objective, codes
  1 to 5 = low, rise, high, fall1 (V), fall2 (D) (tracestate_names in each pickle).
- Recording lists per strain and the stimulation-target dictionary are from
  shared_globals_and_stylization_paper_20250915.py at the same commit (claims file, "Code read").
"""
import io
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
E=$TMPDIR/earlier; sed -n 420,720p $E/dunn.py; ls executed 2>/dev/null
```

```
Exit code 2
@njit(cache=False)
def _ml_rhs(V1, V2, N1, N2, Iext0, Iext1, IextJ, Cap, phiN, V_slope, g_Syn):
    V_Ca, V_K, V_L, V_Syn = 100e-3, -80e-3, -50e-3, -30e-3
    V_1, V_2, V_3, V_4, V_thresh = 0.0, 15e-3, 0.0, 15e-3, 0.0
    g_K, g_Ca, g_L = 20e-6, 15e-6, 5e-6
    Minf1 = 0.5 * (1 + np.tanh((V1 - V_1) / V_2))
    Ninf1 = 0.5 * (1 + np.tanh((V1 - V_3) / V_4))
    Lambda1 = phiN * np.cosh((V1 - V_3) / (2 * V_4))
    Sinf1 = 0.5 * (1 + np.tanh((V2 - V_thresh) / V_slope))
    Minf2 = 0.5 * (1 + np.tanh((V2 - V_1) / V_2))
    Ninf2 = 0.5 * (1 + np.tanh((V2 - V_3) / V_4))
    Lambda2 = phiN * np.cosh((V2 - V_3) / (2 * V_4))
    Sinf2 = 0.5 * (1 + np.tanh((V1 - V_thresh) / V_slope))
    V1dot = (1 / Cap) * (Iext0 + IextJ - g_L * (V1 - V_L) - g_Ca * Minf1 * (V1 - V_Ca)
                         - g_K * N1 * (V1 - V_K) - g_Syn * Sinf1 * (V1 - V_Syn))
    V2dot = (1 / Cap) * (Iext1 + IextJ - g_L * (V2 - V_L) - g_Ca * Minf2 * (V2 - V_Ca)
                         - g_K * N2 * (V2 - V_K) - g_Syn * Sinf2 * (V2 - V_Syn))
    return V1dot, V2dot, Lambda1 * (Ninf1 - N1), Lambda2 * (Ninf2 - N2)

[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,330p entries/dunn-2025/dunn.py
```

```
return y.copy()
    half = int(round(k / 2))
    c = np.concatenate([np.zeros((1,) + y.shape[1:]), np.cumsum(y, 0)])
    s = np.zeros_like(y)
    m = np.arange(n - k + 1)
    s[m + half - 1] = (c[m + k] - c[m]) / k
    s[0] = (y[0] + y[1]) / 2
    for i in range(1, int((w + 1) / 2)):
        s[i] = (c[2 * i + 1] - c[0]) / (2 * i + 1)
        s[n - 1 - i] = (c[n] - c[n - 2 * i - 1]) / (2 * i + 1)
    s[-1] = (y[-1] + y[-2]) / 2
    return s


def butter_lowpass(y, fps, high=0.1):
    """Code, lib/wbliveDataClass.py: 2nd-order causal Butterworth, the cutoff divided by Nyquist twice."""
    sos = scipy.signal.butter(2, high / (0.5 * fps), "lowpass", output="sos", fs=fps)
    return scipy.signal.sosfilt(sos, y, axis=0)


[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,640p entries/dunn-2025/dunn.py
```

```
def knn_cv(x, y, seed, shuffle=False, n_iter=100, folds=20, k=5):
    """Per-fold balanced accuracies of k nearest neighbours (unscaled, as cross-validated in the code,
    figure_3 cell 13) over n_iter stratified fold assignments. Returns accuracies and mean predictions."""
    from sklearn.model_selection import StratifiedKFold
    rng = np.random.default_rng(seed)
    order = np.argsort(((x[:, None] - x[None]) ** 2).sum(-1), 1, kind="stable")
    acc, pred = [], np.zeros(len(y))
    for _ in range(n_iter):
        t = rng.permutation(y) if shuffle else y
        fold = np.zeros(len(y), int)
        cv = StratifiedKFold(folds, shuffle=True, random_state=int(rng.integers(2**31)))
        for f, (_, test) in enumerate(cv.split(x, t)):
            fold[test] = f
        ok = fold[order] != fold[:, None]
        ok &= np.cumsum(ok, 1) <= k
        votes = (t[order] * ok).sum(1) / k
        guess = (votes > 0.5).astype(int)
        pred += guess
        hit = guess == t
        for f in range(folds):
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
E=$TMPDIR/earlier; python $TMPDIR/nb.py $E/reproduce_dunn_2025.ipynb 6 7 9 10 11 28 34 35 69 70 71 72 73 75 76 | cut -c1-1500 | head -330
```

```
=== 6 code ['sanity']
rows = []
for r in recs:
    d = D[r]
    rows.append(dict(rec=r, strain_code=dunn.strain_of(r), notes=d['notes'], frames=d['T'], fps=round(d['fps'], 3),
                     zsize=d['zsize'], minutes=round(d['T'] / d['fps'] / 60, 1), neurons=d['dff'].shape[1],
                     labelled=sum(i is not None for i in d['ids']), states=d['states'] is not None,
                     state_codes=('' if d['states'] is None else ''.join(str(c) for c in np.unique(d['states']))),
                     derivs=d['derivs'] is not None, stims=len(d['stims']),
                     dandi_T=dandi.loc[r, 'shape'][0], dandi_z=dandi.loc[r, 'shape'][3], dandi_dim_z=dandi.loc[r, 'dimension'][2]))
S = pd.DataFrame(rows).set_index('rec')
pd.set_option('display.width', 250, 'display.max_rows', 200, 'display.max_columns', 30)
print(S.groupby('strain_code').agg(recordings=('frames', 'size'), minutes_min=('minutes', 'min'), minutes_max=('minutes', 'max'),
                                     neurons_min=('neurons', 'min'), neurons_max=('neurons', 'max'), with_states=('states', 'sum'),
                                     with_derivs=('derivs', 'sum'), stims=('stims', 'sum')))
print('frame rates (Hz):', S.fps.value_counts().to_dict(), '| z planes per volume:', S.zsize.value_counts().to_dict())
print('dF/F range over all recordings: %.3f to %.3f' % (min(np.nanmin(D[r]['dff']) for r in recs), max(np.nanmax(D[r]['dff']) for r in recs)),
      '| NaN values:', sum(int(np.isnan(D[r]['dff']).sum()) for r in recs))
print('state codes present (1 low, 2 rise, 3 high, 4 fall1 (V), 5 fall2 (D)):', S.state_codes.value_counts().to_dict())
print('recordings in no code list:', [r for r in recs if dunn.strain_of(r) is None])
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
E=$TMPDIR/earlier; python $TMPDIR/nb.py $E/reproduce_dunn_2025.ipynb 81 82 84 86 87 89 90 98 99 | cut -c1-1800
```

```
=== 81 code ['claim:fig6c-model-nesting']
def hist_peaks(r):
    h, e = np.histogram(r, bins=np.arange(0, 6, 0.2)); c = e[:-1] + 0.1
    return [round(c[i], 1) for i in range(1, len(h) - 1) if h[i] >= h[i - 1] and h[i] > h[i + 1] and h[i] >= 0.25 * h.max()]
for k in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(dunn.seed('dunn-2025/fig6c-model-nesting') + k)
    t, v1, fd = dunn.run_model(4.0, rng)
    r4 = dunn.positive_intervals(v1, 0.02) / (per := dunn.mean_peak_period(4.0e-6 * fd, t))
    t, v1k0, _ = dunn.run_model(0.0, rng)
    r0 = dunn.positive_intervals(v1k0, 0.02) / per
    k1 = ss.ks_2samp(r4, r0 + 0.5); k2 = ss.ks_2samp(r4, r0)
    print(f'seed +{k}: fast period {per:.2f}, n k=4 {len(r4)}, n k=0 {len(r0)} | KS with shift D = {k1.statistic:.3f} p = {k1.pvalue:.2g} | '
          f'without D = {k2.statistic:.3f} p = {k2.pvalue:.2g} | peaks k=4 as plotted (+0.5) {hist_peaks(r4 + 0.5)}, unshifted {hist_peaks(r4)} | '
          f'k=0 unshifted {hist_peaks(r0)}')
--- out
=== 82 markdown []
**Result: reproduced.** As coded, the KS test of the coupled against the shifted uncoupled ratios gives D =
0.372 under the claim's seed (within 0.36 +- 0.036), p far below 0.05, with 637 uncoupled intervals against
the reported 635, and the coupled ratios as plotted peak near 1, 2 and 3. Over five seeds D is 0.367 to
0.422, outside the tolerance under one. Without the undescribed +0.5 shift D is 0.197 to 0.238 and the
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/nb.py entries/dunn-2025/reproduce_dunn_2025.ipynb stimulated-revs svm-setup claim:fig5i-termination-loading claim:fig5ij-command-neurons-predict-halt claim:fig5m-headswing-predicts-turn claim:fig6c-model-nesting 122 | cut -c1-1800
```

```
=== 95 code ['stimulated-revs']
Q = pd.DataFrame([t for k in ("FC121_recs", "FC128_recs") for n in G[k] for t in d.rev_trials(R[n], G)])
CONTROL = np.array(sum((d.spontaneous_revs(R[n]) for n in G["FC111_recs"]), []))
# variant: every complete REV, however short its rise, with no rounding of the frame rate anywhere
CONTROL_ALL = np.array([(v["off"] - v["on"]) / R[n].fps for n in G["FC111_recs"] if R[n].state is not None for v in R[n].revs() if v["complete"]])
print("stimulations by target and the code's manual label:\n", pd.crosstab(Q.target.fillna("none"), Q.label.fillna("not listed")))
print(f"control: {len(CONTROL)} REVs with rise and high longer than 1 s ({len(CONTROL_ALL)} without that rule) of {sum(R[n].state is not None for n in G['FC111_recs'])} of the 13 FC111 recordings (3 have no states), median {np.median(CONTROL):.1f} s")


def rev_test(target, listed, exact=False, control=None):
    q = Q[(Q.target == target) & (Q.label.notna() if listed else Q.state.isin([2, 3])) & (Q.since > 0) & (Q.after < 80)]
    if exact or control is not None:
        scale = q.exact if exact else 1
        after, x = q.after * scale, d.control_durations(CONTROL_ALL if control is None else control, q.since * scale)
        k = st.ks_2samp(after, x)
        return f"D {k.statistic:.4f} p {fmt(k.pvalue)}; ended within 5 s {np.mean(after < 5):.2f}, control {np.mean(x < 5):.2f}"
    x = d.control_durations(CONTROL, q.since)
    k = st.ks_2samp(q.after, x)
    boot = [st.ks_2samp(q.after, d.control_durations(np.delete(CONTROL, slice(i, None, 10)), q.since)).statistic for i in range(10)]
    return f"n {len(q)}, {q.rec.nunique()} worms, D {k.statistic:.4f} p {fmt(k.pvalue)}; ended within 5 s {np.mean(q.after < 5):.2f}, control {np.mean(x < 5):.2f}; D with a tenth of the control REVs left out {min(boot):.3f} to {max(boot):.3f}"
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/nb.py entries/dunn-2025/reproduce_dunn_2025.ipynb fit-settings sine-fits claim:fig4bc-fwd-rev-amplitude-frequency 80 claim:fig4jk-phase-stratifies-turn claim:rev-headswing-internalized 93| cut -c1-1800; cat entries/dunn-2025/requirements.in; cat tools/entry.py | head -60
```

```
=== 75 code ['fit-settings']
T15, T31 = TAB["20241215_sine_fits_all_fastsmooth"], TAB["20250131_all_sine_fits_fastsmooth_rescaled"]
for name, t in (("20241215_sine_fits_all_fastsmooth", T15), ("20250131_all_sine_fits_fastsmooth_rescaled", T31)):
    q = t.drop_duplicates("rev_code")
    print(f"\n{name}: {len(q)} REVs; recorded: " + ", ".join(f"{c} {q[c].unique().tolist()}" for c in ("fit_method", "w_init_rev", "theta_init", "rev_start_crop_s", "rev_end_extend_s", "fwd_start_crop_s", "fwd_end_extend_s", "smooth_window_seconds", "fastsmooth_npass", "normalize_traces") if c in q))
    for s in [s for s in ("fwd", "rev", "rev_front", "rev_back") if "fit_freq_" + s in q]:
        w = q["fit_freq_" + s] / q.w_init_rev
        line_ = f"  {s}: fitted w over its start value {w.min():.4f} to {w.max():.4f}, at these limits in {np.isclose(w, w.min(), rtol=1e-3).mean():.0%} and {np.isclose(w, w.max(), rtol=1e-3).mean():.0%}"
        if name.startswith("20241215"):
            ratio = np.concatenate([arr(a) / arr(b) for a, b in zip(q["A_fit_" + s], q.A_init)])
            line_ += f"; fitted amplitudes over theirs {ratio.min():.4f} to {ratio.max():.4f}"
        print(line_)
print("\nStored traces of the projection in the REV window against the code's projection computed here, median r over REVs by box width:")
for name, t, f in (("20241215 (stored scaled to -1..1)", T15, d.plus_minus_one), ("20250131 (stored unscaled)", T31, lambda y: y)):
    for rate, names in (("1 Hz", [n for n in OSC if R[n].fps < 2][:3]), ("3 Hz", [n for n in OSC if R[n].fps > 2][:3])):
        out = {}
        for width in (5, 9):
            v = []
            for n in names:
                r = R[n]
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; df -h $TMPDIR | tail -1; cd $TMPDIR; uv venv -q --python 3.13 venv 2>&1 | tail -2; . venv/bin/activate; uv pip install -q -r ~/work/encore-registry/encore-registry/entries/dunn-2025/requirements.lock.txt 2>&1 | tail -3; python -c "import sklearn,scipy,numba;print(sklearn.__version__,scipy.__version__)"; curl -s -o /dev/null -w "%{http_code} %{time_total}\n" https://zenodo.org/api/records/17353307; cat ~/work/encore-registry/encore-registry/entries/dunn-2025/zenodo_recs.py; grep -n "requirements" earlier/requirements.in; cat earlier/requirements.in
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i "Zenodo\|not a listed\|another deposit\|outside data" docs/protocol.md | head -20; grep -n "severity" docs/protocol.md | head -20; sed -n 483,503p docs/protocol.md; python $TMPDIR/nb.py $TMPDIR/earlier/reproduce_dunn_2025.ipynb 1 3 4 13 22 25| cut -c1-1500 | head -190; sed -n 640,760p entries/dunn-2025/dunn.py; ls entries/*/earlier_findings.ipynb | head -5
```

Result: the fetched text is not kept.

````
168:paper relies on outside data (a model, a reference dataset, measurements of
243:   The registry judges the dataset, so claims that use outside data are
253:   - When outside data has to be matched to the dataset's cells, sessions
269:   - Outside data supplies only what the dataset lacks, such as a label for
272:     paper's datasets, not outside data, wherever it is. When you find one
282:     Zenodo). Give the archive and the pinned identifier under `where`.
576:  Give each finding about the data its `severity`: how much it harms someone
580:  | `severity` | Meaning | Examples |
612:  `agrees`, the `severity` the verifier would give where it differs, and its
702:  still present (added to the record's findings with its `severity` and
### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
[... 190 more lines not kept]
````

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/work && cd $TMPDIR/work; R=~/work/encore-registry/encore-registry/entries/dunn-2025
cat > load.py <<'E'
import sys,pickle,time,importlib.util,io
R,E=sys.argv[1:3]
def imp(n,p):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); return m
z=imp('zenodo_recs',R+'/zenodo_recs.py')
old=imp('old',E+'/dunn.py')
if __name__=='__main__':
    t=time.time(); F=z.files()
    RAW=z.load({n:s for n,(s,_) in F.items() if n.endswith('.pkl')},workers=8)
    pickle.dump(RAW,open('raw.pkl','wb')); print('new',len(RAW),time.time()-t,flush=True)
    TAB=z.tables(F['intermediate_datafiles.zip'][0]); pickle.dump(TAB,open('tab.pkl','wb')); print('tab',time.time()-t,flush=True)
    seen=set(); base=old._Unpickler.find_class
    ok=('numpy','pandas','wbliveDataClass','collections','datetime','copyreg','_codecs')
    def fc(self,mod,name):
        seen.add((mod,name))
        if mod=='builtins' and name not in('set','frozenset','slice','range','complex','object','list','dict','tuple','bytearray'): raise ValueError((mod,name))
        if mod!='builtins' and mod.split('.')[0] not in ok: return type(name,(old._State,),{})
        return base(self,mod,name)
    old._Unpickler.find_class=fc
    recs=sorted(set(old.FC134_recs_osc_fit_20241103+old.FC128_recs))
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as ex: D={d['rec']:d for d in ex.map(old.load_one,recs)}
    print(seen); pickle.dump(D,open('old.pkl','wb')); print('old',len(D),time.time()-t)
E
../venv/bin/python load.py $R $TMPDIR/earlier 2>&1 | tail -20; ls -la; date -u
```

```
new 95 208.1338403224945
tab 271.08588123321533
{('pandas.core.indexes.base', 'Index'), ('wbliveDataClass', 'wbliveDataClass'), ('pandas._libs.internals', '_unpickle_block'), ('pandas.core.indexes.base', '_new_Index'), ('numpy', 'ndarray'), ('pandas.core.indexes.range', 'RangeIndex'), ('numpy.core.multiarray', '_reconstruct'), ('numpy', 'dtype'), ('pandas.core.internals.managers', 'BlockManager'), ('builtins', 'slice'), ('pandas.core.frame', 'DataFrame')}
old 40 523.0927274227142
total 1131460
drwxr-xr-x 2 runner runner       4096 Dec 28 19:37 .
drwx------ 9 runner runner       4096 Dec 28 19:28 ..
-rw-r--r-- 1 runner runner       1454 Dec 28 19:28 load.py
-rw-r--r-- 1 runner runner  115047454 Dec 28 19:37 old.pkl
-rw-r--r-- 1 runner runner 1005944655 Dec 28 19:31 raw.pkl
-rw-r--r-- 1 runner runner   37605026 Dec 28 19:32 tab.pkl
Mon Dec 28 19:37:02 UTC 2026
Shell cwd was reset to
```

**Agent**

Both caches are ready. Now I'll run the diagnostics as separate parallel scripts: decoders, period nesting, sine fits and the strain-note check.

**Agent calls Bash**

```bash
cd $TMPDIR/work
cat > base.py <<'E'
import sys,pickle,importlib.util,json,warnings,os
os.environ['OMP_NUM_THREADS']='1'
warnings.simplefilter('ignore')
import numpy as np,pandas as pd,scipy.stats as ss
from scipy.signal import detrend,find_peaks
from scipy.ndimage import gaussian_filter1d
R_=os.path.expanduser('~/work/encore-registry/encore-registry/entries/dunn-2025'); E_=os.environ['TMPDIR']+'/earlier'
def imp(n,p):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); sys.modules[n]=m; s.loader.exec_module(m); return m
dunn=old=imp('old',E_+'/dunn.py'); d=new=imp('newd',R_+'/dunn.py')
D=pickle.load(open('old.pkl','rb'))
def cell(path,tag):
    for i,c in enumerate(json.load(open(path))['cells']):
        if tag in c.get('metadata',{}).get('tags',[]) or tag==i: return ''.join(c['source'])
oldcell=lambda t:cell(E_+'/reproduce_dunn_2025.ipynb',t); newcell=lambda t:cell(R_+'/reproduce_dunn_2025.ipynb',t)
def raw(names=None):
    RAW=pickle.load(open('raw.pkl','rb')); return RAW
def fam(nm):
    nm = nm.strip().replace('?', '')
    return nm[:-1] if len(nm) > 3 and nm[-1] in 'LR' else nm
E
cat > notes.py <<'E'
from base import *
RAW=raw(); G=d.load_globals()
rows=[]
for n,o in sorted(RAW.items()):
    g=o['md']['gooey_args']; rows.append((n,old.strain_of(n),g.get('subject_strain'),str(g.get('experimental_notes'))[:90],len(o['stim_param_list'])))
x=pd.DataFrame(rows,columns=['rec','code','field','notes','stims'])
print(pd.crosstab(x.code,x.field.fillna('none')))
import re
x['named']=x.notes.str.findall(r'FC\s?-?\d{3}').map(lambda v:v[0] if v else None)
print(pd.crosstab(x.code,x.named.fillna('none')))
pd.set_option('display.width',220,'display.max_colwidth',100)
print(x[(x.named.notna()&(x.named!=x.code))|(x.field.notna()&(x.field!=x.code))].to_string())
E
cat > svm.py <<'E'
from base import *
from sklearn.svm import SVC,LinearSVC
from sklearn.model_selection import StratifiedKFold,cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from concurrent.futures import ProcessPoolExecutor
HS={'methods':{r:old.headswing_projection(D[r],'methods') for r in old.FC128_recs},'code':{r:old.headswing_projection(D[r],'code') for r in old.FC128_recs}}
CP={'a':{r:old.command_projection(D[r],'a') for r in old.FC128_recs}}
src=oldcell(69); src=src[:src.index('def bacc')]
exec(src)
def bacc(X,y,folds,iters,kind):
    m={'SVC':lambda:SVC(kernel='linear'),'LinearSVC':lambda:LinearSVC(dual=False,random_state=0),'SVCbal':lambda:SVC(kernel='linear',class_weight='balanced')}[kind]
    return round(np.mean([cross_val_score(make_pipeline(StandardScaler(),m()),X,y,cv=StratifiedKFold(folds,shuffle=True,random_state=s),scoring='balanced_accuracy').mean() for s in range(iters)]),3)
P0=PS[PS.k==0]
def one(a):
    n,kind,near,lab=a
    g=P0[P0.neuron==n]
    if lab=='turn': g=g[(g.lab=='halt')&g.turn.notna()]
    g=g.drop_duplicates(['rec','ndx']); y=(g[lab]==('halt' if lab=='lab' else 'D')).values.astype(int)
    folds=20 if min(y.sum(),(1-y).sum())>=20 else min(y.sum(),(1-y).sum())
    if folds<5: return n,kind,lab,None,len(y),int(y.sum())
    return n,kind,lab,bacc(g[['dff','der']].values,y,folds,10,kind),len(y),int(y.sum())
J=[(n,k,0,'lab') for n in ['OLQV','OLQR','RMEV','REMV','URX','AVA','proj(command)','proj(headswing)'] for k in ('SVC','LinearSVC','SVCbal')]+[(n,k,0,'turn') for n in ['proj(headswing)','SMDV','RMDV'] for k in ('SVC','LinearSVC','SVCbal')]
with ProcessPoolExecutor(2) as ex:
    for q in ex.map(one,J): print(*q,flush=True)
E
cat > nest.py <<'E'
from base import *
RAW=raw(); G=d.load_globals(); OSC=G['FC134_recs_osc_fit_20241103']; assert set(OSC)==set(old.FC134_recs_osc_fit_20241103)
R={n:d.Rec(n,RAW[n]) for n in OSC}
T={}
for n in OSC:
    r=R[n]; crop=(G['xstart_dict'].get(n),G['xend_dict'].get(n))
    y=d.fastsmooth(r.dff,round(r.fps,2)*5,2)
    h=old.headswing_projection(D[n],'methods')[0]
    T[n]=dict(cn=d.command_pca(y,r,crop)[0],hn=d.headswing_pca(y,r,'methods',crop)[0],hc=d.headswing_pca(y,r,'code',crop,scale_segments=True)[0],co=old.command_projection(D[n],'b')[0],hi=detrend(np.cumsum(h)),hd=h,fps=r.fps)
def run(c,h,scale):
    out=[];peaks=0
    for n in OSC:
        t=T[n]; k=3 if t['fps']<2 else 1; s=old.minmax if scale else (lambda x:x)
        f=lambda y,g:find_peaks(gaussian_filter1d(s(y),g/k),prominence=.05)[0][1:-1]
        pc,ph=f(t[c],20),f(t[h],8)
        for a,b in zip(pc[:-1],pc[1:]):
            z=np.r_[ph[ph<a][-1:],ph[(ph>a)&(ph<b)]]
            if len(z)>1: out.append((b-a,np.diff(z).mean())); peaks+=len(z)
    A=np.array(out); x=A[:,0]/A[:,1]; rng=np.random.default_rng(0)
    sh=np.concatenate([rng.permutation(A[:,0])/rng.permutation(A[:,1]) for _ in range(1000)])
    q=ss.ks_2samp(x,np.r_[x,sh]); print(f'command {c} headswing {h} minmax {scale}: n {len(x)} peaks {peaks} D {q.statistic:.3f} p {q.pvalue:.2g}',flush=True)
for c in ('cn','co'):
    for h in ('hn','hc','hi','hd'):
        for s in (0,1): run(c,h,s)
E
cat > sine.py <<'E'
from base import *
from concurrent.futures import ProcessPoolExecutor
RECS=old.FC134_recs_osc_fit_20241103
def job(a):
    r,sc=a; h=old.headswing_projection(D[r],'methods')[0]; rows=old.sine_trials(D[r],h,scale=sc)
    # uncentred variance explained, and line r2, on the projection of the REV window
    fps=round(D[r]['fps'],2); w=int(round(9*fps)); x=old.box(old.box(h,w),w)
    for q in rows:
        y=x[q['rev_on']:q['rev_off']]; t=(np.arange(len(y)))/D[r]['fps']; f=q['rev']; s=np.sin(f['w']*t+f['phi']); q['unc']=(y@s)**2/(s@s)/(y@y); q['mean_share']=len(y)*y.mean()**2/(y@y)
    return rows
if __name__=='__main__':
    J=[(r,sc) for sc in ('segment','recording') for r in RECS]
    with ProcessPoolExecutor(2) as ex: res=list(ex.map(job,J))
    S={}
    for (r,sc),x in zip(J,res): S.setdefault(sc,[]).extend(x)
    pickle.dump(S,open('sine_old.pkl','wb')); print(len(S['segment']))
    a=S['segment']; f=lambda k,m:(np.mean([m(x) for x in k]).round(3),len(k))
    cen=lambda x:x['rev']['ev'][0]>x['rev']['ev_lin'][0]; unc=lambda x:x['unc']>x['rev']['ev_lin'][0]
    fil=[x for x in a if x['rev']['ev'][0]>0 and x['rev']['ev'][0]>.18*x['rev']['ev_lin'][0] and 35<x['rev_dur']<93.3]
    filu=[x for x in a if x['unc']>.18*x['rev']['ev_lin'][0] and 35<x['rev_dur']<93.3]
    dur=[x for x in a if 35<x['rev_dur']<93.3]
    print('share sine>line: all centred',f(a,cen),'all uncentred',f(a,unc),'filtered centred',f(fil,cen),'filtered uncentred',f(filu,unc),'duration only centred',f(dur,cen))
    for lab,E in (('centred',lambda x:x['rev']['ev'][0]),('uncentred',lambda x:x['unc'])):
        for b in (0,1):
            k=[x for x in a if E(x)>.272 and E(x)>1.23*x['rev']['ev_lin'][0] and 14.54<x['rev_dur']<40 and x['fwd'] and (b or not(x['fwd']['at_bound'] or x['rev']['at_bound']))]
            q=ss.linregress([x['fwd']['w'] for x in k],[x['rev']['w'] for x in k]); print('freq',lab,'keep bounds' if b else 'drop bounds',len(k),round(q.rvalue,3),round(q.pvalue,4))
    for lab in ('fwd','rev'): print(lab,'at bound',np.mean([x[lab]['at_bound'] for x in a if x[lab]]).round(3))
E
P=../venv/bin/python; for s in notes svm nest sine; do (time timeout 900 $P $s.py) > $s.log 2>&1 & done; wait; tail -n +1 notes.log svm.log nest.log sine.log
```

```
==> notes.log <==
field  FC111  FC121  FC128  FC134
code                             
FC111     15      0      0      0
FC121      0     15      0      0
FC128      0      0     15      0
FC134      0      0      0     50
named  FC114  FC121  FC128  FC133  FC134  none
code                                          
FC111      0      2      0      0      0    13
FC121      3      7      0      0      0     5
FC128      0      0      2      0      0    13
FC134      0      0      0      2     48     0
                  rec   code  field                                       notes  stims  named
4   20221106-21-00-09  FC121  FC121  FC114 this ones actually prepped yesterday     20  FC114
5   20221106-21-23-19  FC121  FC121  FC114 this ones actually prepped yesterday     30  FC114
6   20221106-21-47-31  FC121  FC121  FC114 this ones actually prepped yesterday     24  FC114
22  20230506-15-01-45  FC111  FC111   FC121 no binning one stim during AVA high      0  FC121
23  20230506-15-33-51  FC111  FC111   FC121 no binning one stim during AVA high      0  FC121
67  20240724-14-26-00  FC134  FC134                                       FC133     14  FC133
[... 82 more lines not kept]
```

**Agent**

The earlier decoder and sine-fit numbers replicate exactly (OLQV 0.500, AVA 0.500, share 0.419, r -0.050). A second round of swaps will isolate which choice moves each outcome.

**Agent calls Bash**

```bash
cd $TMPDIR/work
cat > svm2.py <<'E'
from base import *
exec(open('svm.py').read().split("P0=PS[PS.k==0]")[0].replace('from base import *',''))
from concurrent.futures import ProcessPoolExecutor
RAW=raw(); G=d.load_globals(); R={n:d.Rec(n,RAW[n]) for n in G['FC128_recs']}; del RAW
PR={}
for n,r in R.items():
    crop=(G['xstart_dict'].get(n),G['xend_dict'].get(n)); x,y=r.smooth_derivs(5,2),d.fastsmooth(r.dff,round(r.fps,2)*5,2)
    PR[n]={'command':(d.command_pca(y,r,crop)[0],d.command_pca(x,r,crop)[0]),'hs dff':(d.headswing_pca(y,r,'methods',crop)[0],d.headswing_pca(x,r,'methods',crop)[0])}
    h=HS['methods'][n][0]; PR[n]['hs summed (earlier)']=(np.cumsum(h),h); PR[n]['hs dff + earlier deriv']=(PR[n]['hs dff'][0],h)
Q=pd.DataFrame([t for n in R for t in d.rev_trials(R[n],G)]); Q=Q[Q.target.isin(['nrV','nrD'])&Q.label.notna()]
print('new trials',len(Q),Q.label.value_counts().to_dict())
o={(a,b):l for a,b,l in PS.drop_duplicates(['rec','ndx'])[['rec','ndx','lab']].itertuples(index=False)}; w={(a,b):l for a,b,l in Q[['rec','stim','label']].itertuples(index=False)}
print('labels differ',{k:(o.get(k),w.get(k)) for k in set(o)|set(w) if o.get(k)!=w.get(k)})
def feat(c,side,what):
    X=[];y=[];used=[]
    for q in Q.itertuples():
        r=R[q.rec]; f=q.on-1
        if what=='turn' and (q.label!='halt' or not isinstance(q.manual_turn,str)): continue
        if c in PR[q.rec]: v=[a[f] for a in PR[q.rec][c]]
        else:
            ids=[(i,m) for i,m in enumerate(r.ids) if m and fam(m)==c]
            if not ids: continue
            if side=='near': i=r.index(c); 
            else: i=ids[0][0]
            if i is None: continue
            used.append(r.ids[i]); v=[r.dff[f,i],r.derivs[f,i]]
        X.append(v); y.append(int(q.label=='halt') if what=='lab' else int(q.manual_turn=='D'))
    return np.array(X),np.array(y),pd.Series(used).value_counts().to_dict() if used else ''
def one(a):
    c,side,kind,what=a; X,y,u=feat(c,side,what); return c,side,kind,what,bacc(X,y,min(20,np.bincount(y).min()),10,kind),len(y),int(y.sum()),u
J=[(c,s,k,'lab') for c in ('OLQV','RMEV','URX','AVA') for s in ('first','near') for k in ('SVC','LinearSVC')]+[('command','-',k,'lab') for k in ('SVC','LinearSVC')]+[(c,'-',k,'turn') for c in ('hs dff','hs summed (earlier)','hs dff + earlier deriv') for k in ('SVC','LinearSVC')]
with ProcessPoolExecutor(1) as ex:
    for q in ex.map(one,J): print(*q,flush=True)
for n in R: print(n,R[n].side,[(m,i) for i,m in enumerate(R[n].ids) if m and fam(m) in('OLQV',)],[(m,i) for i,m in enumerate(R[n].ids) if m and 'OLQ' in m and fam(m)!='OLQV'])
E
cat > nest2.py <<'E'
from base import *
exec(open('nest.py').read().split('def run(')[0].replace('from base import *',''))
def run(c,h,scale,nan):
    out=[];peaks=0
    for n in OSC:
        t=T[n]; k=3 if t['fps']<2 else 1; s=old.minmax if scale else (lambda x:x)
        f=lambda y,g:find_peaks(gaussian_filter1d(s(y),g/k),prominence=.05)[0][1:-1]
        pc,ph=f(t[c],20),f(t[h],8)
        for a,b in zip(pc[:-1],pc[1:]):
            z=np.r_[ph[ph<a][-1:],ph[(ph>a)&(ph<b)]]
            if len(z)>(0 if nan else 1): out.append((b-a,np.diff(z).mean() if len(z)>1 else np.nan)); peaks+=len(z)
    A=np.array(out); x=A[:,0]/A[:,1]; x=x[np.isfinite(x)]; DD=[]
    for k in range(3):
        rng=np.random.default_rng(k); sh=np.concatenate([rng.permutation(A[:,0])/rng.permutation(A[:,1]) for _ in range(1000)]); sh=sh[np.isfinite(sh)]
        DD.append(round(ss.ks_2samp(x,np.r_[x,sh]).statistic,4))
    print(f'command {c} headswing {h} minmax {scale} single-peak intervals in shuffle {nan}: intervals {len(A)} ratios {len(x)} peaks {peaks} D {DD}',flush=True)
for a in [('cn','hn',0,1),('cn','hc',0,1),('co','hi',1,0),('co','hi',1,1),('co','hn',1,0),('co','hn',1,1),('co','hc',1,1),('cn','hi',0,1),('cn','hi',1,1),('cn','hn',1,1),('cn','hc',1,1)]: run(*a)
E
cat > sine2.py <<'E'
from base import *
from concurrent.futures import ProcessPoolExecutor
RAW=raw(); G=d.load_globals(); OSC=G['FC134_recs_osc_fit_20241103']; R={n:d.Rec(n,RAW[n]) for n in OSC}; del RAW
C=d.FITS['criterion']
V={'criterion':(C,False),'criterion, best start':(C,True),'free amplitudes (sign and size)':(dict(C,amp=None),False),'free amplitudes, best start':(dict(C,amp=None),True)}
def job(a):
    n,h,v=a; c,s=V[v]; return d.fit_recording(R[n],h,dict(c,halves=False),s)
def oldjob(n):
    h=old.headswing_projection(D[n],'code')[0]; return old.sine_trials(D[n],h,scale='recording')
def keep(f,floor,ratio,lo,hi):
    e,l=f.ev_pcdv_rev,f.lin_pcdv_rev; return f[(e>floor)&(e>l*ratio)&(f.dur>lo)&(f.dur<hi)]
if __name__=='__main__':
    J=[(n,h,v) for v in V for h in ('methods','code') for n in OSC]
    with ProcessPoolExecutor(2) as ex: res=list(ex.map(job,J)); O=sum(ex.map(oldjob,OSC),[])
    F={}
    for (n,h,v),x in zip(J,res): F.setdefault((v,h),[]).extend(x)
    for k,x in F.items():
        f=pd.DataFrame(x); a=keep(f,0,.18,35,93.3); a=a[a.amp_fwd<200]; c=keep(f,.272,1.23,14.54,40); w=(.5,2.5); c=c[~d.at_bound(c.w_fwd,w)&~d.at_bound(c.w_rev,w)]
        q1,q2=d.regress(a.amp_fwd,a.amp_rev),d.regress(c.w_fwd,c.w_rev); print(k,'amp n',q1['n'],'r %.3f p %.2g'%(q1['r'],q1['p']),'| freq n',q2['n'],'r %.3f p %.2g'%(q2['r'],q2['p']),flush=True)
    m=lambda q:np.mean(np.abs(q['A'])); k=[x for x in O if x['fwd'] and x['rev']['ev'][0]>0 and x['rev']['ev'][0]>.18*x['rev']['ev_lin'][0] and 35<x['rev_dur']<93.3]
    q=ss.linregress([m(x['fwd']) for x in k],[m(x['rev']) for x in k]); print('earlier fits, code projection, amplitude n',len(k),'r %.3f p %.2g'%(q.rvalue,q.pvalue))
E
P=../venv/bin/python; for s in svm2 nest2 sine2; do (time timeout 900 $P $s.py) > $s.log 2>&1 & done; wait; tail -n +1 svm2.log nest2.log sine2.log
cd ~/work/encore-registry/encore-registry; grep -n "uncentred\|uncentered\|explained_variance" transcripts/dunn-2025/author.md | cut -c1-260 | head -12
```

```
==> svm2.log <==
RIA trials: 191 {'continue': 132, 'halt': 59} | recordings 15
Traceback (most recent call last):
  File "/tmp/claude-1001/work/svm2.py", line 4, in <module>
    RAW=raw(); G=d.load_globals(); R={n:d.Rec(n,RAW[n]) for n in G['FC128_recs']}; del RAW
                 ^^^^^^^^^^^^^^
AttributeError: 'dict' object has no attribute 'load_globals'

real	0m3.193s
user	0m2.277s
sys	0m0.910s

==> nest2.log <==
command cn headswing hn minmax 0 single-peak intervals in shuffle 1: intervals 343 ratios 302 peaks 982 D [np.float64(0.1424), np.float64(0.1408), np.float64(0.1405)]
command cn headswing hc minmax 0 single-peak intervals in shuffle 1: intervals 343 ratios 309 peaks 1001 D [np.float64(0.1584), np.float64(0.1583), np.float64(0.1574)]
command co headswing hi minmax 1 single-peak intervals in shuffle 0: intervals 272 ratios 272 peaks 848 D [np.float64(0.1233), np.float64(0.124), np.float64(0.1236)]
command co headswing hi minmax 1 single-peak intervals in shuffle 1: intervals 306 ratios 272 peaks 882 D [np.float64(0.1145), np.float64(0.1149), np.float64(0.1151)]
command co headswing hn minmax 1 single-peak intervals in shuffle 0: intervals 275 ratios 275 peaks 865 D [np.float64(0.142), np.float64(0.1431), np.float64(0.1425)]
command co headswing hn minmax 1 single-peak intervals in shuffle 1: intervals 305 ratios 275 peaks 895 D [np.float64(0.137), np.float64(0.138), np.float64(0.1372)]
command co headswing hc minmax 1 single-peak intervals in shuffle 1: intervals 306 ratios 289 peaks 932 D [np.float64(0.1408), np.float64(0.1414), np.float64(0.1414)]
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/work; sed -i 's/^RAW=raw(); G=/d=new; RAW=raw(); G=/' svm2.py; time timeout 900 ../venv/bin/python svm2.py; cd ~/work/encore-registry/encore-registry; sed -n 2700,2745p transcripts/dunn-2025/author.md | cut -c1-420
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; cat entries/dunn-2025/dandi_link.py | head -40; python - <<'E'
import json
nb=json.load(open('entries/dunn-2025/reproduce_dunn_2025.ipynb')); print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
E
python $TMPDIR/nb.py entries/choi-2025/earlier_findings.ipynb | head; sed -n '/^notebooks/,/^related/p' entries/choi-2025/entry.yaml; sed -n 555,600p docs/protocol.md; tail -c 700 entries/dunn-2025/README.md; grep -n "found: on_prompt" -B12 attempts/choi-2025-02.yaml | head -30
```

```
RIA trials: 191 {'continue': 132, 'halt': 59} | recordings 15
new trials 191 {'continue': 132, 'halt': 59}
labels differ {}
OLQV first SVC lab 0.5 74 27 {'OLQVR': 45, 'OLQVL': 29}
OLQV first LinearSVC lab 0.524 74 27 {'OLQVR': 45, 'OLQVL': 29}
OLQV near SVC lab 0.823 74 27 {'OLQVL': 53, 'OLQVR': 21}
OLQV near LinearSVC lab 0.808 74 27 {'OLQVL': 53, 'OLQVR': 21}
RMEV first SVC lab 0.786 102 41 {'RMEV': 102}
RMEV first LinearSVC lab 0.772 102 41 {'RMEV': 102}
RMEV near SVC lab 0.786 102 41 {'RMEV': 102}
RMEV near LinearSVC lab 0.772 102 41 {'RMEV': 102}
URX first SVC lab 0.487 63 25 {'URXL': 40, 'URXR': 23}
URX first LinearSVC lab 0.47 63 25 {'URXL': 40, 'URXR': 23}
URX near SVC lab 0.487 63 25 {'URXL': 40, 'URXR': 23}
URX near LinearSVC lab 0.47 63 25 {'URXL': 40, 'URXR': 23}
AVA first SVC lab 0.5 191 59 {'AVAL': 101, 'AVAR': 90}
AVA first LinearSVC lab 0.574 191 59 {'AVAL': 101, 'AVAR': 90}
AVA near SVC lab 0.526 191 59 {'AVAL': 125, 'AVAR': 66}
AVA near LinearSVC lab 0.61 191 59 {'AVAL': 125, 'AVAR': 66}
command - SVC lab 0.875 191 59 
[... 71 more lines not kept]
```

```
Mon Dec 28 19:40:16 UTC 2026
"""Pixels of DANDI:001623 at the neuron positions stored with the Zenodo recordings of Dunn et al. (2025).

Each DANDI file holds a CalciumImageSeries (time, x, y, z) and no traces. `pixel_check` streams the
images around a neuron at a few time points and correlates their brightness with the dF/F the
authors deposited for that neuron, reading the z axis as labelled (planes) and as time.
"""
import time

import h5py
import numpy as np
import remfile
import requests

import zenodo_recs

DANDISET, VERSION = "001623", "0.251015.0312"
API = "https://api.dandiarchive.org/api"


[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed "s/^def one(a):.*/def one5(a):\n    c,kind,f=a; X,y,u=feat(c,'-','turn'); return c,kind,f,bacc(X,y,f,30,kind)/; /^J=\[/,\$d" $TMPDIR/work/svm2.py > $TMPDIR/work/svm3.py
cat >> $TMPDIR/work/svm3.py <<'E'
for c in ('hs dff','hs summed (earlier)'):
    for k in ('SVC','LinearSVC'):
        for f in (5,19): print(*one5((c,k,f)),flush=True)
E
cat > $TMPDIR/mk.py <<'E'
import nbformat as nbf
v=nbf.v4; C=[]
def md(s): C.append(v.new_markdown_cell(s))
def code(s,*t): C.append(v.new_code_cell(s,metadata={'tags':list(t)} if t else {}))
md("""# Dunn et al. (2025): the earlier attempt's findings, checked on dandiset 001623

The attempt in `reproduce_dunn_2025.ipynb` was made without sight of the attempt before it. The earlier attempt reported eight findings. Seven are covered by findings of this attempt. The one that is not is checked here, on dandiset 001623 version 0.251015.0312 and the authors' processed recordings of the same sessions, Zenodo record 17353307.""")
code("""import re
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import pandas as pd

import dandi_link
import dunn as d
import zenodo_recs

pd.set_option("display.width", 200, "display.max_colwidth", 80)


def acquisition(name, size):
    \"\"\"Strain field, free-text notes and number of stimulations in a recording's acquisition metadata.\"\"\"
    a = zenodo_recs.read_attributes(name + ".pkl", size)
    g = a["md"]["gooey_args"]
    return dict(strain_field=g.get("subject_strain"), notes=str(g.get("experimental_notes") or ""), stimulations=len(a["stim_param_list"]))


G = d.load_globals()
FILES = zenodo_recs.files()
ASSETS = dandi_link.assets()
with ProcessPoolExecutor(8) as pool:
    jobs = {n: pool.submit(acquisition, n, FILES[n + ".pkl"][0]) for n in sorted(ASSETS)}
    A = pd.DataFrame({n: j.result() for n, j in jobs.items()}).T
LISTS = {"FC111": G["FC111_recs"] + G["FC111_20240628"], "FC121": G["FC121_recs"], "FC128": G["FC128_recs"], "FC134": G["FC134_recs_all"]}
A["code_list"] = [next((k for k, v in LISTS.items() if n in v), None) for n in A.index]""")
md("## Data check")
code("""print("DANDI", dandi_link.DANDISET, dandi_link.VERSION, "| Zenodo record", zenodo_recs.RECORD, "| code commit", d.COMMIT)
print(len(A), "recordings, one per DANDI file; in no strain list of the paper's code:", int(A.code_list.isna().sum()))
print("recordings by the code's list:", A.code_list.value_counts().to_dict(), "| with acquisition notes:", int((A.notes.str.strip() != "").sum()))""","sanity")
md("""## Earlier finding 5: strain named in the acquisition notes

> The acquisition notes in seven processed recordings name another strain than the code's lists: three FC121 recordings say FC114, two FC111 recordings say FC121 (copied notes, no stimulations), and two FC134 recordings say FC133.""")
code("""A["notes_strain"] = [(re.findall(r"FC\\s?-?\\d{3}", s) or [None])[0] for s in A.notes]
print("the code's list (rows) against the strain field of the same metadata:")
print(pd.crosstab(A.code_list, A.strain_field.fillna("none")))
print("\\nthe code's list (rows) against the strain named in the notes:")
print(pd.crosstab(A.code_list, A.notes_strain.fillna("none")))
bad = A[A.notes_strain.notna() & (A.notes_strain != A.code_list)]
print(f"\\n{len(bad)} recordings whose notes name another strain than the code's list:")
print(bad[["code_list", "strain_field", "notes_strain", "stimulations", "notes"]].to_string())""","finding-notes-strain")
code("""def nwb_text(n):
    \"\"\"The subject strain and any free-text notes of one NWB file.\"\"\"
    f, _ = dandi_link.open_file(ASSETS[n][1])
    text = lambda k: f[k][()].decode() if k in f else None
    return dict(strain=text("general/subject/strain"), notes=text("general/notes"), experiment=text("general/experiment_description"))


with ThreadPoolExecutor(4) as pool:
    print("the same seven sessions in the dandiset:")
    print(pd.DataFrame(dict(zip(bad.index, pool.map(nwb_text, bad.index)))).T.to_string())""")
md("RESULT")
nb=v.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'ef-{i}'
nbf.write(nb,'entries/dunn-2025/earlier_findings.ipynb')
E
python $TMPDIR/mk.py
(cd $TMPDIR/work && timeout 600 ../venv/bin/python svm3.py > svm3.log 2>&1) &
(cd entries/dunn-2025 && time timeout 600 $TMPDIR/venv/bin/python -c "
import json
g={'__name__':'__main__'}
for c in json.load(open('earlier_findings.ipynb'))['cells']:
    if c['cell_type']=='code': exec(''.join(c['source']),g)
") ; wait; cat $TMPDIR/work/svm3.log; date -u; ls entries/dunn-2025
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/queues.py", line 262, in _feed
    obj = _ForkingPickler.dumps(obj)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/reduction.py", line 51, in dumps
    cls(buf, protocol).dump(obj)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^
_pickle.PicklingError: Can't pickle <function acquisition at 0x7fc64bd52020>: attribute lookup acquisition on __main__ failed
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<string>", line 5, in <module>
    if c['cell_type']=='code': exec(''.join(c['source']),g)
                               ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 25, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
[... 35 more lines not kept]
```

**Agent**

The pickling error comes from my `exec` harness, not the notebook. I'll run it as a script instead.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import json,os
s='\n'.join(''.join(c['source']) for c in json.load(open('entries/dunn-2025/earlier_findings.ipynb'))['cells'] if c['cell_type']=='code')
open(os.environ['TMPDIR']+'/ef.py','w').write(s)
E
(time PYTHONPATH=entries/dunn-2025 PYTHONDONTWRITEBYTECODE=1 timeout 600 $TMPDIR/venv/bin/python $TMPDIR/ef.py) 2>&1; rm -r entries/dunn-2025/__pycache__; python tools/entry.py run --help | tail -25; git status --short | grep dunn
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/tmp/claude-1001/ef.py", line 15, in acquisition
    a = zenodo_recs.read_attributes(name + ".pkl", size)
  File "entries/dunn-2025/zenodo_recs.py", line 179, in read_attributes
    o = u.load()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pickle.py", line 1246, in load
    key = read(1)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pickle.py", line 292, in read
    return self.file_read(n)
           ~~~~~~~~~~~~~~^^^
  File "entries/dunn-2025/zenodo_recs.py", line 77, in read
    out.append(self._get(i)[a:a + k])
               ~~~~~~~~~^^^
  File "entries/dunn-2025/zenodo_recs.py", line 67, in _get
    self.cache[i] = fetch_range(self.name_, i * self.block, min(self.size, (i + 1) * self.block))
                    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 47 more lines not kept]
```

**Agent**

Zenodo dropped that request under rate limiting. I'll check how little of each file the notes actually need, so the notebook makes fewer requests.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/pos.py <<'E'
import sys,time; sys.path.insert(0,'entries/dunn-2025'); sys.dont_write_bytecode=True
import zenodo_recs as z
F=z.files()
for n in ('20240526-19-18-14','20221106-21-00-09','20240724-15-07-00'):
    t=time.time(); f=z.RangeFile(n+'.pkl',F[n+'.pkl'][0]); u=z._Lazy(f,'wbstruct',50000)
    try: u.load()
    except z._Stop: pass
    print(n,'size MB',f.size/1e6,'blocks',sorted(f.cache),'pos',f.pos/1e6,'keys',[k for k in u.stack[0::2] if isinstance(k,str)][:20],round(time.time()-t,1))
    for i,b in sorted(f.cache.items()):
        for w in (b'gooey_args',b'experimental_notes',b'subject_strain',b'stim_param_list'):
            j=b.find(w)
            if j>=0: print('  ',w,i*f.block+j)
E
timeout 300 $TMPDIR/venv/bin/python $TMPDIR/pos.py
```

```
20240526-19-18-14 size MB 43.403031 blocks [0, 1, 2, 3] pos 13.449064 keys ['fname_root', 'datadir', 'metadatadir', 'tracestatedir', 'pre_post_frames', 'baseline_window', 'raw_datadir', 'tracestate_colors', 'tracestate_names', 'metadata_fname', 'md', 'stim_param_list', 'stim_on_list', 'stim_off_list', 'stim_intensity_list', 'quant_method', 'timeseries_fname', 'x', 'y', 'z'] 9.8
   b'gooey_args' 164442
   b'experimental_notes' 164524
   b'subject_strain' 165201
   b'stim_param_list' 649
20221106-21-00-09 size MB 42.905729 blocks [0, 1, 2, 3, 4, 5, 6, 7] pos 31.054385 keys ['fname_root', 'datadir', 'metadatadir', 'tracestatedir', 'pre_post_frames', 'baseline_window', 'raw_datadir', 'tracestate_colors', 'tracestate_names', 'metadata_fname', 'md', 'stim_param_list', 'stim_on_list', 'stim_off_list', 'stim_intensity_list', 'quant_method', 'timeseries_fname', 'x', 'y', 'z'] 19.4
   b'gooey_args' 227501
   b'experimental_notes' 227624
   b'subject_strain' 228508
   b'stim_param_list' 117727
   b'stim_param_list' 28354941
20240724-15-07-00 size MB 38.512792 blocks [0, 1, 2] pos 11.047393 keys ['fname_root', 'datadir', 'metadatadir', 'tracestatedir', 'pre_post_frames', 'baseline_window', 'raw_datadir', 'tracestate_colors', 'tracestate_names', 'metadata_fname', 'md', 'stim_param_list', 'stim_on_list', 'stim_off_list', 'stim_intensity_list', 'quant_method', 'timeseries_fname', 'x', 'y', 'z'] 7.9
   b'gooey_args' 163599
   b'experimental_notes' 163681
   b'subject_strain' 164355
   b'stim_param_list' 649
```

**Agent**

The notes sit in the first ~250 KB of each file, so one small request per recording is enough.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import os
p=os.environ['TMPDIR']+'/mk.py'; s=open(p).read()
a=s.index('def acquisition'); b=s.index('G = d.load_globals()')
s=s[:a]+'''def acquisition(name, size):
    \\"\\"\\"Strain field, free-text notes and number of stimulations in a recording's acquisition metadata, from
    the first MB of the file: the restricted unpickler is stopped by the end of the bytes, and the
    metadata dictionaries it had filled by then are taken from its memo.\\"\\"\\"
    u = zenodo_recs._Lazy(io.BytesIO(zenodo_recs.fetch_range(name + ".pkl", 0, min(size, 2**20))), None, 50_000)
    try:
        u.load()
    except (EOFError, pickle.UnpicklingError):
        pass
    found = [v for v in u.memo.values() if isinstance(v, dict)]
    g = next(v for v in found if "experimental_notes" in v and "subject_strain" in v)
    s = next((v["stim_on_list"] for v in found if "stim_on_list" in v), None)
    return dict(strain_field=g["subject_strain"], notes=str(g["experimental_notes"] or ""), stimulations=None if s is None else len(s))


'''+s[b:]
s=s.replace('code("""import re\nfrom concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor','code("""import io\nimport pickle\nimport re\nfrom concurrent.futures import ThreadPoolExecutor')
s=s.replace('with ProcessPoolExecutor(8) as pool','with ThreadPoolExecutor(4) as pool')
open(p,'w').write(s)
E
python $TMPDIR/mk.py && python - <<'E'
import json,os
s='\n'.join(''.join(c['source']) for c in json.load(open('entries/dunn-2025/earlier_findings.ipynb'))['cells'] if c['cell_type']=='code')
s+='''
RAW=pickle.load(open('%s/work/raw.pkl','rb'))
print('CHECK notes, field, stims agree with full read:',all(RAW[n]['md']['gooey_args'].get('subject_strain')==A.strain_field[n] and str(RAW[n]['md']['gooey_args'].get('experimental_notes') or '')==A.notes[n] for n in A.index),{n:(len(RAW[n]['stim_param_list']),A.stimulations[n]) for n in A.index if len(RAW[n]['stim_param_list'])!=A.stimulations[n]})
'''%os.environ['TMPDIR']
open(os.environ['TMPDIR']+'/ef.py','w').write(s)
E
(time PYTHONPATH=entries/dunn-2025 PYTHONDONTWRITEBYTECODE=1 timeout 300 $TMPDIR/venv/bin/python $TMPDIR/ef.py) 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ef.py", line 35, in <module>
    A = pd.DataFrame({n: j.result() for n, j in jobs.items()}).T
                         ~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/ef.py", line 25, in acquisition
    g = next(v for v in found if "experimental_notes" in v and "subject_strain" in v)
StopIteration

real	0m19.962s
user	0m4.209s
sys	0m0.417s
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import os
p=os.environ['TMPDIR']+'/mk.py'; s=open(p).read()
a=s.index('def acquisition'); b=s.index('G = d.load_globals()')
s=s[:a]+'''def acquisition(name, size):
    \\"\\"\\"Strain field, free-text notes and number of stimulations in a recording's acquisition metadata, from
    the first MB of the file, or more where they lie further on: the restricted unpickler is stopped by
    the end of the bytes, and the dictionaries it had filled by then are taken from its memo.\\"\\"\\"
    for mb in (1, 4, 16, 64):
        u = zenodo_recs._Lazy(io.BytesIO(zenodo_recs.fetch_range(name + ".pkl", 0, min(size, mb * 2**20))), None, 50_000)
        try:
            u.load()
        except (EOFError, pickle.UnpicklingError):
            pass
        found = [v for v in u.memo.values() if isinstance(v, dict)]
        g = next((v for v in found if "experimental_notes" in v and "subject_strain" in v), None)
        s = next((v["stim_on_list"] for v in found if "stim_on_list" in v), None)
        if g is not None:
            return dict(strain_field=g["subject_strain"], notes=str(g["experimental_notes"] or ""), stimulations=None if s is None else len(s), mb=mb)
    raise ValueError(f"no acquisition metadata in the first 64 MB of {name}")


'''+s[b:]
open(p,'w').write(s)
E
python $TMPDIR/mk.py && python - <<'E'
import json,os
s='\n'.join(''.join(c['source']) for c in json.load(open('entries/dunn-2025/earlier_findings.ipynb'))['cells'] if c['cell_type']=='code')
s+='''
print(A.mb.value_counts().to_dict())
RAW=pickle.load(open('%s/work/raw.pkl','rb'))
print('CHECK notes, field agree with full read:',all(RAW[n]['md']['gooey_args'].get('subject_strain')==A.strain_field[n] and str(RAW[n]['md']['gooey_args'].get('experimental_notes') or '')==A.notes[n] for n in A.index),'stim mismatch',{n:(len(RAW[n]['stim_param_list']),A.stimulations[n]) for n in A.index if len(RAW[n]['stim_param_list'])!=A.stimulations[n]})
'''%os.environ['TMPDIR']
open(os.environ['TMPDIR']+'/ef.py','w').write(s)
E
(time PYTHONPATH=entries/dunn-2025 PYTHONDONTWRITEBYTECODE=1 timeout 400 $TMPDIR/venv/bin/python $TMPDIR/ef.py) 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/ef.py", line 38, in <module>
    A = pd.DataFrame({n: j.result() for n, j in jobs.items()}).T
                         ~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/ef.py", line 30, in acquisition
    raise ValueError(f"no acquisition metadata in the first 64 MB of {name}")
ValueError: no acquisition metadata in the first 64 MB of 20220302-11-45-51

real	0m56.929s
user	0m5.060s
sys	0m1.156s
```

**Agent**

That 2022 recording has no notes key at all, since my full read had returned `None` for it. The metadata lookup should key on the strain field instead.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/if "experimental_notes" in v and "subject_strain" in v)/if "subject_strain" in v)/; s/str(g\["experimental_notes"\] or "")/str(g.get("experimental_notes") or "")/' $TMPDIR/mk.py; sed -i 's/if "experimental_notes" in v and "subject_strain" in v)/if "subject_strain" in v)/; s/str(g\["experimental_notes"\] or "")/str(g.get("experimental_notes") or "")/' $TMPDIR/ef.py; python $TMPDIR/mk.py; (time PYTHONPATH=entries/dunn-2025 PYTHONDONTWRITEBYTECODE=1 timeout 400 $TMPDIR/venv/bin/python $TMPDIR/ef.py) 2>&1; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ef.py", line 38, in <module>
    A = pd.DataFrame({n: j.result() for n, j in jobs.items()}).T
                         ~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "/tmp/claude-1001/ef.py", line 22, in acquisition
    u.load()
    ~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pickle.py", line 1250, in load
    dispatch[key[0]](self)
    ~~~~~~~~~~~~~~~~^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pickle.py", line 1356, in load_binfloat
    self.append(unpack('>d', self.read(8))[0])
                ~~~~~~^^^^^^^^^^^^^^^^^^^^
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; for f in mk ef; do sed -i 's/except (EOFError, pickle.UnpicklingError):/except (EOFError, IndexError, ValueError, struct.error, pickle.UnpicklingError):  # the bytes end inside an item/; s/^import re$/import re\nimport struct/' $TMPDIR/$f.py; done; grep -c "import struct" $TMPDIR/mk.py; python $TMPDIR/mk.py; (time PYTHONPATH=entries/dunn-2025 PYTHONDONTWRITEBYTECODE=1 timeout 400 $TMPDIR/venv/bin/python $TMPDIR/ef.py) 2>&1; date -u
```

```
1
DANDI 001623 0.251015.0312 | Zenodo record 17353307 | code commit 98016334b89ef087bdf39de938dad52a2cc8a47a
95 recordings, one per DANDI file; in no strain list of the paper's code: 0
recordings by the code's list: {'FC134': 50, 'FC111': 15, 'FC121': 15, 'FC128': 15} | with acquisition notes: 91
the code's list (rows) against the strain field of the same metadata:
strain_field  FC111  FC121  FC128  FC134
code_list                               
FC111            15      0      0      0
FC121             0     15      0      0
FC128             0      0     15      0
FC134             0      0      0     50

the code's list (rows) against the strain named in the notes:
notes_strain  FC114  FC121  FC128  FC133  FC134  none
code_list                                            
FC111             0      2      0      0      0    13
FC121             3      7      0      0      0     5
FC128             0      0      2      0      0    13
FC134             0      0      0      2     48     0

[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import os
p=os.environ['TMPDIR']+'/mk.py'; s=open(p).read()
a=s.index('def acquisition'); b=s.index('G = d.load_globals()')
s=s[:a]+'''def acquisition(name, size):
    \\"\\"\\"Strain field and free-text notes in a recording's acquisition metadata. They lie in the first MB of
    each file: the restricted unpickler is stopped by the end of those bytes, and the metadata dictionary
    it had filled by then is taken from its memo.\\"\\"\\"
    u = zenodo_recs._Lazy(io.BytesIO(zenodo_recs.fetch_range(name + ".pkl", 0, min(size, 2**20))), None, 50_000)
    try:
        u.load()
    except (EOFError, IndexError, ValueError, struct.error, pickle.UnpicklingError):  # the bytes end inside an item
        pass
    g = next(v for v in u.memo.values() if isinstance(v, dict) and "subject_strain" in v)
    return dict(strain_field=g["subject_strain"], notes=str(g.get("experimental_notes") or ""))


'''+s[b:]
s=s.replace('"notes_strain", "stimulations", "notes"','"notes_strain", "notes"')
s=s.replace('''.to_string())""","finding-notes-strain")''','''.to_string())
for n in bad.index[bad.code_list == "FC111"]:  # the notes speak of a stimulation
    print(n, "stimulations stored:", len(zenodo_recs.read_attributes(n + ".pkl", FILES[n + ".pkl"][0])["stim_param_list"]))""","finding-notes-strain")''')
s=s.replace('md("RESULT")','''md("""Still present, in the same seven recordings of Zenodo 17353307: the notes of three FC121 recordings begin with FC114, those of two FC111 recordings with FC121 and speak of one stimulation where none is stored, and those of two FC134 recordings say FC133. The strain field of the same metadata agrees with the code's lists in all 95 recordings, so the notes are the odd ones out and the strain can be read from that field. The NWB files of the dandiset carry no notes, and their strain is Unknown (finding 3 of this attempt).""")''')
open(p,'w').write(s)
p='entries/dunn-2025/entry.yaml'; s=open(p).read()
s=s.replace("  runtime_minutes: 26\n","  runtime_minutes: 26\n- path: earlier_findings.ipynb\n  title: The earlier attempt's findings, checked on version 0.251015.0312\n  runtime_minutes: 1\n"); open(p,'w').write(s)
p='entries/dunn-2025/README.md'; s=open(p).read()
k="a good part of it streaming the Zenodo files.\n"; assert k in s
s=s.replace(k,k+"- `earlier_findings.ipynb`: the one finding of the earlier attempt that this one did not report, checked. About 1 minute.\n"); open(p,'w').write(s)
E
python $TMPDIR/mk.py; cp entries/dunn-2025/requirements.lock.txt $TMPDIR/lock.bak
python - <<'E'
import json,os
open(os.environ['TMPDIR']+'/ef.py','w').write('\n'.join(''.join(c['source']) for c in json.load(open('entries/dunn-2025/earlier_findings.ipynb'))['cells'] if c['cell_type']=='code'))
E
(PYTHONPATH=entries/dunn-2025 PYTHONDONTWRITEBYTECODE=1 timeout 300 $TMPDIR/venv/bin/python $TMPDIR/ef.py 2>&1 | tail -22) & 
python tools/entry.py lock entries/dunn-2025 2>&1 | tail -3; diff $TMPDIR/lock.bak entries/dunn-2025/requirements.lock.txt | head; wait; git diff --stat -- entries/dunn-2025; python tools/entry.py check entries/dunn-2025 | tail; date -u
```

```
wrote dunn-2025/requirements.lock.txt (Python 3.13, with hashes)
FC134             0      0      0      2     48     0

7 recordings whose notes name another strain than the code's list:
                  code_list strain_field notes_strain                                       notes
20221106-21-00-09     FC121        FC121        FC114  FC114 this ones actually prepped yesterday
20221106-21-23-19     FC121        FC121        FC114  FC114 this ones actually prepped yesterday
20221106-21-47-31     FC121        FC121        FC114  FC114 this ones actually prepped yesterday
20230506-15-01-45     FC111        FC111        FC121   FC121 no binning one stim during AVA high
20230506-15-33-51     FC111        FC111        FC121   FC121 no binning one stim during AVA high
20240724-14-26-00     FC134        FC134        FC133                                       FC133
20240724-15-07-00     FC134        FC134        FC133                                       FC133
20230506-15-01-45 stimulations stored: 0
20230506-15-33-51 stimulations stored: 0
the same seven sessions in the dandiset:
                    strain notes experiment
20221106-21-00-09  Unknown   NaN        NaN
20221106-21-23-19  Unknown   NaN        NaN
20221106-21-47-31  Unknown   NaN        NaN
20230506-15-01-45  Unknown   NaN        NaN
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "has no outcome" -B28 tools/entry.py | head -70; git log --format='%h %ad %s' --date=iso -- claims/dunn-2025.yaml; git diff --stat dcc341acc HEAD -- claims/dunn-2025.yaml docs/protocol.md; git diff dcc341acc HEAD -- claims/dunn-2025.yaml | head -80; git stash list | head -2; grep -rn "claims_changed\|added after\|no outcome" docs/protocol.md docs/replicates.md | head
```

```
297-                    now = f.get("now")
298-                    if (f.get("status") in ("still_present", "partly_fixed")) != (now is not None):
299-                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
300-                                            "exactly when it is still present or partly fixed")
301-                    if now is not None and not 1 <= now <= n_now:
302-                        report.error(where, f"reconciliation: finding {now} is not in this record")
303-        # A deprecated attempt no longer stands: its claims are being read again, and the claims file it was
304-        # tested on may already have been replaced (docs/pipeline.md), so it is not held to the current one.
305-        if attempt.get("deprecated"):
306-            continue
307-        known = lookup(claims_by_target, attempt)
308-        if lookup(labels_used, attempt):
309-            kinds = {f.get("kind") for f in attempt.get("findings") or []}
310-            if not attempt.get("inputs") or not kinds & {"metadata_insufficient", "identifier_missing"}:
311-                report.error(where, "claims take names for the dataset's codes from elsewhere (`with_labels`), so "
312-                                    "list the source under `inputs` and record the missing names as a finding "
313-                                    "(metadata_insufficient or identifier_missing)")
314-        if known is None:
315-            report.error(where, "no claims file for this paper")
316-            continue
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cp attempts/dunn-2025-02.yaml $TMPDIR/02.bak; cat > $TMPDIR/rec.py <<'E'
import yaml,textwrap
p='attempts/dunn-2025-02.yaml'; s=open(p).read(); assert 'reconciliation:' not in s and s.count('\nverifications:\n')==1
class Dd(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
dump=lambda o:yaml.dump(o,Dumper=Dd,sort_keys=False,width=105,allow_unicode=True)
new=[dict(kind='metadata_error',severity='minor',found='on_prompt',
 statement="In the authors' Zenodo files (17353307), the free-text acquisition notes of seven recordings name another strain than the paper's code. Three FC121 recordings (20221106-21-00-09, 20221106-21-23-19, 20221106-21-47-31) say FC114, two FC111 recordings (20230506-15-01-45, 20230506-15-33-51) say FC121 and speak of one stimulation where none is stored, and two FC134 recordings (20240724-14-26-00, 20240724-15-07-00) say FC133. The strain field of the same metadata agrees with the code's lists in all 95 recordings, so the strain can be read from there. The NWB files of the dandiset hold no notes.",
 notebook='earlier_findings.ipynb',output='finding-notes-strain')]
f=lambda n,now,note:dict(finding=n,status='still_present',now=now,note=note)
R=dict(earlier='dunn-2025-01',date='2026-12-28',blind=True,findings=[
 f(1,1,"Finding 1 reports the same, 95 files with only CalciumImageSeries and, in 87, NeuroPALImageRaw, and the processed recordings on Zenodo 17353307."),
 f(2,2,"Finding 2 reports the same 27 half-brain files, the same array shapes and the same `dimension` field of 4 planes. It corrects the reading, as the 12 entries of the last axis are 12 consecutive volumes with one image each (r 0.941 to 0.999 with the deposited dF/F), so the series cover the whole recording and not a quarter of it."),
 f(3,3,"Finding 3 reports the same template subject metadata in all 95 files, strain Unknown and date of birth 2000-01-01 included."),
 f(4,4,"Finding 4 reports the same FC121 turn states, 13 of 15 recordings with only ventral turns and 1 with only dorsal turns, and adds that 26 of 27 turns labelled dorsal by hand are stored as ventral."),
 f(5,22,"Not reported by the blind attempt. Checked in earlier_findings.ipynb, the notes of the same seven recordings still name another strain, while the strain field beside them agrees with the code's lists in all 95."),
 f(6,13,"Finding 13 asks for the unpublished Figure 4 fitting code; finding 5 lists the same three missing tables, finding 16 the Figure 5K fit and its 167 reversals, and finding 18 the sign of the Figure 5I loading. The state before a REV is not asked again, as this attempt recovered it from the paper's trial table (note of fig3ef-awa-shifts-rev-timing), and the scaling before the peak search of Figure 2J is only in its notes."),
 f(7,12,"Finding 12 reports the same RIV values, D = 0.248 in the paper against 0.368 in the data at p 0.078, and adds that 0.248 is the D of nrV."),
 f(8,11,"Finding 11 reports the same 0.5 added in figure_6.ipynb before the KS test and in the histogram. The Figure 3C window that starts at -10 s is in the deviations of fig3c-awa-response and not in a finding."),
],outcomes=[
 dict(claim='fig2j-period-nesting',earlier='partially_reproduced',cause='reading',
  choice="Which headswing trace is searched for peaks when the projections table is not deposited; the earlier attempt took the summed projection of the derivatives, scaled from 0 to 1, and this one a projection computed on dF/F, unscaled.",
  note="D is 0.124 there (272 ratios) and 0.158 or 0.142 here, against a band of 0.135 to 0.165. In a check, the earlier code with only its headswing trace replaced by this attempt's dF/F projection gives D 0.142, within the band. The criterion names dF/F projections for both traces; the shifted-peak control of this attempt (finding 8) still limits what a match shows.",
  supports='reproduced',confidence='high'),
 dict(claim='fig4bc-fwd-rev-amplitude-frequency',earlier='not_reproduced',cause='reading',
  choice="How the unpublished sine fit is run; the earlier attempt kept the best of four starting phases with amplitudes free in size and sign, and this one started once from the paper's values with bounded amplitudes, on both headswing projections.",
  note="With the Methods' projection the amplitude correlation misses in both (0.244 and 0.283), and the frequency correlation is -0.050 (48 pairs) there and 0.252 (78 pairs) here. In a check, this attempt's code started from the best point of a grid gives 0.194, and 0.131 with the amplitudes free as well, so the start and the bounds explain part of the gap; scaling and the variance measure behind the trial filter differ too. The amplitude match here (0.446) is with the code's projection, which the earlier attempt did not run.",
  confidence='medium'),
 dict(claim='rev-headswing-internalized',earlier='partially_reproduced',cause='error',error_in='earlier',
  note="Only part 1 differs, the sine beating a line in 41.9% of REVs there and 0.80 here. The earlier notebook (cell tagged claim:rev-headswing-internalized, `allr`) takes all 418 REVs for part 1, where the criterion asks for the trial filters it applies to parts 2 and 3, and scores the sine by a centred R squared where the paper's tables hold an uncentred share. In a check on its own fits, the filters alone give 0.705 (95 REVs) and the uncentred share alone 0.711 (418 REVs), both above one half.",
  supports='reproduced',confidence='medium'),
 dict(claim='fig4jk-phase-stratifies-turn',earlier='partially_reproduced',cause='label',
  note="The recorded statistics are close, 1.546 and 1.066 there against 1.45 and 1.10 here, all below the tolerance of 2.11 and 1.77, with the REV test at p < 0.05 in both. The earlier attempt read the partial clause, the REV test alone holds, as significance only, and this one as significance with the statistic within tolerance.",
  confidence='high'),
 dict(claim='fig5i-termination-loading',earlier='partially_reproduced',cause='label',
  note="Both take the loading in magnitude and find r within 0.465 to 0.569 at p < 0.05, 0.557 (p 0.020, 17 neurons) there and 0.508 (p 0.002, 34 classes) here. Both counts miss 23 plus or minus 2.3; the earlier attempt lowered its outcome for that, and the criterion judges r alone.",
  supports='reproduced',confidence='high'),
 dict(claim='fig5ij-command-neurons-predict-halt',earlier='not_reproduced',cause='error',error_in='earlier',
  note="OLQV decides it, 0.500 there and 0.805 here on the same 74 trials. The earlier `per_neuron` (code cell before claim:fig5i-termination-loading) keeps the first row per trial with drop_duplicates, so where both sides of a class are identified the one listed first is used, by column order and not stated. In a check, its own SVM gives 0.500 with that neuron and 0.823 with the one nearest the objective. RMEV holds and URX fails in both.",
  supports='partially_reproduced',confidence='high'),
 dict(claim='fig5m-headswing-predicts-turn',earlier='not_reproduced',cause='reading',
  choice="Which headswing signal the decoder reads at stimulation; the earlier attempt gave it the summed projection of the derivatives, and this one the projection of dF/F, each with the derivative projection.",
  note="On the same 59 halts the projection gives 0.527 there and 0.67 here against a threshold of 0.54, while SMDV agrees (0.863 and 0.85). In a check at 5 folds, the earlier kind of SVM gives 0.552 with the summed projection and 0.625 with the dF/F one, and this attempt's linear SVM 0.590 and 0.672, so the signal explains most of the gap and the SVM the rest. The earlier value is at the threshold (0.527 to 0.549 over five seeds), and the code's projection fails here too (0.46).",
  confidence='medium'),
 dict(claim='fig6c-model-nesting',earlier='reproduced',cause='label',
  note="The model runs agree, D 0.372 there and 0.343 here with the code's 0.5 shift, 0.197 to 0.238 and 0.188 to 0.237 without it, and in both the coupled durations cluster near half-integers (peaks at 0.7, 1.5 and 2.5 there). The earlier attempt judged the peaks near integers on the ratios as plotted, with 0.5 added, and this one on the durations themselves, which the criterion names.",
  supports='not_reproduced',confidence='high'),
])
i=s.index('\nverifications:\n')+1
s=s[:i]+dump(new)+s[i:].rstrip('\n')+'\n'+dump(dict(reconciliation=R))
open(p,'w').write(s)
o=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/02.bak')); n=yaml.safe_load(s)
assert n['outcomes']==o['outcomes'] and n['findings'][:-1]==o['findings'] and n['verifications']==o['verifications'] and len(n['findings'])==22
E
python $TMPDIR/rec.py; tail -c 1200 attempts/dunn-2025-02.yaml; git diff --stat; git diff attempts/dunn-2025-02.yaml | grep -c '^-[^-]'; git diff attempts entries | grep '^+' | grep -nE "—|–|\brather\b|\*\*"; grep -nE "—|–|\brather\b" entries/dunn-2025/earlier_findings.ipynb; python tools/entry.py check entries/dunn-2025 | tail -5; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 51, in <module>
    o=yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/02.bak')); n=yaml.safe_load(s)
                                                                            ~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 127, in compose_mapping_node
    while not self.check_event(MappingEndEvent):
              ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cp $TMPDIR/02.bak attempts/dunn-2025-02.yaml; python - <<'E'
import os
p=os.environ['TMPDIR']+'/rec.py'; s=open(p).read()
a=s.index('class Dd'); b=s.index('dump=lambda'); s=s[:a]+s[b:]; s=s.replace('Dumper=Dd','Dumper=yaml.SafeDumper'); open(p,'w').write(s)
E
python $TMPDIR/rec.py && git diff attempts/dunn-2025-02.yaml | head -60; echo removed lines: $(git diff attempts/dunn-2025-02.yaml | grep -c '^-[^-]'); git diff attempts entries | grep '^+' | grep -nE "—|–|\brather\b|\*\*"; grep -nE "—|–|\brather\b" entries/dunn-2025/earlier_findings.ipynb; python tools/entry.py check entries/dunn-2025 | tail -5; git status --short | grep -E "dunn|earlier"; date -u
```

```
diff --git a/attempts/dunn-2025-02.yaml b/attempts/dunn-2025-02.yaml
index e20534993..195a61d38 100644
--- a/attempts/dunn-2025-02.yaml
+++ b/attempts/dunn-2025-02.yaml
@@ -816,6 +816,17 @@ findings:
     gives 3.
   notebook: reproduce_dunn_2025.ipynb
   output: claim:fig2f-headswing-complex
+- kind: metadata_error
+  severity: minor
+  found: on_prompt
+  statement: In the authors' Zenodo files (17353307), the free-text acquisition notes of seven recordings name
+    another strain than the paper's code. Three FC121 recordings (20221106-21-00-09, 20221106-21-23-19, 20221106-21-47-31)
+    say FC114, two FC111 recordings (20230506-15-01-45, 20230506-15-33-51) say FC121 and speak of one stimulation
+    where none is stored, and two FC134 recordings (20240724-14-26-00, 20240724-15-07-00) say FC133. The strain
+    field of the same metadata agrees with the code's lists in all 95 recordings, so the strain can be read
+    from there. The NWB files of the dandiset hold no notes.
+  notebook: earlier_findings.ipynb
+  output: finding-notes-strain
 verifications:
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python - <<'E'
import os
T=os.environ['TMPDIR']
def sub(p,*rs):
    s=open(p).read()
    for a,b in rs: assert s.count(a)==1,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
sub(T+'/rec.py',("The NWB files of the dandiset hold no notes.","The NWB files of these seven sessions hold no notes."),
 ("so the series cover the whole recording and not a quarter of it.","so the quarter of the planes that the earlier attempt counted spans the whole recording."),
 ("which the earlier attempt did not run.","which the earlier attempt did not run (0.191 with its own fits, in a check)."))
sub(T+'/mk.py',("The NWB files of the dandiset carry no notes, and their strain is Unknown","The NWB files of these seven sessions carry no notes, and their strain is Unknown"))
E
cp $TMPDIR/02.bak attempts/dunn-2025-02.yaml; python $TMPDIR/rec.py; python $TMPDIR/mk.py; python tools/entry.py check entries/dunn-2025 | tail -3; date -u; time python tools/entry.py run entries/dunn-2025 2>&1 | tail -15; date -u
```

```
error: attempts/dunn-2025-01.yaml: claim 'zenodo-recordings-link' has no outcome; give every claim one, blocked included
1 error(s)
Mon Dec 28 19:50:35 UTC 2026
Installed kernelspec registry-dunn-2025 in executed/dunn-2025/.venv/share/jupyter/kernels/registry-dunn-2025
pass  reproduce_dunn_2025.ipynb  (798 s)
pass  earlier_findings.ipynb  (30 s)

real	13m53.128s
user	21m21.687s
sys	0m55.512s
Mon Dec 28 20:04:28 UTC 2026
```

**Agent**

Both notebooks pass. Finally, I'll compare the executed outputs with the numbers I cite and check the record and tree once more.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; X=executed/dunn-2025; python $TMPDIR/nb.py $X/earlier_findings.ipynb sanity finding-notes-strain | grep -A40 -- '--- out'; for t in fig2j-period-nesting fig4bc-fwd-rev-amplitude-frequency rev-headswing-internalized fig4jk-phase-stratifies-turn fig5ij-command-neurons-predict-halt fig5m-headswing-predicts-turn fig6c-model-nesting; do echo "## $t"; python $TMPDIR/nb.py $X/reproduce_dunn_2025.ipynb claim:$t | sed '1,/^--- out/d' | cut -c1-260 | head -14; done; python tools/entry.py check entries/dunn-2025 | tail -3; git status --short | grep -v "^ M tools"; git diff -- attempts/dunn-2025-01.yaml claims entries/dunn-2025/reproduce_dunn_2025.ipynb entries/dunn-2025/requirements.lock.txt | wc -l; ls earlier-entry
```

```
--- out
DANDI 001623 0.251015.0312 | Zenodo record 17353307 | code commit 98016334b89ef087bdf39de938dad52a2cc8a47a
95 recordings, one per DANDI file; in no strain list of the paper's code: 0
recordings by the code's list: {'FC134': 50, 'FC111': 15, 'FC121': 15, 'FC128': 15} | with acquisition notes: 91

=== 5 code ['finding-notes-strain']
A["notes_strain"] = [(re.findall(r"FC\s?-?\d{3}", s) or [None])[0] for s in A.notes]
print("the code's list (rows) against the strain field of the same metadata:")
print(pd.crosstab(A.code_list, A.strain_field.fillna("none")))
print("\nthe code's list (rows) against the strain named in the notes:")
print(pd.crosstab(A.code_list, A.notes_strain.fillna("none")))
bad = A[A.notes_strain.notna() & (A.notes_strain != A.code_list)]
print(f"\n{len(bad)} recordings whose notes name another strain than the code's list:")
print(bad[["code_list", "strain_field", "notes_strain", "notes"]].to_string())
for n in bad.index[bad.code_list == "FC111"]:  # the notes speak of a stimulation
    print(n, "stimulations stored:", len(zenodo_recs.read_attributes(n + ".pkl", FILES[n + ".pkl"][0])["stim_param_list"]))
--- out
the code's list (rows) against the strain field of the same metadata:
strain_field  FC111  FC121  FC128  FC134
code_list                               
[... 148 more lines not kept]
```

**Agent**

The reconciliation is written in `attempts/dunn-2025-02.yaml`. However, `entry.py check` still gives one error, which I couldn't fix within the rules (see section 5). Both notebooks pass a clean run (798 s and 30 s). The blind attempt's outcomes, notes, statements, claims file and main notebook are unchanged.

## 1. Blindness
The author was blind (`blind: true`). Every audit line is a README or protocol link, the instruction to stay blind, or the run's own URL. The transcripts show no access to the earlier record, entry or registry site.

## 2. Earlier findings
All eight are still present.

| Earlier | Subject | Now |
|---|---|---|
| 1 | Dandiset holds only raw images | 1 |
| 2 | 27 half-brain files with a wrong last axis | 2 |
| 3 | Template subject metadata, strain Unknown | 3 |
| 4 | FC121 turn states do not hold direction | 4 |
| 5 | Acquisition notes of seven recordings name another strain | 22, added `on_prompt`, minor |
| 6 | Unpublished methods and missing tables | 13, with parts in 5, 16 and 18 |
| 7 | RIV D of 0.248 does not fit its p | 12 |
| 8 | Undescribed 0.5 shift in the Figure 6 code | 11 |

- **Finding 2:** the blind attempt corrects the earlier reading. The 12 entries of the last axis are consecutive volumes in time.
- **Finding 5:** this was the only one that needed a direct check, in `earlier_findings.ipynb`. The strain field beside the notes is right in all 95 recordings.

## 3. New findings
6, 7, 8, 9, 10, 14, 15, 17, 19, 20 and 21 are new. Findings 5, 16 and 18 overlap parts of earlier finding 6, though no `now` points at them.

## 4. Outcomes that changed

| Claim | Earlier → now | Cause | Supports | Confidence |
|---|---|---|---|---|
| `fig2j-period-nesting` | partial → reproduced | reading | reproduced | high |
| `fig4bc-fwd-rev-amplitude-frequency` | not → partial | reading | – | medium |
| `rev-headswing-internalized` | partial → reproduced | error, earlier | reproduced | medium |
| `fig4jk-phase-stratifies-turn` | partial → not | label | – | high |
| `fig5i-termination-loading` | partial → reproduced | label | reproduced | high |
| `fig5ij-command-neurons-predict-halt` | not → partial | error, earlier | partial | high |
| `fig5m-headswing-predicts-turn` | not → reproduced | reading | – | medium |
| `fig6c-model-nesting` | reproduced → not | label | not reproduced | high |

- **`fig2j`:** the earlier attempt used summed derivatives for the headswing trace. With a dF/F projection, as the criterion names, its own code gives D 0.142, inside the band.
- **`fig4bc`:** the sine-fit code is unpublished. Starting values and amplitude bounds explain part of the gap in the frequency correlation (-0.050 against 0.252).
- **`rev-headswing`:** the earlier attempt skipped the criterion's trial filters for part 1. With them, its own fits give 0.705 in place of 0.419.
- **`fig4jk`:** the statistics are close, and the partial clause was read differently.
- **`fig5i`:** both correlations meet the criterion. The earlier attempt marked itself down for the neuron count, which the criterion does not judge.
- **`fig5ij`:** the earlier code used whichever side of OLQV was listed first. With the side nearest the objective, its own decoder gives 0.823 in place of 0.500.
- **`fig5m`:** the decoders read different headswing signals, and the earlier value (0.527) sits just under the 0.54 threshold.
- **`fig6c`:** the model runs agree. The integer peaks appear only with the plotted 0.5 offset.

The swap checks behind these diagnoses were run outside the entry; only their numbers are in the notes.

## 5. What did not fit
- **Remaining check error:** `attempts/dunn-2025-01.yaml` has no outcome for `zenodo-recordings-link`. The blind author added that claim to the shared claims file, and the checker now expects it of the earlier record too. This may fail the workflow's check. It needs either an exemption for claims added by a later author or an edit to the earlier record.
- **Earlier attempt not verified:** the brief says both attempts went through verification. `dunn-2025-01` has no verification rounds, and its only commit is marked "author (failure)".
- **Earlier entry missing:** `earlier-entry/` was empty and the clone shallow, so I ran `git fetch --deepen=200` and read the entry from commit `dcc341acc`.
- **One `now` per finding:** earlier finding 6 bundles several questions, so its note lists the other matches.
- **Before committing:** I added a line to the entry's README and listed the new notebook in `entry.yaml`. The working tree also shows untracked placeholders such as `.bashrc` and `.mcp.json`, and a `scripts` item I did not create, so files should be staged by name.

## End of run

51 turns, 39 minutes, $3.90 at API prices, result: success.
