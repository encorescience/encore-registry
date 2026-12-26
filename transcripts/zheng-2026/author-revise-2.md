# zheng-2026 · author-revise-2 · run 51961773536

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/zheng-2026/verifier-2-report.md; ls -R entries/zheng-2026 | head -80; ls transcripts/zheng-2026 paper questions; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/effea6a9-0e06-407c-b799-85d45f5b80b8/tool-results/bojxbh7fh.txt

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
Sat Dec 26 14:38:58 UTC 2026
**Report: verifier, round 2, Zheng et al. 2026 on OPENNEURO:ds008610 1.0.0**

I read the notebook outputs and figures, `vpl_fus.py`, the claims file, the attempt record, the README and the paper text. I did not download data or re-run the notebook. Cell numbers count from 0.

The claims file and the record both hold 31 claims, with the same ids. The outcomes are 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. The Summary and README tables agree with the record.

## 1. Outcomes and assumptions

"Stated" means that the assumption is written in the record and I find it reasonable.

| Claim | Outcome in record | Agree | Assumptions and comments |
|---|---|---|---|
| source-data-trace-link | partially | yes | None flagged. 22 of 41 FUS rows match by the criterion, and 26 once left-out trials are allowed (cell 14). |
| fig2c-tactile-lfp-onset-offset | reproduced | yes | Stated. Holds in sets A to D (cell 30). |
| fig2d-fus-lfp-deflection | reproduced | yes | Stated. Holds in sets A to D and in each subject (cell 33). |
| fig2e-tactile-lfp-larger | not | yes | Stated. Rests on the run set: set A with 0–500 ms would be reproduced (p = 0.036, cell 23). |
| fig2f-tactile-lfp-faster | partially | yes, with a reservation | Stated, but the outcome does not follow from the criterion (see 3a). |
| fig3-low-frequency-power-increase | reproduced | yes | Stated (cell 36). |
| fig3i-beta-gamma-limited | not | yes | Stated. The share of all steps in A, B and D, and percent change in D, would give partial (cell 40). |
[... 449 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 50,
 "limit": 390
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
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 440,
 "limit": 380
}
```

```
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
451	  memory, record the claim as blocked, `too_large`, with the estimate, and do
452	  not run it. To survey the dataset, read each file's
453	  metadata and array shapes, not its data.
454	
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
wc entries/zheng-2026/*; cat questions/zheng-2026.yaml; cat entries/zheng-2026/README.md entries/zheng-2026/entry.yaml; grep -rl zheng-2026 --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; cat transcripts/zheng-2026/author-revise-1-report.md
```

```
53    644   3899 entries/zheng-2026/README.md
    24    127    970 entries/zheng-2026/entry.yaml
  1876  14484 111300 entries/zheng-2026/reproduce_zheng_2026.ipynb
     9      9     68 entries/zheng-2026/requirements.in
  1643   3306 134567 entries/zheng-2026/requirements.lock.txt
   431   2673  20694 entries/zheng-2026/vpl_fus.py
  4036  21243 271498 total
cat: questions/zheng-2026.yaml: No such file or directory
# Zheng et al. (2026) from OpenNeuro ds008610

Tests the findings of [Zheng et al. (2026)](https://doi.org/10.1038/s41467-026-75826-8) on
[OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), which holds local field
potentials (LFP) recorded in the thalamic nucleus VPL of two macaques during focused ultrasound (FUS)
and tactile stimulation. The dataset has no spikes, no control without ultrasound and no fMRI. Claims
on those use the paper's source data on
[Figshare](https://doi.org/10.6084/m9.figshare.32329938.v1) where it holds them, and are blocked
where it does not.

| Claim | Outcome |
|---|---|
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
wc attempts/zheng-2026-01.yaml claims/zheng-2026.yaml; ls -la executed/zheng-2026; cat entries/zheng-2026/vpl_fus.py; cat transcripts/zheng-2026/verifier-1-report.md
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/effea6a9-0e06-407c-b799-85d45f5b80b8/tool-results/bk95c2kpl.txt

Preview (first 2KB):
  1042  11712  71752 attempts/zheng-2026-01.yaml
   873   8561  55680 claims/zheng-2026.yaml
  1915  20273 127432 total
total 664
drwxr-xr-x 3 runner runner   4096 Dec 26 14:17 .
drwxr-xr-x 3 runner runner   4096 Dec 26 14:38 ..
-rw-r--r-- 1 runner runner    314 Dec 26 14:17 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 14:14 .venv
-rw-r--r-- 1 runner runner 657170 Dec 26 14:17 reproduce_zheng_2026.ipynb
-rw-r--r-- 1 runner runner    168 Dec 26 14:17 result.json
"""Loading and measures for OPENNEURO:ds008610 (snapshot 1.0.0) and the paper's source data
(FIGSHARE:32329938, version 1). Zheng et al. (2026), doi:10.1038/s41467-026-75826-8.

Where the parameters come from.
- Notch at 60 and 120 Hz, band-pass 1 to 150 Hz, trials averaged within a run, one value per run,
  Hann window of 0.25 s, bands, baseline of 500 ms: the criteria of fig2e-tactile-lfp-larger and
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/zheng-2026-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: zheng-2026-01
3	datasets:
4	- archive: openneuro
5	  id: ds008610
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds008610.v1.0.0
8	  relation: primary
9	paper: doi:10.1038/s41467-026-75826-8
10	date: '2026-12-26'
11	entry: zheng-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1023 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
f=glob.glob('executed/zheng-2026/*.ipynb')[0]
nb=json.load(open(f)); out=open('/tmp/claude/nb.txt','w') if __import__('os').path.isdir('/tmp/claude') else None
import os
p=os.environ.get('TMPDIR','/tmp/claude')+'/nb.txt'
o=open(p,'w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### [{i}] {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+'\n')
    for x in c.get('outputs',[]):
        t=''.join(x.get('text',[]) or x.get('data',{}).get('text/plain',[]))
        o.write('--- OUT\n'+t+'\n')
o.close(); print(p, os.path.getsize(p))
E
```

```
/tmp/claude-1001/nb.txt 177674
```

**Agent calls Bash**

```bash
cat entries/zheng-2026/vpl_fus.py; ls questions | head -0; cat questions/README.md | head -60
```

```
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
- Valley and peak are searched in the 500 ms of stimulation, the peak after the valley (criterion of
  fig2e-tactile-lfp-larger, detail 3). Assumption, for the tactile latencies only: 0 to 50 ms. The
  Results put the tactile peak at about 24 ms, right after the valley, and Figure 2 shows that part in
  an expanded view. Both windows are shown.
- `explain_rows`: which trials the paper averaged is not stated. It is read from the paper's deposited
  traces by least squares; a trial is kept when its weight is above half the largest.
- Assumption: power is that of the run-averaged trace (`evoked_power`), as the Methods average the
[... 422 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown 
3	# Reproducing Zheng et al. (2026) from OpenNeuro ds008610
4	
5	Paper. Zheng N, Yang PF, Phipps MA, et al. (2026). Transcranial focused ultrasound modulates spiking,
6	LFP, and BOLD activity in the primate thalamus. *Nature Communications*.
7	[doi:10.1038/s41467-026-75826-8](https://doi.org/10.1038/s41467-026-75826-8). The claims file was written
8	from the version of record (PMC13500481) and its Supplementary Information.
9	
10	Dataset. [OPENNEURO:ds008610](https://openneuro.org/datasets/ds008610/versions/1.0.0), snapshot 1.0.0,
11	doi:10.18112/openneuro.ds008610.v1.0.0 (openneuro:ds008610/1.0.0). The paper cites no version of it, and 1.0.0 is the only published
12	snapshot. It holds the 1-kHz local field potential (LFP) of two macaques, recorded with 32 channels in the
13	thalamic nucleus VPL during focused ultrasound (FUS) on the VPL, FUS on the insula, and tactile stimulation. It has no
14	spikes, no control without FUS, and no fMRI. The identifier of every NWB file and events table read is printed in the data check.
15	
16	Second source. The paper's Data availability statement names a Figshare record of source data,
17	[doi:10.6084/m9.figshare.32329938.v1](https://doi.org/10.6084/m9.figshare.32329938.v1) (figshare:32329938/1, the only version). It
18	holds run-averaged LFP traces, band powers per run, and the firing rates of the responsive units, processed by the authors.
19	Claims the OpenNeuro dataset cannot test alone use it: "with inputs" takes only the 15 runs without FUS (or, for one claim, the spikes)
20	from it, "elsewhere" is tested on it alone. Those tests start from the authors' processed values, so they check the paper's last
[... 2171 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/zheng-2026/verifier-1-report.md; head -80 claims/zheng-2026.yaml; grep -n -i -A3 "1b" claims/zheng-2026.yaml | head -60
```

```
**Report: verifier, round 1, Zheng et al. 2026 on OPENNEURO:ds008610 1.0.0**

I read the notebook outputs, `vpl_fus.py`, the claims file and the paper. I queried the archive's file list and README, and ran the helpers on synthetic input. I did not download data, open the Figshare workbooks or re-run the notebook.

## A. Outcomes

"Set A" is all 31 distinct FUS runs. "Set B" is the 22 runs matched to deposited traces. "Set D" is the deposited traces.

| Claim | My outcome | Reason |
|---|---|---|
| source-data-trace-link | partially_reproduced | 22 of 41 FUS, 5 of 5 tactile and 3 of 4 insula rows match (r ≥ 0.925, next-best run ≤ 0.754), all to the right condition. 19 FUS rows do not match (cell 14). |
| fig2c-tactile-lfp-onset-offset | reproduced | Onset and offset maxima exceed the 250–500 ms mean in sets A, B and D, for power and for the trace (cell 27). In set A, 5 of 7 single runs show both. |
| fig2d-fus-lfp-deflection | reproduced | Both rules hold in A, B and D. Set B: valley −20.9 µV, peak +8.9 µV, amplitude p = 5e-6 (cell 29). The no-FUS side is deposited traces only. |
| fig2e-tactile-lfp-larger | not_reproduced, depends on reading | The adopted row gives 13.10 against 9.81, p = 0.09, with the tactile mean out of tolerance. All set B rows give p ≥ 0.165. Set A with the criterion's own 0–500 ms window and one channel does meet the criterion (p = 0.036 and 0.011, both means in tolerance; cell 22). |
| fig2f-tactile-lfp-faster | partially_reproduced | Time to valley is shorter for tactile in every reading. Time to peak is shorter only with the author's 0–50 ms tactile window. With 0–500 ms, p = 0.12–0.88 (cell 24). The adopted row has one mean out of tolerance (14.4 against 17 ± 2 ms). |
| fig3-low-frequency-power-increase | reproduced | Set B, percent change: 10, 9, 9 and 7 significant steps, spectral peak at 5 Hz. Shares of all steps also give at least one step in each of the four signals. Set A peaks at 25 Hz because of one artefact run, and at 5 Hz withou
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/zheng-2026.yaml'))
for c in d['claims']:
    if c['id'] in('fig2e-tactile-lfp-larger','fig2f-tactile-lfp-faster','fig6c-time-to-valley-differs','fig6-remote-similar-to-direct','fig6j-insula-fus-spiking','source-data-trace-link','fig3-low-frequency-power-increase','fig3-tactile-fus-temporal-patterns','fig4-channels-increase-rate'):
        print(c['id'],'|',c.get('data'),'|',c['criterion'],'\n   EXP',c.get('expected'),'\n')
print([(k,v) for k,v in d.items() if k!='claims'])
E
grep -n "data:" claims/zheng-2026.yaml; grep -n -i "spreadsheet\|opened" claims/zheng-2026.yaml
grep -rn "findings:" -A8 attempts/*.yaml | grep -A8 "verdict\|agrees" | head -20
python3 - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f))
    for v in d.get('verifications',[]) or []:
        if v.get('findings'): print(f, yaml.safe_dump(v['findings'],width=110)[:900], v['reviewed'][:500]); break
    else: continue
    break
E
```

```
Sat Dec 26 14:39:35 UTC 2026
fig2e-tactile-lfp-larger | None | LFP trace method, used by every claim on LFP traces. From Methods, Electrophysiological data acquisition and analysis, Analysis. Raw LFP notch-filtered at 60 and 120 Hz, then band-passed 1 to 150 Hz; trials cut from 1 s before to 1.5 s after onset; trials averaged within a run; valley-to-peak amplitude and latencies taken from the run average; the channels with the strongest LFP response in each run selected; one value per run. Test, two-tailed Mann-Whitney on runs (Figure 2 legend). Reproduced when tactile exceeds FUS at p < 0.05 and both means are within tolerance; partially reproduced when the test and direction hold and a mean does not.
Open details and their readings. (1) Channels, number and measure of strength not stated; (a) the one channel with the largest valley-to-peak amplitude in the run average, (b) the mean over several of the strongest channels, the number being the author's stated assumption. (2) Z-score, not described; (a) the run average against the mean and SD over time of its own baseline, (b) single trials z-scored on their baseline before averaging. The baseline is the 500 ms before onset, which the Methods define for the power spectra. (3) Search window for valley and peak, not stated; the stimulation period, 0 to 500 ms, with (a) the peak as the maximum after the valley, as the text describes a valley followed by a rebound, or (b) valley and peak as the minimum and maximum of the window in either order. (4) The rule that kept 41 runs at 35 of 109 thalamus locations is not stated; (a) all FUS runs on the thalamus in the data, (b) the 41 runs of the paper if the data identify them. Filter type and order are not stated; FieldTrip's default (two-pass Butterworth) is a standard choice. 
   EXP [{'quantity': 'z-scored valley-to-peak amplitude, tactile (tolerance is the printed SEM)', 'value': 15.33, 'tolerance': 2.0, 'unit': 'z'}, {'quantity': 'z-scored valley-to-peak amplitude, FUS (t
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -o -i ".\{200\}group-level.\{200\}" *.txt | head; grep -n -o ".\{300\}FDR.\{200\}" *.txt | head -5; grep -n -o "Fig[a-z. ]*1b.\{200\}" *.txt | head; cd ..
cat > $TMPDIR/p.py <<'E'
import sys; sys.path.insert(0,'entries/zheng-2026')
import vpl_fus as v
b,_=v.figshare_books()
for s,x in b['Figure5'].items(): print(s,[r[:6] for r in x[:2]], sorted({str(q)[:12] for q in x[0]})[:12])
print(b['Figure6']['Figure6c'][:3]); print(b['Figure6']['Figure6j'][:1])
E
executed/zheng-2026/.venv/bin/python $TMPDIR/p.py
git status --short | head; python3 - <<'E'
import json
nb=json.load(open('entries/zheng-2026/reproduce_zheng_2026.ipynb'))
print(nb['metadata'], len(nb['cells']), nb['cells'][11].keys(), json.dumps(nb,indent=1,ensure_ascii=False)+"\n"==open('entries/zheng-2026/reproduce_zheng_2026.ipynb').read())
E
```

```
25:ophysiological studies outside the MRI environment, we first used fMRI to identify the VPL and insular cortex that respond to tactile stimulation as FUS targets in each animal. Figure 1b presents the group-level fMRI activation map evoked by FUS stimulation of the VPL nucleus, displayed on four selected coronal and two sagittal slices. BOLD activation was detected at both the VPL and posterior insular cortex
35:he insular cortex. The fMRI activation focus identified in the insular cortex was subsequently used as the remote target for FUS stimulation during electrophysiology recordings in these subjects. The group-level whole-brain fMRI activation map is presented in Supplementary Fig. S1 . Event-averaged fMRI BOLD time courses extracted from both the VPL nucleus and the posterior insular cortex exhibited hemodynami
65:-stimulus time histogram (PSTH) plots, were detected at nearly all electrode channels (Fig. 4b ). The spike waveform isolated at each channel is displayed alongside the PSTH plots. Figure 5 shows the group-level quantification and comparison with tactile stimulus-evoked spiking activity changes. Increased spiking activity—shown in the spike raster plots and PSTH plot of the spiking rate—was sustained through
171:d then linearly interpolated and registered to the high-resolution T 1 -weighted anatomical images for display. All fMRI activation maps were later registered to the macaque monkey atlas (NMT v2) for group-level quantification using SPM12/MATLAB19. Details of the procedures are similar to what has been described in our previous publications 1 . For ROI-based time-course analyses, BOLD signal change was quant
25:n setup, including FUS stimulation of the hand region within the VPL that responds to tactile stimulation of one hand (left coronal fMRI activation insert), together with multichannel electrode-array recording from the same site. b Representative fMRI BOLD activation map (thresholded at t = 2, with FDR-corrected q < 0.05) in response 
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e1.py <<'E'
import json,sys
P='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=json.load(open(P))
def rep(i,a,b,n=1):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==n,(i,a,s.count(a))
    nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
# 11: all 21 wide files
rep(11,'''wide = info[info.channels == 96].file.iloc[0]
with v.open_nwb(files, wide) as f:
    x = f["acquisition/lfp/data"][:20000]
status = v.read_table(files, wide.replace("_ieeg.nwb", "_channels.tsv")).status
print(f"files with 96 channels: {(info.channels == 96).sum()}; in {wide.split('/')[-1]} channels 33 to 96 hold only zeros "
      f"(first 20 s): {bool((x[:, 32:] == 0).all())}; their status: {status[32:].unique().tolist()}")
''','''wide = info[info.channels == 96].file.tolist()
used = [v.channels_with_signal(files, n) for n in wide]           # every sample of every channel
status = [v.read_table(files, n.replace("_ieeg.nwb", "_channels.tsv")).status for n in wide]
print(f"files with 96 channels: {len(wide)}; all samples of channels 33 to 96 are zero in {sum(not u[32:].any() for u in used)} of them, and "
      f"channels 1 to 32 all hold a signal in {sum(bool(u[:32].all()) for u in used)}; "
      f"files whose channels.tsv marks all of 33 to 96 good: {sum(len(s) == 96 and (s[32:] == 'good').all() for s in status)}")
''')
rep(14,'''cut_n = hit.left_out.map(len)
''','''cut_n = hit.left_out.map(len)
print("  FUS rows matched by the average of all trials:", int((hit.matched & (hit.traces == "FUS")).sum()), "; of these, with trials left out:",
      int((hit.matched & (hit.traces == "FUS") & (cut_n > 0)).sum()), "; FUS rows identified only with trials left out:", int((~hit.matched & (hit.traces == "FUS")).sum()))
''')
# 28
rep(28,'(("FUS", tr["A"]["FUS"], "FUS", "FUS on VPL, 31 runs"), ("no FUS", dep["no FUS"], "no FUS", "no FUS, 15 deposited"),','(("FUS", tr["C"]["FUS"], "FUS", "FUS on VPL, 26 runs"), ("no FUS", dep["no FUS"], "no FUS", "no FUS, 15 deposited"),')
rep(28,'("tactile", tr["A"]["tactile"], "tactile", "tactile, 7 runs")','("tactile", tr["C"]["tactile"], "tactile", "tactile, 5 runs")')
rep(28,'enumerate(main["q"].items())','enumerate(pick("C", 500)["q"].items())')
# 36
rep(36,'''def spectral_peak(p):
    q = (p / p[:, :, v.SBASE].mean(2, keepdims=True) - 1).mean(0)[1:][:, STIM]
    a = np.unravel_index(q.argmax(), q.shape)
    return f"{a[0] + 1} Hz''','''def spectral_peak(p, grid=1):
    q = (p / p[:, :, v.SBASE].mean(2, keepdims=True) - 1).mean(0)[1:][:, STIM]
    a = np.unravel_index(q.argmax(), q.shape)
    return f"{(a[0] + 1) * grid} Hz''')
rep(36,'''print("   set A without the run with''','''print("   set C on the 4-Hz grid: evoked", spectral_peak(P4["FUS"], 4))
print("   set A without the run with''')
# 49
rep(49,'''chance(b"zheng''','''def tactile_steps(base):
    return {b: tuple(sum(len(q) for q in v.steps_that_differ(v.percent(Q["FUS"], b, base=base), v.percent(Q["tactile"], b, base=base), w)) for w in (STIM, LONG)) for b in list(v.BANDS)[1:]}
print("  evoked set C, percent change (c), baseline steps that end before onset", tactile_steps(v.CLEAN))
print("  gamma power in the baseline steps -0.5 to -0.05 s, share of all steps, median over runs, set C:",
      {g: [float(f"{x:.2g}") for x in np.median(v.share_all(Q[g], "gamma")[:, v.SBASE], 0)] for g in ("FUS", "tactile")})
chance(b"zheng''')
# 55
rep(55,'''print("On the day of the insula runs (sub-02, 2023-05-22) against all insula runs:")
for s in "CBA":
    q = {g: np.array([v.valley_peak(v.zscore(x))[0, 1] for x in tr[s][g]]) for g in ("insula", "FUS")}
    k = np.array([runs.start[r].startswith("2023-05-22") for r in who[s]["FUS"]])
    print(f"  set {s}: thalamus {q['FUS'][k].mean():.1f} ms (n = {k.sum()}) {q['FUS'][k].tolist()}, insula {q['insula'].mean():.1f} ms, p = {mw(q['FUS'][k], q['insula']):.3f}; thalamus on other days {q['FUS'][~k].mean():.1f} ms")''',
'''traced = {g: np.array([v.valley_peak(v.zscore(x))[0, 1] for x in dep[g]]) for g in ("insula", "FUS")}
given = {"insula": c6[:4, 3], "FUS": c6[:41, 4]}
print("Which side makes the difference, same 4 and 41 rows (p):", {f"insula {a}, thalamus {b}": round(mw(x["insula"], y["FUS"]), 4)
      for a, x in (("from the trace", traced), ("as deposited", given)) for b, y in (("from the trace", traced), ("as deposited", given))})
print("  insula rows, from the trace", traced["insula"].tolist(), "and as deposited", given["insula"].tolist(), "; thalamus rows that differ by more than 10 ms:",
      [(int(a), int(b)) for a, b in zip(traced["FUS"], given["FUS"]) if abs(a - b) > 10], "(from the trace, as deposited)")
def by_subject_and_day(col, unit, orders=(True,)):
    """The insula runs, all of sub-02 on 2023-05-22, against the thalamus runs of the same subject, the same day and the rest."""
    for ordered in orders:
        for s in "CBA":
            q = {g: np.array([v.valley_peak(v.zscore(x), .5, ordered)[0, col] for x in tr[s][g]]) for g in ("insula", "FUS")}
            day = np.array([runs.start[r].startswith("2023-05-22") for r in who[s]["FUS"]])
            two = subject(s, "FUS", "sub-02")
            print(f"  set {s}, peak {'after valley' if ordered else 'in any order'}: insula {q['insula'].mean():.1f} {unit};", "; ".join(
                f"thalamus, {name} {q['FUS'][k].mean():.1f} (n = {k.sum()}, p = {mw(q['insula'], q['FUS'][k]):.3f})"
                for name, k in (("same day", day), ("other days", ~day), ("sub-02", two), ("sub-01", ~two))))
print("Insula runs (all sub-02, 2023-05-22) against groups of thalamus runs, time to valley:")
by_subject_and_day(1, "ms")''')
rep(58,'''print("\\nBand power, share''','''print("\\nInsula runs (all sub-02, 2023-05-22) against groups of thalamus runs, amplitude and then time to peak:")
by_subject_and_day(0, "z", (True, False))
by_subject_and_day(2, "ms", (True, False))
print("\\nBand power, share''')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
H='entries/zheng-2026/vpl_fus.py'; s=open(H).read()
a='''def hash_all('''
assert s.count(a)==1
s=s.replace(a,'''def channels_with_signal(files, name):
    """For each channel of one file, whether any sample differs from zero. The whole array is read, as a stream."""
    with open_nwb(files, name) as f:
        d = f["acquisition/lfp/data"]
        offset, shape = d.id.get_offset(), d.shape

    def scan():
        row, seen, rest, used = shape[1] * 8, 0, b"", np.zeros(shape[1], bool)
        r = fetch(files[name]["urls"][0], headers={"Range": f"bytes={offset}-{offset + shape[0] * row - 1}"}, timeout=600, stream=True)
        for block in r.iter_content(2**22):
            rest += block
            k = len(rest) // row
            used |= (np.frombuffer(rest[:k * row], "<f8").reshape(k, -1) != 0).any(0)
            seen, rest = seen + k, rest[k * row:]
        if seen != shape[0]:
            raise OSError(f"{name}: {seen} of {shape[0]} samples")
        return used
    return patiently(scan)


def hash_all(''')
open(H,'w').write(s)
E
python3 $TMPDIR/e1.py
sed -i 's/used = \[v.channels_with_signal(files, n) for n in wide\] /used = [v.channels_with_signal(files, n) for n in wide] /' entries/zheng-2026/reproduce_zheng_2026.ipynb
cat > $TMPDIR/t.py <<'E'
import sys,time; sys.path.insert(0,'entries/zheng-2026')
import vpl_fus as v
f=v.snapshot(); t=time.time(); u=v.channels_with_signal(f,'sub-02/ses-ieeg01/ieeg/sub-02_ses-ieeg01_task-FUS_acq-VPL_run-016_ieeg.nwb'); print(time.time()-t,u.sum(),u[:32].all())
E
executed/zheng-2026/.venv/bin/python $TMPDIR/t.py; nproc
```

```
2.922673225402832 32 True
4
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/zheng-2026 2>&1 | tail -15; date -u
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open('executed/zheng-2026/reproduce_zheng_2026.ipynb'))
for i in map(int,sys.argv[1:]):
    print('#####',i)
    for x in nb['cells'][i].get('outputs',[]): print(''.join(x.get('text',[]) or x.get('data',{}).get('text/plain',[])))
E
python3 $TMPDIR/show.py 11 28 55 58 91; python3 $TMPDIR/show.py 14 36 49 | grep -n "with trials left out\|4-Hz\|before onset\|gamma power\|Chance"
```

```
Sat Dec 26 14:40:53 UTC 2026
Installed kernelspec registry-zheng-2026 in executed/zheng-2026/.venv/share/jupyter/kernels/registry-zheng-2026
0 error(s)
pass  reproduce_zheng_2026.ipynb  (177 s)
Sat Dec 26 14:44:06 UTC 2026
##### 11
species, participants.tsv: {'sub-01': 'Macaca fascicularis', 'sub-02': 'Macaca mulatta'}
species, NWB files:       {'sub-01': ['Macaca mulatta'], 'sub-02': ['Macaca mulatta']}
days of recording under one session label: {('sub-01', 'ses-ieeg01'): 3, ('sub-01', 'ses-ieeg02'): 3, ('sub-01', 'ses-ieeg03'): 2, ('sub-02', 'ses-ieeg01'): 3, ('sub-02', 'ses-ieeg02'): 3, ('sub-02', 'ses-ieeg03'): 1, ('sub-02', 'ses-ieeg04'): 1}

files with 96 channels: 21; all samples of channels 33 to 96 are zero in 21 of them, and channels 1 to 32 all hold a signal in 21; files whose channels.tsv marks all of 33 to 96 good: 21
tactile events: columns ['onset', 'duration', 'trial_type', 'stim_site'] ; duration [0.02] s; paper: 500 ms

ultrasound events: columns ['onset', 'duration', 'trial_type', 'stim_site']

sidecar fields of all runs: ['CogAtlasID', 'CogPOID', 'DeviceSerialNumber', 'ECGChannelCount', 'ECOGChannelCount', 'EEGChannelCount', 'EMGChannelCount', 'EOGChannelCount', 'ElectrodeManufacturer', 'ElectrodeManufacturersModelName', 'HardwareFilters', 'InstitutionAddress', 'InstitutionName', 'InstitutionalDepartmentName', 'Instructions', 'Manufacturer', 'ManufacturersModelName', 'MiscChannelCount', 'PowerLineFrequency', 'RecordingDuration', 'RecordingType', 'SEEGChannelCount', 'SamplingFrequency', 'SoftwareFilters', 'SoftwareVersions', 'Species', 'SpikeHardwareFilters', 'SpikeSamplingFrequency', 'StimSite', 'SubjectArtefactDescription', 'TaskDescription', 'TaskName', 'TriggerChannelCount', 'iEEGElectrodeGroups', 'iEEGGround', 'iEEGPlacementScheme', 'iEEGReference']
sidecars that mention MPa or pressure: 0 of 65 ; targets named: ['Left_hand', 'VPL', 'insular'] ; iEEGReference: {'TODO'}

##### 28
FUS on VPL, 26 runs: mean trace -17.9 to 7.2 uV
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
s=open('attempts/zheng-2026-01.yaml').read(); d=yaml.safe_load(s)
for w in range(90,121):
    if yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==s: print('roundtrip',w)
E
grep -n "finding\b\|'findings'\|proposed" tools/entry.py tools/*.py | head -20; grep -n '"verifications"' -A60 schema/*attempt*.json 2>/dev/null | grep -n '"[a-z_]*": {' | head -40; ls
```

```
roundtrip 100
tools/entry.py:292:                numbers = [f.get("finding") for f in rec.get("findings") or []]
tools/entry.py:299:                        report.error(where, f"reconciliation: earlier finding {f.get('finding')} needs `now` "
tools/entry.py:302:                        report.error(where, f"reconciliation: finding {now} is not in this record")
tools/entry.py:312:                                    "list the source under `inputs` and record the missing names as a finding "
tools/entry.py:328:        # A finding is about the data (its dataset's page) or the paper (the paper's page). Its kind says which,
tools/entry.py:329:        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
tools/entry.py:336:        # hazon-2022 did on 2026-11-12), and the site takes such a finding by its kind.
tools/entry.py:357:                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
tools/entry.py:361:                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
tools/entry.py:363:            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
tools/entry.py:366:                report.error(where, f"finding {n}: it is about the data; give its `severity` (critical, major, minor "
tools/entry.py:370:                    report.error(where, f"finding {n}: {d} is not a dataset of this attempt ({', '.join(used)})")
tools/entry.py:371:            # From pilot-20 a finding is a problem: a check that passed is shown in the notebook, not recorded as a
tools/entry.py:372:            # finding rated `none` (docs/protocol.md, the attempt record).
tools/entry.py:374:                report.error(where, f"finding {n}: rated `none`, a check that passed; that is not a finding. Leave it "
tools/entry.py:376:            # The versions of the dataset a finding was s
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import json
P='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=json.load(open(P))
def rep(i,a,b,n=1):
    s=''.join(nb['cells'][i]['source']); assert s.count(a)==n,(i,a,s.count(a))
    nb['cells'][i]['source']=s.replace(a,b).splitlines(True)
rep(11,'used = [v.channels_with_signal(files, n) for n in wide]           # every sample of every channel\n','''with ThreadPoolExecutor(6) as p:
    used = list(p.map(lambda n: v.channels_with_signal(files, n), wide))      # every sample of every channel
''')
rep(0,'before that, set B had this place. All sets are shown.','before that, set B had this place, so set C was chosen when the results of sets A and B were known. Compared with set B it changes the outcome of fig6-remote-similar-to-direct only. All sets are shown.')
rep(12,'as a 500 ms stimulus gives.','as a 500 ms stimulus gives.\nChannels 33 to 96 are zero at every sample in all 21 files that have them, and `channels.tsv` marks them good.')
rep(15,'In 23 of the 35 identified rows the paper left out 1 to 6 trials. It does not mention this.','In 23 of the 35 identified rows the paper left out 1 to 6 trials. It does not mention this. They include 13 of the 22 FUS rows that the average of all trials already matches at r above 0.9.')
rep(27,'''The valley half of the claim is therefore taken as shown and the peak half as resting on the window.''','''The valley half of the claim is therefore taken as shown and the peak half as resting on the window.

This outcome is a judgement between two readings and departs from the letter of the criterion, whose "partially reproduced" needs both tests to hold. By that letter the 50 ms window gives reproduced in set C and partially reproduced in sets A and B, and the 0 to 500 ms window alone gives not reproduced in every set, because the test on the time to peak fails.''')
rep(29,'The shaded band is the stimulation period.','The traces and amplitudes are those of set C, and the amplitudes are searched in 0 to 500 ms for both kinds of run, the reading adopted for fig2e-tactile-lfp-larger. The shaded band is the stimulation period.')
rep(37,'and against a baseline that ends before the spectral window reaches the onset.','and against a baseline that ends before the spectral window reaches the onset. On the 4 Hz grid they are raised at 11, 10, 5 and 5 steps and the largest mean change is at 4 Hz, which gives the same outcome.')
rep(50,'as a share of all steps it has four.','as a share of all steps it has four.\nGamma differs at all 11 steps as a percentage change, partly because of the baseline: the last baseline window of the tactile runs takes in the onset response (median share of gamma power 0.0014 at -50 ms against 0.00014 or less before). With a baseline that ends before the spectral window reaches the onset gamma differs at 4 steps, and every band still has one.')
rep(56,'''give p = 0.0297 and the same direction, and set C is close to it.''','''give p = 0.0297 and the same direction.

The smaller number of thalamus runs does not explain the failure: the same measure on all 41 deposited thalamus traces and the 4 insula traces gives p = 0.0665 and a superiority probability of 0.784, close to set C (0.0625 and 0.798). What differs is the latency read from a trace against the value the authors deposited for it.
With the deposited latencies on either side alone the test is significant (p = 0.0362 for the insula, 0.0460 for the thalamus). Ten of the 41 thalamus latencies and one of the four insula latencies differ by more than 10 ms.

''')
rep(56,'against 183.3 ms on other days. The difference in the full sample is\ntherefore confounded with the day of recording.','against 183.3 ms on other days. The insula runs do not differ from the thalamus runs of the same subject either (118.9 ms, p = 0.948), and those of sub-01 are later (185.5 ms, p = 0.003). The difference in the full sample is\ntherefore confounded with the subject and the day of recording.')
rep(59,'''If the peak may come before the valley, the time to peak differs in no set (p of 0.58 or more).''','''

The outcome rests on two assumptions, the run set and the order of valley and peak. The peak is taken after the valley, because the paper describes a deflection followed by a rebound and the deposited FUS times to peak are closer to that reading (median difference 5 ms against 9). If the peak may come before the valley, the time to peak differs in no set (p of 0.58 or more), which would be reproduced.

The difference is confounded with subject and day. All four insula runs are from sub-02 on 2023-05-22. The eight thalamus runs of that day have the same time to peak (252.5 against 243.5 ms in set C, p = 0.865) and amplitude (13.0 against 12.7, p = 0.933), and so do all thalamus runs of sub-02 (271.6 ms, p = 0.360, and 11.6, p = 0.489). The thalamus runs of sub-01 peak later (444.1 ms, p = 0.003).
So the later peak with FUS on the thalamus cannot be put down to the target. The criterion compares all runs, and the outcome follows it.
''')
rep(64,'up to 69 of 102 units, from different channels and trials, have a spike in the same 2-ms bin','up to 69 of 102 units have a spike in the same 2-ms bin')
rep(64,'these PSTHs cannot say which.','these PSTHs cannot say which, and the sheet names no channel or run for a unit.')
rep(70,'none between and 3 in the 100 ms after offset.','none between and 3 in the 100 ms after offset. That comparison also lowers 15 of the 20 bins between. It too sets one short bin against the average of a longer baseline, and the mean rates are close (1.67 against 1.71 spikes/s), so this is no clear sign of a drop below baseline. The claim needs only that none is raised.')
rep(85,'With the 500 ms baseline they give 1 and 3.','With the 500 ms baseline they give 1 and 3.\n\nThe outcome therefore depends on which test is used for which part. The unpaired test for both the bins and the mean gives not reproduced. The paired test for both gives reproduced with the 250 ms baseline (2 raised bins) and partially reproduced with the 500 ms baseline (1 raised bin). The outcome recorded uses the unpaired test of the criterion for the bins and the paired test for the mean.\n')
rep(85,'The limit of one bin and the use of the paired test are assumptions.','The limit of one bin and the use of the paired test for the mean are assumptions.')
rep(90,'The other 26 do, 22 of them as averages of all trials at r above 0.9 and four only when some trials are left out, which the paper does not mention.','The other 26 do. For 22 of them the average of all trials correlates above 0.9 with the trace, though 13 of these 22 fit better with 1 to 4 trials left out; the other four are found only when some trials are left out. The paper does not mention leaving out trials.')
rep(90,'the search window for the tactile peak, the filters','the search window for the tactile peak, the order of valley and peak, the filters')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
R='entries/zheng-2026/README.md'; s=open(R).read()
a='the window searched for the tactile peak, and power'; assert a in s
s=s.replace(a,'the window searched for the tactile peak, whether the peak must follow the valley, and power')
a='empty channels, the clock'; assert a in s
open(R,'w').write(s)
E
python3 $TMPDIR/e2.py
python3 $TMPDIR/show.py 14 | sed -n 38,46p; git diff --stat
(python tools/entry.py all entries/zheng-2026 2>&1 | tail -4; date -u)
```

```
Reference, the 15 rows without FUS, which are not in the dataset: at most {'average': 0.391, 'unfiltered': 0.34, 'channels': 0.612, 'trials': 0.825}
Rows identified by trials (r above 0.95): {'FUS': 26, 'insula': 4, 'tactile': 5} ; lowest r 0.978 ; highest r of the others 0.894 ; highest r with a second run 0.894
  all matched rows among them: True ; distinct runs 35 ; same condition True
  rows with trials left out: 23 of 35 ; largest weight of a trial left out 0.16 ; r of the plain mean of the kept trials 0.975 to 0.999
  FUS rows matched by the average of all trials: 22 ; of these, with trials left out: 13 ; FUS rows identified only with trials left out: 4
  trials left out per row: {'FUS': [0, 1, 0, 0, 0, 0, 0, 2, 1, 0, 2, 2, 2, 3, 2, 3, 3, 2, 1, 1, 1, 0, 0, 4, 1, 2], 'tactile': [0, 0, 6, 0, 5], 'insula': [2, 2, 4, 3]} ; in all 55 of 1075
  channel of an identified FUS row is the strongest of its run by the rule used below: 12 of 26
  FUS rows in order of recording: True; within each subject True; subjects in row order ['sub-01', 'sub-02']
  tactile rows in order of recording: False; within each subject True; subjects in row order ['sub-02', 'sub-01']
 entries/zheng-2026/README.md                  |   2 +-
 entries/zheng-2026/reproduce_zheng_2026.ipynb | 103 ++++++++++++++++++--------
 entries/zheng-2026/vpl_fus.py                 |  20 +++++
 3 files changed, 94 insertions(+), 31 deletions(-)
Installed kernelspec registry-zheng-2026 in executed/zheng-2026/.venv/share/jupyter/kernels/registry-zheng-2026
0 error(s)
pass  reproduce_zheng_2026.ipynb  (146 s)
Sat Dec 26 14:47:27 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import json
P='entries/zheng-2026/reproduce_zheng_2026.ipynb'
nb=json.load(open(P)); c=nb['cells'][90]; s=''.join(c['source'])
a='though 13 of these 22 fit better with 1 to 4 trials left out;'; assert a in s
c['source']=s.replace(a,'though the paper left out 1 to 4 trials in 13 of these 22;').splitlines(True)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/e3.py
cat > $TMPDIR/rec.py <<'E'
import yaml
P='attempts/zheng-2026-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def rn(c,a,b,k='notes'):
    assert O[c][k].count(a)==1,(c,a); O[c][k]=O[c][k].replace(a,b)
def rd(c,a,b):
    h=[i for i,x in enumerate(O[c]['deviations']) if a in x]; assert len(h)==1,(c,a,h)
    O[c]['deviations'][h[0]]=O[c]['deviations'][h[0]].replace(a,b)
c='fig2f-tactile-lfp-faster'
rn(c,'so the claim is taken to hold in part.','so the claim is taken to hold in part. This is a judgement between two readings and departs from the letter of the criterion, whose partially reproduced needs both tests to hold. By that letter the 0 to 50 ms window gives reproduced in set C and partially reproduced in sets A and B, and the 0 to 500 ms window alone gives not reproduced in every set.')
O[c]['deviations'].insert(1,'The outcome departs from the letter of the criterion and from the rule that set C is adopted. Set C with the 0 to 50 ms window would be reproduced, but that window nearly forces the result for the peak, and the 0 to 500 ms window alone would be not reproduced. Partially reproduced stands for the half, the time to valley, that holds under both.')
rd('fig3-low-frequency-power-increase','The 4 Hz grid gives the same outcome.','The 4 Hz grid gives the same outcome (11, 10, 5 and 5 raised steps, and the largest mean change at 4 Hz).')
c='fig3-tactile-fus-temporal-patterns'
rn(c,'whose last windows take in the tactile onset response;','whose last windows take in the tactile onset response (with a baseline that ends before the spectral window reaches the onset gamma differs at 4 steps, and every band still has one);')
rn('fig5ab-sustained-vs-phasic-spiking','Paired by unit, 3, none and 3 bins are raised.','Paired by unit, 3, none and 3 bins are raised, and 15 of the 20 between are lower as well.')
c='fig6c-time-to-valley-differs'
rn(c,'All readings have the same direction, so the smaller number of thalamus runs may be the reason. The insula runs are from one day,','All readings have the same direction. The smaller number of thalamus runs does not explain the failure, as the same measure on all 41 deposited thalamus traces gives p = 0.0665 and 0.784. What differs is the latency read from a trace against the deposited value, which is off by more than 10 ms in 10 of 41 thalamus rows and 1 of 4 insula rows; with the deposited values on one side alone p is 0.036 (insula) or 0.046 (thalamus). The insula runs are from one subject and one day,')
rn(c,'so the difference is confounded with the day.','so the difference is confounded with the day. It is confounded with the subject too (thalamus runs of sub-02 118.9 ms, p = 0.95; of sub-01 185.5 ms, p = 0.003).')
c='fig6-remote-similar-to-direct'
rn(c,'With the peak in either order the time to peak differs in no set.','With the peak in either order the time to peak differs in no set (set C p = 0.58), which would be reproduced. The difference is confounded with subject and day. All insula runs are from sub-02 on 2023-05-22; the 8 thalamus runs of that day do not differ from them (set C, time to peak 252.5 ms, p = 0.87; amplitude 13.0, p = 0.93), nor do the 11 of sub-02 (271.6 ms, p = 0.36; 11.6, p = 0.49), while the 15 of sub-01 peak later (444.1 ms, p = 0.003). The criterion compares all runs, and the outcome follows it.')
O[c]['notes']+=' Question for the authors. Was the peak searched only after the valley?'
O[c]['deviations'].insert(0,'Assumed. The peak is the maximum after the valley, reading (a) of detail 3 of fig2e-tactile-lfp-larger, because the text describes a negative deflection followed by a rebound and the deposited ultrasound times to peak are closer to this reading (median difference 5 ms against 9). The outcome rests on it; reading (b), either order, is shown and would be reproduced.')
c='fig6j-insula-fus-spiking'
rn(c,'with the 500 ms baseline 1 and 3.','with the 500 ms baseline 1 and 3. The mix of tests decides the outcome. The unpaired test for both the bins and the mean gives not reproduced; the paired test for both gives reproduced with the 250 ms baseline (2 raised bins) and partially reproduced with the 500 ms baseline (1).')
rd('discussion-response-latency','Assumed. In set A the channel','In set A the channel')
F=d['findings']
def rf(n,a,b):
    s=F[n-1]['statement']; assert s.count(a)==1,(n,a); F[n-1]['statement']=s.replace(a,b)
rf(1,'Nothing in the files says so, and pooling','No file states it (the equal start times in the NWB files reveal it), and pooling')
rf(3,'(22 as averages of all trials, 4 with some trials left out)','(22 correlate above 0.9 with the average of all trials, although the paper left out trials in 13 of them, and 4 are found only with some trials left out)')
rf(8,'of which 33 to 96 hold only zeros, and channels.tsv marks them good.','of which 33 to 96 hold only zeros at every sample, and channels.tsv marks them good.')
rf(17,'and how was the tactile amplitude z-scored?','was the peak searched only after the valley, and how was the tactile amplitude z-scored?')
rf(17,'It bears on fig2e-tactile-lfp-larger and fig2f-tactile-lfp-faster.','It bears on fig2e-tactile-lfp-larger, fig2f-tactile-lfp-faster and fig6-remote-similar-to-direct.')
F.append(dict(kind='paper_inconsistency',about='paper',statement='The Results call Figure 1b "the group-level fMRI activation map", and its legend calls it a "representative" map "in one subject".'))
V=d['verifications']
V[0]['reviewed']+=' It made two remarks on the claims file. Its header says that the Figshare sheets were not opened, yet the link criterion and the data fields rely on them, so those parts were added later; and it omits that the Results call Figure 1b group-level while the legend says one subject.'
B='No spikes, images, CT or run values are available.'
N='No change.'
R=[
('fig1-tactile-bold-vpl-insula',B,N),('fig1c-arfi-targeting',B,N),('fig1d-vpl-fus-bold-increase',B,N),
('fig1d-vpl-stronger-faster-than-insula','No assumption needed (cell 87).',N),
('fig1e-insula-fus-bold-increase',B,N),('figs1-off-target-activation',B,N),
('fig2c-tactile-lfp-onset-offset','Assumptions stated and reasonable. Holds in sets A to D (cell 30).',N),
('fig2d-fus-lfp-deflection','Assumptions stated and reasonable. Holds in sets A to D and in each subject (cell 33).',N),
('fig2e-tactile-lfp-larger','Assumptions stated and reasonable. Rests on the run set; set A with 0-500 ms would be reproduced (p = 0.036, cell 23). The amplitude panel (cells 28 and 29) shows set A with the 0-50 ms window, where the adopted reading is set C with 0-500 ms, and neither the figure nor the text says so.','The figure now shows set C, with amplitudes searched in 0 to 500 ms, and the text says so.'),
('fig2f-tactile-lfp-faster','Agrees, with a reservation. The assumption is stated, but the outcome does not follow from the criterion. The declared reading (set C, 0-50 ms) gives reproduced, and the 0-500 ms window fails the test on time to peak (p = 0.957) and so gives not reproduced, because the criterion\'s "partially" needs both tests to hold. "Partially" is therefore a judgement between two readings, and it departs from the rule that set C is adopted. It is fair, because the short window nearly forces the peak result. The record should say that it departs from the criterion, and that 0-500 ms alone would be not reproduced.','The conclusion, the notes and a deviation now say both.'),
('fig3-low-frequency-power-increase','Assumptions stated and reasonable (cell 36). The record says that the 4 Hz grid gives the same outcome, but cell 36 prints only step counts for that grid, and the outcome also needs the spectral peak below 10 Hz.','The peak on the 4 Hz grid is now printed. It is at 4 Hz, so the outcome is the same.'),
('fig3i-beta-gamma-limited','Assumptions stated and reasonable. The share of all steps in A, B and D, and percent change in D, would give partial (cell 40).','No change; the conclusion already gives these readings.'),
('fig3-early-phase-stronger','No assumption needed (cell 43).',N),
('figs4-window-comparison','Assumptions stated and reasonable. Half-open windows also give partial (cell 46). The verifier\'s round 1 statement that alpha early fails (p = 0.12) was wrong; the failing comparison is theta late (p = 0.118), and the author\'s correction is right.',N),
('fig3-tactile-fus-temporal-patterns','Assumptions stated and reasonable. Holds for evoked power only (cell 49). That the gamma difference at every step comes partly from the baseline is plausible, but cell 49 prints no FUS-tactile comparison with the shortened baseline.','The comparison is now printed. With the shortened baseline gamma differs at 4 steps in place of 11, and every band still has one. The conclusion says so.'),
('fig4-channels-increase-rate','Assumptions stated and reasonable (cell 65).',N),
('fig5-responsive-unit-fractions',B,N),
('fig5ab-sustained-vs-phasic-spiking','Assumptions stated and reasonable (cell 69). Cell 70 explains the 20 lowered tactile bins as a bias of the unpaired test. The paired test also lowers 15 of the 20, which is not mentioned. The claim is unaffected. In cell 64, no output gives the channels of the Figure 5 units, which are said to be from different channels and trials.','The conclusion and the notes now give the 15 lowered bins of the paired test. The words on channels and trials are removed from cell 64, which now says that the sheet names no channel or run.'),
('fig5d-baseline-rate-lower','At the edge of the interval, and said so (cell 72).',N),
('fig5e-maximum-rate-higher','No assumption (cell 75).',N),
('figs6-no-lasting-effect','No assumption (cell 78).',N),
('figs5-no-pulse-locking',B,N),
('discussion-response-latency','Not flagged as an assumption, correctly, as all sets agree. One deviation still begins "Assumed." (cell 81).','The word is removed from the deviation.'),
('fig6b-insula-fus-lfp-power','Assumptions stated and reasonable. Holds for evoked power and the share of all steps only (cell 52).',N),
('fig6c-time-to-valley-differs','No assumption needed (cell 55). The record says that the smaller number of thalamus runs may be the reason. The same measure on all 41 deposited thalamus traces still gives p = 0.0665 and superiority 0.784, so the number of runs does not explain the failure. What differs is the latency measured from the trace against the deposited value (p = 0.0297). Cell 56 also leaves out the 0.0665.','The sentence is withdrawn. The conclusion and the notes give the 0.0665 and the reason, with a new output that tests the deposited latencies on one side at a time. The comparison by subject is added to that by day.'),
('fig6-remote-similar-to-direct','Agrees, weakly. The run set is stated. The order of valley and peak is a second assumption, and is not declared; the difference in time to peak (p = 0.024) vanishes when the peak may come before the valley (p = 0.58, cell 58). All insula runs come from sub-02 on one day, and FUS time to peak in set A averages 289 ms in sub-02 and 426 ms in sub-01, so the difference is confounded with subject and day. Neither the conclusion nor the note says so. A comparison with the sub-02 or same-day runs should be printed.','The order is now declared as an assumption, with its basis and the other result. The comparisons are printed for every run set. The insula runs do not differ from the thalamus runs of the same day (p = 0.87) or subject (p = 0.36) in time to peak, and the conclusion says that the difference is confounded. No change of outcome is proposed, because the criterion compares all runs.'),
('fig6j-insula-fus-spiking','The assumption is stated, but the mix of tests decides the outcome. The unpaired test for both parts gives not reproduced, and the record says this. The paired test for both parts gives two raised bins with the 250 ms baseline, which would be reproduced (cell 84); with the 500 ms baseline it gives one bin, so partially. The record should add the paired reading. "Partially" remains the best summary.','The paired reading is added to the conclusion and the notes.'),
('correspondence-spike-lfp-bold',B,N),('simulated-pressure-transmission',B,N),('figs7-limited-heating',B,N),
('source-data-trace-link','No assumption flagged. 22 of 41 FUS rows match by the criterion, and 26 once left-out trials are allowed (cell 14). The Summary and finding 3 call the 22 averages of all trials, but trials are left out in 13 of them. They correlate above 0.9 with the all-trial average; they are not all averages of all trials.','The Summary, the link conclusion and finding 3 are reworded, and the 13 of 22 is printed.')]
assert [r[0] for r in R]==[o['claim'] for o in d['outcomes']]
V.append(dict(date='2026-12-26',kind='agent',by=V[0]['by'],
 reviewed='The full executed notebook of the first revision with its figures, the helper module, the claims file, the attempt record and the README, with the paper\'s full text (round 2). The verifier did not download data or re-run the notebook. Its report is transcripts/zheng-2026/verifier-2-report.md. It agreed with all 31 outcomes. It found no misreading in the claims file that changes a test, so no question to a reader was added. It noted again that the header of the claims file says "The spreadsheets were not opened", yet the link criterion and the data fields rely on them. The header describes the reader\'s work; this attempt wrote the link criterion after opening the sheets. It also noted that set C was adopted after the results of sets A and B were known, and that compared with set B it changes the outcome of fig6-remote-similar-to-direct only; the notebook\'s header now says so. Its remark on finding 8 (one file checked, and only its first 20 s) is met by a check of every sample in all 21 files, which confirms the finding. Its remark that Figure 1b is called group-level in the Results and one subject in the legend is added as the last finding.',
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=r,response=q) for c,r,q in R],
 findings=[dict(finding=1,agrees=True,reason='Shown by the outputs in cell 7, which lists 23 recordings present in both ses-ieeg01 and ses-ieeg02, all with the same start time and an identical MD5 of the whole array; seven have different run numbers. Cell 3 confirms 31 distinct FUS recordings on the VPL. Critical is right. It is the case of one recording deposited as two, and pooling the sessions silently counts 23 runs twice. "Nothing in the files says so" should be reworded, as the identical start times in the NWB files reveal it. 1.0.0 is the only snapshot, so there is no other version to compare.',response='Severity kept. The statement now says that no file states it and that the equal start times reveal it.')]))
yaml.safe_dump(d,open(P,'w'),sort_keys=False,width=100,allow_unicode=True)
E
python3 $TMPDIR/rec.py && ls schemas && grep -c . attempts/zheng-2026-01.yaml && git diff attempts | grep -c "—\|\brather\b"
(python tools/entry.py all entries/zheng-2026 2>&1 | tail -4) & (python tools/entry.py check entries/zheng-2026 2>&1 | tail -5; python tools/entry.py --help | head -30; grep -n "attempt" tools/*.py | grep "def " | head; git diff entries | grep "^+" | grep -c "—\|\brather\b" ) ; wait; date -u
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
1303
0
0 error(s)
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
[... 33 more lines not kept]
```

**Agent**

The outcomes stand and the entry runs clean. Next I'm checking that every number in the revised text appears in the final outputs.

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 11 55 | grep -n "96 channels\|side makes\|set C\|recomputed"; python3 $TMPDIR/show.py 58 | grep "set C.*same day"; python3 $TMPDIR/show.py 14 36 49 | grep "of these, with\|4-Hz\|4 Hz\|before onset\|baseline steps"; python3 $TMPDIR/show.py 23 26 84 | grep "Both\| set [ABC]:\|^   [CBA] .* 1 \|baseline [25]\|mean count"
python3 - <<'E'
import json
nb=json.load(open('executed/zheng-2026/reproduce_zheng_2026.ipynb'))
for i in (12,15,27,37,50,56,59,64,70,85): print(i,''.join(nb['cells'][i]['source']),'\n')
import base64
for o in nb['cells'][28]['outputs']:
    if 'image/png' in o.get('data',{}): open('/tmp/claude-1001/f.png','wb').write(base64.b64decode(o['data']['image/png']))
E
git status --short | grep -v '^??'; git diff --stat; ls questions | grep zheng
```

```
6:files with 96 channels: 21; all samples of channels 33 to 96 are zero in 21 of them, and channels 1 to 32 all hold a signal in 21; files whose channels.tsv marks all of 33 to 96 good: 21
16:  set C, peak after valley: insula 98.8 ms [95.0, 101.0, 98.0, 101.0], thalamus 157.3 (median 169.0, n = 26), p = 0.0625, P(thalamus larger) = 0.798
17:  set C, peak in any order: insula 98.8 ms [95.0, 101.0, 98.0, 101.0], thalamus 157.3 (median 169.0, n = 26), p = 0.0625, P(thalamus larger) = 0.798
22:  recomputed from the deposited traces: insula 99.8, thalamus 144.8, p = 0.0665, P(thalamus larger) = 0.784
24:Which side makes the difference, same 4 and 41 rows (p): {'insula from the trace, thalamus from the trace': 0.0665, 'insula from the trace, thalamus as deposited': 0.046, 'insula as deposited, thalamus from the trace': 0.0362, 'insula as deposited, thalamus as deposited': 0.0297}
27:  set C, peak after valley: insula 98.8 ms; thalamus, same day 99.0 (n = 8, p = 0.440); thalamus, other days 183.3 (n = 18, p = 0.002); thalamus, sub-02 118.9 (n = 11, p = 0.948); thalamus, sub-01 185.5 (n = 15, p = 0.003)
  set C, peak after valley: insula 12.7 z; thalamus, same day 13.0 (n = 8, p = 0.933); thalamus, other days 7.9 (n = 18, p = 0.010); thalamus, sub-02 11.6 (n = 11, p = 0.489); thalamus, sub-01 7.9 (n = 15, p = 0.014)
  set C, peak in any order: insula 12.7 z; thalamus, same day 13.0 (n = 8, p = 0.933); thalamus, other days 8.5 (n = 18, p = 0.019); thalamus, sub-02 11.6 (n = 11, p = 0.489); thalamus, sub-01 8.6 (n = 15, p = 0.027)
  set C, peak after valley: insula 243.5 ms; thalamus, same day 252.5 (n = 8, p = 0.865); thalamus, other days 423.9 (n = 18, p = 0.002); thalamus, sub-02 271.6 (n = 11, p = 0.360); thalamus, sub-01 444.1 (n = 15, p = 0.003)
  set C, peak in any order: insula 243.5 ms; thalamus, same day 252.5 (n = 8, p = 0.865); thalamus, other days 256.0 (n = 18, p = 0.523); thalamus, sub-02 271.6 (n = 11, p = 0.360); thalamus, sub-01 242.7 (n = 15, p = 0.881)
  
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls summaries | grep -i zheng; ls papers | head; python tools/entry.py check entries/zheng-2026; cat executed/zheng-2026/result.json; python3 tools/claims_check.py claims/zheng-2026.yaml 2>&1 | tail -3; git diff attempts | grep '^-' | head -80; date -u
```

```
zheng-2022-01.md
zheng-2024-01.md
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
0 error(s)
{
 "entry": "zheng-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_zheng_2026.ipynb",
   "ok": true,
   "seconds": 147,
[... 46 more lines not kept]
```

**Agent**

The round-2 revision of `zheng-2026-01` is finished. No outcome changed and none is proposed for change, so a third verification round isn't needed. The verifier agreed with all 31 outcomes: 10 reproduced, 8 partially reproduced, 3 not reproduced and 10 blocked. The entry re-ran cleanly in 147 s with 0 check errors, and I haven't committed anything.

## Corrected
- **`fig6c-time-to-valley-differs`:** I withdrew the suggestion that too few thalamus runs explains the failure. All 41 deposited traces also miss significance (p = 0.0665). The gap comes from latencies read off the traces differing from the values the authors deposited.
- **`fig6-remote-similar-to-direct`:**
  - The order of valley and peak is now declared as an assumption. With either order allowed, the claim would be reproduced.
  - The difference in time to peak is confounded with subject and day. Insula runs don't differ from thalamus runs of the same day (p = 0.87) or the same subject (p = 0.36).
  - I kept the outcome because the criterion compares all runs.
- **`fig2f-tactile-lfp-faster`:** the record now says that "partially reproduced" departs from the letter of the criterion. The 0–500 ms window alone would give "not reproduced".
- **`fig6j-insula-fus-spiking`:** the result of using the paired test for both parts is added.
- **Wording:** I fixed the Summary, findings 1, 3 and 8, the text on tactile bins and unit channels, and one deviation wrongly marked "Assumed".
- **Figure:** the LFP trace and amplitude figure now shows the adopted run set and window.

## Added
- **Empty channels:** every sample in all 21 files with 96 channels was checked, and channels 33 to 96 are zero throughout.
- **4 Hz grid:** the spectral peak is at 4 Hz, so the outcome is the same.
- **Gamma, ultrasound against tactile:** with a baseline that ends before the response, gamma differs at 4 steps instead of 11. Every band still differs somewhere.
- **Record:** round 2 is recorded for all 31 claims and for the one `critical` finding (duplicate sessions), which the verifier confirmed. A new last finding notes that the paper calls Figure 1b both group-level and from one subject.

## Not done, and why
- **No reader question:** the verifier found no misreading in the claims file that changes a test. Its remarks on the file's header and on Figure 1b are in the record.
- **Ultrasound pressure per run:** the dataset doesn't give it, so it stays unknown.

## End of run

22 turns, 13 minutes, $2.72 at API prices, result: success.
