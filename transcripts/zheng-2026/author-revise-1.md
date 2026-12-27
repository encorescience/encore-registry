# zheng-2026 · author-revise-1 · run 51955727478

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat transcripts/zheng-2026/verifier-1-report.md; ls -la entries/zheng-2026 entries/zheng-2026/* transcripts/zheng-2026 paper questions 2>&1 | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b69ff73-0858-4be6-8a0d-90a9d319e153/tool-results/bcq2nw0tz.txt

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
Sat Dec 26 13:49:34 UTC 2026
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
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '40,330p' docs/protocol.md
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
sed -n '330,900p' docs/protocol.md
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
ls -R attempts | grep -n zheng; ls attempts | head -3; cat entries/zheng-2026/vpl_fus.py entries/zheng-2026/README.md entries/zheng-2026/entry.yaml
```

```
639:zheng-2022-01.yaml
640:zheng-2024-01.yaml
641:zheng-2026-01.yaml
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
"""Loading and measures for OPENNEURO:ds008610 (snapshot 1.0.0) and the paper's source data
(FIGSHARE:32329938, version 1). Zheng et al. (2026), doi:10.1038/s41467-026-75826-8.

Where the parameters come from.
- Notch at 60 and 120 Hz, band-pass 1 to 150 Hz, trials averaged within a run, one value per run,
  Hann window of 0.25 s, bands, baseline of 500 ms: the criteria of fig2e-tactile-lfp-larger and
  fig3-low-frequency-power-increase, which cite the paper's Methods (Analysis, paragraph 1).
- Trial window -1 to 3 s: the Methods say -1 to 1.5 s. The deposited traces hold 4000 samples and the
  deposited spectra 81 steps of 50 ms, which fit -1 to 3 s. The extra time only adds steps after
  1.5 s, which no claim uses, except as the "all steps" total of one normalisation.
- Two-pass Butterworth filters of order 4 (notch 1 Hz to each side): FieldTrip's default type, a
  standard choice for a detail the paper leaves open.
- 1 Hz frequency grid: reading (b) of the criterion; the deposited spectra have 80 rows (1 to 80 Hz).
- Assumption: the tactile valley and peak are searched in 0 to 50 ms, the peak after the valley. The
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/zheng-2026-01.yaml
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b69ff73-0858-4be6-8a0d-90a9d319e153/tool-results/b2yuqtco7.txt

Preview (first 2KB):
schema_version: 3
id: zheng-2026-01
datasets:
- archive: openneuro
  id: ds008610
  version: 1.0.0
  doi: 10.18112/openneuro.ds008610.v1.0.0
  relation: primary
paper: doi:10.1038/s41467-026-75826-8
date: '2026-12-26'
entry: zheng-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/zheng-2026.yaml; cat questions/zheng-2026.yaml; ls executed/zheng-2026
```

```
<persisted-output>
Output too large (54.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b69ff73-0858-4be6-8a0d-90a9d319e153/tool-results/brtrvy8l7.txt

Preview (first 2KB):
# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
# of the main figures were not available to the reader: anything shown only as a mark in a main
# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
# 6c and 6e to 6i) is named as unseen where it matters.
#
# Code: the paper links none and has no code availability statement. It says "custom-written
# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
p='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=json.load(open(p))
o=open(os.environ['TMPDIR']+'/src.txt','w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n######## {i} {c['cell_type']} {c['metadata'].get('tags')} id={c.get('id')}\n"+''.join(c['source'])+'\n')
E
wc $TMPDIR/src.txt; sed -n '1,420p' $TMPDIR/src.txt
```

```
1002 10129 71860 /tmp/claude-1001/src.txt

######## 0 markdown None id=c000
# Reproducing Zheng et al. (2026) from OpenNeuro ds008610

Paper. Zheng N, Yang PF, Phipps MA, et al. (2026). Transcranial focused ultrasound modulates spiking,
LFP, and BOLD activity in the primate thalamus. *Nature Communications*.
[doi:10.1038/s41467-026-75826-8](https://doi.org/10.1038/s41467-026-75826-8). The claims file was written
from the version of record (PMC13500481) and its Supplementary Information.

Dataset. [OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds008610.v1.0.0 (openneuro:ds008610/1.0.0). The paper cites no version of it, and 1.0.0 is the only published
snapshot. It holds the 1-kHz local field potential (LFP) of two macaques, recorded with 32 channels in the
thalamic nucleus VPL during focused ultrasound (FUS) on the VPL, FUS on the insula, and tactile stimulation. It has no
spikes, no control without FUS, and no fMRI. The identifier of every NWB file and events table read is printed in the data check.

Second source. The paper's Data availability statement names a Figshare record of source data,
[doi:10.6084/m9.figshare.32329938.v1](https://doi.org/10.6084/m9.figshare.32329938.v1) (figshare:32329938/1, the only version). It
holds run-averaged LFP traces, band powers per run, and the firing rates of the responsive units, processed by the authors.
Claims the OpenNeuro dataset cannot test alone use it: "with inputs" takes only the 15 runs without FUS (or, for one claim, the spikes)
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '420,720p' $TMPDIR/src.txt
```

```
> A 500-ms tactile stimulus evokes LFP power changes mainly at its onset and at its offset.

######## 30 code ['claim:fig2c-tactile-lfp-onset-offset'] id=c030
def onset_offset(y, steps):
    late = y[(steps > .25) & (steps <= .5)].mean()
    res = {}
    for name, lo in (("onset", 0), ("offset", .5)):
        k = [j for j in range(1, len(y) - 1) if lo < steps[j] <= lo + .25 + 1e-9 and y[j] >= y[j - 1] and y[j] >= y[j + 1]]
        best = max(k, key=lambda j: y[j]) if k else None
        res[name] = (float(steps[best]), float(y[best])) if k else None
    ok = all(x is not None and x[1] > late for x in res.values())
    return res, float(late), ok
centres = np.round(np.arange(-1, 3, .05) + .025, 3)
for s in ("A", "B", "D"):
    for kind in ("evoked", "trial"):
        if (kind, s) in pw:
            res, late, ok = onset_offset(v.percent(pw[kind, s]["tactile"], "broadband").mean(0), STEPS)
            print(f"set {s}, power ({kind}), fraction of change: onset peak {res['onset']}, offset peak {res['offset']}, mean 250-500 ms {late:.2f}: {ok}")
    x = tr[s]["tactile"]
    dev = np.abs(x.mean(0) - x[:, BASE].mean()).reshape(-1, 50).mean(1)
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '720,1002p' $TMPDIR/src.txt
```

```
f5 = books["Figure5"]
U = {"FUS": v.num(f5["Figure5a&c"][1:]).T, "tactile": v.num(f5["Figure5b&c"][1:]).T}
P20 = {k: v.rebin20(x) for k, x in U.items()}
b250 = {k: v.rate(x, -.25, 0) for k, x in U.items()}
b500 = {k: v.rate(x, -.5, 0) for k, x in U.items()}
for k, x in U.items():
    small = np.array([r[r > 0].min() for r in x])
    n = np.round(500 / small).astype(int)
    print(f"{k}: {len(x)} units, {x.shape[1]} bins; smallest step in rate (spikes/s) {dict(zip(*[a.tolist() for a in np.unique(small.round(2), return_counts=True)]))}, "
          f"which is one spike in a 2-ms bin over trials {dict(zip(*[a.tolist() for a in np.unique(n, return_counts=True)]))}")
    print("   mean rate per 100 ms from -1 s:", np.round(x.reshape(len(x), 25, 50).mean((0, 2)), 1).tolist())
ntr = np.round(500 / np.array([r[r > 0].min() for r in U["FUS"]])).astype(int)
d5, e5 = v.num(f5["Figure5d"][1:]), v.num(f5["Figure5e"][1:])
for name, k, c in (("FUS", "FUS", 0), ("tactile", "tactile", 1)):
    n = len(U[k])
    print(f"{name}: baseline from the PSTH against the Figure 5d sheet, r = {np.corrcoef(b250[k], d5[:n, c])[0, 1]:.3f}; maximum in 0 to 500 ms against the 5e sheet, "
          f"r = {np.corrcoef(U[k][:, 500:750].max(1), e5[:n, c])[0, 1]:.3f} with 2-ms bins and {np.corrcoef(P20[k][:, 50:75].max(1), e5[:n, c])[0, 1]:.3f} with 20-ms bins")

######## 62 markdown None id=c062
The smallest step in rate gives the number of trials behind each unit: 34 of the 102 FUS units come from runs of 5 trials, where the paper states 20 to 50. The rate of FUS units rises in the first bin after onset and falls in
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '38,330p' attempts/zheng-2026-01.yaml
```

```
blocked_by: data_missing
  notes: Neither the dataset nor the Figshare source data hold fMRI images or values per run or epoch.
    No MR-ARFI displacement images are deposited.
- claim: fig1d-vpl-fus-bold-increase
  outcome: blocked
  blocked_by: data_missing
  notes: Neither the dataset nor the Figshare source data hold fMRI images or values per run or epoch.
    The mean time course rises by 0.238% in the VPL and 0.188% in the insula (2 to 16 s against -6 to
    -2 s), which has the claimed direction, but the paired t-test needs values per run or epoch.
- claim: fig1d-vpl-stronger-faster-than-insula
  outcome: partially_reproduced
  notebook: reproduce_zheng_2026.ipynb
  output: claim:fig1d-vpl-stronger-faster-than-insula
  measured:
  - 0.34
  - 0.26
  - 8
  - 10
  notes: Reading (a), the peak of the deposited mean time course, gives 0.340% at 8 s in the VPL and
    0.260% at 10 s in the insula. Both amplitudes are within tolerance and the order holds, but neither
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '330,900p' attempts/zheng-2026-01.yaml
```

```
LFP responses within each run were selected for group analysis" (criterion of fig2e-tactile-lfp-larger,
    details 1 and 2). In 11 of the 22 matched runs the paper's own channel is another one.
  - Assumed. Set A is all 31 distinct ultrasound runs in the dataset, set B the 22 whose averages match
    a deposited trace, with the paper's channels. The paper analysed 41 runs and does not say how they
    were chosen. Where the two sets give different outcomes set B is adopted, because it is the paper's
    own selection as far as the data identify it.
  - Two-pass Butterworth filters of order 4 (FieldTrip's default type) and a window of -1 to 3 s in
    place of -1 to 1.5 s, which is the length of the deposited traces; standard choices for details
    the paper leaves open.
  - 5 or 7 tactile runs and 22 or 31 ultrasound runs.
  assumed: true
- claim: fig4-channels-increase-rate
  outcome: reproduced
  notebook: reproduce_zheng_2026.ipynb
  output: claim:fig4-channels-increase-rate
  notes: In the one deposited run (52 units on 32 channels) the rate exceeds the 95% limit on 31 or
    32 of 32 channels under all six readings. The rates are multiples of one spike in 25 trials, where
    the legend says 30. That the run was at 0.70 MPa is the legend's word; the sheet does not say so.
  deviations:
  - Tested on the authors' processed values in the source data. The recordings with spikes are not public,
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '28,480p' claims/zheng-2026.yaml
```

```
#   animals, 7 runs. FUS on posterior insula: 3 animals, 35 runs. Targeted pressure 550 kPa.
#   The paper names no archive for the images.
# Electrophysiology: two monkeys, isoflurane, 32-channel linear array (100 um spacing) in the
#   hand region of the right VPL. FUS at 650 kHz, 500 ms bursts, 1 kHz PRF, 50% duty cycle, one
#   burst every 5 s, 20 to 50 trials per run, targeted pressure 1.00 to 1.05 MPa (subject 1) and
#   0.70 to 1.45 MPa (subject 2). LFP: 41 thalamus FUS runs (from 35 of 109 target locations), 15
#   no-FUS runs, 6 tactile runs, 4 insula FUS runs (3 locations). Tactile: 500 ms, on two
#   fingers D2 and D3 (Results) or one distal pad at 8 Hz (Methods).
# Spikes: 1233 units sorted under FUS, 102 responsive; 452 sorted under tactile, 227 responsive.
#
# Shared methods. Three claims carry the full method that others refer to:
#   LFP traces:  fig2e-tactile-lfp-larger
#   LFP power:   fig3-low-frequency-power-increase
#   Spikes:      fig5-responsive-unit-fractions
#
# Disagreements and inconsistencies inside the paper, for the author:
# - Figure 3 tests: the Results say two-tailed two-sample t-test, the legend two-tailed
#   Mann-Whitney. Statistical analysis says Welch's t-test for normal data, Mann-Whitney
#   otherwise. The legend's test is the main one here and the t-test is a named reading.
# - Figure 2e: the Results print p < 0.001, the legend p = 0.0198. U = 51 with 6 and 41 runs
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '480,1200p' claims/zheng-2026.yaml; echo =====Q; cat questions/zheng-2026.yaml; ls executed/zheng-2026
```

```
source: Results, Ultrasound-evoked spiking activity in thalamic neurons, paragraph 1; Figure 4b
  quote: robust increases in spiking rates, as indicated by peri-stimulus time histogram (PSTH) plots,
    were detected at nearly all electrode channels (Fig. 4b ).
  depends_on:
  - fig5-responsive-unit-fractions
  criterion: One run at a targeted pressure of 0.70 MPa, PSTHs over 30 trials, a channel counted when
    its rate during the 500 ms exceeds the 95% confidence limit (Figure 4 legend), with the unit and
    confidence-limit readings of fig5-responsive-unit-fractions. The run is not identified, and the
    text gives no count for "nearly all". Every run at 0.70 MPa is shown with its count of channels.
    Reproduced when one of them has an increase at 29 or more of 32 channels (90%, the registry's
    10% tolerance applied to all 32); partially reproduced at 17 to 28. This cut-off is an
    assumption.
  data: elsewhere
  where: Figshare doi:10.6084/m9.figshare.32329938.v1
- id: fig5-responsive-unit-fractions
  statement: Few sorted units respond to ultrasound on the VPL (102 of 1233, 8.27%), against half of
    the units under tactile stimulation (227 of 452, 50.2%).
  source: Methods, Electrophysiological data acquisition and analysis, Analysis, paragraph 2;
    Discussion, FUS-induced LFP activities are slower than tactile processing, paragraph 3
  quote: A total of 1233 units were sorted during FUS stimulation, and 102 units were responsive to
[... 378 more lines not kept]
```

**Agent**

The round-1 report raises no claims-file misreading that changes a test, so the work is in the analysis. Next I'll check the executed outputs.

**Agent calls Bash**

```bash
date -u; nproc; free -g|head -2; python3 - <<'E'
import json,os
nb=json.load(open('executed/zheng-2026/reproduce_zheng_2026.ipynb'))
o=open(os.environ['TMPDIR']+'/out.txt','w')
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    o.write(f"\n######## {i} {c['metadata'].get('tags')}\n")
    for x in c['outputs']:
        o.write(''.join(x.get('text',x.get('data',{}).get('text/plain',''))))
E
grep -v '_ieeg.nwb [0-9a-f]\{32\}' $TMPDIR/out.txt; sed -n 1,80p tools/entry.py; ls ~/.cache 2>/dev/null; which uv
```

```
<persisted-output>
Output too large (59.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b69ff73-0858-4be6-8a0d-90a9d319e153/tool-results/b34gwkle9.txt

Preview (first 2KB):
Sat Dec 26 13:50:36 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           0          10           0           4          14

######## 1 []
353 files in ds008610 1.0.0; 65 NWB files described in 6 s

######## 3 ['sanity']
NWB files by subject, session label, event and target:
                                       files  trials
sub    ses        kind      site                    
sub-01 ses-ieeg01 FUS_pulse VPL           10     270
       ses-ieeg02 FUS_pulse VPL           16     440
       ses-ieeg03 Tactile   Left_hand      5     250
sub-02 ses-ieeg01 FUS_pulse VPL           14     420
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A60 "verifications" schemas/*attempt* | head -150; grep -l "^verifications" attempts/*.yaml | tail -3; f=$(grep -l "^verifications" attempts/*.yaml | tail -1); grep -n -A40 "^verifications" $f
```

```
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
419-              "person",
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/out.txt').read()
i=t.index('clock: range'); print(t[i:i+24000])
E
```

```
clock: range of the run average in 0 to 300 ms over the same with every onset shifted into the rest period (best channel);
clock_rank: fraction of 28 shifts whose largest channel range is below the one at the true onsets
       sub                start  run    group  trials  channels  sd_uV  clock  clock_rank
0   sub-01  2022-10-05T22:40:36   01  tactile      50        32   32.2    5.4        1.00
1   sub-01  2022-10-05T22:47:50   02  tactile      50        32   32.4    5.5        1.00
2   sub-01  2022-10-05T22:53:09   03  tactile      50        32   36.9    6.1        1.00
3   sub-01  2022-12-15T21:54:34  005      FUS       5        32   31.6    1.5        0.96
4   sub-01  2022-12-15T22:42:59   01      FUS      25        32   29.1    1.1        0.14
5   sub-01  2023-03-29T19:39:27   13      FUS      20        96   37.5    0.9        0.14
6   sub-01  2023-03-29T20:56:58   09      FUS      30        96   30.9    1.8        1.00
7   sub-01  2023-03-29T21:25:52   14      FUS      30        96   32.6    1.5        1.00
8   sub-01  2023-03-29T22:27:28   15      FUS      30        96   30.7    1.8        1.00
9   sub-02  2023-04-19T22:49:52   01  tactile      30        32   45.0    2.1        1.00
10  sub-02  2023-04-19T22:53:20   02  tactile      30        32   43.7    2.6        1.00
11  sub-02  2023-05-22T20:37:03  003   insula      25        96   40.8    3.4        1.00
12  sub-02  2023-05-22T20:40:26  004      FUS      25        96   40.6    2.5        1.00
13  sub-02  2023-05-22T21:28:42  013      FUS      25        96   39.1    3.1        1.00
14  sub-02  2023-05-22T21:32:07  014      FUS      25        96   39.5    3.3        1.00
15  sub-02  2023-05-22T21:35:11  015      FUS      25        96   39.2    2.5        1.00
16  sub-02  2023-05-22T21:42:21  016      FUS      50        96   39.2    4.0        1.00
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/out.txt').read()
i=t.index('clock: range'); print(t[i+24000:i+53000])
E
```

```
6286      196.1714    151.0903  248.2258    0.0000  0.4979         nnyy
   B         1                 50 after valley         22.2000       27.4000    152.4545  347.0909    0.0007  0.0007         nyyy
   B         1                 50    any order         22.2000       12.6000    152.4545  231.0909    0.0007  0.0073         nnyn
   B         1                500 after valley         23.6000      330.0000    152.4545  347.0909    0.0007  0.8799         nnyy
   B         1                500    any order         23.6000      256.0000    152.4545  231.0909    0.0007  0.5742         nnyn

Adopted reading (first row), tactile runs, valley and peak in ms:
   sub-01 2022-10-05T22:40:36 channel 30 valley 13.0 peak 18.0
   sub-01 2022-10-05T22:47:50 channel 30 valley 13.0 peak 18.0
   sub-01 2022-10-05T22:53:09 channel 30 valley 13.0 peak 18.0
   sub-02 2023-04-19T22:49:52 channel 8 valley 18.0 peak 23.0
   sub-02 2023-04-19T22:53:20 channel 8 valley 18.0 peak 24.0
   sub-01 2024-01-05T02:27:06 channel 31 valley 13.0 peak 19.0
   sub-01 2024-01-05T02:32:26 channel 11 valley 13.0 peak 17.0
   sub-01 {'tactile': [13.0, 18.0], 'FUS': [152.0, 426.1]}
   sub-02 {'tactile': [18.0, 23.5], 'FUS': [128.4, 289.1]}
Deposited run values: p = ['0.00032', '0.00032'] (valley, peak), 5 tactile and 41 FUS runs

######## 28 []
FUS on VPL, 31 runs: mean trace -23.0 to 7.0 uV
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,120p tools/entry.py; which uv; ls ~/.cache .venv 2>/dev/null; ls -la executed/zheng-2026; f=attempts/zynudheen-2026-01.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('$f'));print(d['verifications'][0].keys())"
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
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/a.py <<'E'
import sys,pickle,time,os
sys.path.insert(0,'entries/zheng-2026')
import numpy as np,pandas as pd
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
if __name__=='__main__':
    t=time.time()
    files=v.snapshot(); info=v.describe_all(files)
    info["copy"]=info.duplicated(["start","samples"])
    runs=info[~info["copy"]].sort_values("start").reset_index(drop=True)
    runs["group"]=np.where(runs.kind=="Tactile","tactile",np.where(runs.site=="insular","insula","FUS"))
    R=v.load_runs(files,runs); books,md5=v.figshare_books()
    pickle.dump((files,info,runs,R,books),open(D+'d.pkl','wb'))
    print(time.time()-t)
    print(info.assign(gb=info.samples*info.channels*8/1e9)[info.duplicated(["start","samples"],keep=False)].gb.sum())
E
executed/zheng-2026/.venv/bin/python $TMPDIR/dev/a.py; ls -la $TMPDIR/dev
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/b.py <<'E'
import sys,pickle,os,zlib
sys.path.insert(0,'entries/zheng-2026')
import numpy as np
from scipy import stats
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
files,info,runs,R,books=pickle.load(open(D+'d.pkl','rb'))
f5=books["Figure5"]
U={"FUS":v.num(f5["Figure5a&c"][1:]).T,"tactile":v.num(f5["Figure5b&c"][1:]).T}
P={k:v.rebin20(x) for k,x in U.items()}
j6=v.num(books["Figure6"]["Figure6j"][1:])
def show(p,lo,hi,bl):
    bb=(v.BT>=bl-1e-9)&(v.BT<-1e-9); base=p[:,bb].mean(1)
    for j in np.flatnonzero((v.BT>=lo-1e-9)&(v.BT<hi-1e-9)):
        d=p[:,j]-base
        w=stats.wilcoxon(p[:,j],base).pvalue
        pool=v.mw(p[:,j],p[:,bb].ravel())
        print(f"{v.BT[j]:.2f} mean {p[:,j].mean():6.2f} base {base.mean():.2f} sup {v.superiority(p[:,j],base):.3f} p {v.mw(p[:,j],base):.3g} | paired mean diff {d.mean():.2f} up {np.mean(d>0):.2f} wilc {w:.3g} | pooled sup {v.superiority(p[:,j],p[:,bb].ravel()):.3f} p {pool:.3g}")
print('tactile');show(P['tactile'],0,.6,-.25)
print('fus');show(P['FUS'],0,.1,-.25)
print('insula');show(j6,0,.5,-.25)
E
executed/zheng-2026/.venv/bin/python $TMPDIR/dev/b.py
```

```
38.79530882835388
3.6380257280000006
total 174624
drwxr-xr-x 2 runner runner      4096 Dec 26 13:51 .
drwx------ 7 runner runner      4096 Dec 26 13:50 ..
-rw-r--r-- 1 runner runner       742 Dec 26 13:50 a.py
-rw-r--r-- 1 runner runner 178802627 Dec 26 13:51 d.pkl
```

```
tactile
0.00 mean   7.06 base 1.71 sup 0.743 p 2.96e-19 | paired mean diff 5.35 up 0.75 wilc 1.75e-26 | pooled sup 0.767 p 7.57e-46
0.02 mean  10.31 base 1.71 sup 0.780 p 5.5e-25 | paired mean diff 8.59 up 0.80 wilc 7.27e-31 | pooled sup 0.802 p 3.47e-58
0.04 mean   3.16 base 1.71 sup 0.493 p 0.8 | paired mean diff 1.44 up 0.44 wilc 0.00015 | pooled sup 0.570 p 0.000166
0.06 mean   2.51 base 1.71 sup 0.408 p 0.000539 | paired mean diff 0.80 up 0.35 wilc 0.568 | pooled sup 0.504 p 0.845
0.08 mean   1.98 base 1.71 sup 0.406 p 0.000446 | paired mean diff 0.27 up 0.34 wilc 0.89 | pooled sup 0.500 p 0.984
0.10 mean   1.99 base 1.71 sup 0.391 p 4.46e-05 | paired mean diff 0.28 up 0.30 wilc 0.113 | pooled sup 0.487 p 0.498
0.12 mean   1.73 base 1.71 sup 0.372 p 1.38e-06 | paired mean diff 0.02 up 0.29 wilc 0.00643 | pooled sup 0.472 p 0.129
0.14 mean   1.76 base 1.71 sup 0.391 p 4.17e-05 | paired mean diff 0.04 up 0.30 wilc 0.016 | pooled sup 0.487 p 0.478
0.16 mean   1.69 base 1.71 sup 0.372 p 1.44e-06 | paired mean diff -0.02 up 0.26 wilc 0.0178 | pooled sup 0.475 p 0.182
0.18 mean   1.75 base 1.71 sup 0.380 p 6.38e-06 | paired mean diff 0.03 up 0.27 wilc 0.073 | pooled sup 0.481 p 0.298
0.20 mean   1.65 base 1.71 sup 0.379 p 5.27e-06 | paired mean diff -0.06 up 0.27 wilc 0.00236 | pooled sup 0.477 p 0.206
0.22 mean   1.59 base 1.71 sup 0.402 p 0.000226 | paired mean diff -0.12 up 0.28 wilc 0.00983 | pooled sup 0.494 p 0.737
0.24 mean   1.74 base 1.71 sup 0.382 p 9.2e-06 | paired mean diff 0.03 up 0.26 wilc 0.0201 | pooled sup 0.482 p 0.323
0.26 mean   1.43 base 1.71 sup 0.377 p 3.68e-06 | paired mean diff -0.28 up 0.26 wilc 0.000199 | pooled sup 0.473 p 0.151
0.28 mean   1.53 base 1.71 sup 0.360 p 1.39e-07 | paired mean diff -0.18 up 0.26 wilc 0.000183 | pooled sup 0.465 p 0.0623
0.30 mean   1.65 base 1.71 sup 0.381 p 7.78e-06 | paired mean diff -0.06 up 0.28 wilc 0.00693 | pooled sup 0.480 p 0.287
0.32 mean   1.53 base 1.71 sup 0.385 p 1.6e-05 | paired mean diff -0.18 
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; R=$OLDPWD; cat > hashd.py <<'E'
import sys,pickle,os,time,hashlib
sys.path.insert(0,'entries/zheng-2026')
from concurrent.futures import ThreadPoolExecutor
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
files,info,runs,R_,books=pickle.load(open(D+'d.pkl','rb'))
def h(name):
    with v.open_nwb(files,name) as f:
        d=f["acquisition/lfp/data"]; off,shape=d.id.get_offset(),d.shape
        assert d.dtype=='<f8',d.dtype
    n=shape[0]*shape[1]*8; m=hashlib.md5()
    r=v.fetch(files[name]["urls"][0],headers={"Range":f"bytes={off}-{off+n-1}"},timeout=600,stream=True)
    k=0
    for c in r.iter_content(2**20): m.update(c);k+=len(c)
    assert k==n
    return shape,m.hexdigest()
t=time.time()
p=info[info.duplicated(["start","samples"],keep=False)].sort_values(["start","ses"])
with ThreadPoolExecutor(6) as ex: H=list(ex.map(h,p.file))
p=p.assign(shape=[a for a,_ in H],h=[b for _,b in H])
g=p.groupby("start"); print(len(g),(g.h.nunique()==1).sum(),(g["shape"].nunique()==1).sum(),"filemd5 same",(g.md5.nunique()==1).sum(),time.time()-t)
E
cat > fit.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,'entries/zheng-2026')
from concurrent.futures import ProcessPoolExecutor
import numpy as np,pandas as pd
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
def unit(a):
    a=a-a.mean(-1,keepdims=True); return a/np.linalg.norm(a,axis=-1,keepdims=True)
def one(files,row,Y):
    ev=v.read_table(files,row.file.replace("_ieeg.nwb","_events.tsv"))
    raw=v.load_lfp(files,row.file); tr=v.cut(v.filter_lfp(raw),ev.onset)
    Y=unit(Y); m=tr.mean(0); mr=v.cut(raw,ev.onset).mean(0)
    span=lambda X:np.sqrt(((np.linalg.qr(X-X.mean(0))[0].T@Y.T)**2).sum(0))
    out=dict(average=(Y@unit(m.T).T).max(1), unfiltered=(Y@unit(mr.T).T).max(1), channels=span(m),
             trials=np.max([span(tr[:,:,c].T) for c in range(32)],0))
    lag=[]
    inner=unit(Y[:,250:3750])
    for L in range(-250,251,2): lag.append((inner@unit(m[250+L:3750+L].T).T).max(1))
    out['lag']=np.max(lag,0)
    return out
if __name__=='__main__':
    t=time.time()
    files,info,runs,R,books=pickle.load(open(D+'d.pkl','rb'))
    f2=books["Figure2"]
    dep={"FUS":v.num(f2["Figure2d"][18:59]),"no FUS":v.num(f2["Figure2d"][1:16]),"tactile":v.num(f2["Figure2c"]),"insula":v.num(books["Figure6"]["Figure6b"])}
    Y=np.vstack(list(dep.values())); lab=[(k,i) for k in dep for i in range(len(dep[k]))]
    from functools import partial
    with ProcessPoolExecutor(3) as p: O=list(p.map(partial(one,files),[r for _,r in runs.iterrows()],[Y]*len(runs)))
    keys=list(O[0]); M={k:np.array([o[k] for o in O]) for k in keys}
    pickle.dump((lab,M),open(D+'fit.pkl','wb'))
    df=pd.DataFrame(lab,columns=['set','row'])
    for k in keys: df[k]=M[k].max(0); 
    df['tr_run']=M['trials'].argmax(0); df['tr_next']=np.sort(M['trials'],0)[-2]
    print(df.round(3).to_string()); print(time.time()-t)
E
cat > gam.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/zheng-2026')
import numpy as np
from scipy import optimize
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
*_,books=pickle.load(open(D+'d.pkl','rb'))
q=v.num(books["Figure1"]["Sheet1"][4:]); print(q)
def dg(t,a,p1,b1,c,p2,b2):
    t=np.clip(t,1e-9,None); return a*((t/p1)**(p1/b1)*np.exp((p1-t)/b1)-c*(t/p2)**(p2/b2)*np.exp((p2-t)/b2))
lo,hi=[0,1,.3,-3,5,.3],[3,25,30,3,44,30]
fine=np.arange(0,44,.01)
for c,n in ((1,'VPL'),(2,'ins')):
    t,y=q[:,0],q[:,c]; S=[]
    for a in (.2,.4):
     for p1 in (4,6,8,12,16):
      for b1 in (1,3,8):
       for cc in (-.5,.3):
        for p2 in (14,20,28):
         for b2 in (2,6):
          try: par,_=optimize.curve_fit(dg,t,y,p0=(a,p1,b1,cc,p2,b2),bounds=(lo,hi),maxfev=3000)
          except RuntimeError: continue
          f=dg(fine,*par); S.append((np.std(y-dg(t,*par)),fine[f.argmax()],f.max(),*par))
    S=np.array(S);S=S[S[:,0].argsort()]; print(n,len(S)); 
    u=np.unique(S.round(3)[:,:3],axis=0,return_counts=True); print(np.c_[u][:12]); print(S[0].round(3))
E
cat > win.py <<'E'
import sys,pickle,os,zlib
sys.path.insert(0,'entries/zheng-2026')
import numpy as np
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
files,info,runs,R,books=pickle.load(open(D+'d.pkl','rb'))
f2=books["Figure2"]
dep={"FUS":v.num(f2["Figure2d"][18:59]),"no FUS":v.num(f2["Figure2d"][1:16]),"tactile":v.num(f2["Figure2c"]),"insula":v.num(books["Figure6"]["Figure6b"])}
match={k:v.match_rows(x,R) for k,x in dep.items()}
B={k:np.array([R[int(r)]["mean"][:,int(c)] for r,c in match[k][match[k].matched][["run","channel"]].values]) for k in ("FUS","tactile")}
i=[r for r in np.flatnonzero(runs.group=="insula")]; k=dict(match["insula"][match["insula"].matched][["run","channel"]].values)
B["insula"]=np.array([R[r]["mean"][:,int(k.get(r,v.strongest(R[r])[0]))] for r in i]); B["no FUS"]=dep["no FUS"]
P={k:v.evoked_power(x) for k,x in B.items()}
CLEAN=(v.STEPS>=-.5)&(v.STEPS<=-.15)
def wm(x,w): 
    lo,hi=w; return np.nanmean(x[:,(v.STEPS>=lo-1e-9)&(v.STEPS<hi-1e-9)],1)
W={"half":[(-.5,0),(0,.25),(.25,.5),(.5,1)],"clean":[(-.5,-.125),(0,.25),(.25,.5),(.5,1)],"clean+resp":[(-.5,-.125),(.05,.25),(.25,.5),(.5,1)]}
for n,ws in W.items():
    print(n)
    for b in list(v.BANDS)[1:]:
        s=lambda g,w:wm(v.share_all(P[g],b),w)
        print('  s4',b,[f"{v.mw(s('FUS',w),s('no FUS',w)):.2g}{'+' if v.superiority(s('FUS',w),s('no FUS',w))>.5 else '-'}" for w in ws],
          ' 6b',[f"{v.mw(s('insula',w),s('insula',ws[0])):.4f}" for w in ws[1:]])
def pc(p,b,base):
    x=v.band(p,b); return x/x[:,base].mean(1,keepdims=True)-1
for nm,base in(("all",v.SBASE),("clean",CLEAN)):
    print(nm,{b:v.steps_that_differ(pc(P["FUS"],b,base),pc(P["no FUS"],b,base)) for b in v.BANDS})
    print(nm,'tac',{b:[len(q) for q in v.steps_that_differ(pc(P["FUS"],b,base),pc(P["tactile"],b,base))] for b in v.BANDS})
from scipy import stats
def nsteps(X,n1,rng,N):
    res=[]
    for _ in range(N):
        pm=rng.permutation(len(X)); 
        p=stats.mannwhitneyu(X[pm[:n1]],X[pm[n1:]],axis=0).pvalue; res.append((p<.05).any())
    return np.mean(res)
E
cd $R; PY=executed/zheng-2026/.venv/bin/python; T=$TMPDIR/dev
(time $PY $T/hashd.py) > $T/hash.log 2>&1 & (time $PY $T/fit.py) > $T/fit.log 2>&1 & $PY $T/gam.py > $T/gam.log 2>&1 & $PY $T/win.py > $T/win.log 2>&1 & wait; cat $T/hash.log $T/gam.log $T/win.log $T/fit.log; date -u
```

```
23 23 23 filemd5 same 0 24.122918605804443

real	0m26.734s
user	0m7.197s
sys	0m2.884s
[[-6.000e+00 -1.880e-02  1.240e-02  1.520e-02  1.470e-02]
 [-4.000e+00  1.940e-02 -1.800e-03  1.500e-02  1.460e-02]
 [-2.000e+00  1.800e-02 -3.450e-02  1.500e-02  1.400e-02]
 [ 0.000e+00 -2.000e-02 -1.810e-02  1.490e-02  1.370e-02]
 [ 2.000e+00  1.400e-03  4.200e-02  1.490e-02  1.390e-02]
 [ 4.000e+00  1.346e-01  1.074e-01  1.480e-02  1.420e-02]
 [ 6.000e+00  2.871e-01  1.798e-01  1.470e-02  1.460e-02]
 [ 8.000e+00  3.400e-01  2.478e-01  1.470e-02  1.470e-02]
 [ 1.000e+01  3.016e-01  2.600e-01  1.460e-02  1.480e-02]
 [ 1.200e+01  2.683e-01  2.195e-01  1.440e-02  1.510e-02]
 [ 1.400e+01  2.904e-01  1.939e-01  1.430e-02  1.490e-02]
 [ 1.600e+01  3.285e-01  1.928e-01  1.490e-02  1.520e-02]
 [ 1.800e+01  3.112e-01  1.554e-01  1.480e-02  1.560e-02]
 [ 2.000e+01  2.222e-01  7.600e-02  1.440e-02  1.590e-02]
 [ 2.200e+01  1.261e-01  1.840e-02  1.460e-02  1.530e-02]
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
T=$TMPDIR/dev; PY=executed/zheng-2026/.venv/bin/python; export OPENBLAS_NUM_THREADS=1
cat > $T/wt.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/zheng-2026')
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
files,info,runs,R,books=pickle.load(open(D+'d.pkl','rb'))
f2=books["Figure2"]; F=v.num(f2["Figure2d"][18:59]); I=v.num(books["Figure6"]["Figure6b"])
def job(a):
    r,y=a; row=runs.loc[r]
    ev=v.read_table(files,row.file.replace("_ieeg.nwb","_events.tsv")); tr=v.cut(v.filter_lfp(v.load_lfp(files,row.file)),ev.onset)
    y0=y-y.mean(); best=None
    for c in range(32):
        X=tr[:,:,c].T; X=X-X.mean(0); w,*_=np.linalg.lstsq(X,y0,rcond=None); rr=np.corrcoef(X@w,y0)[0,1]
        if best is None or rr>best[0]: best=(rr,c,w,X)
    rr,c,w,X=best; k=w>w.max()/2; m=X[:,k].mean(1)
    return r,row.start,c+1,round(rr,3),"kept %d of %d"%(k.sum(),len(k)),"r of mean of kept %.3f"%np.corrcoef(m,y0)[0,1],"sd ratio %.2f"%(y0.std()/m.std()),np.round(w,3).tolist(),np.round(X.std(0),0).tolist(),(r,c,tr[k,:,:].mean(0)[:,c])
if __name__=='__main__':
    jobs=[(23,F[23]),(24,F[24]),(25,F[25]),(26,F[26]),(19,I[2]),(34,F[34]),(4,F[1]),(30,F[30])]
    with ProcessPoolExecutor(4) as p: O=list(p.map(job,jobs))
    for o in O: print(*o[:-1],sep='\n  ')
    pickle.dump([o[-1] for o in O[:5]],open(D+'extra.pkl','wb'))
E
cat > $T/null6.py <<'E'
import sys,pickle,os,zlib
sys.path.insert(0,'entries/zheng-2026')
import numpy as np
from scipy import stats
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
*_,books=pickle.load(open(D+'d.pkl','rb')); j6=v.num(books["Figure6"]["Figure6j"][1:])
def count(p,nb):   # p: units x (baseline bins + stim bins)
    b,s=p[:,:nb],p[:,nb:]; base=b.mean(1); n,k=s.shape
    a=stats.mannwhitneyu(s,np.repeat(base[:,None],k,1),axis=0); u1=((a.pvalue<.05)&(a.statistic>n*n/2)).sum()
    bb=b.ravel(); c=stats.mannwhitneyu(s,np.repeat(bb[:,None],k,1),axis=0); u2=((c.pvalue<.05)&(c.statistic>n*len(bb)/2)).sum()
    d=s-base[:,None]; w=stats.wilcoxon(d,axis=0); r=stats.rankdata(abs(d),axis=0)*np.sign(d); u3=((w.pvalue<.05)&(r.sum(0)>0)).sum()
    m=s.mean(1); return u1,u3,u2,((a.pvalue<.05)&(a.statistic<n*n/2)).sum(),(stats.wilcoxon(m,base).pvalue<.05)and(np.median(m-base)>0)
for lo in (-.25,-.5):
    k0=np.flatnonzero(v.BT>=lo-1e-9)[0]; X=j6[:,k0:75]; nb=50-k0
    print(lo,nb,'obs unpaired,paired,pooled',count(X,nb))
    for s in (0,1000):
        g=np.random.default_rng(zlib.crc32(b"zheng-2026/fig6j-insula-fus-spiking")+s)
        N=np.array([count(g.permuted(X,axis=1),nb) for _ in range(300)])
        print('  mean',N.mean(0).round(2),'P(>1)',(N>1).mean(0).round(3),'P(>=obs 2,3)',(N[:,1]>=2).mean(),(N[:,2]>=3).mean())
E
cat > $T/chance.py <<'E'
import sys,pickle,os,zlib
sys.path.insert(0,'entries/zheng-2026')
exec(open(os.environ['TMPDIR']+'/dev/win.py').read().split("CLEAN=")[0])
from scipy import stats
def sig(X,n1,up):
    a=stats.mannwhitneyu(X[:n1],X[n1:],axis=0); s=a.pvalue<.05
    return (s&(a.statistic>n1*(len(X)-n1)/2) if up else s).sum(-1)
def chance(gs,bands,claim,up,N=200,fn=v.percent):
    st=np.stack([np.vstack([fn(P[g],b)[:,v.STIM] for g in gs]) for b in bands],1); n1=len(P[gs[0]])
    print(claim,'obs',sig(st,n1,up))
    for s in (0,1000,2000,3000,4000):
        g=np.random.default_rng(zlib.crc32(b"zheng-2026/"+claim)+s)
        C=np.array([sig(g.permutation(st),n1,up) for _ in range(N)])>0
        print('  per band',C.mean(0).round(3).tolist(),'all',C.all(1).mean())
chance(("FUS","no FUS"),["broadband","delta","theta","alpha"],b"fig3-low-frequency-power-increase",True)
chance(("FUS","tactile"),list(v.BANDS)[1:],b"fig3-tactile-fus-temporal-patterns",False)
E
sed -i '/^\[\]/d' $T/chance.py
for s in wt null6 chance; do (time $PY $T/$s.py) > $T/$s.log 2>&1 & done; wait; cut -c1-900 $T/wt.log; cat $T/null6.log $T/chance.log; date -u
```

```
23
  2023-09-13T20:30:43
  10
  0.982
  kept 28 of 30
  r of mean of kept 0.982
  sd ratio 0.97
  [0.033, 0.032, 0.036, 0.033, 0.034, 0.001, 0.034, 0.035, 0.034, 0.033, 0.034, 0.034, 0.034, 0.033, 0.033, 0.034, 0.034, 0.034, 0.035, 0.036, 0.033, 0.034, 0.0, 0.032, 0.034, 0.033, 0.036, 0.037, 0.036, 0.034]
  [12.0, 11.0, 15.0, 12.0, 13.0, 17.0, 14.0, 15.0, 14.0, 16.0, 15.0, 15.0, 15.0, 16.0, 14.0, 14.0, 15.0, 18.0, 17.0, 13.0, 13.0, 12.0, 614.0, 13.0, 15.0, 13.0, 13.0, 12.0, 13.0, 11.0]
24
  2023-09-13T20:36:06
  9
  0.99
  kept 27 of 30
  r of mean of kept 0.989
  sd ratio 1.00
  [0.038, 0.041, 0.038, 0.038, 0.037, 0.037, 0.042, 0.035, 0.034, 0.033, 0.033, 0.036, 0.038, 0.039, 0.038, 0.033, -0.001, 0.037, 0.034, 0.033, 0.035, 0.034, 0.036, 0.037, 0.0, 0.033, 0.037, 0.04, -0.0, 0.035]
  [9.0, 10.0, 10.0, 10.0, 13.0, 11.0, 10.0, 11.0, 12.0, 14.0, 12.0, 14.0, 14.0, 13.0, 13.0, 10.0, 10.0, 16.0, 13.0, 11.0, 12.0, 13.0, 10.0, 13.0, 183.0, 13.0, 16.0, 12.0, 12.0, 16.0]
25
  2023-09-13T20:39:38
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/zheng-2026/vpl_fus.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('''- Everything named "reading"''','''- Half-open windows (`window_mean` with `half_open`) and a baseline that ends before the 0.25 s spectral
  window reaches onset (`CLEAN`): variants added after the first verification round, not the paper's.
- Everything named "reading"''')
rep('''import io
import time
''','''import hashlib
import io
import time
''')
rep('''def filter_lfp(x):''','''def lfp_hash(files, name):
    """Shape and MD5 of the whole LFP array of one file, read as a stream."""
    with open_nwb(files, name) as f:
        d = f["acquisition/lfp/data"]
        offset, shape = d.id.get_offset(), d.shape
    n, seen, md5 = shape[0] * shape[1] * 8, 0, hashlib.md5()
    r = fetch(files[name]["urls"][0], headers={"Range": f"bytes={offset}-{offset + n - 1}"}, timeout=600, stream=True)
    for block in r.iter_content(2**20):
        md5.update(block)
        seen += len(block)
    if seen != n:
        raise OSError(f"{name}: {seen} of {n} bytes")
    return shape, md5.hexdigest()


def hash_all(files, names, workers=6):
    with ThreadPoolExecutor(workers) as p:
        return list(p.map(partial(retried, lfp_hash, files), names))


def filter_lfp(x):''')
rep('''def band(power, name, grid=1):''','''def explain_rows(files, row, rows):
    """How well one run can give each deposited trace (rows by samples): best r over the 32 channels for the
    unfiltered run average, for any weighted sum of the 32 channel averages, and for any weighted sum of the trials
    of one channel (least squares, so any subset of trials is covered). For the last, also the channel, the weights
    and the average of the trials whose weight is above half the largest."""
    ev = read_table(files, row.file.replace("_ieeg.nwb", "_events.tsv"))
    raw = load_lfp(files, row.file)
    trials = cut(filter_lfp(raw), ev.onset)
    y = rows - rows.mean(1, keepdims=True)
    y /= np.linalg.norm(y, axis=1, keepdims=True)
    u = cut(raw, ev.onset).mean(0)
    u = u - u.mean(0)
    m = trials.mean(0)
    fits = []
    for x in [m - m.mean(0)] + [trials[:, :, c].T - trials[:, :, c].T.mean(0) for c in range(trials.shape[2])]:
        q, r = np.linalg.qr(x)
        fits.append((np.sqrt(((q.T @ y.T) ** 2).sum(0)), q, r))
    by_trials = np.array([f[0] for f in fits[1:]])
    out = []
    for i in range(len(y)):
        c = int(by_trials[:, i].argmax())
        _, q, r = fits[c + 1]
        w = np.linalg.solve(r, q.T @ y[i])
        keep = w > w.max() / 2
        out.append(dict(unfiltered=float((y[i] @ (u / np.linalg.norm(u, axis=0))).max()), channels=float(fits[0][0][i]),
                        trials=float(by_trials[c, i]), channel=c, weights=w / w[keep].mean(), kept=keep,
                        average=trials[keep][:, :, c].mean(0)))
    return out


def explain_all(files, runs, rows, workers=4):
    with ProcessPoolExecutor(workers) as p:
        return list(p.map(partial(retried, explain_rows, files), [r for _, r in runs.iterrows()], [rows] * len(runs)))


def band(power, name, grid=1):''')
rep('''def percent(power, name, grid=1):
    """Band power as a fraction of change from the mean of the baseline steps (runs by steps)."""
    x = band(power, name, grid)
    return x / x[:, SBASE].mean(1, keepdims=True) - 1''','''def percent(power, name, grid=1, base=SBASE):
    """Band power as a fraction of change from the mean of the baseline steps (runs by steps)."""
    x = band(power, name, grid)
    return x / x[:, base].mean(1, keepdims=True) - 1''')
rep('''def window_mean(x, lo, hi):
    return np.nanmean(x[:, (STEPS >= lo) & (STEPS <= hi)], 1)''','''def window_mean(x, lo, hi, half_open=False):
    """Mean over the steps from lo to hi, both ends included; half_open leaves out the step at hi, so that
    neighbouring windows share no step."""
    return np.nanmean(x[:, (STEPS >= lo - 1e-9) & (STEPS < hi - 1e-9 if half_open else STEPS <= hi + 1e-9)], 1)''')
rep('''STIM = (STEPS >= 0)''','''CLEAN = (STEPS >= -0.5) & (STEPS <= -0.15)    # baseline steps whose 0.25 s spectral window ends before onset
STIM = (STEPS >= 0)''')
rep('''    """Steps (s) where x is above y, and where it is below, at p < 0.05."""
    up, down = [], []
    for j in np.flatnonzero(steps):
        if test(x[:, j], y[:, j]) < 0.05:
            higher = np.median(x[:, j]) > np.median(y[:, j])
''','''    """Steps (s) where x is above y, and where it is below, at p < 0.05. The direction is that of the ranks."""
    up, down = [], []
    for j in np.flatnonzero(steps):
        if test(x[:, j], y[:, j]) < 0.05:
            higher = superiority(x[:, j], y[:, j]) > 0.5
''')
rep('''def steps_that_differ(''','''def chance_of_a_step(x, y, rng, n=200, raised=True):
    """Label permutation. x and y: runs by signals by steps. For n random splits of the pooled runs, whether each
    signal has at least one step at p < 0.05 (with x higher, if raised). Returns the n by signals array."""
    pool, k = np.concatenate([x, y]), len(x)

    def hit(z):
        r = stats.mannwhitneyu(z[:k], z[k:], axis=0)
        return ((r.pvalue < 0.05) & ((r.statistic > k * (len(z) - k) / 2) | (not raised))).any(-1)
    return np.array([hit(rng.permutation(pool)) for _ in range(n)])


def steps_that_differ(''')
a=s.index('def bin_tests('); b=s.index('def first_bin_above(')
s=s[:a]+'''def bin_tests(p, base, lo, hi):
    """20-ms bins from lo to hi (left edges, s) against each unit's baseline rate, two-tailed Mann-Whitney.
    Returns the bins raised and lowered at p < 0.05 and the number of bins. The direction is that of the ranks, as
    the test compares ranks: with few spikes the mean can be above baseline while most units are below it."""
    up, down, n = [], [], 0
    for j in np.flatnonzero((BT >= lo - 1e-9) & (BT < hi - 1e-9)):
        n += 1
        if mw(p[:, j], base) < 0.05:
            (up if superiority(p[:, j], base) > 0.5 else down).append(float(BT[j]))
    return up, down, n


def bin_table(b, s):
    """Every bin of s against the baseline bins b (both units by bins), by three comparisons, one row per bin:
    unpaired, the bin against each unit's mean baseline (the criterion); paired, the same by Wilcoxon signed-rank;
    pooled, the bin against all baseline bins. `sup` is the probability that a bin value exceeds a baseline one,
    and for the paired test the share of the rank sum of units that rise."""
    m = b.mean(1)
    d = s - m[:, None]
    rank = stats.rankdata(np.abs(d), axis=0)
    out = {"mean": s.mean(0), "baseline": np.full(s.shape[1], m.mean())}
    for name, ref in (("unpaired", m), ("pooled", b.ravel())):
        r = stats.mannwhitneyu(s, np.repeat(ref[:, None], s.shape[1], 1), axis=0)
        out[f"sup_{name}"], out[f"p_{name}"] = r.statistic / len(s) / len(ref), r.pvalue
    out["sup_paired"] = np.where(d > 0, rank, np.where(d == 0, rank / 2, 0)).sum(0) / rank.sum(0)
    out["p_paired"] = stats.wilcoxon(d, axis=0).pvalue
    return pd.DataFrame(out)


def raised(table):
    """Number of bins raised, and lowered, at p < 0.05 by each comparison of `bin_table`."""
    return {k: (int(((table[f"p_{k}"] < .05) & (table[f"sup_{k}"] > .5)).sum()), int(((table[f"p_{k}"] < .05) & (table[f"sup_{k}"] < .5)).sum()))
            for k in ("unpaired", "paired", "pooled")}


'''+s[b:]
open(p,'w').write(s)
E
cat > $TMPDIR/dev/c.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,'entries/zheng-2026')
import numpy as np,vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
if __name__=='__main__':
    files,info,runs,R,books=pickle.load(open(D+'d.pkl','rb'))
    f2=books["Figure2"]
    dep={"FUS":v.num(f2["Figure2d"][18:59]),"no FUS":v.num(f2["Figure2d"][1:16]),"tactile":v.num(f2["Figure2c"]),"insula":v.num(books["Figure6"]["Figure6b"])}
    t=time.time(); E=v.explain_all(files,runs,np.vstack(list(dep.values()))); print(time.time()-t)
    pickle.dump((dep,E),open(D+'E.pkl','wb'))
E
time OPENBLAS_NUM_THREADS=1 executed/zheng-2026/.venv/bin/python $TMPDIR/dev/c.py
```

```
22.530364990234375

real	0m23.752s
user	0m19.936s
sys	0m8.911s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/o.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/zheng-2026')
import numpy as np
from scipy import stats
import vpl_fus as v
D=os.environ['TMPDIR']+'/dev/'
files,info,runs,R,books=pickle.load(open(D+'d.pkl','rb')); dep,E=pickle.load(open(D+'E.pkl','rb'))
C={};k=0
for g,x in dep.items():
    C[g]=[]
    for i in range(len(x)):
        r=[e[k]['trials'] for e in E]; b=int(np.argmax(r)); e=E[b][k]; k+=1
        if r[b]>.95: C[g].append((i,b,e)); 
        if r[b]>.95: print(g,i,b,runs.start[b],runs.group[b],e['channel']+1,round(r[b],3),f"{e['kept'].sum()}/{len(e['kept'])}",'r avg %.3f'%np.corrcoef(e['average'],x[i])[0,1],'maxabs w dropped %.3f'%(abs(e['weights'][~e['kept']]).max() if (~e['kept']).any() else 0),'kept range %.2f-%.2f'%(e['weights'][e['kept']].min(),e['weights'][e['kept']].max()))
T={g:np.array([e['average'] for *_,e in q]) for g,q in C.items() if q}; T['no FUS']=dep['no FUS']; print({k:len(x) for k,x in T.items()})
z=lambda g,w=.5:np.array([v.valley_peak(v.zscore(x),w)[0] for x in T[g]])
F=z('FUS')
for w in (.05,.5):
    t=z('tactile',w); print('2e/f',w,t.mean(0),F.mean(0),[round(v.mw(t[:,j],F[:,j]),4) for j in range(3)])
I=z('insula'); print('6',I.mean(0),[round(v.mw(I[:,j],F[:,j]),4) for j in range(3)],[round(v.superiority(F[:,j],I[:,j]),3) for j in range(3)],'2d',v.mw(F[:,0],np.array([v.valley_peak(v.zscore(x))[0,0] for x in dep['no FUS']])), 'lat med',np.median(F[:,1]))
P={k:v.evoked_power(x) for k,x in T.items()}
for nm,fn in (('pct',v.percent),('all',v.share_all)):
    print(nm,{b:v.steps_that_differ(fn(P['FUS'],b),fn(P['no FUS'],b)) for b in v.BANDS})
    print(nm,'tac',{b:[len(q) for q in v.steps_that_differ(fn(P['FUS'],b),fn(P['tactile'],b))] for b in v.BANDS})
    print(' e>l',{b:v.window_mean(fn(P['FUS'],b),0,.25).mean()>v.window_mean(fn(P['FUS'],b),.25,.5).mean() for b in ('delta','theta','alpha')})
q=(P['FUS']/P['FUS'][:,:,v.SBASE].mean(2,keepdims=True)-1).mean(0)[1:][:,v.STIM]; print('peak Hz',np.unravel_index(q.argmax(),q.shape)[0]+1)
for b in list(v.BANDS)[1:]:
    s=lambda g,w,h:v.window_mean(v.share_all(P[g],b),*w,h)
    for h in (False,True): print(b,h,[f"{v.mw(s('FUS',w,h),s('no FUS',w,h)):.2g}{'+' if v.superiority(s('FUS',w,h),s('no FUS',w,h))>.5 else '-'}" for w in v.WINDOWS.values()],'6b',[round(v.mw(s('insula',w,h),s('insula',(-.5,0),h)),4) for w in list(v.WINDOWS.values())[1:]])
print('6b step',{b:[round(v.mw(v.window_mean(v.share_step(P['insula'],b),*w),v.window_mean(v.share_step(P['insula'],b),-.5,0)),3) for w in ((0,.25),(.25,.5))] for b in('delta','theta')})
E
executed/zheng-2026/.venv/bin/python $TMPDIR/dev/o.py
```

```
FUS 0 3 2022-12-15T21:54:34 FUS 32 0.991 5/5 r avg 0.991 maxabs w dropped 0.000 kept range 0.97-1.03
FUS 1 4 2022-12-15T22:42:59 FUS 17 0.978 24/25 r avg 0.975 maxabs w dropped 0.026 kept range 0.81-1.18
FUS 3 7 2023-03-29T21:25:52 FUS 25 0.995 30/30 r avg 0.995 maxabs w dropped 0.000 kept range 0.89-1.08
FUS 4 8 2023-03-29T22:27:28 FUS 27 0.996 30/30 r avg 0.996 maxabs w dropped 0.000 kept range 0.94-1.07
FUS 6 12 2023-05-22T20:40:26 FUS 18 0.996 25/25 r avg 0.995 maxabs w dropped 0.000 kept range 0.93-1.07
FUS 12 13 2023-05-22T21:28:42 FUS 20 0.996 25/25 r avg 0.996 maxabs w dropped 0.000 kept range 0.93-1.05
FUS 13 14 2023-05-22T21:32:07 FUS 20 0.997 25/25 r avg 0.997 maxabs w dropped 0.000 kept range 0.91-1.11
FUS 14 15 2023-05-22T21:35:11 FUS 22 0.995 23/25 r avg 0.995 maxabs w dropped 0.023 kept range 0.93-1.04
FUS 15 16 2023-05-22T21:42:21 FUS 20 0.997 49/50 r avg 0.996 maxabs w dropped 0.048 kept range 0.86-1.14
FUS 17 17 2023-05-22T22:30:47 FUS 20 0.996 30/30 r avg 0.996 maxabs w dropped 0.000 kept range 0.94-1.08
FUS 18 21 2023-05-22T23:04:50 FUS 20 0.997 28/30 r avg 0.997 maxabs w dropped 0.008 kept range 0.94-1.10
FUS 20 22 2023-05-22T23:17:12 FUS 17 0.995 28/30 r avg 0.994 maxabs w dropped 0.031 kept range 0.94-1.06
FUS 23 23 2023-09-13T20:30:43 FUS 10 0.982 28/30 r avg 0.982 maxabs w dropped 0.015 kept range 0.94-1.08
FUS 24 24 2023-09-13T20:36:06 FUS 9 0.99 27/30 r avg 0.989 maxabs w dropped 0.035 kept range 0.90-1.15
FUS 25 25 2023-09-13T20:39:38 FUS 15 0.994 28/30 r avg 0.994 maxabs w dropped 0.027 kept range 0.93-1.10
FUS 26 26 2023-09-13T20:43:26 FUS 13 0.995 27/30 r avg 0.994 maxabs w dropped 0.044 kept range 0.89-1.09
FUS 27 27 2023-09-13T20:47:13 FUS 13 0.995 27/30 r avg 0.995 maxabs w dropped 0.082 kept range 0.93-1.16
FUS 28 28 2023-09-13T20:51:06 FUS 5 0.991 28/30 r avg 0.991 maxabs w dropped 0.044 kept range 0.92-1.12
FUS 29 29 2023-09-13T20:54:51 FUS 11 0.991 29/30 r avg 0.990 maxabs w dropped 0.039 kept range 0.85-1.23
FUS 30 30 2023-09-1
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/g2.py <<'E'
import sys,pickle,os
sys.path.insert(0,'entries/zheng-2026')
import numpy as np
from scipy import optimize
exec(open(os.environ['TMPDIR']+'/dev/gam.py').read().split("lo,hi=")[0].replace("print(q)",""))
fine=np.arange(0,44,.01)
for cl in (-3,0):
  lo,hi=[0,1,.3,cl,5,.3],[3,25,30,3,44,30]
  for c,n in ((1,'VPL'),(2,'ins')):
    for tm in (99,31):
      t,y=q[:,0],q[:,c]; m=t<tm; S=[]
      for a in (.2,.4):
       for p1 in (4,8,12,16):
        for b1 in (1,3,8):
         for cc in ((-.5,.3) if cl<0 else (.1,.5)):
          for p2 in (14,20,28):
            try: par,_=optimize.curve_fit(dg,t[m],y[m],p0=(a,p1,b1,cc,p2,3),bounds=(lo,hi),maxfev=3000)
            except RuntimeError: continue
            f=dg(fine,*par); S.append((np.std(y[m]-dg(t[m],*par)),fine[f.argmax()],f.max(),*par))
      S=np.array(S);S=S[S[:,0].argsort()]
      u,k=np.unique(S.round(3)[:,:3],axis=0,return_counts=True); print('c>=',cl,n,'t<',tm,len(S),np.c_[u,k][:4].tolist(),S[0].round(2))
E
time executed/zheng-2026/.venv/bin/python $TMPDIR/dev/g2.py; grep -n -i "gamma" paper/*.txt | cut -c1-500 | head -20; grep -n -i -E "reject|exclud|artifact|artefact|noisy" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit1.py <<'E'
import nbformat
p='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=nbformat.read(p,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b,n=1):
    s=C[i]['source']; assert s.count(a)==n,(i,a[:70],s.count(a)); C[i]['source']=s.replace(a,b)
rep('c001','import time\nimport warnings','import os\nimport time\nimport warnings')
rep('c001','import matplotlib.pyplot as plt','os.environ["OPENBLAS_NUM_THREADS"] = "1"      # many small fits run in parallel processes\n\nimport matplotlib.pyplot as plt')
C['c007']['source']='''pairs = info[info.duplicated(["start", "samples"], keep=False)].sort_values(["start", "ses"])
pairs[["shape", "lfp_md5"]] = v.hash_all(files, pairs.file)
rows = []
for (start, n), g in pairs.groupby(["start", "samples"]):
    rows.append(dict(sub=g["sub"].iloc[0], start=start, samples=n, **{s: r for s, r in zip(g.ses, "run-" + g.run)},
                     shapes=" ".join(sorted({f"{a}x{b}" for a, b in g["shape"]})), lfp_md5=" ".join(sorted(set(g.lfp_md5))), identical=g.lfp_md5.nunique() == 1))
dup = pd.DataFrame(rows)
print("MD5 of the whole LFP array (all samples, all channels) of both files; one value means the arrays are identical")
print(dup.to_string(index=False))
print(f"\\n{len(dup)} recordings are deposited twice, in ses-ieeg01 and ses-ieeg02; {int(dup.identical.sum())} have an identical LFP array "
      f"in both. {int((dup['ses-ieeg01'] != dup['ses-ieeg02']).sum())} have different run numbers.")
only = info[info.ses.isin(["ses-ieeg01", "ses-ieeg02"]) & ~info.start.isin(dup.start)]
print("In one of the two sessions only:", only.groupby(["sub", "ses"]).size().to_dict())'''
C['c013']['source']+='''

# Every deposited trace against every run again: unfiltered average, weighted sums of channels, weighted sums of trials.
order = [(k, i) for k, x in dep.items() for i in range(len(x))]
explained = v.explain_all(files, runs, np.vstack(list(dep.values())))
rec, KEPT = [], {k: {} for k in dep}
for n, (k, i) in enumerate(order):
    r = np.array([e[n]["trials"] for e in explained])
    b = int(r.argmax())
    e = explained[b][n]
    rec.append(dict(traces=k, row=i, matched=bool(match[k].matched[i]), average=match[k].r[i], unfiltered=max(q[n]["unfiltered"] for q in explained),
                    channels=max(q[n]["channels"] for q in explained), trials=r[b], next_run=np.sort(r)[-2], run=b, channel=e["channel"] + 1,
                    kept=f"{e['kept'].sum()}/{len(e['kept'])}", left_out=(np.flatnonzero(~e["kept"]) + 1).tolist(), r_kept=np.corrcoef(e["average"], dep[k][i])[0, 1],
                    w_kept=f"{e['weights'][e['kept']].min():.2f}-{e['weights'][e['kept']].max():.2f}",
                    w_left_out=round(float(np.abs(e["weights"][~e["kept"]]).max()), 2) if (~e["kept"]).any() else np.nan))
    if r[b] > .95:
        KEPT[k][i] = (b, e["channel"], e["average"])
ex = pd.DataFrame(rec)
ex["identified"] = ex.trials > .95'''
C['c014']['source']+='''

print("\\nBest r over all runs of each deposited trace with (average) a run average, filtered; (unfiltered) the same without filters; (channels) any weighted sum")
print("of the 32 channel averages of a run; (trials) any weighted sum of the trials of one channel. run to w_left_out describe the last: trials with a weight")
print("above half the largest are kept, r_kept is for their plain mean, and weights are relative to the mean weight of the kept trials.")
print("\\nRows not matched by a run average, except those without FUS:")
print(ex[~ex.matched & (ex.traces != "no FUS")].drop(columns=["matched"]).round(3).to_string(index=False))
ref = ex[ex.traces == "no FUS"]
print("\\nReference, the 15 rows without FUS, which are not in the dataset: at most", ref[["average", "unfiltered", "channels", "trials"]].max().round(3).to_dict())
hit = ex[ex.identified]
print("Rows identified by trials (r above 0.95):", hit.groupby("traces").size().to_dict(), "; lowest r", round(hit.trials.min(), 3), "; highest r of the others",
      round(ex[~ex.identified].trials.max(), 3), "; highest r with a second run", round(hit.next_run.max(), 3))
print("  all matched rows among them:", bool(ex[ex.matched].identified.all()), "; distinct runs", hit.run.nunique(), "; same condition", all(runs.group[r] == t for r, t in zip(hit.run, hit.traces)))
print("  rows with trials left out:", int(hit.w_left_out.notna().sum()), "of", len(hit), "; largest weight of a trial left out", hit.w_left_out.max(), "; r of the plain mean of the kept trials",
      round(hit.r_kept.min(), 3), "to", round(hit.r_kept.max(), 3))
for k in ("FUS", "tactile"):
    h = hit[hit.traces == k].sort_values("row")
    s = runs.start[h.run].reset_index(drop=True)
    u = runs["sub"][h.run].reset_index(drop=True)
    print(f"  {k} rows in order of recording: {bool(s.is_monotonic_increasing)}; within each subject {all(s[u == q].is_monotonic_increasing for q in u.unique())}; subjects in row order {list(dict.fromkeys(u))}")
print("  FUS runs of the dataset used by no row:", (31 - hit[hit.traces == "FUS"].run.nunique()), "; FUS rows with no run:", int((~ex[ex.traces == "FUS"].identified).sum()))'''
C['c014']['metadata']['tags']=['claim:source-data-trace-link']
rep('c019','''for s in "AB":
    tr[s]["no FUS"]''','''tr["C"] = {k: np.array([x for _, _, x in KEPT[k].values()]) for k in A}
who = {s: {k: [r for r, *_ in p] for k, p in P.items()} for s, P in (("A", A), ("B", B), ("C", {k: list(KEPT[k].values()) for k in A}))}
def subject(s, g, sub):
    return np.array([runs["sub"][r] == sub for r in who[s][g]])
for s in "ABC":
    tr[s]["no FUS"]''')
rep('c021','''print("channels of this run with''','''j = who["C"]["FUS"].index(i)
q = np.nanmax((pw["evoked", "C"]["FUS"][j] / pw["evoked", "C"]["FUS"][j][:, v.SBASE].mean(1, keepdims=True) - 1)[12:31][:, STIM])
row = ex[(ex.traces == "FUS") & (ex.run == i) & ex.identified].iloc[0]
print(f"the paper's trace of this run (row {row.row}, channel {row.channel}) leaves out trials {row.left_out}; without them the largest rise is {q:.1f} times baseline")
print("channels of this run with''')
# fig2e
rep('c023','''        for zname in ("run average", "single trials"):''','''        for zname in ("run average", "single trials") if sname != "C" else ("run average",):''')
rep('c023','''                            vals = []
                            for r, ch in pairs[g]:''','''                            vals = [v.valley_peak(v.zscore(x), w, ordered)[0] for x in tr["C"][g]] if sname == "C" else []
                            for r, ch in pairs[g] if sname != "C" else ():''')
rep('c023','tab = amplitude_table({"A": A}, n_channels=(1, 3, 5)) + amplitude_table({"B": B})','tab = amplitude_table({"C": None, "B": B}) + amplitude_table({"A": A}, n_channels=(1, 3, 5))')
rep('c023','''main = tab[0]
print("\\nAdopted (first row): tactile %.2f, FUS %.2f, p = %.4f" % (main["tactile"], main["FUS"], main["p"]))
for s in ("sub-01", "sub-02"):
    a, b = [main["q"][g][[runs["sub"][r] == s for r, _ in A[g]], 0] for g in ("tactile", "FUS")]
    print(f"  {s}: tactile {a.mean():.2f} (n = {len(a)}), FUS {b.mean():.2f} (n = {len(b)}), p = {mw(a, b):.3f}")
''','''def pick(runset, window):
    return next(x for x in tab if (x["runs"], x["z"], x["channels"], x["tactile_window_ms"], x["peak"]) == (runset, "run average", 1, window, "after valley"))
print("\\nBoth tactile windows in every run set (run average, one channel, peak after valley):")
for s in "CBA":
    print(f"  set {s}:", "; ".join(f"0-{w} ms tactile {pick(s, w)['tactile']:.2f}, FUS {pick(s, w)['FUS']:.2f}, p = {pick(s, w)['p']:.4f}" for w in (500, 50)))
print("Adopted: set C, 0-500 ms")
main = pick("A", 50)
for w in (500, 50):
    for s in ("sub-01", "sub-02"):
        a, b = [pick("A", w)["q"][g][subject("A", g, s), 0] for g in ("tactile", "FUS")]
        print(f"  set A, 0-{w} ms, {s}: tactile {a.mean():.2f} (n = {len(a)}), FUS {b.mean():.2f} (n = {len(b)}), p = {mw(a, b):.3f}")
''')
rep('c023','print("  other tactile windows:"','print("  set A, other tactile windows:"')
# fig2f
rep('c026','print("\\nAdopted reading (first row), tactile runs, valley and peak in ms:")','print("\\nTactile runs of set A, 0-50 ms, valley and peak in ms:")')
rep('c026','''main["q"][g][[runs["sub"][r] == s for r, _ in A[g]], 1:]''','''main["q"][g][subject("A", g, s), 1:]''')
rep('c030','for s in ("A", "B", "D"):','for s in ("C", "A", "B", "D"):')
rep('c033','for s in ("A", "B", "D"):','for s in ("C", "A", "B", "D"):')
rep('c033','''        P = {"A": A, "B": B}[s]["FUS"]
''','')
rep('c033','''            k = [runs["sub"][r] == sub for r, _ in P]
''','''            k = subject(s, "FUS", sub)
''')
# fig3 low
rep('c036','for s in ("B", "A", "D"):','for s in ("C", "B", "A", "D"):')
rep('c036','P4 = {k: v.evoked_power(tr["B"][k], 250)','P4 = {k: v.evoked_power(tr["C"][k], 250)')
rep('c036','"  set B, percent change, 4-Hz grid "','"  set C, percent change, 4-Hz grid "')
rep('c036','"\\nSteps, set B, percent change:"','''"  set C, percent change, baseline steps that end before onset ", {b: len(v.steps_that_differ(v.percent(pw["evoked", "C"]["FUS"], b, base=v.CLEAN), v.percent(pw["evoked", "C"]["no FUS"], b, base=v.CLEAN))[0]) for b in v.BANDS})
print("\\nSteps, set C, percent change:"''')
rep('c036','pw["evoked", "B"]["FUS"], b), v.percent(pw["evoked", "B"]["no FUS"], b))[0] for b in LOW})','pw["evoked", "C"]["FUS"], b), v.percent(pw["evoked", "C"]["no FUS"], b))[0] for b in LOW})')
rep('c036','"Mean change at 100 ms (times baseline), set B, FUS and no FUS:", {b: [round(float(v.percent(pw["evoked", "B"]','"Mean change at 100 ms (times baseline), set C, FUS and no FUS:", {b: [round(float(v.percent(pw["evoked", "C"]')
rep('c036','for key in (("evoked", "B"),','for key in (("evoked", "C"), ("evoked", "B"),')
a=C['c036']['source'].index('print("\\nBy subject'); C['c036']['source']=C['c036']['source'][:a]+'''print("\\nBy subject, set C, percent change:")
for sub in ("sub-01", "sub-02"):
    k = subject("C", "FUS", sub)
    print("  ", sub, sum(k), "runs", {b: len(v.steps_that_differ(v.percent(pw["evoked", "C"]["FUS"][k], b), v.percent(pw["evoked", "C"]["no FUS"], b))[0]) for b in LOW}, spectral_peak(pw["evoked", "C"]["FUS"][k]))
def chance(claim, groups, bands, raised, n=200):
    """How often random labels give each band, and all bands, at least one significant step in 0 to 500 ms: five seeds."""
    x, y = [np.stack([v.percent(pw["evoked", "C"][g], b)[:, STIM] for b in bands], 1) for g in groups]
    h = [v.chance_of_a_step(x, y, np.random.default_rng(zlib.crc32(claim) + k), n, raised) for k in (0, 1000, 2000, 3000, 4000)]
    print(f"Chance level, set C, percent change, group labels shuffled {n} times: at least one step, by band", dict(zip(bands, np.mean(h, (0, 1)).round(3).tolist())),
          "; in all of them", [round(float(q.all(1).mean()), 3) for q in h], "under the five seeds")
print()
chance(b"zheng-2026/fig3-low-frequency-power-increase", ("FUS", "no FUS"), LOW, True)'''
rep('c038','pw["evoked", "B"]','pw["evoked", "C"]')
rep('c040','for s in ("B", "A", "D"):','for s in ("C", "B", "A", "D"):')
rep('c040','print("\\nMedian change (times baseline) at each step, set B,','''Q = pw["evoked", "C"]
print("  set C, percent change, baseline steps that end before onset ", {b: " | ".join(str(x) for x in v.steps_that_differ(v.percent(Q["FUS"], b, base=v.CLEAN), v.percent(Q["no FUS"], b, base=v.CLEAN))) for b in ("beta", "gamma")})
print("\\nMedian change (times baseline) at each step, set C,''')
s=C['c040']['source'].replace('pw["evoked", "B"]','Q').replace('p at each step, set B, gamma:", [round','p at each step, set C, gamma:", [round'); C['c040']['source']=s
rep('c043','for key in (("evoked", "A"),','for key in (("evoked", "C"), ("evoked", "A"),')
# figs4
rep('c046','for s in ("B", "A", "D"):','for s in ("C", "B", "A", "D"):')
rep('c046','sheets = dict(','''print("\\nThe same without shared steps at the window edges (half-open windows), and with the baseline cut to steps whose spectral window ends before onset:")
HALF = {w: lambda x, w=w: v.window_mean(x, *v.WINDOWS[w], half_open=True) for w in v.WINDOWS}
CUT = HALF | {"1 baseline": lambda x: x[:, v.CLEAN].mean(1)}
for s in ("C", "B", "A"):
    for label, W in (("half-open windows", HALF), ("half-open, baseline cut", CUT)):
        s4(lambda b, w: [W[w](v.share_all(pw["evoked", s][g], b)) for g in ("FUS", "no FUS")], f"set {s}, share of all steps (b), {label}")
sheets = dict(''')
rep('c046','np.median(x) > np.median(y)','v.superiority(x, y) > .5')
rep('c049','for key in (("evoked", "B"),','for key in (("evoked", "C"), ("evoked", "B"),')
C['c049']['source']+='''
chance(b"zheng-2026/fig3-tactile-fus-temporal-patterns", ("FUS", "tactile"), list(v.BANDS)[1:], False)'''
rep('c052','for key in (("evoked", "B"),','for key in (("evoked", "C"), ("evoked", "B"),')
rep('c052','if key == ("evoked", "B"):','if key == ("evoked", "C"):')
C['c052']['source']+='''
print("Without shared steps at the window edges, share of all steps:")
for s in ("C", "B", "A"):
    for label, W in (("half-open windows", HALF), ("half-open, baseline cut", CUT)):
        d = {b: " ".join(f"{mw(W[w](x), W['1 baseline'](x)):.4f}" for w in list(W)[1:]) for b in ("delta", "theta") for x in [v.share_all(pw["evoked", s]["insula"], b)]}
        print(f"  evoked set {s}, {label:24s}", d)'''
# fig6 tables
rep('c055','for s, P in (("B", B), ("A", A)):','for s in "CBA":')
rep('c055','q = {g: np.array([v.valley_peak(v.zscore(R[r]["mean"][:, c]), .5, ordered)[0, col] for r, c in P[g]]) for g in ("insula", "FUS")}','q = {g: np.array([v.valley_peak(v.zscore(x), .5, ordered)[0, col] for x in tr[s][g]]) for g in ("insula", "FUS")}')
a=C['c055']['source'].index('k = [i for i, (r, _)'); C['c055']['source']=C['c055']['source'][:a]+'''print("On the day of the insula runs (sub-02, 2023-05-22) against all insula runs:")
for s in "CBA":
    q = {g: np.array([v.valley_peak(v.zscore(x))[0, 1] for x in tr[s][g]]) for g in ("insula", "FUS")}
    k = np.array([runs.start[r].startswith("2023-05-22") for r in who[s]["FUS"]])
    print(f"  set {s}: thalamus {q['FUS'][k].mean():.1f} ms (n = {k.sum()}) {q['FUS'][k].tolist()}, insula {q['insula'].mean():.1f} ms, p = {mw(q['FUS'][k], q['insula']):.3f}; thalamus on other days {q['FUS'][~k].mean():.1f} ms")'''
rep('c058','insula against thalamus runs, set B:','insula against thalamus runs, set C:')
rep('c058',"pw['evoked', 'B'][g]","pw['evoked', 'C'][g]")
rep('c081','for s, P in (("A", A), ("B", B)):','for s in "CBA":')
rep('c081','q = np.array([v.valley_peak(v.zscore(R[r]["mean"][:, c]))[0, 1] for r, c in P["FUS"]])','q = np.array([v.valley_peak(v.zscore(x))[0, 1] for x in tr[s]["FUS"]])')
rep('c081',"np.median(q[[runs['sub'][r] == sub for r, _ in P[\"FUS\"]]])",'np.median(q[subject(s, "FUS", sub)])')
# fig4
C['c065']['source']+='''
totals = [np.round(rate4[w] * width * trials4).sum(0) for w in (on, bs)]
p4 = np.array([stats.binomtest(int(a), int(a + b), on.sum() / (on.sum() + bs.sum())).pvalue if a + b else 1 for a, b in zip(*totals)])
up = (p4 < .05) & (rate4[on].mean(0) > mu)
print(f"units with no spike in the 250 ms baseline: {int((totals[1] == 0).sum())} of {len(unit)}; units whose bound (mean + 1.96 SD) is below the rate of one spike in a bin: {int((bounds['mean + 1.96 SD'] < rate4[rate4 > 0].min()).sum())}")
print(f"a stricter check, spikes of the 500 ms against those of the baseline (two-sided binomial test, p < 0.05): {int(up.sum())} of {len(unit)} units, {len(set(chan[up]))} of {len(set(chan))} channels")'''
# fig5ab, 6j
C['c069']['source']+='''
print("\\nTactile units, every bin from 0 to 600 ms against the 250 ms baseline. sup: probability that a unit in the bin exceeds baseline (0.5 is none); the direction of a test is that of sup.")
bb = (v.BT >= -.25 - 1e-9) & (v.BT < -1e-9)
t5 = v.bin_table(P20["tactile"][:, bb], P20["tactile"][:, 50:80])
t5.insert(0, "ms", (v.BT[50:80] * 1000).round().astype(int))
print(t5.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("bins raised and lowered, 0-100 ms, 100-500 ms, 500-600 ms:", [v.raised(t5[a:b]) for a, b in ((0, 5), (5, 25), (25, 30))])'''
C['c084']['source']='''j6 = v.num(books["Figure6"]["Figure6j"][1:])
print("units by bins:", j6.shape, "; values are counts", bool((j6 == j6.round()).all()), "; total per unit", j6.sum(1).astype(int).tolist())
SEED = zlib.crc32(b"zheng-2026/fig6j-insula-fus-spiking")
for nm, lo in (("250 ms", -.25), ("500 ms", -.5)):
    bb = np.flatnonzero((v.BT >= lo - 1e-9) & (v.BT < -1e-9))
    t6 = v.bin_table(j6[:, bb], j6[:, 50:75])
    base, m = j6[:, bb].mean(1), j6[:, 50:75].mean(1)
    print(f"\\nbaseline {nm} ({len(bb)} bins): bins (raised, lowered) of 25 at p < 0.05: {v.raised(t6)}")
    print(f"   mean count per bin {m.mean():.2f} during FUS, {base.mean():.2f} before; Mann-Whitney p = {mw(m, base):.3f}, sup {v.superiority(m, base):.3f}; paired Wilcoxon p = {stats.wilcoxon(m, base).pvalue:.4f}; "
          f"higher in {int((m > base).sum())} of {len(m)} units")
    if lo == -.25:
        t6.insert(0, "ms", (v.BT[50:75] * 1000).round().astype(int))
        print(t6.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
        x = j6[:, bb[0]:75]
        print("Null: each unit's bins shuffled over baseline and stimulation, 100 times under each of five seeds (the claim's, +1000 to +4000)")
        for k in ("unpaired", "paired", "pooled"):
            pass
        null = []
        for s in (0, 1000, 2000, 3000, 4000):
            g = np.random.default_rng(SEED + s)
            for _ in range(100):
                y = g.permuted(x, axis=1)
                null.append([q for pair in v.raised(v.bin_table(y[:, :len(bb)], y[:, len(bb):])).values() for q in pair])
        null = np.array(null).reshape(5, 100, 3, 2)
        for i, k in enumerate(("unpaired", "paired", "pooled")):
            up, seen = null[:, :, i, 0], v.raised(t6)[k][0]
            print(f"   {k:8s}: raised bins in the null, mean {up.mean():.2f}, more than one in {(up > 1).mean():.1%}; as many as observed ({seen}) in {(up >= seen).mean():.1%} "
                  f"(by seed {(up >= seen).mean(1).tolist()}); lowered bins in the null, mean {null[:, :, i, 1].mean():.2f}")'''
C['c084']['source']=C['c084']['source'].replace('''        for k in ("unpaired", "paired", "pooled"):
            pass
''','')
# fig1d
s=C['c087']['source']
rep('c087','''fine = np.arange(0, 44, .01)
''','''fine = np.arange(0, 44, .01)
LOWER, UPPER = [0, 1, .3, -3, 5, .3], [3, 25, 30, 3, 44, 30]
def fit_all(t, y, undershoot):
    """Fits from 144 starting points, best first: residual SD, time and height of the peak, parameters. undershoot: the second gamma can only subtract."""
    low, out = [0, 1, .3, 0 if undershoot else -3, 5, .3], []
    for a in (.2, .4):
        for p1 in (4, 8, 12, 16):
            for b1 in (1, 3, 8):
                for c in ((.1, .5) if undershoot else (-.5, .3)):
                    for p2 in (14, 20, 28):
                        try:
                            par, _ = optimize.curve_fit(double_gamma, t, y, p0=(a, p1, b1, c, p2, 3), bounds=(low, UPPER), maxfev=3000)
                        except RuntimeError:
                            continue
                        f = double_gamma(fine, *par)
                        out.append((np.std(y - double_gamma(t, *par)), fine[f.argmax()], f.max(), *par))
    out = np.array(out)
    return out[out[:, 0].argsort()]
''')
rep('c087','''    par, _ = optimize.curve_fit(double_gamma, t, y, p0=(.3, 8, 3, .3, 28, 4), bounds=([0, 1, .3, -3, 5, .3], [3, 25, 30, 3, 44, 30]), maxfev=20000)
''','''    fits = fit_all(t, y, False)
    par = fits[0, 3:]
''')
rep('c087','''print("VPL larger:"''','''    FITS[region] = (t, y, fits, fit_all(t, y, True))
    for name, S in (("second gamma of either sign", FITS[region][2]), ("second gamma subtracts only", FITS[region][3])):
        found = pd.DataFrame(S[:, :3].round(3), columns=["residual_SD", "peak_s", "peak_%"]).value_counts(sort=False).reset_index(name="starts").head(4)
        print(f"   {name}: {len(S)} fits converged; best four solutions (residual SD, peak time in s, peak in %, starts):", found.values.tolist())
        print("      parameters of the best (a, p1, b1, c, p2, b2):", S[0, 3:].round(2).tolist())
print("bounds of the parameters:", LOWER, UPPER, "(lower bound of c is 0 where the second gamma only subtracts)")
print("VPL larger:"''')
rep('c087','res = {}\n','res, FITS = {}, {}\n')
fig=nbformat.v4.new_code_cell('''fig, ax = plt.subplots(1, 2, figsize=(11, 3.4), sharey=True)
for a, (region, (t, y, S, _)) in zip(ax, FITS.items()):
    other = S[S[:, 0] > S[0, 0] + .002][0]
    a.plot(t, y, "o", ms=5, color="0.25", label="mean time course")
    a.plot(fine, double_gamma(fine, *S[0, 3:]), color="#257de0", lw=1.8, label=f"best fit, peak {S[0, 1]:.1f} s")
    a.plot(fine, double_gamma(fine, *other[3:]), color="#f47230", lw=1.4, ls="--", label=f"next solution, peak {other[1]:.1f} s")
    a.set(title=region, xlabel="Time from FUS onset (s)", xlim=(-7, 45))
    a.legend(fontsize=8)
    print(f"{region}: time course {y.min():.3f} to {y.max():.3f}%; residual SD {S[0, 0]:.3f} (best) and {other[0]:.3f} (next)")
ax[0].set_ylabel("BOLD change (%)")
fig.tight_layout()
plt.show()'''); fig['id']='c087b'; fig['metadata']['tags']=[]
i=[c['id'] for c in nb.cells].index('c087'); nb.cells.insert(i+1,fig)
nbformat.write(nb,p)
E
cp entries/zheng-2026/reproduce_zheng_2026.ipynb $TMPDIR/dev/orig.ipynb
python3 $TMPDIR/dev/edit1.py && python tools/entry.py check entries/zheng-2026; cat > $TMPDIR/dev/dump.py <<'E'
import json,os
nb=json.load(open('executed/zheng-2026/reproduce_zheng_2026.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print(f"\n######## {c['id']} {c['metadata'].get('tags')}")
    for x in c['outputs']: print(''.join(x.get('text',x.get('data',{}).get('text/plain',x.get('traceback','')))),end='')
E
time python tools/entry.py run entries/zheng-2026 2>&1 | tail -30; date -u
```

```
0 error(s)

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/zheng-2026/.venv/lib/python3.13/site-packages/pandas/core/frame.py:4647[39m, in [36mDataFrame.__setitem__[39m[34m(self, key, value)[39m
[32m   4643[39m 
[32m   4644[39m         [38;5;28;01mif[39;00m isinstance(key, DataFrame) [38;5;28;01mor[39;00m getattr(key, [33m"ndim"[39m, [38;5;28;01mNone[39;00m) == [32m2[39m:
[32m   4645[39m             self._setitem_frame(key, value)
[32m   4646[39m         [38;5;28;01melif[39;00m isinstance(key, (Series, np.ndarray, list, Index)):
[32m-> [39m[32m4647[39m             self._setitem_array(key, value)
[32m   4648[39m         [38;5;28;01melif[39;00m isinstance(value, DataFrame):
[32m   4649[39m             self._set_item_frame_value(key, value)
[32m   4650[39m         elif (

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/zheng-2026/.venv/lib/python3.13/site-packages/pandas/core/frame.py:4697[39m, in [36mDataFrame._setitem_array[39m[34m(self, key, value)[39m
[32m   4693[39m 
[32m   4694[39m         [38;5;28;01melif[39;00m isinstance(value, np.ndarray) [38;5;28;01mand[39;00m value.ndim == [32m2[39m:
[32m   4695[39m             self._iset_not_inplace(key, value)
[32m   4696[39m 
[32m-> [39m[32m4697[39m         [38;5;28;01melif[39;00m np.ndim(value) > [32m1[39m:
[32m   4698[39m             [38;5;66;03m# list of lists[39;00m
[32m   4699[39m             value = DataFrame(value).values
[... 16 more lines not kept]
```

**Agent**

I'll fix that, then debug with a runner that carries on past errors, so one pass shows all of them.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/zheng-2026/reproduce_zheng_2026.ipynb'
import nbformat
nb=nbformat.read(p,4)
for c in nb.cells:
    if c['id']=='c007':
        c['source']=c['source'].replace('pairs[["shape", "lfp_md5"]] = v.hash_all(files, pairs.file)','pairs["shape"], pairs["lfp_md5"] = zip(*v.hash_all(files, pairs.file))')
nbformat.write(nb,p)
E
cat > $TMPDIR/dev/run.sh <<'E'
cd entries/zheng-2026 && ../../executed/zheng-2026/.venv/bin/python -m nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.record_timing=True --output-dir $TMPDIR/dev/exec reproduce_zheng_2026.ipynb 2>&1 | tail -3
E
time bash $TMPDIR/dev/run.sh
sed "s#executed/zheng-2026/repro#'+os.environ['TMPDIR']+'/dev/exec/repro#" $TMPDIR/dev/dump.py > $TMPDIR/dev/dump2.py
python3 $TMPDIR/dev/dump2.py > $TMPDIR/dev/out2.txt; grep -n -i "error" $TMPDIR/dev/out2.txt | head -20
python3 - <<'E'
import json,os,datetime as d
nb=json.load(open(os.environ['TMPDIR']+'/dev/exec/reproduce_zheng_2026.ipynb'))
f=lambda x:d.datetime.fromisoformat(x.replace('Z','+00:00'))
for c in nb['cells']:
    t=c['metadata'].get('execution',{})
    if t and 'shell.execute_reply' in t:
        s=(f(t['shell.execute_reply'])-f(t['iopub.execute_input'])).total_seconds()
        if s>3: print(c['id'],round(s,1))
E
rm -rf entries/zheng-2026/__pycache__; git status --short
```

```
[NbConvertApp] Converting notebook reproduce_zheng_2026.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 651031 bytes to /tmp/claude-1001/dev/exec/reproduce_zheng_2026.ipynb

real	2m11.493s
user	1m40.495s
sys	0m31.396s
c001 9.2
c003 26.6
c005 4.2
c007 27.2
c013 22.2
c084 27.6
c087 5.4
 M entries/zheng-2026/reproduce_zheng_2026.ipynb
 M entries/zheng-2026/vpl_fus.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
[... 7 more lines not kept]
```

**Agent**

The notebook runs clean. The untracked dotfiles are sandbox placeholders, not mine. Now the new numbers.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/out2.txt').read()
s=t.split('\n######## ')
want=['c007','c014','c019','c021','c023','c026','c030','c033','c036']
for x in s:
    if x[:4] in want: print('########',x[:9000])
E
```

```
######## c007 ['finding-duplicate-sessions']
MD5 of the whole LFP array (all samples, all channels) of both files; one value means the arrays are identical
   sub               start  samples ses-ieeg01 ses-ieeg02    shapes                          lfp_md5  identical
sub-01 2022-12-15T21:54:34    71119    run-005    run-005  71119x32 fa9a3b4c91548479414a8bf478babb1e       True
sub-01 2022-12-15T22:42:59   141434     run-01     run-01 141434x32 eb8dba5ade7854b4057fe974d7721a8b       True
sub-02 2023-05-22T20:40:26   154548    run-004    run-004 154548x96 813ffd771d529d037e2430415db6328c       True
sub-02 2023-05-22T21:28:42   150908    run-013    run-013 150908x96 db262a9400e0eafce9e36a3e5c328397       True
sub-02 2023-05-22T21:32:07   149114    run-014    run-014 149114x96 93ebaaae9bacea29166868620ea07494       True
sub-02 2023-05-22T21:35:11   166667    run-015    run-015 166667x96 4cc5670442f93abca6ddd41d7cb1bc77       True
sub-02 2023-05-22T21:42:21   317556    run-016    run-016 317556x96 f009f1456cb3e30026c4f67e645c775d       True
sub-02 2023-05-22T22:30:47   216536    run-018    run-018 216536x32 b50c102e589095c52ca1e46589953eb0       True
sub-02 2023-05-22T23:04:50   256664    run-023    run-023 256664x32 706704d580554359806212c6cf4436ed       True
sub-02 2023-05-22T23:17:12   174925    run-026    run-026 174925x32 a01dfc58178c4612a6022e92f472043a       True
sub-01 2023-09-13T20:36:06   171261     run-02     run-03 171261x32 b5f228a2ed55a08f73312be7c3e6a067       True
sub-01 2023-09-13T20:39:38   186004     run-03     run-04 186004x32 d170c1abbdf363e1e0771ce1a650d6f8       True
sub-01 2023-09-13T20:43:26   187983     run-04     run-05 187983x32 8335942ac608eec1864902733e1aca82       True
sub-01 2023-09-13T20:47:13   170917     run-05     run-06 170917x32 a713582c1eb64b3176c6a04906c07935       True
sub-01 2023-09-13T20:54:51   180965     run-06     run-08 180965x32 1e9a53615f38a68add12b5b4ed404b86       True
sub-01 2023-09-13T21:02:18   172185     run-07     r
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/out2.txt').read()
s=t.split('\n######## ')
want=['c040','c043','c046','c049','c052','c055','c058']
for x in s:
    if x[:4] in want: print('########',x[:9000])
E
```

```
######## c040 ['claim:fig3i-beta-gamma-limited']
Steps (s) in 0 to 0.5 s at p < 0.05, FUS higher | FUS lower
  set C, percent change (c)      {'beta': '[0.0, 0.05, 0.4, 0.45, 0.5] | []', 'gamma': '[0.0, 0.05] | [0.3]'}
  set C, share of all steps (b)  {'beta': '[] | [0.1, 0.15, 0.2, 0.25, 0.35]', 'gamma': '[0.0] | []'}
  set C, share of step (a)       {'beta': '[] | [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]', 'gamma': '[] | [0.1, 0.15, 0.2, 0.25, 0.3]'}
  set B, percent change (c)      {'beta': '[0.0, 0.05, 0.45, 0.5] | []', 'gamma': '[0.0] | [0.3]'}
  set B, share of all steps (b)  {'beta': '[] | [0.1, 0.15, 0.35, 0.4]', 'gamma': '[] | []'}
  set B, share of step (a)       {'beta': '[] | [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]', 'gamma': '[] | [0.1, 0.15, 0.2, 0.25, 0.3, 0.35]'}
  set A, percent change (c)      {'beta': '[0.0, 0.05, 0.4, 0.45, 0.5] | []', 'gamma': '[0.0] | [0.3]'}
  set A, share of all steps (b)  {'beta': '[] | [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]', 'gamma': '[] | [0.25, 0.3]'}
  set A, share of step (a)       {'beta': '[] | [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]', 'gamma': '[] | [0.1, 0.15, 0.2, 0.25, 0.3, 0.35]'}
  set D, percent change (c)      {'beta': '[0.0, 0.05, 0.45] | []', 'gamma': '[] | [0.25, 0.3]'}
  set D, share of all steps (b)  {'beta': '[] | [0.1, 0.15, 0.2, 0.25, 0.3, 0.35]', 'gamma': '[] | [0.25, 0.3]'}
  set D, share of step (a)       {'beta': '[] | [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]', 'gamma': '[] | [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35]'}
  the paper's deposited values      {'beta': '[0.05] | []', 'gamma': '[] | []'}
  set C, percent change, baseline steps that end before onset  {'beta': '[0.0, 0.05, 0.4, 0.45, 0.5] | []', 'gamma': '[0.0, 0.05] | []'}

Median change (times baseline) at each step, set C, FUS and no FUS:
  beta FUS     [1.03, 0.82, 0.3, 0.22, -0.12, 0.06, 0.09, 0.06, 0.3, 0.81, 0.83]
  beta no FUS  [-0.35, -0.05, -0.07, -0.11, 0.13, -0.12, -0.09, -0.12, -0.35, -0.18, -0.11]
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/out2.txt').read()
s=t.split('\n######## ')
want=['c038','c065','c069','c081','c084','c087','c090']
for x in s:
    if x[:4] in want: print('########',x[:9500])
E
```

```
######## c038 []
broadband FUS      mean change -0.17 to 11.98 times baseline
broadband no FUS   mean change -0.16 to 0.87 times baseline
broadband tactile  mean change -0.58 to 13.51 times baseline
delta     FUS      mean change -0.26 to 18.23 times baseline
delta     no FUS   mean change -0.34 to 2.27 times baseline
delta     tactile  mean change -0.73 to 10.85 times baseline
theta     FUS      mean change -0.21 to 17.90 times baseline
theta     no FUS   mean change -0.12 to 1.07 times baseline
theta     tactile  mean change -0.53 to 26.97 times baseline
alpha     FUS      mean change -0.31 to 5.28 times baseline
alpha     no FUS   mean change -0.23 to 0.98 times baseline
alpha     tactile  mean change -0.39 to 28.18 times baseline
beta      FUS      mean change -0.17 to 2.01 times baseline
beta      no FUS   mean change -0.32 to 0.79 times baseline
beta      tactile  mean change -0.51 to 16.82 times baseline
gamma     FUS      mean change -0.13 to 0.71 times baseline
gamma     no FUS   mean change -0.10 to 0.38 times baseline
gamma     tactile  mean change -0.78 to 26.42 times baseline
<Figure size 1170x504 with 6 Axes>
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'E'
import nbformat
p='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=nbformat.read(p,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b,n=1):
    s=C[i]['source']; assert s.count(a)==n,(i,a[:70],s.count(a)); C[i]['source']=s.replace(a,b)
def md(i,t): assert C[i]['cell_type']=='markdown'; C[i]['source']=t.strip()
# small output changes
rep('c013','left_out=(np.flatnonzero(~e["kept"]) + 1).tolist()','left_out=(np.flatnonzero(~e["kept"]) + 1).tolist() if r[b] > .95 else "not identified"')
rep('c014','''for k in ("FUS", "tactile"):
    h = hit''','''cut_n = hit.left_out.map(len)
print("  trials left out per row:", {k: cut_n[hit.traces == k].tolist() for k in ("FUS", "tactile", "insula")}, "; in all", int(cut_n.sum()), "of", int(hit.kept.str.split("/").str[1].astype(int).sum()))
print("  channel of an identified FUS row is the strongest of its run by the rule used below:",
      sum(int(v.strongest(R[r])[0]) + 1 == c for r, c in zip(hit[hit.traces == "FUS"].run, hit[hit.traces == "FUS"].channel)), "of", int((hit.traces == "FUS").sum()))
for k in ("FUS", "tactile"):
    h = hit''')
rep('c046','''    print(f"{label}\\n   {line}''','''    line = [" ".join(line[k:k + 4]) for k in range(0, 20, 4)]
    print(f"{label}\\n   {line}''')
rep('c046','{p:.2g}','{p:.3g}')
# text
rep('c000','''Run sets. The paper analysed 41 of its FUS runs and does not say how they or their channels were chosen. Set A is all 31 distinct FUS
runs in the dataset, with the channel that has the largest valley-to-peak amplitude. Set B is the 22 runs, with their channels, whose
averages match a deposited trace, so it is the paper's own selection as far as the data identify it. Set D is the deposited traces.
Where A and B give different outcomes, B is adopted, as an assumption.

Random draws are used only for the check of synchrony between units, seeded from the claim; no outcome depends on them.''','''Run sets. The paper analysed 41 of its FUS runs and does not say how they, their channels or their trials were chosen.

- Set A is all distinct runs in the dataset (31 FUS, 7 tactile, 4 insula), all trials, with the channel that has the largest valley-to-peak amplitude.
- Set B is the runs, with their channels, whose average over all trials matches a deposited trace (22 FUS, 5 tactile, and the 4 insula runs).
- Set C is the runs for which an average over some of the trials gives a deposited trace (26 FUS, 5 tactile, 4 insula), with the paper's channel and only the trials the paper kept.
- Set D is the deposited traces themselves.

One rule holds for every LFP claim: where the sets differ, set C is adopted, as an assumption, because it is the paper's own selection of runs, channels and trials as far as the data identify it. Set C was added after
the first verification round, which asked whether the unmatched traces are averages of some of the trials; before that, set B had this place. All sets are shown.

Random draws are used for the check of synchrony between units, for the chance levels of the LFP power tests and for the null of the bins of Figure 6j, each seeded from its claim; no outcome depends on them.''')
rep('c004','''rows 3 and 4 match deposited traces of the paper, so their onsets are the ones the paper used.''','''the paper's deposited traces are averages of rows 3, 4, 19, 23 and 25 around these same onsets (link section below), so their onsets are the ones the paper used. That leaves rows 5 and 37.''')
md('c012',C['c012']['source'].replace('''`r_next` is the best value in any other run.''','''`r_next` is the best value in any other run.
Each trace is then compared with the unfiltered run averages, with weighted sums of the 32 channels, and with weighted sums of the single trials of one channel, which cover any subset of trials.'''))
md('c015','''**Result: partially reproduced.** By the rule of the criterion, 22 of 41 FUS traces, 5 of 5 tactile traces and 3 of 4 insula traces match one run each at r of 0.925 or more, while no other run exceeds 0.754. The matched runs have the right
condition. The FUS rows are in order of recording. The tactile rows are so only within each subject, because the sheet lists sub-02 before sub-01.

Four more FUS traces and the fourth insula trace are averages of some of the trials of one run (r of 0.982 to 0.996; the traces without FUS, which are not in the dataset, reach at most 0.825). The weights of the trials are close to equal or close to zero, so
these are plain averages with trials left out. In 23 of the 35 identified rows the paper left out 1 to 6 trials. It does not mention this. So 26 of 41 FUS traces come from this dataset. The other 15 match nothing tried: r is at most 0.894 for any weighting of trials and lower for unfiltered
averages and for sums of channels, so they are more likely recordings that are not deposited than other processing of deposited ones. Five FUS runs of the dataset are used by no trace. None of the 15 traces without FUS is in the dataset.
In 11 of the 22 matched runs the paper's channel is the one with the largest valley-to-peak amplitude, and in the other 11 it is not.''')
rep('c018','''so the
tactile valley and peak are searched in 0 to 50 ms, for the amplitude as for the latency, since the Methods extract both from the same trace. This window is an assumption. The deposited
tactile amplitudes do not follow from the deposited traces under any reading tried (r from -0.33 to -0.12).''','''so for
the latencies the tactile valley and peak are searched in 0 to 50 ms. This window is an assumption, and it keeps the tactile peak below 50 ms by construction. The deposited tactile amplitudes do not support it: they do not follow from the deposited traces under any
reading tried (r from -0.33 to -0.12), and the 50 ms window is further from them (median ratio 0.48) than the 500 ms one (0.68). The amplitude is therefore judged in the 0 to 500 ms window that the criterion lists. Both windows are shown for both claims.''')
rep('c018','''so this reading (evoked) is adopted, and power averaged over trials (trial) is shown wherever the data allow it.''','''so this reading (evoked) is adopted, and power averaged over trials (trial) is shown wherever the data allow it.
The support is good for the low bands and weak for beta (r = 0.61, against 0.12 for trials) and gamma (0.29, against 0.15).

How power is normalised, claim by claim:

| Claim | Adopted measure | Reason |
|---|---|---|
| fig2c-tactile-lfp-onset-offset | percentage change from baseline | the criterion names it |
| fig3-low-frequency-power-increase, fig3i-beta-gamma-limited | percentage change from baseline | the Results name it as the quantity of Figure 3, and the deposited values of Figure 3 follow it |
| fig3-early-phase-stronger, fig3-tactile-fus-temporal-patterns | none needed | percentage change and share of all steps give the same outcome |
| figs4-window-comparison, fig6b-insula-fus-lfp-power | share of the power of all steps, reading (b) | the claims file notes that the scale of Figure S4 fits it, and a share of the step does not |''')
rep('c022','This run dominates any mean of percentage changes above 10 Hz in set A. It is kept in set A, and is not in set B.','''This run dominates any mean of percentage changes above 10 Hz in set A, where it is kept with all trials. The paper used the run without three of its trials, and so does set C. It is not in set B.''')
md('c024','''**Result: not reproduced.** In set C, with the 0 to 500 ms window of the criterion, the tactile amplitude is 13.00 and the FUS amplitude 9.44 (p = 0.159), and the tactile mean is below the tolerance. With a tactile window of 0 to 50 ms it is 10.95 against 9.44 (p = 0.584).
Set B gives the same answer in both windows (p = 0.165 and 0.786), and so do amplitudes recomputed from the paper's deposited traces (p = 0.389 and 0.758).

The outcome rests on the run set. In set A, all runs of the dataset with the strongest channel, the 0 to 500 ms window gives 14.39 against 9.81 (p = 0.036), both within tolerance, which would be reproduced; the 0 to 50 ms window gives 13.10 against 9.81 (p = 0.091), which would not.
The difference of set A comes from sub-01 (p = 0.031, five tactile runs); sub-02, with two, shows none (p = 0.817). The tactile mean is the larger one in set C in every reading, and with 5 to 7 tactile runs the test has little power. The paper's deposited run values do give U = 51 and p = 0.0198.''')
md('c027','''**Result: partially reproduced.** The valley comes much sooner after tactile onset in every run set, window and reading (p < 0.001). The peak does so only when it is searched within 50 ms.

- Tactile window 0 to 50 ms, set C: valley 15.2 and peak 21.2 ms for tactile, 157 and 371 ms for FUS, all four within tolerance and both p = 0.0005, which would be reproduced. In sets A and B the tactile valley is just outside tolerance (14.4 and 22.2 ms).
- Tactile window 0 to 500 ms, as the criterion lists: the tactile peak falls at 345 ms in set C (253 in A, 330 in B) and does not differ from FUS (p = 0.957, 0.214 and 0.880).

The 50 ms window agrees with the paper's deposited latencies within 1 ms, but it forces the tactile peak below 50 ms, so the shorter time to peak is close to built in. The valley half of the claim is therefore taken as shown and the peak half as resting on the window.''')
md('c031','''**Result: reproduced.** In every run set, for power and for the trace, the average over runs peaks within 150 ms of onset and within 100 ms of offset, and both peaks are far above the 250 to 500 ms level (for evoked power in set C,
12.9 and 13.5 against 1.71 times baseline). Power averaged over trials shows both peaks too, but they are small (about 0.4 to 0.5 times baseline). Five of seven single runs show both peaks. The 250 ms limit is an assumption of the criterion.''')
md('c034','''**Result: reproduced.** In set C the mean FUS trace falls to -17.9 uV at 121 ms and rises to 7.2 uV at 345 ms, each beyond its SEM, while the mean without FUS is within 1 uV of baseline at both times. The z-scored amplitude is larger with FUS
(median 9.04 against 4.46, p = 2.3e-06), in each subject (p < 0.001), and in sets A, B and D. The two rules of judgement are assumptions of the criterion. The runs without FUS exist only as the authors' traces, whose channels were chosen in a way the paper does not
state. In sets B, C and D the authors chose the FUS channels as well; in set A the strongest channel was taken, which favours a larger amplitude.''')
md('c037','''**Result: reproduced.** In set C, as a percentage change (the quantity of Figure 3), broadband, delta, theta and alpha power exceed the runs without FUS at 10, 10, 10 and 6 of 11 steps, and the largest mean change is at 5 Hz. Both subjects show
this, and so do the share of all steps and a baseline that ends before the spectral window reaches the onset. Some steps are expected by chance, as the tests are not corrected: with shuffled labels one band has at least one raised step in 11% to 15% of cases, and all four have one in 1.5% to 4.5%.

In set A the four signals also differ, but the largest mean change is at 25 Hz because of the one run with the artefact; without it, it is at 5 Hz. As a share of the power at each step, alpha never
exceeds the runs without FUS. The increase is in the evoked response. Averaged over trials it is about 1 times baseline at most in set B, against 22 times for the evoked power, and it cannot be compared with runs without FUS, of which only run averages exist.''')
rep('c039','of set B','of set C')
md('c041','''**Result: not reproduced.** As a percentage change in set C, gamma power is higher with FUS at 0 and 50 ms (p = 0.014 and 0.034), and beta power at 0, 50, 400, 450 and 500 ms and not at 100 ms. A baseline that ends before the spectral window reaches the onset gives the same steps.
Sets A and B have one gamma step, at 0 ms, whose 250 ms window straddles the onset, and set D has none, which would be partially reproduced.

As a share of all steps, set C again has gamma higher at 0 ms and beta never higher but lower at five steps, so neither part holds; in sets A, B and D gamma is never higher under that measure, which would be partially reproduced. The percentage change is adopted because it is the quantity Figure 3 shows.
The test is on evoked power, whose agreement with the deposited values is weak in these two bands (r = 0.61 and 0.29). In the paper's deposited values gamma is never higher and beta only at the step at 50 ms.''')
md('c044','''**Result: reproduced.** The early mean exceeds the late one in delta, theta and alpha in all twelve combinations of run set, kind of power and measure, and in 73% to 91% of runs. Both subjects show it.''')
md('c047','''**Result: partially reproduced.** In set C, as a share of all steps, four of the five marked comparisons are significant with FUS higher; theta in the late window is not (p = 0.096), and alpha in the early window is at the limit. Five of the fifteen
others are significant, all with FUS lower in alpha or beta. Set B gives four of five and set A three.

The windows above share their edge steps. When they do not, all five marked comparisons are significant in sets C and B (theta late p = 0.027 and 0.032), three in set A, and seven, five and eight of the others are too; ending the baseline before the spectral window reaches the onset changes no marked comparison. The outcome is the same either way.
The paper's deposited values give five of five, and two others below 0.05 (beta before onset and gamma in the early window).''')
md('c050','''**Result: reproduced.** With evoked power every band differs at one or more steps within 500 ms, in all run sets and both measures. This rests on evoked power: averaged over trials, beta never differs, and three or four of the five bands do, which would be
partially reproduced. The rule is lenient. With shuffled labels one band has at least one step in 27% to 34% of cases, though all five have one in only 0.5% to 3%. Alpha has a single step in set C as a percentage change, so on its own it is no evidence; as a share of all steps it has four.
The brief increases after tactile onset and offset are shown under fig2c-tactile-lfp-onset-offset.''')
md('c053','''**Result: reproduced.** With evoked power as a share of all steps, delta in the early and late windows and theta in the early window exceed baseline at p = 0.0286 in every run set, the smallest p that four runs can give. Windows that share no edge step and a baseline that ends before the
spectral window reaches the onset give the same. This rests on evoked power and on that measure: as a share of each step theta does not exceed baseline (p = 0.34 or more), and with power averaged over trials none of the three does as a share of all steps (p = 0.20) and one, delta early, as a share of each step.''')
md('c056','''**Result: not reproduced.** The valley comes at 98.8 ms with FUS on the insula and later on average with FUS on the thalamus (157.3 ms in set C, 152.5 in B, 141.3 in A), but the difference is not significant (p = 0.0625, 0.110 and 0.204). The paper's deposited values
give p = 0.0297 and the same direction, and set C is close to it. All four insula runs were made on one day (2023-05-22), and the eight thalamus runs of that day have the same latency (99.0 ms in set C, p = 0.440), against 183.3 ms on other days. The difference in the full sample is
therefore confounded with the day of recording.''')
md('c059','''**Result: partially reproduced.** In set C the amplitude does not differ (12.7 against 9.4, p = 0.071) but the time to peak does: the peak comes at 243.5 ms with FUS on the insula and at 371.2 ms with FUS on the thalamus (p = 0.024). Set A (p = 0.031) and the traces deposited by the authors (p = 0.026) agree. In set B
(256.8 against 347.1 ms, p = 0.076) and in the paper's deposited run values (p = 0.070) neither measure differs, which would be reproduced. If the peak may come before the valley, no set shows a difference (p of 0.58 or more).
With four insula runs, a missing difference in amplitude is weak evidence of similarity: the insula mean is the larger one in every set.''')
md('c066','''**Result: reproduced.** In the one deposited run the rate exceeds the 95% limit on 31 or 32 of 32 channels under all six readings, above the 29 the criterion asks for. The limit is easy to pass, because 27 of the 52 units have no spike in the baseline and for 45 one spike in a bin exceeds the bound. A stricter
comparison of the spike counts of the two periods still finds 31 of 32 channels. The deposited rates are multiples of one spike in 25 trials, in 25 ms bins, where the paper states 30 trials and 20 ms. The sheet does not give the pressure. The cut-off of 29 channels is an assumption of the criterion.''')
md('c070','''**Result: reproduced.** The rate of the FUS units is 18.4 to 22.5 spikes/s in every fifth of the period against 0.48 before it (p < 1e-26). For the tactile units, 2 of 5 bins are raised in the first 100 ms (0 and 20 ms), 2 of 5 in the 100 ms after offset (540 and 560 ms), and none of the 20
bins between them, with either baseline. All 20 of those are lower by this test, which is what it gives when a single 20 ms bin of few spikes is compared with the average of a longer baseline; against all baseline bins none of the 20 differs. Compared within units, 3 bins are raised after onset, none between and 3 after offset.

FUS units with 25 trials or more show the same at 3.2 to 4.4 spikes/s, so the size of the group mean comes from the 34 units with 5 trials. As shown above, up to 69 of the 102 FUS units fire in the same 2 ms bin, so an artefact locked to the stimulus cannot be excluded as part of this response. Judging by 100 ms blocks is an assumption of the criterion.''')
rep('c076','''and among units with 25 trials or more the maxima do not differ (medians 10.0 and 10.0, p = 0.86).''','''and among units with 25 trials or more the maxima do not differ (medians 10.0 and 10.0, p = 0.86).
The paper states 20 to 50 trials per run, so by its own description those 34 units should not be there, and without them the claim would not be reproduced.''')
rep('c082','is 137 ms (set A) or 149 ms (set B)','is 169 ms (set C), 149 ms (set B) or 137 ms (set A)')
md('c085','''**Result: partially reproduced.** By the test of the criterion, each bin against the units' mean baseline, no bin of 25 is raised and 9 are lower. That test cannot find a raised bin here: with each unit's bins shuffled it finds on average none raised and 9 lower. The mean rate over the 500 ms is above baseline when compared
within units (11 of 12 units, p = 0.0034), which is the criterion's rule for partly reproduced; by the unpaired test it is not (p = 0.125).

Two fairer comparisons point to a rise at about 60 to 120 ms. Within units 2 bins are raised (80 and 100 ms), as many as in 0.8% of shuffles; against all baseline bins 3 are (60, 80 and 100 ms), as many as in 2.6%. With the 500 ms baseline they give 1 and 3.
The first version of this section counted three raised bins at 240, 260 and 360 ms. That was an error of this attempt: it took the direction from the mean, and by rank those bins are lower.

The sheet gives spike counts of 12 units and does not say whether they were selected as responsive. The limit of one bin and the use of the paired test are assumptions.''')
md('c088','''**Result: partially reproduced.** The peaks of the mean time courses, 0.340% in the VPL and 0.260% in the insula, match the paper, and the VPL peaks first (8 against 10 s). The best double gamma fits agree: 0.342% at 7.86 s in the VPL and 0.248% at 10.14 s in the insula, and 7.40 against 10.14 s when the second gamma can only subtract.
Neither reading gives a time within tolerance of the printed 6.32 and 8.157 s.

The fit has several solutions, because the VPL time course has two humps. From most starting points the VPL fit ends in a worse one (residual SD 0.033 against 0.021) that peaks at 11.24 s, later than the insula. The first version of this section had that solution and wrongly reported that the fit reverses the order.''')
rep('c089','fig6-remote-similar-to-direct | Reproduced (assumption)','fig6-remote-similar-to-direct | Partially reproduced (assumption)')
rep('c089','fig6j-insula-fus-spiking | Reproduced (assumption)','fig6j-insula-fus-spiking | Partially reproduced (assumption)')
rep('c089','fig1d-vpl-stronger-faster-than-insula | Partially reproduced (assumption)','fig1d-vpl-stronger-faster-than-insula | Partially reproduced')
rep('c089','- 31 FUS runs of the dataset (22 of them identified among the paper\'s 41)','- 31 FUS runs of the dataset (26 of them identified among the paper\'s 41)')
rep('c089','- The choice of channel, the search window for the tactile peak, the filters, and the use of the run average for power are not stated in the paper; the readings run and the ones adopted are given above.','- The choice of runs, trials and channel, the search window for the tactile peak, the filters, and the use of the run average for power are not stated in the paper; the readings run and the ones adopted are given above. The claims on LFP power hold for the evoked response; fig6b-insula-fus-lfp-power and fig3-tactile-fus-temporal-patterns would not hold in full for power averaged over trials.')
rep('c089','with different run numbers.','with different run numbers. The whole LFP arrays are identical.')
rep('c089',"- 19 of the paper's 41 FUS traces match no run in the dataset at r above 0.9.","- 15 of the paper's 41 FUS traces match no run in the dataset. The other 26 do, 22 of them as averages of all trials at r above 0.9 and four only when some trials are left out, which the paper does not mention.")
rep('c089','- One FUS run has a 12 to 30 Hz oscillation up to 4815 times baseline during stimulation, and its channels are marked good.','- One FUS run has a 12 to 30 Hz oscillation up to 4815 times baseline during stimulation. The paper left out three of its trials, which brings it to 12.6 times; nothing in the files marks them.')
nbformat.write(nb,p)
E
cp entries/zheng-2026/reproduce_zheng_2026.ipynb $TMPDIR/dev/after1.ipynb
python3 $TMPDIR/dev/edit2.py && grep -n "—" entries/zheng-2026/*.ipynb entries/zheng-2026/*.py entries/zheng-2026/README.md; grep -n -i "\brather\b" entries/zheng-2026/*.ipynb entries/zheng-2026/*.py | head
(python tools/entry.py all entries/zheng-2026 2>&1 | tail -5); date -u
python3 $TMPDIR/dev/dump.py > $TMPDIR/dev/final.txt; diff $TMPDIR/dev/out2.txt $TMPDIR/dev/final.txt | cut -c1-400 | head -120
```

```
Installed kernelspec registry-zheng-2026 in executed/zheng-2026/.venv/share/jupyter/kernels/registry-zheng-2026
0 error(s)
pass  reproduce_zheng_2026.ipynb  (134 s)
Sat Dec 26 14:07:10 UTC 2026
3c3
< 353 files in ds008610 1.0.0; 65 NWB files described in 8 s
---
> 353 files in ds008610 1.0.0; 65 NWB files described in 9 s
98c98
< 42 recordings loaded and reduced in 27 s
---
> 42 recordings loaded and reduced in 26 s
314,334c314,334
< traces  row  average  unfiltered  channels  trials  next_run  run  channel  kept                                                                                                                                                                                 left_out  r_kept    w_kept  w_left_out  identified
<    FUS    2    0.244       0.210     0.512   0.769     0.742    2       17  3/50     [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 31, 32, 33, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]   0.366 0.70-1.33        1.04       False
<    FUS    5    0.604       0.605     0.657   0.798     0.782   41       32  6/50                 [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 25, 28, 29, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50]   0.458 0.79-1.52        1.13       False
<    FUS    7    0.721       0.707     0.817   0.844     0.823   16       22 16/50                                                       [2, 5, 6, 7, 8, 9, 11, 12, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 27, 28, 29, 30, 32, 33, 34, 35, 37, 38, 40, 41, 42, 44, 50]   0.779 0.72-1.40        0.80       False
<    FUS    8    0.553       0.549     0.714   0.780     0.780   40        9  7/50                    [2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 19, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]   0.390 0.71-1.42        1.07       False
<    FUS    9 
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "verifications\|agrees\|proposed" tools/entry.py | head -30; python3 - <<'E'
import yaml
p='attempts/zheng-2026-01.yaml'; t=open(p).read(); d=yaml.safe_load(t)
for w in (100,99,101,110):
    print(w, yaml.dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
print([(i+1,f['kind']) for i,f in enumerate(d['findings'])], [k for k in d])
E
ls transcripts/zheng-2026; grep -n -A12 '"verifications"' schemas/attempt*.json | grep -n reviewed; grep -n '"reviewed"' -A4 schemas/attempt*.json
```

```
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
425:        for rnd in (attempt.get("verifications") or [])[1:]:
427:                agreed[r["claim"]] = r.get("outcome") if r.get("agrees") else None
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
100 False
99 False
101 False
110 False
[(1, 'other'), (2, 'data_missing'), (3, 'data_missing'), (4, 'other'), (5, 'metadata_error'), (6, 'metadata_insufficient'), (7, 'metadata_error'), (8, 'metadata_error'), (9, 'metadata_insufficient'), (10, 'metadata_insufficient'), (11, 'paper_inconsistency'), (12, 'paper_inconsistency'), (13, 'paper_inconsistency'), (14, 'paper_inconsistency'), (15, 'other'), (16, 'methods_unavailable'), (17, 'methods_unavailable'), (18, 'methods_unavailable'), (19, 'methods_unavailable'), (20, 'methods_unavailable')] ['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings']
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
462:          "reviewed": {
463-            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
464-            "type": "string"
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' | head -30
import yaml,difflib
t=open('attempts/zheng-2026-01.yaml').read(); d=yaml.safe_load(t)
u=yaml.dump(d,sort_keys=False,allow_unicode=True,width=100)
print(*list(difflib.unified_diff(t.splitlines(),u.splitlines(),lineterm='',n=0))[:24],sep='\n')
E
cat > $TMPDIR/dev/edit3.py <<'E'
import nbformat
p='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=nbformat.read(p,4); C={c['id']:c for c in nb.cells}
def rep(i,a,b):
    s=C[i]['source']; assert s.count(a)==1,(i,a[:70],s.count(a)); C[i]['source']=s.replace(a,b)
rep('c027','the tactile valley is just outside tolerance (14.4 and 22.2 ms)','the tactile valley is outside tolerance (14.4 and 22.2 ms) and the other three are within')
rep('c037','''Both subjects show
this, and so do the share of all steps and a baseline that ends before the spectral window reaches the onset.''','''Both subjects show
this. The four signals are also raised as a share of all steps, and against a baseline that ends before the spectral window reaches the onset.''')
rep('c059','If the peak may come before the valley, no set shows a difference (p of 0.58 or more).','If the peak may come before the valley, the time to peak differs in no set (p of 0.58 or more).')
rep('c070','Compared within units, 3 bins are raised after onset, none between and 3 after offset.','Compared within units, 3 bins are raised in the first 100 ms, none between and 3 in the 100 ms after offset.')
rep('c076','''The paper states 20 to 50 trials per run, so by its own description those 34 units should not be there, and without them the claim would not be reproduced.''','''The paper states 20 to 50 trials per run, which those 34 units do not fit, and without them the claim would not be reproduced.''')
rep('c088','From most starting points the VPL fit ends in a worse one (residual SD 0.033 against 0.021) that peaks at 11.24 s, later than the insula.','From most starting points the VPL fit ends in a worse one, most often one that peaks at 11.24 s (residual SD 0.033 against 0.021), later than the insula.')
nbformat.write(nb,p)
p='entries/zheng-2026/README.md'; s=open(p).read()
for a,b in (
 ('| FUS on the insula evokes responses similar to FUS on the VPL | Reproduced |','| FUS on the insula evokes responses similar to FUS on the VPL | Partially reproduced |'),
 ('| FUS on the insula raises spiking in the VPL (source data) | Reproduced |','| FUS on the insula raises spiking in the VPL (source data) | Partially reproduced |'),
 ('such as the channel used in\neach run, the window searched for the tactile peak, and power computed on the run average.','such as the runs,\ntrials and channels used, the window searched for the tactile peak, and power computed on the run average.'),
 ('established for five of 42 recordings), and the match between the dataset and the paper\'s deposited\ntraces.','shown for seven of 42 recordings by themselves; five of those are runs the paper averaged around the\nsame onsets), and the match between the dataset and the paper\'s deposited traces, which shows that the\npaper left some trials out of its averages.')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='entries/zheng-2026/vpl_fus.py'; s=open(p).read()
a='''- Assumption: the tactile valley and peak are searched in 0 to 50 ms, the peak after the valley. The
  Results put the tactile peak at about 24 ms, right after the valley, and Figure 2 shows that part
  in an expanded view. The FUS search covers the 500 ms of stimulation (Methods).'''
b='''- Valley and peak are searched in the 500 ms of stimulation, the peak after the valley (criterion of
  fig2e-tactile-lfp-larger, detail 3). Assumption, for the tactile latencies only: 0 to 50 ms. The
  Results put the tactile peak at about 24 ms, right after the valley, and Figure 2 shows that part in
  an expanded view. Both windows are shown.
- `explain_rows`: which trials the paper averaged is not stated. It is read from the paper's deposited
  traces by least squares; a trial is kept when its weight is above half the largest.'''
assert s.count(a)==1; open(p,'w').write(s.replace(a,b))
E
python3 $TMPDIR/dev/edit3.py; grep -n -A8 "Checks made" entries/zheng-2026/README.md
```

```
--- 
+++ 
@@ -56,6 +56,6 @@
-  notes: Reading (a), the peak of the deposited mean time course, gives 0.340% at 8 s in the VPL and
-    0.260% at 10 s in the insula. Both amplitudes are within tolerance and the order holds, but neither
-    time is (printed 6.32 and 8.157 s, and the time course has 2 s steps). Reading (b), a fitted double
-    gamma, gives 0.339% at 11.24 s and 0.248% at 10.14 s, so the VPL is larger and not earlier. Reading
-    (c), the mean over the 16 s, gives 0.244% and 0.180%. Question for the authors. How was the double
-    gamma function fitted, with which free parameters and over which span?
+  notes: Reading (a), the peak of the deposited mean time course, gives 0.340% at 8 s in the VPL and 0.260%
+    at 10 s in the insula. Both amplitudes are within tolerance and the order holds, but neither time
+    is (printed 6.32 and 8.157 s, and the time course has 2 s steps). Reading (b), a fitted double gamma,
+    gives 0.339% at 11.24 s and 0.248% at 10.14 s, so the VPL is larger and not earlier. Reading (c),
+    the mean over the 16 s, gives 0.244% and 0.180%. Question for the authors. How was the double gamma
+    function fitted, with which free parameters and over which span?
@@ -64,3 +64,3 @@
-  - Assumed. The order is judged on reading (a), the measured time course, because the parameters of
-    the paper's fit are not given and the fit made here leaves the second hump of the VPL response as
-    its peak. Reading (b) would not support the order.
+  - Assumed. The order is judged on reading (a), the measured time course, because the parameters of the
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'E'
import yaml,re
p='entries/zheng-2026/README.md'; s=open(p).read()
a='''the clock of the event tables against the LFP (not
shown for seven of 42 recordings by themselves; five of those are runs the paper averaged around the
same onsets), and the match'''
b='''the clock of the event tables against the LFP (a response
stands out at the true onsets in 35 of 42 recordings, and five of the other seven are runs that the
paper averaged around the same onsets), and the match'''
if a in s: open(p,'w').write(s.replace(a,b))
p='attempts/zheng-2026-01.yaml'
d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
CH='''Assumed. In set A the channel of a run is the one with the largest valley-to-peak amplitude in the run average (z-scored on its own baseline); in sets B and C it is the paper's own. The Methods say only that time series at channels "with the strongest LFP responses within each run were selected for group analysis" (criterion of fig2e-tactile-lfp-larger, details 1 and 2). In 14 of the 26 identified ultrasound runs the paper's channel is not the one with the largest amplitude.'''
SET='''Assumed. Set A is all distinct runs in the dataset (31 ultrasound on the VPL, 7 tactile, 4 insula) with all trials. Set B is the runs whose average over all trials matches a deposited trace (22 ultrasound, 5 tactile, the 4 insula), with the paper's channels. Set C is the runs for which an average over some of the trials gives a deposited trace (26, 5 and 4), with the paper's channel and only the trials the paper kept, found by least squares. The paper analysed 41 ultrasound runs and does not say how runs, channels or trials were chosen. Where the sets give different outcomes set C is adopted, because it is the paper's own selection as far as the data identify it.'''
for o in d['outcomes']:
    dv=o.get('deviations')
    if not dv: continue
    new=[]
    for x in dv:
        if re.match(r'(Assumed\. )?The channel of a run is',x): x=CH if x.startswith('Assumed') else CH.replace('Assumed. ','')
        elif re.match(r'(Assumed\. )?Set A is all 31',x): x=SET if x.startswith('Assumed') else SET.replace('Assumed. ','').split(' Where the sets')[0]+' All sets give the same outcome.'
        new.append(x)
    o['deviations']=new
def dev(c,start,new):
    dv=O[c]['deviations']; k=[i for i,x in enumerate(dv) if x.startswith(start)]; assert len(k)==1,(c,start,k); 
    if new is None: dv.pop(k[0])
    else: dv[k[0]]=new
def note(c,t): O[c]['notes']=t
c='fig1d-vpl-stronger-faster-than-insula'
note(c,'''Reading (a), the peak of the deposited mean time course, gives 0.340% at 8 s in the VPL and 0.260% at 10 s in the insula. Reading (b), the best of 144 double gamma fits, gives 0.342% at 7.86 s and 0.248% at 10.14 s (7.40 against 10.14 s when the second gamma can only subtract). Under both the amplitudes are within tolerance and the order holds, but neither time is (printed 6.32 and 8.157 s; the time course has 2 s steps). Reading (c), the mean over the 16 s, gives 0.244% and 0.180%. The VPL fit has worse solutions, reached from most starting points, that peak at about 11 s, later than the insula. Question for the authors. How was the double gamma function fitted, with which free parameters and over which span?''')
dev(c,'Assumed. The order',"The parameters of the paper's double gamma fit are not given. The best of 144 fits from different starting points is used, with the second gamma of either sign and only subtracting; both give the same order.")
del O[c]['assumed']
note('fig2c-tactile-lfp-onset-offset','''Set C, evoked broadband power, peaks at 12.9 times baseline at 50 ms and 13.5 times at 600 ms, against 1.71 from 250 to 500 ms. The rule holds in sets A, B, C and D, for evoked power and for the trace, and for trial-averaged power in sets A and B, where the peaks are 0.43 to 0.54 times baseline. 5 of 7 single runs show both peaks.''')
dev('fig2c-tactile-lfp-onset-offset','7 tactile runs','5 tactile runs in sets B and C and 7 in set A, where the paper has 6 for amplitude and 5 for latency.')
note('fig2d-fus-lfp-deflection','''Set C mean trace, valley -17.9 (SEM 3.8) uV at 121 ms and peak 7.2 (1.9) uV at 345 ms; without ultrasound within 1 uV of baseline at these times. Amplitude z 9.04 against 4.46 (medians, 26 and 15 runs), p = 2.3e-06; set A p = 4.9e-06, set B p = 5e-06, set D p = 8.9e-08. Each subject p < 0.001. The dataset's runs carry the deflection by themselves; only the comparison uses outside data. The link is partial, which bears on sets B and C and not on set A.''')
c='fig2e-tactile-lfp-larger'
O[c]['measured']=[13.0,9.44]
note(c,'''Set C with the criterion's 0 to 500 ms window gives 13.00 against 9.44 (5 and 26 runs, p = 0.159), the tactile mean out of tolerance; with a tactile window of 0 to 50 ms, 10.95 against 9.44 (p = 0.58). Set B gives 14.14 against 9.89 (p = 0.165) and 9.14 against 9.89 (p = 0.79). Set A, all runs with the strongest channel, gives 14.39 against 9.81 (7 and 31 runs, p = 0.036) with 0 to 500 ms, both within tolerance, which would be reproduced, and 13.10 against 9.81 (p = 0.091) with 0 to 50 ms, which would not. With valley and peak in either order set A gives p = 0.011 (500 ms) and 0.027 (50 ms), set B p = 0.31 and 0.48, set C p = 0.19 and 0.42. The difference of set A comes from sub-01 (p = 0.031); sub-02, with 2 tactile runs, shows none (p = 0.82). Z-scoring single trials gives means near 2. The deposited run values give U = 51 and p = 0.0198 as printed, but amplitudes recomputed from the deposited traces do not differ (p = 0.39 or 0.76). Question for the authors. How was the tactile amplitude computed (the window, the z-score and the channels)? The deposited tactile amplitudes do not follow from the deposited tactile traces under any reading tried (r -0.33 to -0.12), while the ultrasound ones do (r = 0.90).''')
dev(c,'Assumed. The tactile valley','The tactile window of 0 to 50 ms, supported by the latencies, is shown beside the 0 to 500 ms of the criterion and not adopted here, because the deposited tactile amplitudes are further from it (median ratio 0.48) than from the 500 ms window (0.68). The peak is the maximum after the valley, reading (a) of detail 3; reading (b) is shown.')
dev(c,'7 tactile runs','5 tactile and 26 ultrasound runs in set C, 7 and 31 in set A; the paper has 6 and 41.')
c='fig2f-tactile-lfp-faster'
O[c]['measured']=[157.35,371.15,15.2,21.2]
note(c,'''The time to valley is shorter for tactile stimulation in every run set, window and reading (p < 0.001). The time to peak is shorter only when the tactile peak is searched within 50 ms, which keeps it below 50 ms by construction, so the claim is taken to hold in part. With that window, set C gives a tactile valley at 15.2 ms and peak at 21.2 ms, and an ultrasound valley at 157.3 ms and peak at 371.2 ms, all within tolerance and both p = 0.0005, which would be reproduced; in sets A and B only the tactile valley is out of tolerance (14.4 and 22.2 ms). With the criterion's 0 to 500 ms window the tactile peak falls at 345 ms (C), 253 ms (A) or 330 ms (B) and does not differ from ultrasound (p = 0.96, 0.21 and 0.88). The values in measured are those of set C with the 50 ms window. Question for the authors. In which window was the tactile peak searched, and which tactile run was left out of the latencies (the deposited sheet has 5 values, the legend says 6)?''')
dev(c,'7 or 5 tactile','5 tactile and 26 ultrasound runs in set C, 7 and 31 in set A.')
c='fig3-low-frequency-power-increase'
note(c,'''Set C, percentage change. Ultrasound exceeds no ultrasound at 10 (broadband), 10 (delta), 10 (theta) and 6 (alpha) of 11 steps, and the largest mean change is at 5 Hz. The Welch test gives 11, 9, 10 and 6; a baseline that ends before the spectral window reaches the onset gives 11, 10, 10 and 8. As a share of all steps, 10, 10, 6 and 2 steps. As a share of each step, broadband is constant and alpha has none. With shuffled labels a band has at least one raised step in 11% to 15% of cases and all four in 1.5% to 4.5% (five seeds). Set B gives 10, 9, 9 and 7 steps. Set A gives 11, 10, 8 and 5 steps, but its largest change is at 25 Hz because of one run with a 12 to 30 Hz artefact, 5 Hz without that run; as a share of all steps set A has no alpha step. The increase is that of the evoked response. Averaged over trials the largest change in set B is 0.9 times baseline, against 22 for evoked power, and it cannot be compared with runs without ultrasound, for which only run averages exist. Question for the authors. Was power computed on the run average or on single trials?''')
c='fig3i-beta-gamma-limited'
note(c,'''Set C, percentage change. Gamma is higher with ultrasound at 0 and 50 ms (p = 0.014 and 0.034) and beta at 0, 50, 400, 450 and 500 ms, not at 100 ms. A baseline that ends before the spectral window reaches the onset gives the same. Median gamma change 0.42 and 0.66 against -0.11 and -0.05 times baseline. As a share of all steps set C has gamma higher at 0 ms and beta lower at five steps, so neither part holds either. Sets A and B give gamma at 0 ms as a percentage change and none as a share of all steps; set D gives none under either, and those readings would be partially reproduced. Evoked power follows the deposited values only weakly in these bands (r = 0.61 for beta, 0.29 for gamma). The deposited values give beta at 50 ms only (a column with an edge at 100 ms if columns are labelled by their left edge) and no gamma step.''')
note('fig3-early-phase-stronger','''Set C, evoked power as a share of all steps, early against late, delta 0.0371 and 0.0207, theta 0.0149 and 0.0052, alpha 0.0024 and 0.0015. The early mean is higher in all three bands in every one of 12 combinations of run set, evoked or trial-averaged power and measure, in 73% to 91% of runs, and in both subjects.''')
note('figs4-window-comparison','''Set C, share of all steps. 4 of the 5 marked comparisons are significant with ultrasound higher (delta early 1.2e-06 and late 2.3e-06, theta early 7.8e-07, alpha early 0.0497); theta late is not (p = 0.096). 5 of the other 15 are significant, all with ultrasound lower (alpha and beta). Set B gives 4 of 5 and 4 of 15, set A 3 of 5 and 6 of 15. With windows that share no edge step sets C and B give 5 of 5 (theta late 0.027 and 0.032) with 7 and 5 of 15, and set A 3 of 5 with 8 of 15, which are partially reproduced as well; a baseline that ends before the spectral window reaches the onset changes no marked comparison. As a share of each step, sets C and B give 3 of 5 and set A 2 of 5, which would not be reproduced. The deposited values give 5 of 5 and 2 of 15 (beta baseline p = 0.046, gamma early p = 0.028).''')
note('fig3-tactile-fus-temporal-patterns','''Set C, evoked power, percentage change. Steps with a difference in 0 to 500 ms are 4 (delta), 4 (theta), 1 (alpha), 4 (beta) and 11 (gamma) of 11; every band has one in sets A, B, C and D, with both measures and both spans. It rests on evoked power. Trial-averaged power gives 3 or 4 bands and never beta, which would be partially reproduced. The rule is lenient; with shuffled labels a band has at least one step in 27% to 34% of cases, though all five do in 0.5% to 3% (five seeds). The gamma difference at every step comes partly from the baseline, whose last windows take in the tactile onset response; as a share of all steps gamma differs at 8 steps.''')
dev('fig3-tactile-fus-temporal-patterns','5 or 7 tactile runs','5 tactile and 26 ultrasound runs in set C, 7 and 31 in set A.')
note('fig4-channels-increase-rate','''In the one deposited run (52 units on 32 channels) the rate exceeds the 95% limit on 31 or 32 of 32 channels under all six readings. The limit is easy to pass, as 27 of the 52 units have no spike in the baseline and for 45 one spike in a bin exceeds the bound; a binomial test of the spike counts of the two periods also gives 31 of 32 channels. The rates are multiples of one spike in 25 trials, where the legend says 30. That the run was at 0.70 MPa is the legend's word; the sheet does not say so.''')
note('fig5ab-sustained-vs-phasic-spiking','''102 ultrasound units have 18.4 to 22.5 spikes/s in each fifth of the 500 ms against 0.48 before (all p < 1e-26). Of 227 tactile units, 2 of 5 bins are raised in the first 100 ms (0 and 20 ms), 2 of 5 in the 100 ms after offset (540 and 560 ms) and none of the 20 between, with either baseline. The 20 are lower by this test, a bias of comparing one bin of few spikes with the average of a longer baseline; against all baseline bins none differs. Paired by unit, 3, none and 3 bins are raised. The 68 ultrasound units with 25 trials or more show 3.2 to 4.4 spikes/s in each fifth (p < 1e-14); the 34 units with 5 trials average 52.3. Up to 69 of the 102 ultrasound units fire in the same 2-ms bin, so an artefact locked to the stimulus cannot be excluded as part of the response.''')
note('discussion-response-latency','''Median time to the LFP valley 169 ms (set C), 149 ms (set B) or 137 ms (set A), 81%, 77% and 71% of runs at 100 ms or more. The first 20-ms bin above the 95% limit is the first bin after onset (median 0 ms) for the ultrasound units with either limit and also for those with 25 trials or more; 10% or fewer take 100 ms. The LFP side comes from the dataset, the spike side from the source data. Question for the authors. How was the latency of the spikes measured?''')
c='fig6b-insula-fus-lfp-power'
note(c,'''4 runs. Evoked power as a share of all steps, set C, delta early and late and theta early each p = 0.0286 with power 14.2, 4.6 and 10.0 times baseline (ratio of medians); sets A, B and D agree, and so do windows that share no edge step and a baseline that ends before the spectral window reaches the onset. It rests on evoked power and on this measure. As a share of each step theta is not significant (p = 0.69), and trial-averaged power gives p = 0.20 for all three as a share of all steps, which would not be reproduced, and p = 0.0286 for delta early alone as a share of each step.''')
O[c]['deviations'].insert(3,SET)
c='fig6c-time-to-valley-differs'
note(c,'''Insula 98.8 ms (4 runs) against thalamus 157.3 ms (set C, p = 0.0625, superiority 0.80), 152.5 ms (set B, p = 0.110, 0.76) and 141.3 ms (set A, p = 0.204, 0.70). The deposited run values give 98.0 against 144.5 ms, p = 0.030, 0.835. All readings have the same direction, so the smaller number of thalamus runs may be the reason. The insula runs are from one day, and the 8 thalamus runs of that day have the same latency (set C, 99.0 against 98.8 ms, p = 0.44) while those of other days average 183.3 ms, so the difference is confounded with the day.''')
dev(c,'31 or 22 thalamus','26 (set C), 22 (B) or 31 (A) thalamus runs in place of 41; all give the same outcome.')
c='fig6-remote-similar-to-direct'
O[c]['outcome']='partially_reproduced'
note(c,'''Set C, amplitude 12.7 against 9.4 (p = 0.071) and time to peak 243.5 against 371.2 ms (p = 0.024), so one of the two measures differs. Set A (p = 0.104 and 0.031) and the deposited traces (p = 0.062 and 0.026) agree. Set B (p = 0.172 and 0.076) and the deposited run values (p = 0.099 and 0.070) give no difference in either, which would be reproduced. With the peak in either order the time to peak differs in no set. With 4 insula runs the test has little power, and the insula amplitude is the larger one in every set. Of 20 band and window comparisons one is below 0.05 (theta, early, p = 0.044).''')
c='fig6j-insula-fus-spiking'
O[c]['outcome']='partially_reproduced'
note(c,'''12 units. By the unpaired test of the criterion no bin of 25 is raised and 9 are lower, with either baseline. The mean over the 500 ms is above baseline paired by unit (p = 0.0034; 11 of 12 units higher), which is the criterion's rule for partially reproduced, and not by the unpaired test (p = 0.125), under which the claim would not be reproduced. With each unit's bins shuffled the unpaired test finds on average 0.0 raised and 9.1 lower bins, so it cannot show a rise. Paired by unit 2 bins are raised (80 and 100 ms; as many in 0.8% of shuffles, 0% to 2% by seed), and against all baseline bins 3 (60 to 100 ms; 2.6%, 1% to 5% by seed); with the 500 ms baseline 1 and 3.''')
dev(c,'Assumed, as the criterion says','Assumed, as the criterion says. More than one raised bin of 25 counts.')
O[c]['deviations'].insert(2,"Assumed. The mean rate over the 500 ms is compared with baseline by a paired test (Wilcoxon signed-rank), because each unit gives both values. The criterion names the two-tailed Mann-Whitney test for the bins and no test for the mean.")
note('correspondence-spike-lfp-bold','''It needs fig1d-vpl-fus-bold-increase and fig1e-insula-fus-bold-increase, which are blocked because no fMRI data per run are public. Of the four electrophysiology claims it depends on, three are reproduced here and fig6j-insula-fus-spiking partially.''')
c='source-data-trace-link'
note(c,'''By the criterion, 22 of 41 ultrasound rows, 5 of 5 tactile rows and 3 of 4 insula rows match one run each (r 0.925 to 0.997; best r with any other run 0.754). Condition agrees for all. The ultrasound rows are in order of recording; the tactile rows are so within each subject only. Four more ultrasound rows and the fourth insula row are averages of some of the trials of one run (r 0.982 to 0.996; at most 0.825 for the 15 rows without ultrasound, which are not in the dataset). In 23 of the 35 identified rows 1 to 6 trials are left out. The other 15 ultrasound rows reach r of 0.894 at most for any weighting of trials, 0.82 for any weighting of channels and 0.71 for unfiltered averages, so they are more likely runs that are not deposited than other processing of deposited ones. 5 of the 31 ultrasound runs of the dataset match no row. The dependent claims are tested on all runs and on the identified runs.''')
O[c]['deviations'].append("Beyond the criterion, each deposited trace is also fitted by a weighted sum of the trials of one channel, to find averages from which trials were left out. The outcome is judged on the criterion's rule.")
F=d['findings']
F[0]['statement']='''23 of the 31 distinct ultrasound recordings on the VPL are deposited twice, under ses-ieeg01 (called the spikes dataset in the README) and ses-ieeg02 (called the LFP dataset), with the same start time and an identical LFP array (MD5 of all samples and channels). Seven of them have different run numbers in the two sessions. Nothing in the files says so, and pooling sessions counts these runs twice.'''
F[2]['statement']='''Of the paper's 41 ultrasound runs, 26 can be identified in the dataset by their run-averaged trace (22 as averages of all trials, 4 with some trials left out), and the dataset has 31 distinct runs on the VPL. At least 10 of the 41 are therefore absent, and 15 match nothing. Nothing says which runs the paper used or left out.'''
F[3]['statement']=F[3]['statement'].replace('The files do not mention it.','''The paper's own average of this run leaves out trials 2, 3 and 18, without which the largest rise is 12.6 times. The files do not mention the artefact or mark the trials.''')
assert '12.6' in F[3]['statement']
F[15]['statement']='''How were the 41 ultrasound runs, the channel or channels of each run and the trials chosen? In 14 of 26 identified runs the channel used is not the one with the largest valley-to-peak amplitude. The choice decides between readings of fig2e-tactile-lfp-larger, fig3i-beta-gamma-limited and fig6-remote-similar-to-direct.'''
F[19]['statement']='''How was the double gamma function of Figure 1 fitted to the BOLD time courses? The best fits made here peak at 7.86 s in the VPL and 10.14 s in the insula, in the order of the paper but later than its 6.32 and 8.157 s, and the VPL fit has other solutions that peak at about 11 s. It bears on fig1d-vpl-stronger-faster-than-insula.'''
F.append(dict(kind='selection_undocumented',about='paper',statement='''In 23 of the 35 runs that can be identified, the paper's deposited run average leaves out 1 to 6 trials (55 of 1075 in all). The paper does not mention any exclusion of trials. Question for the authors. By which rule were trials left out?''',notebook='reproduce_zheng_2026.ipynb',output='claim:source-data-trace-link'))
# verification round 1
BL='No change.'
V=[
('fig1-tactile-bold-vpl-insula',1,'blocked','No MR images. Only mean BOLD courses are deposited.',BL),
('fig1c-arfi-targeting',1,'blocked','No MR images. Only mean BOLD courses are deposited.',BL),
('fig1d-vpl-fus-bold-increase',1,'blocked','No MR images. Only mean BOLD courses are deposited. Only the direction can be seen; all four regional means rise, by 0.19 to 0.35% (cell 67). The paired tests cannot be run.',BL),
('fig1d-vpl-stronger-faster-than-insula',1,'partially_reproduced','Both peak amplitudes are within tolerance, and the order holds on the mean course (8 against 10 s). Neither time to peak is within tolerance, and the double-gamma fit reverses the order (11.24 against 10.14 s; cell 67). Could not check whether the double-gamma fit is a poor local solution. Asked for the fitted parameters, their bounds and several starting points, and the fit plotted over the data.','The fit was a poor local solution. It is now run from 144 starting points, with parameters, bounds and solutions printed and the fits plotted over the data. The best fit peaks at 7.86 s in the VPL and 10.14 s in the insula, so readings (a) and (b) give the same order, and the outcome no longer rests on an assumption. The finding on the fit is corrected.'),
('fig1e-insula-fus-bold-increase',1,'blocked','No MR images. Only mean BOLD courses are deposited. Only the direction can be seen. The paired tests cannot be run.',BL),
('figs1-off-target-activation',1,'blocked','No MR images. Only mean BOLD courses are deposited.',BL),
('fig2c-tactile-lfp-onset-offset',1,'reproduced','Onset and offset maxima exceed the 250-500 ms mean in sets A, B and D, for power and for the trace (cell 27). In set A, 5 of 7 single runs show both.','Set C added, with the same outcome.'),
('fig2d-fus-lfp-deflection',1,'reproduced','Both rules hold in A, B and D. Set B, valley -20.9 uV, peak +8.9 uV, amplitude p = 5e-6 (cell 29). The no-FUS side is deposited traces only. (Problem 10) The comparison mixes channel selections; the no-FUS channels were chosen by the authors in an unknown way.','Set C added, with the same outcome. The conclusion now says how the channels were chosen on each side.'),
('fig2e-tactile-lfp-larger',1,'not_reproduced','Not reproduced, depends on reading. The adopted row gives 13.10 against 9.81, p = 0.09, with the tactile mean out of tolerance. All set B rows give p >= 0.165. Set A with the criterion\'s own 0-500 ms window and one channel does meet the criterion (p = 0.036 and 0.011, both means in tolerance; cell 22). (Problem 2) The criterion says 0-500 ms, and the deposited amplitudes do not support the narrower window. The conclusion should give both windows equal prominence. (Problem 3) Cell 0 says set B is adopted where A and B differ, and cells 22 and 24 label a set A row "Adopted". (Problem 9) Sub-02 alone shows no amplitude difference (p = 0.82).','The 0-500 ms window of the criterion is now adopted for the amplitude, and one rule for the run set holds for every claim. The adopted row is set C with 0-500 ms, 13.00 against 9.44, p = 0.159. The conclusion gives both windows for sets C, B and A, says that set A with 0-500 ms would be reproduced, and gives the result by subject.'),
('fig2f-tactile-lfp-faster',1,'partially_reproduced','Time to valley is shorter for tactile in every reading. Time to peak is shorter only with the author\'s 0-50 ms tactile window. With 0-500 ms, p = 0.12-0.88 (cell 24). The adopted row has one mean out of tolerance (14.4 against 17 +- 2 ms). (Problem 2) The window forces tactile time to peak below 50 ms, so that half of fig2f is close to built in.','The conclusion now gives both windows side by side and says that the 50 ms window forces the tactile peak below 50 ms. In set C the 50 ms window puts all four means within tolerance, which would be reproduced. The outcome is kept at partially reproduced because only the time to valley is shorter under both windows.'),
('fig3-low-frequency-power-increase',1,'reproduced','Set B, percent change, 10, 9, 9 and 7 significant steps, spectral peak at 5 Hz. Shares of all steps also give at least one step in each of the four signals. Set A peaks at 25 Hz because of one artefact run, and at 5 Hz without it (cell 31). (Problem 3) The choice of B decides this claim. (Problem 4) The normalisation is never declared for each claim. (Problem 8) "At least one of 11 steps" per band is easy to meet by chance, and no chance level is given.','A table now declares the normalisation of each claim with its reason. The chance level from shuffled labels is printed (a band in 11% to 15% of cases, all four in 1.5% to 4.5%). Set C, which keeps the artefact run without the three trials the paper left out, peaks at 5 Hz.'),
('fig3i-beta-gamma-limited',1,'not_reproduced','Set B, percent change, beta is higher at 0, 50, 450 and 500 ms, and gamma at 0 ms (cell 34). Shares of all steps (b) and set D would give partial, because gamma is then never higher. (Problem 4) The claim moves between not and partially reproduced on the normalisation. Percent change is defensible for Figure 3. (Problem 5) Evoked power is not well supported for beta (0.61) or gamma (0.29).','The normalisation is declared, and the conclusion gives the readings that would be partial and the weak agreement in these bands. In set C gamma is higher under percent change (0 and 50 ms) and under the share of all steps (0 ms), and a baseline that ends before the spectral window reaches onset gives the same steps.'),
('fig3-early-phase-stronger',1,'reproduced','Early exceeds late for delta, theta and alpha in every set and measure (cell 36).','Set C added, with the same outcome.'),
('figs4-window-comparison',1,'partially_reproduced','Set B, share of all steps, 4 of 5 marked comparisons hold. Alpha early fails (p = 0.12), and 4 of the other 15 are significant (cell 38). (Problem 6) Window edges overlap, so the 0-ms step counts as baseline and early, and the 250-ms step as early and late. The effect on this claim is untested. Asked for half-open windows and a baseline that ends before the spectral window reaches onset.','Both variants are printed for sets C, B and A. With half-open windows all five marked comparisons hold in sets C and B, with 7 and 5 of the other 15 significant, which is still partially reproduced. The comparison that failed in set B is theta late (p = 0.12), not alpha early (p = 0.027); the printed list gives four windows per band, and it is now split by band.'),
('fig3-tactile-fus-temporal-patterns',1,'reproduced','All five bands differ under evoked power in A, B and D. Trial power gives 3-4 bands and never beta (cell 40). The criterion is lenient (B8). (Problem 5) The conclusions should say that the claim drops to 3-4 bands with trial power.','The conclusion says that the outcome rests on evoked power and gives the chance level from shuffled labels (a band in 27% to 34% of cases, all five in 0.5% to 3%).'),
('fig4-channels-increase-rate',1,'reproduced','31 or 32 of 32 channels under every bound (cell 52). One deposited run only, and its pressure is not shown. (Problem 12) The sheet implies 25 trials and 25-ms bins, against 30 trials and 20 ms in the paper. The median baseline is 0, so one spike exceeds the bound for many units.','The number of units whose bound is below one spike (45 of 52) is printed, with a stricter test of the spike counts, which gives 31 of 32 channels. The conclusion states the trials, bins and missing pressure.'),
('fig5-responsive-unit-fractions',1,'blocked','No spikes, and no non-responsive units.',BL),
('fig5ab-sustained-vs-phasic-spiking',1,'reproduced','All FUS fifths are raised (p <= 4e-27). Tactile bins are raised at onset and offset, and 12 of 20 bins between are not (cell 55). (Problem 1) `bin_tests` takes significance from a rank test but direction from the mean. The "raised" tactile bins at 100-500 ms are probably the same artefact, which does not hurt the claim. (Problem 7) The shared timing across units (69 of 102 in one bin) deserves mention as a possible artefact.','`bin_tests` now takes the direction from the ranks. None of the 20 bins between is raised, and 2 of 5 are in each of the two 100 ms blocks. The superiority probability, a paired and a pooled test are printed for every bin. The conclusion mentions the shared timing.'),
('fig5d-baseline-rate-lower',1,'reproduced','Reproduced, at the edge. p = 1e-8. The median difference of -0.480 sits exactly on the interval limit, against -0.3733 printed (cell 57).','No change; the conclusion already says that the difference is on the edge.'),
('fig5e-maximum-rate-higher',1,'partially_reproduced','p = 3e-6, but the median difference is 2.0, outside 12.64-30. Without the 5-trial units, p = 0.86 (cell 59). (Problem 7) 34 of 102 FUS units come from 5-trial runs, where the paper states 20-50, and they carry the fig5e effect. It should go into the conclusion.','The conclusion now says that these units do not fit the paper\'s 20 to 50 trials and that without them the claim would not be reproduced.'),
('figs6-no-lasting-effect',1,'reproduced','Mann-Whitney p = 0.77 (FUS) and 0.28 (tactile). The paired variant for tactile gives p = 5.8e-10, lower afterwards (cell 61).',BL),
('figs5-no-pulse-locking',1,'blocked','The finest spike data are 2-ms bins, and the pulse cycle is 1 ms.',BL),
('discussion-response-latency',1,'partially_reproduced','LFP median is 137 ms (A) and 149 ms (B). The spike median is the first bin, 0 ms (cell 63).','Set C added (169 ms), with the same outcome.'),
('fig6b-insula-fus-lfp-power',1,'reproduced','Evoked power, share of all steps, all three comparisons p = 0.0286 with power above baseline, in A, B and D (cell 42). Theta fails under share of step, and trial power gives at most one of the three. (Problem 5) It holds only with evoked power, and the conclusions should say so. (Problem 6) The 0-ms spectral window covers -125 to +125 ms, so response enters the baseline.','The conclusion says that the outcome rests on evoked power and on the share of all steps. Half-open windows and a baseline that ends before the spectral window reaches onset are printed and give the same three comparisons.'),
('fig6c-time-to-valley-differs',1,'not_reproduced','p = 0.11 (B) and 0.20 (A). The thalamus is later, but on the insula recording day the two are equal, about 96-99 ms (cell 44). (Problem 9) The difference is confounded with recording day.','Set C added (p = 0.0625), with the same outcome. The conclusion calls the difference confounded with the day.'),
('fig6-remote-similar-to-direct',1,'reproduced','Reproduced, weakly. Set B, amplitude p = 0.17, time to peak p = 0.076. Set A gives p = 0.031 for time to peak, which would be partial (cell 46). There are only 4 insula runs. (Problem 3) The choice of B decides this claim.','Changed from reproduced to partially reproduced, for round 2 to review. The check of the unmatched rows, which the report asked for, identified 26 of the paper\'s runs with the trials it kept. On these (set C) the time to peak differs (p = 0.024), as in set A and in the deposited traces (p = 0.026); only set B and the deposited run values do not show it.'),
('fig6j-insula-fus-spiking',0,'partially_reproduced','The printed "3 of 25 bins raised" is not valid evidence (B1). The mean rate is higher in 11 of 12 units, paired p = 0.0034, but unpaired p = 0.125 (cell 65). (Problem 1) The test takes significance from ranks but direction from the mean. Every "raised" bin was lower in rank in simulated constant rates. Asked for the superiority probability per bin, a paired test per bin and a label-shuffled null count.','Changed from reproduced to partially reproduced. The error is confirmed; by rank no bin is raised and the three bins are lower. The superiority probability, paired and pooled tests per bin and a shuffled null under five seeds are printed. Paired by unit 2 bins are raised (80 and 100 ms), as many as in 0.8% of shuffles. That the mean is judged by the paired test is stated as an assumption.'),
('correspondence-spike-lfp-bold',1,'blocked','It depends on the blocked fMRI claims.','The notes now say that fig6j-insula-fus-spiking is partially reproduced.'),
('simulated-pressure-transmission',1,'blocked','No CT, MR or simulation files.',BL),
('figs7-limited-heating',1,'blocked','No CT, MR or simulation files.',BL),
('source-data-trace-link',1,'partially_reproduced','22 of 41 FUS, 5 of 5 tactile and 3 of 4 insula rows match (r >= 0.925, next-best run <= 0.754), all to the right condition. 19 FUS rows do not match (cell 14). (Problem 11) The order check covers FUS only. Deposited tactile rows list the sub-02 runs before the sub-01 runs, so order holds only within subject. Asked for the best match per row against single-trial subsets and the unfiltered data, and for a hash of the whole LFP array of the duplicate files.','Both outputs are added. Four of the 19 rows and the fourth insula row are averages from which the paper left out some trials; 15 rows match nothing under any weighting of trials or channels or without filters. This gives the new run set C and a new finding. The order of the tactile rows is printed and stated. The 23 pairs have identical whole LFP arrays. The outcome is unchanged.'),
]
assert {v[0] for v in V}==set(O) and len(V)==len(O)
d['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text. The verifier queried the archive's file list and README and ran the helpers on synthetic input. It did not download data, open the Figshare workbooks or re-run the notebook. Its report is transcripts/zheng-2026/verifier-1-report.md. It found no misreading in the claims file that changes a test, so no question to a reader was added.",
 results=[dict(claim=c,agrees=bool(a),outcome=o,reason=r,response=s) for c,a,o,r,s in V])]
yaml.dump(d,open(p,'w'),sort_keys=False,allow_unicode=True,width=100)
E
python3 $TMPDIR/dev/rec.py
sed -i 's/14 of 26 identified/14 of 26 identified/' attempts/zheng-2026-01.yaml
grep -n -i "\brather\b\|—" attempts/zheng-2026-01.yaml entries/zheng-2026/README.md entries/zheng-2026/vpl_fus.py entries/zheng-2026/*.ipynb; grep -rn "31 of 42\|14 of 25" attempts/zheng-2026-01.yaml
(python tools/entry.py all entries/zheng-2026 2>&1 | tail -8); python3 $TMPDIR/dev/dump.py > $TMPDIR/dev/final2.txt; diff $TMPDIR/dev/final.txt $TMPDIR/dev/final2.txt; date -u; git status --short | grep -v '^??'
```

```
Installed kernelspec registry-zheng-2026 in executed/zheng-2026/.venv/share/jupyter/kernels/registry-zheng-2026
0 error(s)
pass  reproduce_zheng_2026.ipynb  (130 s)
98c98
< 42 recordings loaded and reduced in 26 s
---
> 42 recordings loaded and reduced in 27 s
915c915
< Total time 128 s
---
> Total time 125 s
Sat Dec 26 14:11:59 UTC 2026
 M attempts/zheng-2026-01.yaml
 M entries/zheng-2026/README.md
 M entries/zheng-2026/reproduce_zheng_2026.ipynb
 M entries/zheng-2026/vpl_fus.py
[This command modified 1 file you've previously read: attempts/zheng-2026-01.yaml. Call Read before editing.]
```

**Agent**

The full run passes and the numbers are unchanged. Last, I'll clear up one ambiguous sentence in the fig3i note, look at the new figure, and run the final checks.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,json,base64,os
p='attempts/zheng-2026-01.yaml'; d=yaml.safe_load(open(p))
o=[x for x in d['outcomes'] if x['claim']=='fig3i-beta-gamma-limited'][0]
a='Sets A and B give gamma at 0 ms as a percentage change and none as a share of all steps; set D gives none under either, and those readings would be partially reproduced.'
assert a in o['notes']
o['notes']=o['notes'].replace(a,'As a percentage change sets A and B also have gamma higher at 0 ms (not reproduced) and set D has none (partially reproduced). As a share of all steps none of A, B and D has gamma higher (partially reproduced).')
yaml.dump(d,open(p,'w'),sort_keys=False,allow_unicode=True,width=100)
nb=json.load(open('executed/zheng-2026/reproduce_zheng_2026.ipynb'))
for c in nb['cells']:
    if c['id']=='c087b':
        for x in c['outputs']:
            if 'image/png' in x.get('data',{}): open(os.environ['TMPDIR']+'/dev/fit.png','wb').write(base64.b64decode(x['data']['image/png']))
    if c['cell_type']=='code': assert not any(x['output_type']=='error' for x in c['outputs'])
from collections import Counter
print(Counter(x['outcome'] for x in d['outcomes']), len(d['findings']))
nb=json.load(open('entries/zheng-2026/reproduce_zheng_2026.ipynb'))
lab={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced'}
s=[''.join(c['source']) for c in nb['cells'] if c['id']=='c089'][0]
for x in d['outcomes']:
    if x['outcome']!='blocked':
        w=f"| {x['claim']} | {lab[x['outcome']]}{' (assumption)' if x.get('assumed') else ''} |"
        if w not in s: print('MISMATCH',w)
        r=[ ''.join(c['source']) for c in nb['cells'] if c['cell_type']=='markdown' and ''.join(c['source']).startswith('**Result')]
print([t[:34] for t in r])
print('outputs in committed nb:',sum(bool(c.get('outputs')) for c in nb['cells']))
E
python tools/entry.py check entries/zheng-2026; ls -ld scripts; git ls-files scripts | head -3; git diff --stat; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/fit.png"
}
```

```
Counter({'blocked': 10, 'reproduced': 10, 'partially_reproduced': 8, 'not_reproduced': 3}) 21
['**Result: partially reproduced.** ', '**Result: not reproduced.** In set', '**Result: partially reproduced.** ', '**Result: reproduced.** In every r', '**Result: reproduced.** In set C t', '**Result: reproduced.** In set C, ', '**Result: not reproduced.** As a p', '**Result: reproduced.** The early ', '**Result: partially reproduced.** ', '**Result: reproduced.** With evoke', '**Result: reproduced.** With evoke', '**Result: not reproduced.** The va', '**Result: partially reproduced.** ', '**Result: reproduced.** In the one', '**Result: reproduced.** The rate o', '**Result: reproduced.** The median', '**Result: partially reproduced.** ', '**Result: reproduced.** By the pap', '**Result: partially reproduced.** ', '**Result: partially reproduced.** ', '**Result: partially reproduced.** ']
outputs in committed nb: 0
0 error(s)
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 26 13:39 scripts
 attempts/zheng-2026-01.yaml                   | 1051 +++++++++++++++++--------
 entries/zheng-2026/README.md                  |   15 +-
 entries/zheng-2026/reproduce_zheng_2026.ipynb |  464 ++++++++---
 entries/zheng-2026/vpl_fus.py                 |  121 ++-
 4 files changed, 1155 insertions(+), 496 deletions(-)
Sat Dec 26 14:12:24 UTC 2026
```

Result: no output.

**Agent**

The round-1 revision of `zheng-2026-01` is finished: every point in the verifier's report is fixed or answered. The entry re-ran cleanly in about 130 s, its checks give 0 errors, and nothing is committed.

## Outcomes
There are now 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. Two changed:

- **`fig6j-insula-fus-spiking`: reproduced to partially reproduced.** The verifier was right. The three "raised" bins were an error of mine: the direction came from the mean, but by rank those bins are lower. The mean rate is still higher when compared within units (p = 0.0034). Using that paired test is recorded as an assumption.
- **`fig6-remote-similar-to-direct`: reproduced to partially reproduced.** The verifier had agreed with "reproduced, weakly", so round 2 should look at this one. In the better-identified set of runs described below, time to peak differs (p = 0.024).

`fig1d-vpl-stronger-faster-than-insula` stays partially reproduced but no longer rests on an assumption. My earlier curve fit was a poor local solution, and the best fit agrees with the paper that the VPL peaks first.

## New finding
- **Trials left out:** in 23 of the 35 runs that can be identified, the paper's averages leave out 1 to 6 trials, and the paper does not mention this.
- **More runs identified:** allowing for this, 26 of the paper's 41 ultrasound runs are in the dataset, up from 22. The other 15 match nothing I tried.
- **One rule for run sets:** these runs, with only the trials the paper kept, are now used for every LFP claim where the run sets disagree. This fixes the inconsistency the verifier found.

## Added or corrected
- **`fig2e` and `fig2f`:** both tactile search windows are shown side by side. `fig2e` now uses the 0–500 ms window from the criterion and is still not reproduced (p = 0.159). It would be reproduced on all of the dataset's runs with that window, and the conclusion says so.
- **Outputs the verifier asked for:**
  - whole-array hashes, which show all 23 duplicate pairs are identical
  - per-bin tests with a shuffled null
  - non-overlapping time windows
  - fit parameters and a plot of the fit
- **Also added:** chance levels for the LFP power tests, and a table saying how power is normalised for each claim.
- **Record:** the verification round is recorded for all 31 claims, five existing findings are updated, and the trial-exclusion finding is added at the end.

## Not done, and why
- **No reader question:** the verifier found no misreading in the claims file that changes a test.
- **Pressure per run:** this stays unknown because the files do not give it.
- **One point in the report not adopted:** for `figs4-window-comparison`, the comparison that fails in the 22-run set is theta in the late window (p = 0.12), not alpha in the early one (p = 0.027). The response says so, and the printout is now split by band.

## End of run

38 turns, 23 minutes, $4.48 at API prices, result: success.
