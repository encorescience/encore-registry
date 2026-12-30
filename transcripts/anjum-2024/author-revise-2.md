# anjum-2024 · author-revise-2 · run 52639951368

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/anjum-2024/verifier-2-report.md; ls -la entries/anjum-2024 transcripts/anjum-2024 paper questions; git diff | head -40; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8099136d-bcb7-4050-aff3-a40206ce1a00/tool-results/blbnr5x4k.txt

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
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8099136d-bcb7-4050-aff3-a40206ce1a00/tool-results/b5gkejmfv.txt

Preview (first 2KB):
Tue Dec 29 23:57:41 UTC 2026
# Verifier report, round 2: anjum-2024-01

I read both executed notebooks, `leapd.py`, the claims file, the attempt record, the README and the paper text. I did not re-run anything or download EEG. I also queried OpenNeuro metadata for the datasets named in the blocked notes.

## 1. Outcomes

**I agree with all 38 outcomes.** Counted from the attempt record, 17 are reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. The Summary table, the README table and the record agree on every outcome and flag.

**Assumptions.** Four outcomes carry `assumed: true`. Each assumption is stated.

| Outcome | Assumption | Reasonable? |
|---|---|---|
| fig2a-beta-power, fig2a-theta-power | S-a | Acceptable only because it was fixed beforehand. The outputs favour S-b (cells 27, 30, 33, 36, 39, 89), and the entry says so. |
| fig2d-frequency-ranges, table2-moca-pd-and-controls | H-a | Defensible but debatable. The Methods twice word the maximized quantity as "Spearman's rho correlation" without age. The Summary now gives both arguments. |

[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +33 transcripts/anjum-2024/verifier-2-report.md | head -c 24000
```

```
1. **filter_checks cell 9:** "the size of the correlations does not depend on these choices". The main notebook's Summary (cell 111) repeats it: "The size of the correlations stays".
   - filter_checks cells 7 and 8 contradict this for Yule-Walker. Its LOOCV rho under H-a is 0.554 to 0.601, against 0.621 to 0.707 with the main setting. The ranges do not overlap.
   - The first-seed value, 0.597, is below the LOOCV tolerance of table2-leapd-moca (0.63).
   - The record prints 0.597 without saying it misses the tolerance. The claims file calls Yule-Walker "the usual meaning of LPC", so this should be said.
   - The sentence holds for `butter(3)` and for the narrower bands.

2. **filter_checks cell 9:** "fig2d-frequency-ranges would therefore not be reproduced with `butter(3)`".
   - This holds for H-a. Under H-b at the first seed, `butter(3)` over 4 Hz puts 7 electrodes on their side, which is partially reproduced (cell 7).
   - The record's note states the H-a limit correctly.

3. **README:** "no sign of a recording deposited twice, in whole or in part".
   - Cell 5 tests one planted 30 s copy in one pair (0.173, against an observed maximum of 0.13). Shorter copies could be missed.
   - Cell 6 states the 30 s limit. The README should too.

4. **Cell 17:** the statement that two runs of the first-round code gave different numbers at the second seed is not shown in any output. The text admits "not run here". The record's "two full runs of the revised entry agree in every result" is also not shown.

5. **Record, fig2e note:** "Means of linear values and either scale of the LPC spectrum give the same".
   - The outcome is the same. The peaks are not: 8.35 to 8.40 and 10.00 to 10.15 Hz with linear means, against 9.55 and 10.75 Hz (cell 51).

6. **Record, fig2a-delta note:** it gives 0.221 for S-b with the mean removed, but not that this variant is only partially reproduced (cell 36).
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
tail -n +33 transcripts/anjum-2024/verifier-2-report.md | tail -c +24001; ls -la entries/anjum-2024 transcripts/anjum-2024 paper questions attempts 2>&1; git diff | head -40; grep -n '^#' docs/protocol.md
```

```
<persisted-output>
Output too large (82.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8099136d-bcb7-4050-aff3-a40206ce1a00/tool-results/b22hh3w0x.txt

Preview (first 2KB):
attempts:
total 56380
drwxr-xr-x  2 runner runner  36864 Dec 29 23:50 .
drwxr-xr-x 21 runner runner   4096 Dec 29 23:57 ..
-rw-r--r--  1 runner runner  42660 Dec 29 23:50 abramson-2023-01.yaml
-rw-r--r--  1 runner runner  46589 Dec 29 23:50 adams-2017-01.yaml
-rw-r--r--  1 runner runner  53064 Dec 29 23:50 agarwal-2018-01.yaml
-rw-r--r--  1 runner runner  54157 Dec 29 23:50 aimon-2019-01.yaml
-rw-r--r--  1 runner runner  56956 Dec 29 23:50 aksenov-2026-01.yaml
-rw-r--r--  1 runner runner  64842 Dec 29 23:50 alagapan-2016-01.yaml
-rw-r--r--  1 runner runner 178059 Dec 29 23:50 alasfour-2024-01.yaml
-rw-r--r--  1 runner runner 120044 Dec 29 23:50 ali-2023-01.yaml
-rw-r--r--  1 runner runner  66568 Dec 29 23:50 allen-2026-01.yaml
-rw-r--r--  1 runner runner  59056 Dec 29 23:50 alonso-2020-01.yaml
-rw-r--r--  1 runner runner  43070 Dec 29 23:50 alvarez-estevez-2022-01.yaml
-rw-r--r--  1 runner runner  36003 Dec 29 23:50 amjad-2025-01.yaml
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 docs/protocol.md | tail -c +2000
```

```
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
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25000 docs/protocol.md
```

```
ents.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p attempts/anjum-2024-01.yaml | head -c 29000; ls -la entries/anjum-2024 executed/anjum-2024 transcripts/anjum-2024 paper; ls questions | grep anjum; git diff --stat
```

```
schema_version: 3
id: anjum-2024-01
datasets:
- archive: openneuro
  id: ds004584
  version: 1.0.0
  doi: 10.18112/openneuro.ds004584.v1.0.0
  relation: primary
paper: doi:10.1038/s41531-023-00602-0
date: '2026-12-29'
entry: anjum-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/anjum-2024-01.yaml
```

```
ng of sub-087 is about 150 times larger than the typical one (median electrode
    standard deviation 3366 against 22.8 over participants; values to 34164), with 82% of its 1 to 45
    Hz power below 4 Hz. Nothing in the files marks it. Whether it is an artefact or another scale cannot
    be told, as no units are given. Leaving it out moves the band-power correlations tested here by at
    most 0.004.
- kind: metadata_insufficient
  about: data
  severity: minor
  notebook: reproduce_anjum_2024.ipynb
  output: finding-channel-metadata
  statement: All channels.tsv files give type and units as n/a, including the channels that are not EEG
    (Resp in 29 recordings, X, Y and Z in sub-068). Amplitudes are of a size that fits microvolts.
- kind: metadata_error
  about: data
  severity: minor
  notebook: reproduce_anjum_2024.ipynb
  output: finding-channel-metadata
  statement: The JSON files give AFz as the ground, but AFz is a recorded channel in all 149 recordings.
    The electrode coordinates are stated in mm and lie on a unit sphere. The README says EEG was recorded
    for two minutes; the recordings last 2.0 to 5.7 minutes.
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/anjum-2024; cat entry.yaml README.md leapd.py 2>/dev/null | head -c 29500
```

```
schema_version: 1
name: anjum-2024
type: reproduction
title: Resting-state EEG and cognitive impairment in Parkinson's disease (Anjum et al. 2024)
description: Tests the findings of Anjum et al. (2024) on OpenNeuro ds004584, which holds eyes-open resting
  EEG of 100 participants with Parkinson's disease and 49 controls. It correlates band power and the LEAPD
  index, built from linear predictive coding, with MoCA scores, and tests the detection of cognitive impairment,
  its shuffled controls and its robustness. The NIH-Toolbox scores and the 32 out-of-sample participants
  are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_anjum_2024.ipynb
  title: Reproducing Anjum et al. (2024) from OpenNeuro ds004584
  runtime_minutes: 55
- path: filter_checks.ipynb
  title: How the LEAPD search depends on the filter order, the narrowest band and the LPC estimator
  runtime_minutes: 12
helpers:
- leapd.py
related:
[... 706 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -n "^findings\|^verifications\|^- date\|^- kind" attempts/anjum-2024-01.yaml; sed -n 330,475p attempts/anjum-2024-01.yaml; tail -30 attempts/anjum-2024-01.yaml; sed -n '1,/^claims/p' claims/anjum-2024.yaml; python3 - <<'E'
import json
for n in ['filter_checks']:
    d=json.load(open(f'executed/anjum-2024/{n}.ipynb'))
    for i,c in enumerate(d['cells']):
        print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')}"); print(''.join(c['source']))
        for o in c.get('outputs',[]): print('--out', ''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:4000])
E
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8099136d-bcb7-4050-aff3-a40206ce1a00/tool-results/b93vctfwt.txt

Preview (first 2KB):
478:findings:
479:- kind: data_missing
488:- kind: data_missing
496:- kind: other
506:- kind: metadata_insufficient
513:- kind: metadata_error
521:- kind: metadata_insufficient
529:- kind: methods_unavailable
536:- kind: methods_unavailable
546:- kind: other
560:- kind: paper_inconsistency
566:verifications:
567:- date: '2026-12-29'
  outcome: blocked
  blocked_by: data_missing
  notes: Needs the NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT). participants.tsv has age, sex,
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
d=json.load(open('executed/anjum-2024/reproduce_anjum_2024.ipynb'))
f=open(os.environ['TMPDIR']+'/main.txt','w')
for i,c in enumerate(d['cells']):
    print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')} {c.get('metadata',{}).get('execution','')}",file=f); print(''.join(c['source']),file=f)
    for o in c.get('outputs',[]): print('--out', ''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:5000],file=f)
f.close()
E
wc $TMPDIR/main.txt; head -c 29000 $TMPDIR/main.txt
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/main.txt | head -c 29000
```

```
1561  17678 141477 /tmp/claude-1001/main.txt
=== 0 markdown  
# Reproducing Anjum et al. (2024) from OpenNeuro ds004584

**Paper.** Anjum MF and colleagues (2024). Resting-state EEG measures cognitive impairment in Parkinson's disease. *npj Parkinson's Disease*. [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0). The claims file was written from the version of record (PubMed Central, PMC10764756) with its supplement.

**Dataset.** [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), "Rest eyes open", snapshot 1.0.0, doi:10.18112/openneuro.ds004584.v1.0.0. The paper names the dataset without a version. Snapshot 1.0.0 is the only published one, so it is pinned. Files are read into memory at the addresses the archive gives for that snapshot; the cell after the loading cell prints their identifiers.

**What the dataset holds.** Resting EEG with eyes open of 149 participants (100 with Parkinson's disease, PD, and 49 controls), with age, sex, MoCA and UPDRS. It lacks the NIH-Toolbox scores, disease duration, levodopa dose and depression scores, and the 32 out-of-sample participants.

**Method.** The letters (E, S, R, L, H, G, V, D, Q, X) are those of the header of the claims file, which gives the source of each choice. Where the paper is silent, the claims file follows the code of the group's 2020 LEAPD paper; its code files were read for the details named in `leapd.py`, and none of its data. Where a detail has several readings, all are shown and the one the claims file marks as best supported decides (S-a, H-a, V-a).

**A second notebook.** `filter_checks.ipynb` repeats the search on the paper's eight electrodes with a filter of lower order, narrower bands and Yule-Walker LPC. It decides no outcome.

**Random numbers.** Every generator is seeded from its claim, and each result that draws random numbers is shown for the claim's seed and four more. For claims on the combined index the five seeds also change the split of th
[... 339 more lines not kept]
```

```
18 markdown  
## Participants and cognitive scores

### methods-impairment-counts

> By MoCA (score below 26), 53 of the 100 PD participants and 11 of the 49 controls are cognitively impaired; the median MoCA of all 149 is 26, with a range of 22 to 30 in controls and 9 to 30 in PD.
=== 19 code ['claim:methods-impairment-counts'] {'iopub.execute_input': '2026-12-29T22:49:21.185471Z', 'iopub.status.busy': '2026-12-29T22:49:21.185337Z', 'iopub.status.idle': '2026-12-29T22:49:21.188408Z', 'shell.execute_reply': '2026-12-29T22:49:21.187838Z'}
print("PD impaired", (LOW & PD_).sum(), "| controls impaired", (LOW & ~PD_).sum(), "| median", np.median(MOCA))
print("range, controls", MOCA[~PD_].min(), MOCA[~PD_].max(), "| PD", MOCA[PD_].min(), MOCA[PD_].max())
--out PD impaired 53 | controls impaired 11 | median 26.0
range, controls 22.0 30.0 | PD 9.0 30.0

=== 20 markdown  
**Result: reproduced.** 53 of 100 PD participants and 11 of 49 controls score below 26, the median is 26, and
the ranges are 22 to 30 and 9 to 30.
=== 21 markdown  
### table1-moca-lower-in-pd

> MoCA scores are lower in PD participants (24.31, SD 4.02) than in controls (26.67, SD 1.86).
=== 22 code ['claim:table1-moca-lower-in-pd'] {'iopub.execute_input': '2026-12-29T22:49:21.189520Z', 'iopub.status.busy': '2026-12-29T22:49:21.189401Z', 'iopub.status.idle': '2026-12-29T22:49:21.193507Z', 'shell.execute_reply': '2026-12-29T22:49:21.193024Z'}
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/main.txt | head -c 29500
```

```
2 2 3 11 12 12 13 14 15 16 17 partially_reproduced
  linear, unit noise                 9.45               9.95               21.85             20.80                10 of 19 2 2 3 4 5 10 11 12 12 13 14 15 16 17 18 18 19 20 21 partially_reproduced
linear, fitted noise                 9.45              11.80               21.95             20.75                10 of 19 2 2 3 4 5 10 11 12 12 13 14 15 16 17 18 18 19 20 21 partially_reproduced
Welch cognitively impaired plotted mean from -83.3 to -70.3 dB
LPC cognitively impaired plotted mean from 90.3 to 111.1 dB
Welch cognitively normal plotted mean from -82.5 to -70.2 dB
LPC cognitively normal plotted mean from 91.1 to 111.2 dB

--out <Figure size 1000x340 with 2 Axes>
=== 52 markdown  
**Result: reproduced.** The LPC theta-alpha peak is at 10.75 Hz in normal and 9.55 Hz in impaired
participants, and the raw density of the normal group is higher at every frequency from 13 to 29 Hz. Both hold
within PD. In controls, only the peak shift does.
=== 53 markdown  
### fig2f-theta-alpha-frequency

> The frequency of the theta-alpha (7 to 13 Hz) oscillation captured by LPC at P8 rises with MoCA score (slope 0.9 MoCA points per Hz).

Reading (a) takes the highest local maximum of the LPC spectrum between 7 and 13 Hz, (b) the angle of the complex pole there (the one nearest the unit circle if there are two).
=== 54 code ['claim:fig2f-theta-alpha-frequency'] {'iopub.execute_input': '2026-12-29T22:59:44.983272Z', 'iopub.status.busy': '2026-12-29T22:59:44.983145Z', 'iopub.status.idle': '2026-12-29T22:59:45.004997Z', 'shell.execute_reply': '2026-12-29T22:59:45.004455Z'}
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87501 $TMPDIR/main.txt | head -c 29500; echo; echo; cat executed/anjum-2024/result.json executed/anjum-2024/.clean-run.json; nproc; lscpu | grep Model; date -u
```

```
<persisted-output>
Output too large (29.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8099136d-bcb7-4050-aff3-a40206ce1a00/tool-results/bo74yk5a2.txt

Preview (first 2KB):
 the cross-validation schemes, and R2 is higher in PD than in controls.
=== 74 code ['claim:table2-regression-fit'] {'iopub.execute_input': '2026-12-29T23:04:39.011518Z', 'iopub.status.busy': '2026-12-29T23:04:39.011379Z', 'iopub.status.idle': '2026-12-29T23:04:39.097422Z', 'shell.execute_reply': '2026-12-29T23:04:39.097087Z'}
for g in GROUPS: print(g); print(RES[MAIN, g][["R2lin", "Flin", "plin", "R2quad", "Fquad", "pquad"]].to_string(float_format=lambda x: f"{x:.3g}"))
def rg(s, v):
    t_ = RES[s, "all"]; a, b = t_.R2lin[f"mean {v}"], t_.R2quad[f"mean {v}"]; pl, cl = RES[s, "PD"].loc["LOOCV"], RES[s, "control"].loc["LOOCV"]
    sig = max(t_.plin["LOOCV"], t_.pquad["LOOCV"]) < .001; pdhi = pl.R2lin > cl.R2lin and pl.R2quad > cl.R2quad
    return dict(R2lin=a, R2quad=b, both_p001=sig, PD_lin=pl.R2lin, control_lin=cl.R2lin, PD_quad=pl.R2quad, control_quad=cl.R2quad, outcome="reproduced" if within(a, .39, .039) and within(b, .46, .046) and sig and pdhi else "partially_reproduced" if sig else "not_reproduced")
verdicts(v_rows(rg))
o = LOO[MAIN]; x = np.linspace(9, 30, 100); fig, ax = plt.subplots(figsize=(5, 3.6))
for m, c, n in ((PD_, "#b8860b", "PD"), (~PD_, "#2060b0", "control")): ax.scatter(MOCA[m], o[m], s=14, color=c, label=n, alpha=.8)
for d, st in ((1, "--"), (2, "-")): ax.plot(x, np.polyval(np.polyfit(MOCA, o, d), x), st, color="k", lw=1.2, label={1: "linear", 2: "quadratic"}[d])
ax.axhline(.5, color="0.7", lw=.8); ax.set(xlabel="MoCA", ylabel="combined LEAPD index, LOOCV"); ax.legend(frameon=False, fontsize=8); plt.tight_layout(); plt.show()
print("plotted index from", o.min().round(3), "to", o.max().round(3), "; MoCA from", MOCA.min(), "to", MOCA.max(), "; no point outside the axes")
print("search-matched null (search repeated 
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +89500 $TMPDIR/main.txt | head -c 27500
```

```
R2lin  Flin     plin  R2quad  Fquad    pquad
LOOCV        0.345  77.4 3.46e-15   0.405   49.7 3.44e-17
5-fold V-a   0.343   NaN      NaN   0.403    NaN      NaN
10-fold V-a  0.349   NaN      NaN   0.412    NaN      NaN
mean V-a     0.345   NaN      NaN   0.406    NaN      NaN
5-fold V-b   0.343   NaN      NaN   0.403    NaN      NaN
10-fold V-b  0.349   NaN      NaN   0.412    NaN      NaN
mean V-b     0.346   NaN      NaN   0.407    NaN      NaN
PD
             R2lin  Flin    plin  R2quad  Fquad   pquad
LOOCV        0.295    41 5.3e-09   0.342   25.2 1.5e-09
5-fold V-a   0.295   NaN     NaN   0.345    NaN     NaN
10-fold V-a  0.301   NaN     NaN   0.353    NaN     NaN
mean V-a     0.297   NaN     NaN   0.347    NaN     NaN
5-fold V-b   0.296   NaN     NaN   0.346    NaN     NaN
10-fold V-b  0.301   NaN     NaN   0.354    NaN     NaN
mean V-b     0.297   NaN     NaN   0.348    NaN     NaN
control
             R2lin  Flin     plin  R2quad  Fquad    pquad
LOOCV        0.424  34.6 4.05e-07   0.427   17.1 2.76e-06
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +117001 $TMPDIR/main.txt
```

```
.09     47.94   4.503    0.4955 0.05405 reproduced
    4 H-b    0.4546       0.09      48.6   4.432    0.4971 0.05341 reproduced

=== 96 markdown  
**Result: reproduced.** With parameters kept, shuffled scores give 49.48% accuracy, an AUC of 0.506 and a
median p of 0.46.
=== 97 markdown  
### suppfig3-balanced-groups

> With equal numbers of impaired and normal participants, detection is as good as in the full dataset (AUC 0.91, 79.70% accuracy, 79.60% sensitivity, 79.80% specificity).
=== 98 code ['claim:suppfig3-balanced-groups'] {'iopub.execute_input': '2026-12-29T23:04:45.991126Z', 'iopub.status.busy': '2026-12-29T23:04:45.990987Z', 'iopub.status.idle': '2026-12-29T23:04:46.226110Z', 'shell.execute_reply': '2026-12-29T23:04:46.225696Z'}
rows = []
for s in SETS:
    g = rng("suppfig3-balanced-groups", s[0]); subs = [np.concatenate([g.choice(np.flatnonzero(LOW), 50, False), g.choice(np.flatnonzero(~LOW), 50, False)]) for _ in range(10)]
    for name in ("(a) after LOOCV on all", "(b) LOOCV within"):
        d = pd.DataFrame([L.detection(LOO[s][i] if name[1] == "a" else L.geo_mean(L.loocv(COEF[s][:, i].copy(), TOP[s], LOW[i]))[0], LOW[i]) for i in subs]); m = d.mean()
        a = [within(m.auc, .91, .091), within(m.acc, 79.7, 7.97), within(m.sens, 79.6, 7.96), within(m.spec, 79.8, 7.98)]
        rows.append(dict(seed=s[0], H=s[1], reading=name, **m, acc_sd=d.acc.std(), outcome="reproduced" if all(a) else "partially_reproduced" if all(a[:2]) else "not_reproduced"))
verdicts(rows)
--out  seed   H                reading    auc  acc  sens  spec  acc_sd              outcome
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 350,500p attempts/anjum-2024-01.yaml; date -u
```

```
- claim: supptable2-shuffled-nih
  outcome: blocked
  blocked_by: data_missing
  notes: Needs the NIH-Toolbox scores (PVT, PCPST, DCCST, FICAT, PSMT). participants.tsv has age, sex,
    MoCA and UPDRS only, and no other file of the snapshot holds scores. The lab site's link for this
    paper (bit.ly/CogPDEEG) says the file was deleted. Two later OpenNeuro datasets of the group that
    could be opened (ds008875, ds007020) list no scores, and a third (ds008768) could not be opened.
- claim: table2-detection-all
  outcome: partially_reproduced
  notebook: reproduce_anjum_2024.ipynb
  output: claim:table2-detection-all
  measured:
  - 0.847
  - 76.95
  - 85.65
  - 70.41
  notes: Mean of the three schemes, AUC 0.847, accuracy 76.95%, sensitivity 85.65%, specificity 70.41%
    (tolerance from 73.03%); rank-sum p = 6e-13, impaired lower. Over the five seeds (H-a) AUC is 0.835
    to 0.863, accuracy 72.5 to 78.0%, sensitivity 85.6 to 93.5% and specificity 61.5 to 70.4%, the same
    outcome each time, as is H-b. With the mean of odds of the 2020 code all four are within tolerance
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,/^claims/p' claims/anjum-2024.yaml | head -c 20000; cat executed/anjum-2024/result.json executed/anjum-2024/.clean-run.json; nproc; lscpu | grep Model
```

```
# Claims for Anjum et al. (2024), "Resting-state EEG
# measures cognitive impairment in Parkinson's disease", npj Parkinson's Disease,
# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as served by PubMed Central (PMC10764756, open access JATS), main
# text, Methods, legends and tables, in paper/10.1038-s41531-023-00602-0.txt; and the supplement
# (Supplementary Tables 1 and 2, Supplementary Figures 1 to 3, legend and one frame of Supplementary
# Video 1) in the PDF beside it. No PDF of the main text was supplied, so the images of Figures 2 and
# 3 were read from PMC's open access bucket (pmc-oa-opendata, PMC10764756.1). The Reporting Summary was
# read there by the checker; it repeats the Methods and adds that no data were excluded. The video
# itself was not read; no claim rests on it. The reference list is empty in the text.
#
# Code. The paper's Code availability names https://github.com/MDFahimAnjum and
# http://narayanan.lab.uiowa.edu. On 2026-12-29 neither gave the code of this paper. None of the
# GitHub account's repositories holds LEAPD code, and the lab site's link for this paper
# (bit.ly/CogPDEEG, a Dropbox zip) says the file was deleted. The same lab page links the code of the
# group's 2020 LEAPD paper ("Linear predictive coding distinguishes spectral EEG features of
# Parkinson's disease"; bit.ly/2QD3N7j, "Data and Code.zip", folder "sharable code", MATLAB files dated
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('executed/anjum-2024/filter_checks.ipynb'))
for i,c in enumerate(d['cells']):
        print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags','')} {c.get('metadata',{}).get('execution',{}).get('iopub.execute_input','')}"); print(''.join(c['source']))
        for o in c.get('outputs',[]): print('--out', ''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))[:6000])
E
```

```
=== 0 markdown  
# Anjum et al. (2024): does the LEAPD search depend on the filter, the narrowest band and the LPC estimator?

A check beside `reproduce_anjum_2024.ipynb`, added after the first verification round. It decides no outcome.

**Paper and dataset.** [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0), tested on [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), snapshot 1.0.0. The claims file was written from the version of record.

**What is open.** The paper says "6th order" Butterworth and gives neither the narrowest band nor the LPC estimator. The main notebook follows the group's 2020 code: `butter(6, band)`, which has 12 poles, bands wider than 4 Hz, and Burg's method. Here the search is repeated with `butter(3, band)`, which has 6 poles, with bands down to 2 Hz wide, and with the Yule-Walker estimator.

**Limits.** To keep the run short, only the eight electrodes named in the paper are encoded. fig2c-single-electrode-leapd can be judged in part (how many named electrodes reach 0.369, not their rank) and fig2d-frequency-ranges in full. The combined index is that of the paper's eight electrodes, not of the best eight found here.
=== 1 code  2026-12-29T23:08:27.160539Z
import time, zlib
import leapd as L
import numpy as np, pandas as pd
from scipy import signal
pd.set_option("display.width", 190); pd.set_option("display.max_columns", 30)
CLOCK = time.time()
FILES = L.list_files(); P = L.participants(FILES)
INFO, CH, RAW = L.load_all(FILES, P.participant_id)
NAMED = ["P8", "PO7", "CP1", "CP2", "P6", "O2", "P4", "F4"]
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/anjum-2024/.venv/bin | head -30; cat > $TMPDIR/time.py <<'E'
import sys,time,resource; sys.path.insert(0,'entries/anjum-2024')
import leapd as L, numpy as np
F=L.list_files(); P=L.participants(F)
I,CH,RAW=L.load_all(F,list(P.participant_id[:4]))
L.encode(L.prep(RAW[0])[:, :3000],L.BANDS[:4],6,True); L.encode(L.prep(RAW[0])[:, :3000],L.BANDS[:4],3)
for x in RAW:
    X=L.prep(x); m=x.shape[1]/30000
    t=time.time(); L.encode(X,L.BANDS,6,True); a=time.time()-t
    t=time.time(); L.encode(X,L.BANDS,3); b=time.time()-t
    t=time.time(); L.encode(X,L.BANDS,6); c=time.time()-t
    print(round(m,2),'min data | per minute: 6+ac',round(a/m,2),'3',round(b/m,2),'6',round(c/m,2),flush=True)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
executed/anjum-2024/.venv/bin/python $TMPDIR/time.py; date -u; free -g | head -2
```

**Agent calls Bash**

```bash
grep -n "def cmd_\|fresh\|subparsers\|60\b" tools/entry.py | head -40; git status --short | head; grep -n "random_intercept" -A25 entries/anjum-2024/leapd.py | head -5; ls entries/*/ | grep -c ipynb
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
[... 18 more lines not kept]
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
33:so, without executing anything; --fresh executes all the same.
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
 M tools/runner/chain.sh
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/anjum-2024/leapd.py $TMPDIR/leapd_enc.py; cat > $TMPDIR/enc.py <<'E'
import os,sys,time; T=os.environ['TMPDIR']; sys.path.insert(0,T)
import leapd_enc as L, numpy as np
F=L.list_files(); P=L.participants(F); I,CH,RAW=L.load_all(F,P.participant_id)
P.to_pickle(T+'/P.pkl'); np.save(T+'/cz.npy',np.array([x[CH.index('Cz')] for x in RAW],dtype=object),allow_pickle=True)
t=time.time(); R=[];A=[]
for i,x in enumerate(RAW):
    r,a=L.encode(L.prep(x),L.BANDS,6,True); R.append(r);A.append(a); RAW[i]=None
    if i%25==24: print(i+1,round(time.time()-t),flush=True)
np.save(T+'/R.npy',np.stack(R)); np.save(T+'/YW.npy',L.yule_walker(np.stack(A)))
import json; json.dump(CH,open(T+'/CH.json','w')); print('done',round((time.time()-t)/60,1),'min')
E
executed/anjum-2024/.venv/bin/python $TMPDIR/enc.py; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/anjum-2024/leapd.py'; s=open(p).read()
mark="# ---------------------------------------------------------------- whole-dataset passes\n"
assert s.count(mark)==1
new='''# ---------------------------------------------------------------- the claims that rest on the search
NAMED = ("P8", "PO7", "CP1", "CP2", "P6", "O2", "P4", "F4")   # the paper's eight electrodes
BROAD, LOWF = ("P6", "CP1", "CP2", "P8"), ("PO7", "O2", "P4", "F4")


def _in(x, target):
    return bool(abs(x - target) <= .1 * target + 1e-12)       # every tolerance used here is 10%


def _grade(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def chosen(rho, names, bands=BANDS):
    """best() with electrode names and band edges, strongest electrode first"""
    t = best(rho)
    t["chan"] = range(len(names)); t["name"] = list(names)
    t["lo"] = [bands[b][0] for b in t.band]; t["hi"] = [bands[b][1] for b in t.band]
    return t.sort_values("rho", ascending=False, kind="stable").reset_index(drop=True)


def evaluate(R, P, names, fold, rng, rounds=100):
    """The whole search for one split, then the numbers and outcomes of nine claims that rest on it, by the
    criteria of the claims file (reading V-a), as the main notebook applies them one by one. Used for variants
    and for the rounding test. rng() returns the generator of the k-fold rounds. One row for H-a, one for H-b."""
    score, age, low, pdg = P.MOCA.to_numpy(float), P.AGE.to_numpy(float), P.impaired.to_numpy(), P.pd.to_numpy()
    rows, tables = [], []
    for h, rho in zip(("H-a", "H-b"), search(R, score, age, low, fold)):
        t = chosen(rho, names); q = t.set_index("name"); top = t.head(8); As = coefficients(R, top); g = rng()
        idx = [geo_mean(loocv(As, top, low)), geo_mean(kfold_rounds(As, top, low, 5, rounds, g)),
               geo_mean(kfold_rounds(As, top, low, 10, rounds, g))]

        def stat(m):
            out = []
            for i in idx:
                v = i[:, m]; r = len(v); v = v.ravel(); s, a, w = np.tile(score[m], r), np.tile(age[m], r), np.tile(low[m], r)
                c, p = partial_spearman(v, s, [a]); l1, l2 = regression(v, s, 1), regression(v, s, 2)
                out.append(dict(rho=c, p=p, **detection(v, w), R2lin=l1["R2"], plin=l1["p"], R2quad=l2["R2"], pquad=l2["p"], LR=2 * (l2["ll"] - l1["ll"])))
            return pd.Series(out[0]), pd.DataFrame(out).mean()          # leave-one-out, and the mean of the three schemes

        (al, am), (pl, pm), (cl, cm) = stat(np.ones(len(P), bool)), stat(pdg), stat(~pdg)
        named = int((q.rho[list(NAMED)] > .369).sum()); shared = len(set(top.name) & set(NAMED))
        side = int(sum(q.hi[c] > 20 for c in BROAD) + sum(q.hi[c] <= 20 for c in LOWF))
        I = loocv(coefficients(R, t), t, low)[:, 0]; cum = np.exp(np.cumsum(np.log(I), 0) / np.arange(1, len(t) + 1)[:, None])
        c = pd.DataFrame([dict(rho=partial_spearman(x, score, [age])[0], auc=auc(x, low), acc=detection(x, low)["acc"]) for x in cum])
        gain = c.iloc[10:].max() / c.iloc[9] - 1
        ranksum = stats.mannwhitneyu(idx[0][0][low], idx[0][0][~low]).pvalue
        lower = np.median(idx[0][0][low]) < np.median(idx[0][0][~low])
        d = [_in(am.auc, .9), _in(am.acc, 80.44), _in(am.sens, 79.52), _in(am.spec, 81.14)]
        e = [_in(m[k], x) for m, w in ((pm, (.9, 78.9, 82.62, 74.7)), (cm, (.85, 83.59, 64.55, 89.11))) for k, x in zip(("auc", "acc", "sens", "spec"), w)]
        pattern = cm.acc > am.acc and cm.spec > am.spec and cm.auc < am.auc and cm.sens < am.sens
        sig = max(al.plin, al.pquad) < .001; pq = stats.chi2.sf(al.LR, 1)
        rows.append({
            "H": h, "named_above_0369": named, "in_top8": shared, "median_rho": t.rho.median(), "eighth_rho": t.rho[7], "on_their_side": side,
            "loocv_rho": al.rho, "mean_rho": am.rho, "PD_rho": pm.rho, "control_rho": cm.rho, "R2lin": am.R2lin, "R2quad": am.R2quad, "p_quad": pq,
            "auc": am.auc, "acc": am.acc, "sens": am.sens, "spec": am.spec, "rho_gain%": 100 * gain.rho, "top8": " ".join(top.name),
            "fig2c-single-electrode-leapd": _grade(named == 8 and shared >= 4, named >= 4),
            "fig2d-frequency-ranges": _grade(side == 8, side >= 6),
            "table2-leapd-moca": _grade(_in(am.rho, .68) and _in(al.rho, .7) and al.p < .001, al.rho > .37 and al.p < .001),
            "table2-moca-pd-and-controls": _grade(_in(pm.rho, .66) and _in(cm.rho, .46) and max(pl.p, cl.p) < .001 and cm.rho < pm.rho,
                                                  min(pm.rho, cm.rho, pl.rho, cl.rho) > 0 and max(pl.p, cl.p) < .05 and cm.rho < pm.rho),
            "table2-regression-fit": _grade(_in(am.R2lin, .39) and _in(am.R2quad, .46) and sig and pl.R2lin > cl.R2lin and pl.R2quad > cl.R2quad, sig),
            "results-quadratic-better": _grade(pq < .001, pq < .05),
            "table2-detection-all": _grade(all(d) and ranksum < .001 and lower, all(d[:2]) and ranksum < .001),
            "table2-detection-pd-and-controls": _grade(all(e), pattern),
            "fig3e-number-of-electrodes": _grade((gain <= .1).all() and (c.iloc[9] > c.iloc[0]).all(), False)})
        tables.append(t)
    return rows, tables


'''
s=s.replace(mark,new+mark); open(p,'w').write(s)
E
python3 -m py_compile entries/anjum-2024/leapd.py && rm -rf entries/anjum-2024/__pycache__
sed -n 735,795p tools/entry.py; for c in fig2c-single table2-regression-fit fig3e-number table2-detection-pd; do grep -n "id: $c" -A45 claims/anjum-2024.yaml | grep -n "criterion" -A14; done
```

```
25 378
50 640
75 867
100 1107
125 1449
done 28.3 min
Wed Dec 30 00:32:43 UTC 2026
```

```
parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
    parser.add_argument("entry", type=Path, nargs="+",
                        help="the entry directory, e.g. entries/000582-sargolini-2006; `check` takes several")
    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
    parser.add_argument("--max-minutes", type=float, default=60,
                        help="a notebook that takes longer than this fails")
    parser.add_argument("--fresh", action="store_true",
                        help="run: execute even when the executed copies were made from the entry as it is now")
    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
                                         "upgrade-python: the version to move to")
    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
                                                    "(default: executed/<entry>)")
    args = parser.parse_args()

    if args.command == "check" and len(args.entry) > 1:
        # Several entries in one process, so that the claims files and records are read once.
        failed = 0
        for entry in args.entry:
            entry_dir = entry.resolve()
[... 102 more lines not kept]
```

**Agent**

Encoding took 28 min and is cached. Next, in parallel with the threads split between them: the evaluations, the null and rounding tests, and the two revised data checks.

**Agent calls Bash**

```bash
cat > $TMPDIR/ev.py <<'E'
import os,sys,time,json,zlib; T=os.environ['TMPDIR']; sys.path.insert(0,'entries/anjum-2024'); sys.dont_write_bytecode=True
import leapd as L, numpy as np, pandas as pd
L.nb.set_num_threads(2)
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
P=pd.read_pickle(T+'/P.pkl'); CH=json.load(open(T+'/CH.json')); LOW=P.impaired.to_numpy(); MOCA=P.MOCA.to_numpy(float); AGE=P.AGE.to_numpy(float); N=149
F2C,T2="fig2c-single-electrode-leapd","table2-leapd-moca"
def rng(c,k=0,s=0): return np.random.default_rng(zlib.crc32(f"anjum-2024/{c}".encode())+1000*k+s)
def fold(k): return L.stratified_folds(LOW,10,rng(F2C,k))
mode=sys.argv[1]; t=time.time()
if mode=='ev':
    D=[]
    for name,f in (("Burg","R"),("Yule-Walker","YW")):
        R=np.load(f"{T}/{f}.npy")
        for k in range(5):
            for r in L.evaluate(R,P,CH,fold(k),lambda: rng(T2,k))[0]: D.append(dict(estimator=name,seed=k,**r))
        print(name,round(time.time()-t),flush=True)
    D=pd.DataFrame(D); D.to_pickle(T+'/D.pkl')
if mode=='round':
    R=np.load(T+"/R.npy"); D=[]
    for k in range(5):
        g=rng(F2C,k,2)
        for d in range(4):
            r=L.evaluate(R*(1+2.0**-52*g.choice([-1,1],R.shape)),P,CH,fold(k),lambda: rng(T2,k))[0][0]; D.append(dict(seed=k,draw=d+1,**r))
        print(k,round(time.time()-t),flush=True)
    D=pd.DataFrame(D); D.to_pickle(T+'/E.pkl')
if mode=='null':
    R=np.load(T+"/YW.npy"); g=rng(F2C,0,1); D=[]
    for _ in range(20):
        sc=MOCA[g.permutation(N)]; low=sc<26; tab=L.chosen(L.search(R,sc,AGE,low,L.stratified_folds(low,10,g))[0],CH); i=L.geo_mean(L.loocv(L.coefficients(R,tab.head(8)),tab.head(8),low))[0]
        D.append(dict(median=tab.rho.median(),eighth=tab.rho[7],loocv=L.partial_spearman(i,sc,[AGE])[0],auc=L.auc(i,low)))
    D=pd.DataFrame(D); D.to_pickle(T+'/N.pkl'); print(D.describe().round(3))
print(mode,round(time.time()-t))
E
cat > $TMPDIR/chk.py <<'E'
import os,sys,time; T=os.environ['TMPDIR']; sys.path.insert(0,'entries/anjum-2024'); sys.dont_write_bytecode=True
import leapd as L, numpy as np, json, collections, concurrent.futures as cf
from scipy import signal; import scipy.fft as sfft
t=time.time()
cz=[x.astype(float) for x in np.load(T+'/cz.npy',allow_pickle=True)]; N=149
def bandpass(x, lo, hi): return signal.sosfiltfilt(signal.butter(4, (lo, hi), "bandpass", fs=500, output="sos"), x)
n = max(map(len, cz)) // 4 + 1; Y = np.zeros((N, n))
for q, x in enumerate(cz):
    y = bandpass(x, 5, 45)[::4]; lim = 5 * 1.4826 * np.median(np.abs(y)); y = np.clip(y, -lim, lim); Y[q, :len(y)] = y / np.sqrt(y @ y)
for sec in (10,20,30,45,60):
    w=125*sec; v=[]
    for q in range(N):
        a,b=Y[q],Y[(q+1)%N].copy(); b[5000:5000+w]=a[1000:1000+w]*np.sqrt((b@b)/ (b@b)); b/=np.sqrt(b@b)
        v.append(np.abs(sfft.irfft(sfft.rfft(a,2*n).conj()*sfft.rfft(b,2*n))).max())
    print(sec,'s', np.percentile(v,[0,5,50]).round(3),'share above 0.13',np.mean(np.array(v)>.13).round(2))
print(round(time.time()-t),'s'); t=time.time()
f=L.list_files(); subs=sorted({n.split("/")[0] for n in f if n.startswith("sub-")})
def get(s,e): return L.fetch(f,f"{s}/eeg/{s}_task-Rest_{e}").decode()
with cf.ThreadPoolExecutor(8) as ex: side=[json.loads(x) for x in ex.map(lambda s:get(s,"eeg.json"),subs)]
print(collections.Counter((j["EEGGround"],j["EEGReference"]) for j in side))
for e in ("coordsystem.json","electrodes.tsv"):
    print(e,collections.Counter(f[f"{s}/eeg/{s}_task-Rest_{e}"]["id"] for s in subs).most_common(5))
print(get(subs[0],"coordsystem.json")); d=[j["RecordingDuration"]/60 for j in side]; print(min(d),max(d),round(time.time()-t))
E
PY=executed/anjum-2024/.venv/bin/python
($PY $TMPDIR/ev.py ev > $TMPDIR/ev.log 2>&1; $PY $TMPDIR/ev.py null > $TMPDIR/null.log 2>&1) & ($PY $TMPDIR/ev.py round > $TMPDIR/round.log 2>&1; $PY $TMPDIR/chk.py > $TMPDIR/chk.log 2>&1) & wait
cat $TMPDIR/{ev,null,round,chk}.log; date -u
```

```
Burg 162
Yule-Walker 305
ev 305
       median  eighth   loocv     auc
count  20.000  20.000  20.000  20.000
mean    0.322   0.354   0.668   0.847
std     0.007   0.010   0.029   0.025
min     0.312   0.331   0.604   0.796
25%     0.315   0.350   0.649   0.830
50%     0.323   0.352   0.674   0.852
75%     0.325   0.358   0.687   0.865
max     0.341   0.377   0.708   0.888
null 496
0 136
1 246
2 354
3 464
4 573
round 573
10 s [0.032 0.041 0.066] share above 0.13 0.0
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import os,pandas as pd; T=os.environ['TMPDIR']
pd.set_option("display.width",260); pd.set_option("display.max_columns",60)
D=pd.read_pickle(T+'/D.pkl'); E=pd.read_pickle(T+'/E.pkl')
num=[c for c in D.columns if '-' not in c and c not in('top8','H','estimator')]; cl=[c for c in D.columns if '-' in c]
ab={"reproduced":"R","partially_reproduced":"P","not_reproduced":"N"}
for X,k in((D,["estimator","H"]),(E,["draw"])):
    print(X[[c for c in k+num if c in X]].round(4).to_string(index=False)); Y=X[k+["seed"]+cl].replace(ab); Y.columns=[c[:22] for c in Y.columns]; print(Y.to_string(index=False)); print(X[k+["seed","top8"]].to_string(index=False))
E
executed/anjum-2024/.venv/bin/python $TMPDIR/show.py
cat > $TMPDIR/dup.py <<'E'
import os,numpy as np,time; T=os.environ['TMPDIR']; t=time.time()
cz=[x.astype('<f4') for x in np.load(T+'/cz.npy',allow_pickle=True)]
def shared(cz,w=16):
    h,o=[],[]
    for q,x in enumerate(cz):
        v=np.diff(x).view('<u4').astype(np.uint64); s=np.zeros(len(v)-w+1,np.uint64)
        for i in range(w): s=s*np.uint64(1099511628211)+v[i:len(v)-w+1+i]
        k=np.lib.stride_tricks.sliding_window_view(np.diff(x),w).std(1)>0
        s=np.unique(s[k]); h.append(s); o.append(np.full(len(s),q))
    h=np.concatenate(h);o=np.concatenate(o); i=np.argsort(h,kind='stable'); h,o=h[i],o[i]; m=h[1:]==h[:-1]
    return m.sum(), set(zip(o[:-1][m],o[1:][m]))
print(shared(cz)); y=[x.copy() for x in cz]; y[20][5000:5500]=cz[10][1000:1500]; print(shared(y)); print(time.time()-t)
E
executed/anjum-2024/.venv/bin/python $TMPDIR/dup.py
```

```
estimator   H  seed  named_above_0369  in_top8  median_rho  eighth_rho  on_their_side  loocv_rho  mean_rho  PD_rho  control_rho  R2lin  R2quad  p_quad    auc     acc    sens    spec  rho_gain%
       Burg H-a     0                 7        5      0.3560      0.3916              6     0.6564    0.6558  0.5983       0.6452 0.3454  0.4065  0.0002 0.8474 76.9530 85.6458 70.4078    21.1820
       Burg H-b     0                 7        5      0.3663      0.4041              5     0.6313    0.6263  0.5939       0.5172 0.3308  0.3834  0.0005 0.8545 74.3714 86.5938 65.1686    24.3616
       Burg H-a     1                 6        5      0.3608      0.3932              5     0.6336    0.6334  0.5798       0.6681 0.3190  0.3942  0.0000 0.8351 72.5034 87.1302 61.4902    18.5390
       Burg H-b     1                 6        5      0.3673      0.4060              6     0.6221    0.6192  0.5736       0.5593 0.3282  0.3815  0.0005 0.8406 72.6868 86.8542 62.0196    19.9789
       Burg H-a     2                 6        4      0.3598      0.3933              3     0.6853    0.6816  0.6393       0.6632 0.3769  0.4353  0.0001 0.8629 78.0022 88.6562 69.9804    13.2317
       Burg H-b     2                 6        3      0.3703      0.4119              4     0.6005    0.5943  0.5817       0.4143 0.3354  0.3692  0.0051 0.8330 74.0940 81.3177 68.6549    18.7487
       Burg H-a     3                 6        4      0.3567      0.4012              7     0.6687    0.6657  0.6340       0.5816 0.3700  0.4151  0.0010 0.8525 75.4631 88.1979 65.8745    15.7668
       Burg H-b     3                 7        5      0.3655      0.4058              5     0.6219    0.6167  0.6051       0.4744 0.3406  0.3913  0.0006 0.8580 73.6935 88.6771 62.4118    15.8418
       Burg H-a     4                 6        4      0.3528      0.3896              6     0.7287    0.7088  0.6930       0.6763 0.3298  0.4248  0.0000 0.8573 75.2237 93.4896 61.4706     5.4535
       Burg H-b     4                 7        5    
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,copy
p='entries/anjum-2024/reproduce_anjum_2024.ipynb'; d=json.load(open(p)); C=d['cells']
print('outputs in source:',sum(bool(c.get('outputs')) for c in C), len(C))
def S(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=S(i); assert s.count(a)==1,(i,s.count(a),a[:60]); put(i,s.replace(a,b))
rep(0,"""**A second notebook.** `filter_checks.ipynb` repeats the search on the paper's eight electrodes with a filter of lower order, narrower bands and Yule-Walker LPC. It decides no outcome.""",
"""**Two more notebooks.** `lpc_estimator.ipynb` repeats the search on all 60 electrodes with Yule-Walker LPC, and tests how far rounding matters under all five seeds. `filter_checks.ipynb` repeats it on the paper's eight electrodes with a filter of lower order and narrower bands. Neither decides an outcome.""")
s=S(5); k=s.index("a, b = Y[10], Y[20].copy()")
put(5,s[:k]+'''# how long must a copy be to stand out? a stretch of each recording is written into the next one
for sec in (10, 20, 30, 45, 60):
    v = []
    for q in range(N):
        a, b = Y[q], Y[(q + 1) % N].copy(); b[5000:5000 + 125 * sec] = a[1000:1000 + 125 * sec]; b /= np.sqrt(b @ b)
        v.append(np.abs(sfft.irfft(sfft.rfft(a, 2 * n).conj() * sfft.rfft(b, 2 * n))).max())
    print(f"  a planted copy of {sec} s gives {np.median(v):.3f} (median of {N} pairs, lowest {min(v):.3f}); above the highest real pair in {100 * np.mean(np.array(v) > top.max()):.0f}% of them")
# exact copies of any length: is a run of 16 sample-to-sample differences at Cz found in two recordings?
def shared_runs(series, w=16):
    h, o = [], []
    for q, x in enumerate(series):
        u = np.diff(x); v = u.view("<u4").astype(np.uint64); s = np.zeros(len(v) - w + 1, np.uint64)
        for g in range(w): s = s * np.uint64(1099511628211) + v[g:len(s) + g]
        s = np.unique(s[np.lib.stride_tricks.sliding_window_view(u, w).std(1) > 0]); h.append(s); o.append(np.full(len(s), q))   # constant stretches left out
    h, o = np.concatenate(h), np.concatenate(o); g = np.argsort(h, kind="stable"); same = h[g][1:] == h[g][:-1]
    return int(same.sum()), sorted({(P.participant_id[a], P.participant_id[b]) for a, b in zip(o[g][:-1][same], o[g][1:][same])})
raw = [x[CI["Cz"]].copy() for x in RAW]; print("exact runs shared by two recordings:", shared_runs(raw))
raw[20][5000:5500] = raw[10][1000:1500]; print("the same with 1 s of", P.participant_id[10], "written into", P.participant_id[20], ":", shared_runs(raw)); del raw''')
put(6,"""The participants, sexes, ages, MoCA and UPDRS scores and the recording lengths are those of Table 1, in PD and controls and in the
two MoCA classes. The lengths by class agree only if the scores sit beside the right recordings, so this supports the link between the
table and the recordings without proving it for each participant.

There is no sign at Cz that a recording, or a part of one, is deposited twice. No run of 16 successive sample differences occurs in two
recordings, so no stretch was copied exactly; the check does find 1 s written from one recording into another. A copy that was filtered or
rescaled would escape it. For that, the correlation at any lag is at most 0.13. A planted copy of 60 s exceeds this in every pair, one of
30 s in 84% of them, and one of 10 s in none, so a short altered copy could be missed. The highest correlation in the first check (0.67 in
size, sub-121 and sub-133) is shared 60 Hz line noise. It is -0.03 between 1 and 45 Hz, and 90% of the power of sub-121 at Cz lies near
60 Hz.

There is one signal per participant and no trials, so there are no
clocks to align.

### Problems found in the data

Each cell below can be copied and run by itself.""")
s=S(9); k=s.index('j = json.loads(L.fetch(f, "sub-001'); k2=s.index('print("README:"')
put(9,s[:k]+'''from concurrent.futures import ThreadPoolExecutor
get = lambda s, e: L.fetch(f, f"{s}/eeg/{s}_task-Rest_{e}").decode()
with ThreadPoolExecutor(8) as ex: side = [json.loads(t) for t in ex.map(lambda s: get(s, "eeg.json"), subs)]
print("ground and reference stated in the JSON files:", dict(collections.Counter((j["EEGGround"], j["EEGReference"]) for j in side)), "| AFz is a recorded channel in", len(subs) if "AFz" in base else 0, "recordings")
minutes = [j["RecordingDuration"] / 60 for j in side]; print("stated durations:", round(min(minutes), 2), "to", round(max(minutes), 2), "minutes")
first = {}
for s in subs: first.setdefault((f[f"{s}/eeg/{s}_task-Rest_electrodes.tsv"]["id"], f[f"{s}/eeg/{s}_task-Rest_coordsystem.json"]["id"]), []).append(s)
for m in first.values():                                      # one line for each distinct pair of files
    xyz = [r.split("\\t")[:4] for r in get(m[0], "electrodes.tsv").strip().split("\\n")[1:]]; r = [sum(float(v) ** 2 for v in q[1:]) ** .5 for q in xyz if "n/a" not in q]
    print("electrode coordinates of", len(m), "recordings: unit", json.loads(get(m[0], "coordsystem.json"))["EEGCoordinateUnits"], "| distance from the origin", round(min(r), 3), "to", round(max(r), 3), "|", len(r), "of", len(xyz), "channels have coordinates")
info, x = L.read_recording(f, "sub-001"); print("sub-001: median standard deviation of a channel", round(float(sorted(x.std(1))[len(x) // 2]), 1), "(no unit given)")
'''+s[k2:])
rep(12,"""Yule-Walker LPC, a filter of lower order
and narrower bands are run on the paper's eight electrodes in `filter_checks.ipynb`.""","""Yule-Walker LPC is run on all 60 electrodes in
`lpc_estimator.ipynb`, and a filter of lower order and narrower bands on the paper's eight in `filter_checks.ipynb`.""")
rep(17,"""Here no electrode changes its choice. The code
of the first round was compiled for the processor at hand, and two runs of it (not run here) gave different numbers at the second
seed; `leapd.py` now uses the same machine code on every x86-64 processor.""","""Here no electrode changes its choice.
This is one change under the first seed. `lpc_estimator.ipynb` makes four under each of the five seeds, and no outcome moves. `leapd.py`
uses the same machine code on every x86-64 processor, so that a new run should not differ by rounding.""")
rep(37,"""strongest electrode.""","""strongest electrode. With each electrode's mean removed first it is 0.232 (S-a) and 0.221 (S-b). The last is below the tolerance
(0.225), so under that variant the claim would be partially reproduced.""")
rep(46,"""shuffles (p = 0.016), so single electrodes do carry some relation with MoCA.""","""shuffles (p = 0.016, the smallest that 60 shuffles can give), so single electrodes do seem to carry some relation with MoCA.""")
rep(52,"""Both hold
within PD.""","""With means of linear values the peaks are at other frequencies (10.00 to 10.15 and 8.35 to 8.40 Hz), in the same order, and the
outcome is the same. Both parts hold within PD.""")
rep(61,"""0.23 over three outer splits (p = 0.004 to 0.013).""","""0.23 over three outer splits. Its p-values (0.004 to 0.013) come from the t formula and not from shuffles, and the three splits share
the same participants, so this is a hint of a weaker relation and not a test of one. With Yule-Walker LPC (`lpc_estimator.ipynb`) the
two values are 0.623 and 0.638 under the first seed, still within tolerance, and two of the five seeds fall just short.""")
s=S(63); put(63,s.rstrip('\n')+'''
q = NULL.loocv_rho - TRUE.loocv_rho + TRUE.rho_less_beta; print("the same with beta power kept at its true rho in every shuffle: null mean {:.3f}, range {:.3f} to {:.3f}, p {:.2f}".format(q.mean(), q.min(), q.max(), (1 + (q >= TRUE.rho_less_beta).sum()) / (1 + SHUFFLES)))''')
rep(64,"""and the search repeated, LEAPD exceeds beta power by 0.42 to 0.74 in rho, more than the 0.33 of the true scores in
every one of 60 shuffles. The advantage is therefore no evidence for LEAPD.""","""and the search repeated, LEAPD exceeds beta power by 0.42 to 0.74 in rho, more than the 0.33 of the true scores in
every one of 60 shuffles. That comparison is not a fair test, since shuffling also removes the real correlation of beta power and so
widens the difference. With beta power kept at its true 0.324, the null difference is 0.27 to 0.43 and p = 0.61. The LEAPD correlation
itself is no better than its null, so the advantage is no evidence for LEAPD.""")
rep(87,"""All
seeds and readings agree.""","""All
seeds and readings agree, but under the second seed accuracy (72.50%) is only 0.1 point above its bound (72.40%). It stays there under four
changes in the last digit of the coefficients (`lpc_estimator.ipynb`).""")
rep(111,"""Two results do point to a real relation, though a weaker one. The search finds higher single-electrode correlations on the true scores than on any of the 60 shuffles, and the nested rho is above zero.""",
"""Two results hint at a real relation, though a weaker one. The search finds higher single-electrode correlations on the true scores than on any of the 60 shuffles, and the nested rho is above zero. The second was not compared with shuffled scores, and its three splits share the same participants.""")
rep(111,"""`filter_checks.ipynb` shows `butter(3, band)`, narrower bands and Yule-Walker LPC on the paper's eight electrodes. The size of the correlations stays, and the bands chosen change.""",
"""`filter_checks.ipynb` shows `butter(3, band)` and narrower bands on the paper's eight electrodes. The size of the correlations stays, and the bands chosen change with `butter(3, band)`. It was not run on all 60 electrodes, so whether fig2c-single-electrode-leapd would change with it is not known.
- Burg's estimator follows the 2020 code. Yule-Walker, the usual meaning of LPC, is run on all 60 electrodes in `lpc_estimator.ipynb`. The combined correlation is lower (mean 0.623 against 0.656 under the first seed) and falls just short of the tolerance under two of the five seeds. Only 1 to 3 of the paper's electrodes are among the best eight, and fig2d-frequency-ranges would not be reproduced. On the paper's eight electrodes alone it gives 0.597, below the tolerance.""")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='entries/anjum-2024/filter_checks.ipynb'; d=json.load(open(p)); C=d['cells']
rep(0,"The combined index is that of the paper's eight electrodes, not of the best eight found here.","The combined index is that of the paper's eight electrodes, not of the best eight found here. `lpc_estimator.ipynb` runs Yule-Walker on all 60 electrodes; `butter(3, band)` was not run on all 60, as it would add about half an hour of encoding.")
s=S(9); k=s.index("In the transfer-function form")
put(9,"""**Result: the size of the correlations holds with `butter(3)` and with narrower bands and is lower with Yule-Walker, and the bands chosen
change with `butter(3)` and with Yule-Walker.** With the first seed and H-a, 7 of the 8 named electrodes reach 0.369 with the main setting, 7
with bands down to 2 Hz, 8 with `butter(3)` (with either band limit) and 6 with Yule-Walker. The combined index of these eight electrodes gives a
LOOCV rho of 0.650 with the main setting (0.621 to 0.707 over the five seeds), 0.641 with narrower bands (0.618 to 0.670) and 0.672 with
`butter(3)` (0.641 to 0.687). With Yule-Walker it is 0.597 (0.554 to 0.601). That range lies wholly below that of the main setting and below
0.63, the lower bound that table2-leapd-moca sets for LOOCV. As in the main notebook, the parameters are chosen on the participants that test them.

Under H-a and the first seed the number of electrodes on their side of 20 Hz is 6 with the main setting, 6 with narrower bands, 5 and 4 with
`butter(3)` and 3 with Yule-Walker, so fig2d-frequency-ranges would not be reproduced with the last two. Under H-b and the first seed,
`butter(3)` over 4 Hz puts 7 on their side, which would be partially reproduced; Yule-Walker again puts 3. For
fig2c-single-electrode-leapd, `butter(3)` brings F4 to 0.420, and all eight electrodes reach the bound. Their rank among all 60 is not tested,
so whether that outcome would change is not known.

"""+s[k:])
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
meta={k:v for k,v in d.items() if k!='cells'}
cells=[]
def md(s): cells.append(dict(cell_type='markdown',metadata={},source=s.strip('\n').splitlines(True)))
def code(s,tags=None): cells.append(dict(cell_type='code',execution_count=None,metadata={'tags':tags} if tags else {},outputs=[],source=s.strip('\n').splitlines(True)))
md("""
# Anjum et al. (2024): does the LEAPD search depend on the LPC estimator, or on rounding?

A check beside `reproduce_anjum_2024.ipynb`, added after the second verification round. It decides no outcome.

**Paper and dataset.** [doi:10.1038/s41531-023-00602-0](https://doi.org/10.1038/s41531-023-00602-0), tested on [OPENNEURO:ds004584](https://openneuro.org/datasets/ds004584/versions/1.0.0), snapshot 1.0.0. The claims file was written from the version of record.

**What is asked.** (1) The paper does not name its LPC estimator. The main notebook uses Burg's method, after the group's 2020 code. The claims file calls the Yule-Walker (autocorrelation) estimator the usual meaning of LPC and asks for it as a variant. `filter_checks.ipynb` runs it on the paper's eight electrodes; here the whole search is run on all 60, so that the claims on the best eight can be judged. (2) The highest LPC orders work close to rounding precision. The main notebook changes the last digit once, under the first seed. Here it is changed four times under each of the five seeds.

**How.** `leapd.evaluate` runs the search for one split and applies the criteria of nine claims, as the main notebook does one by one (reading V-a). The Burg rows below are therefore the main notebook's numbers, computed again.
""")
code('''
import time, zlib
import leapd as L
import numpy as np, pandas as pd
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 200)
CLOCK = time.time()
FILES = L.list_files(); P = L.participants(FILES)
INFO, CH, RAW = L.load_all(FILES, P.participant_id)
MOCA, AGE, LOW = P.MOCA.to_numpy(float), P.AGE.to_numpy(float), P.impaired.to_numpy(); N = len(P)
F2C, T2 = "fig2c-single-electrode-leapd", "table2-leapd-moca"
def rng(claim, k=0, second=0): return np.random.default_rng(zlib.crc32(f"anjum-2024/{claim}".encode()) + 1000 * k + second)
''')
code('''
MIN = np.array([x.shape[1] for x in RAW]) / 30000
print(N, "participants:", (P.GROUP == "PD").sum(), "PD,", (P.GROUP == "Control").sum(), "controls;", LOW.sum(), "with MoCA below 26 |", len(CH), "electrodes")
print("MoCA", MOCA.min(), "to", MOCA.max(), "| age", AGE.min(), "to", AGE.max(), "years | sampling rate", {i["srate"] for i in INFO}, "Hz | length", MIN.min().round(2), "to", MIN.max().round(2), "min | non-finite samples", sum(int((~np.isfinite(x)).sum()) for x in RAW))
''',['sanity'])
md("""
## Encoding with both estimators

Every electrode is filtered in the 406 bands of the main notebook. Burg's coefficients and the autocorrelations that Yule-Walker needs are taken from the same filtered signals.
""")
code('''
t = time.time(); BURG, YW = [], []
for i in range(N):
    r, a = L.encode(L.prep(RAW[i]), L.BANDS, 6, True); BURG.append(r); YW.append(L.yule_walker(a)); RAW[i] = None
BURG, YW = np.stack(BURG), np.stack(YW)
print(BURG.shape, "coefficients of each kind in", round((time.time() - t) / 60, 1), "min; |k| < 1 everywhere:", bool((np.abs(BURG) < 1).all()), bool((np.abs(YW) < 1).all()))
''')
md("""
## Yule-Walker on all 60 electrodes
""")
code('''
def fold(k): return L.stratified_folds(LOW, 10, rng(F2C, k))
rows = [dict(estimator=n, seed=k, **r) for n, R in (("Burg (main)", BURG), ("Yule-Walker", YW)) for k in range(5) for r in L.evaluate(R, P, CH, fold(k), lambda: rng(T2, k))[0]]
T = pd.DataFrame(rows); CLAIMS = [c for c in T.columns if "-" in c]
NUM = ["named_above_0369", "in_top8", "median_rho", "eighth_rho", "on_their_side", "loocv_rho", "mean_rho", "PD_rho", "control_rho", "R2lin", "R2quad", "p_quad", "auc", "acc", "sens", "spec", "rho_gain%"]
print("numbers (means over the three cross-validation schemes unless named LOOCV):"); print(T[["estimator", "seed", "H"] + NUM].to_string(index=False, float_format="%.4g"))
print("\\nbest eight electrodes, H-a:"); print(T[T.H == "H-a"][["estimator", "seed", "top8"]].to_string(index=False))
def outcomes(d, by):
    for key, g in d.groupby(by, sort=False):
        print(key if isinstance(key, str) else " ".join(map(str, key)))
        for c in CLAIMS: print(f"   {c:34s} first: {g[c].iloc[0]:22s} all: {g[c].value_counts().to_dict()}")
print("\\noutcome that each criterion would give (first seed, then all five):"); outcomes(T, ["estimator", "H"])
''',['check-yule-walker'])
code('''
# reference: the search repeated on shuffled scores, with Yule-Walker coefficients (the first 20 shuffles of the main notebook)
g = rng(F2C, 0, 1); null = []
for _ in range(20):
    sc = MOCA[g.permutation(N)]; low = sc < 26; t_ = L.chosen(L.search(YW, sc, AGE, low, L.stratified_folds(low, 10, g))[0], CH); i = L.geo_mean(L.loocv(L.coefficients(YW, t_.head(8)), t_.head(8), low))[0]
    null.append(dict(median_rho=t_.rho.median(), eighth_rho=t_.rho[7], loocv_rho=L.partial_spearman(i, sc, [AGE])[0]))
NULL = pd.DataFrame(null); TRUE = T[(T.estimator == "Yule-Walker") & (T.seed == 0) & (T.H == "H-a")].iloc[0][list(NULL)].astype(float)
print("Yule-Walker, search repeated on 20 shuffles of the scores (the smallest possible p is 0.048):")
print(pd.DataFrame(dict(true=TRUE, null_mean=NULL.mean(), null_min=NULL.min(), null_max=NULL.max(), p=(1 + (NULL >= TRUE).sum()) / 21)).round(3).to_string())
''',['check-yule-walker-null'])
md("""
## A change in the last digit, under every seed

Each of Burg's coefficients is multiplied by 1 plus or minus 2^-52 at random, and the search and everything after it is repeated.
""")
code('''
rows = []
for k in range(5):
    g = rng(F2C, k, 2)
    for draw in range(1, 5): rows.append(dict(seed=k, draw=draw, **L.evaluate(BURG * (1 + 2.0 ** -52 * g.choice([-1, 1], BURG.shape)), P, CH, fold(k), lambda: rng(T2, k))[0][0]))
E = pd.DataFrame(rows); base = T[(T.estimator == "Burg (main)") & (T.H == "H-a")].set_index("seed")
print("H-a; unchanged coefficients, then the range over four changes:")
for k, g in E.groupby("seed"):
    print(f"seed {k} |", " | ".join(f"{c} {base[c][k]:.4g} ({g[c].min():.4g} to {g[c].max():.4g})" for c in ("loocv_rho", "mean_rho", "control_rho", "auc", "acc", "spec", "rho_gain%")), "| changes that alter the best eight:", int(sum(set(x.split()) != set(base.top8[k].split()) for x in g.top8)))
moved = [(int(r.seed), int(r.draw), c) for _, r in E.iterrows() for c in CLAIMS if r[c] != base[c][r.seed]]
print("outcomes that differ from those of the unchanged coefficients:", len(moved), "of", len(E) * len(CLAIMS), moved)
print("seed 1: accuracy under each change", E[E.seed == 1].acc.round(3).tolist(), "| lower bound of table2-detection-all", round(.9 * 80.44, 3))
print("whole notebook:", round((time.time() - CLOCK) / 60, 1), "min")
''',['check-rounding'])
md("CONCLUSION")
json.dump(dict(cells=cells,**meta),open('entries/anjum-2024/lpc_estimator.ipynb','w'),indent=1,ensure_ascii=False); open('entries/anjum-2024/lpc_estimator.ipynb','a').write('\n')
E
head -c 300 entries/anjum-2024/filter_checks.ipynb; python3 - <<'E'
import json
d=json.load(open('entries/anjum-2024/filter_checks.ipynb')); print({k:v for k,v in d.items() if k!='cells'}, [list(c) for c in d['cells'][:2]], d['cells'][0].get('id'))
E
cp -r entries/anjum-2024 $TMPDIR/entry_backup; python3 $TMPDIR/edit.py && git diff --stat -- entries
executed/anjum-2024/.venv/bin/python - <<'E'
import os,pandas as pd; T=os.environ['TMPDIR']; N=pd.read_pickle(T+'/N.pkl'); print((1+(N.loocv>=0.6384).sum())/21,(1+(N['median']>=.3725).sum())/21)
E
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-000",
   "metadata": {},
   "source": [
    "# Anjum et al. (2024): does the LEAPD search depend on the filter, the narrowest band and the LPC estimator?\n",
    "\n",
    "A check beside `reproduce_anjum_2024.ipynb`, added after the first{'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}, 'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5} [['cell_type', 'id', 'metadata', 'source'], ['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source']] cell-000
outputs in source: 0 112
 entries/anjum-2024/filter_checks.ipynb        | 20 ++++---
 entries/anjum-2024/leapd.py                   | 70 ++++++++++++++++++++++
 entries/anjum-2024/reproduce_anjum_2024.ipynb | 86 +++++++++++++++++++--------
 3 files changed, 143 insertions(+), 33 deletions(-)
0.8571428571428571 0.047619047619047616
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,yaml
p='entries/anjum-2024/lpc_estimator.ipynb'; d=json.load(open(p))
for i,c in enumerate(d['cells']): c['id']=f'cell-{i:03d}'
d['cells'][-1]['source']="""**Result: with Yule-Walker the combined correlation is lower but within tolerance under the deciding seed, and the bands and electrodes
chosen change.** Under H-a and the first seed the combined index gives a mean rho of 0.623 and a LOOCV rho of 0.638, against 0.656 and 0.656
with Burg's method. The bounds of table2-leapd-moca are 0.612 and 0.630, so that claim would be reproduced. It is fragile. Under two of the four
other seeds (plus 2000 and plus 4000) one or both values fall just short, and it would be partially reproduced. On the paper's eight electrodes
alone the LOOCV rho is 0.597 (`filter_checks.ipynb`), so choosing the best eight of 60 is what lifts it.

Under H-a and the first seed, six of the paper's eight electrodes reach 0.369, and only two are among the best eight (1 to 3 over the seeds), where Burg's
method has five (4 or 5). fig2c-single-electrode-leapd would still be partially reproduced under every seed. Two electrodes have the band the
paper describes in two of the seeds and three in the rest at most, so fig2d-frequency-ranges would not be reproduced. table2-moca-pd-and-controls would be
partially reproduced (0.573 in PD, 0.465 in controls) where it is not reproduced with Burg's method, and is not reproduced under the four other
seeds. results-quadratic-better would be partially reproduced under the first seed, and table2-detection-pd-and-controls not reproduced.
table2-regression-fit, table2-detection-all and fig3e-number-of-electrodes keep their outcomes under the first seed.

The correlation is again no better than chance once the search is counted. With the search repeated on 20 shuffles of the scores it is 0.60 to
0.71 (p = 0.86). The median and the eighth-best single electrode are higher on the true scores than on any shuffle, as with Burg's method.

**Rounding changes no outcome.** In 20 searches with the last digit changed, four under each seed, none of the 180 outcomes moves. Under the seed plus
1000 one change replaces an electrode of the best eight and the LOOCV rho goes from 0.634 to 0.653. Accuracy there stays at 72.50%, just
above the bound of 72.40%.""".replace("""Two electrodes have the band the
paper describes in two of the seeds and three in the rest at most, so""","""Two or three electrodes are on the paper's side of
20 Hz, depending on the seed, so""").splitlines(True)
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/edit2.py
cat > $TMPDIR/smoke.py <<'E'
import json,sys,os; sys.path.insert(0,'entries/anjum-2024'); sys.dont_write_bytecode=True
import matplotlib; matplotlib.use('Agg'); import time; import leapd as L; L.nb.set_num_threads(2)
which=sys.argv[1]
def src(p): return [(c['cell_type'],''.join(c['source'])) for c in json.load(open(p))['cells']]
g={}
if which=='main':
    C=src('entries/anjum-2024/reproduce_anjum_2024.ipynb')
    for i,(t,s) in enumerate(C):
        if t=='code': compile(s,str(i),'exec')
    for i in (1,4,5,9): t0=time.time(); print('---',i,flush=True); exec(C[i][1],g); print(round(time.time()-t0),'s')
    import pandas as pd,numpy as np
    g2=dict(NULL=pd.DataFrame(dict(loocv_rho=[.6,.7,.65],rho_less_beta=[.5,.6,.7])),TRUE=pd.Series(dict(loocv_rho=.656,rho_less_beta=.332)),SHUFFLES=3); exec(C[63][1].rstrip().split('\n')[-1],g2)
else:
    L.BANDS=L.BANDS[:20]
    for i,(t,s) in enumerate(src('entries/anjum-2024/lpc_estimator.ipynb')):
        if t!='code': continue
        t0=time.time(); print('---',i,flush=True); exec(s,g)
        if i==1: g['RAW']=[x[:,2000:7000] for x in g['RAW']]
        print(round(time.time()-t0),'s',flush=True)
E
PY=executed/anjum-2024/.venv/bin/python
$PY $TMPDIR/smoke.py main > $TMPDIR/s1.log 2>&1 & $PY $TMPDIR/smoke.py lpc > $TMPDIR/s2.log 2>&1 & wait; tail -60 $TMPDIR/s1.log; echo =======; cut -c1-260 $TMPDIR/s2.log | tail -120; date -u
```

```
--- 1
149 participants, 60 electrodes, loaded in 23 s
24 s
--- 4
sampling rate in the .set files: {500.0}  in the JSON files: {500}
samples stated and read agree: True | JSON duration agrees: True | channels.tsv agrees with the .set labels: True
original file name matches the EEG column of participants.tsv: True
events: {('boundary',)} | non-finite samples: 0
distinct data files by checksum: 149 | highest correlation of two recordings (Cz, differenced): -0.671 for sub-121 and sub-133
electrodes used: 60 ['AF3', 'AF4', 'AF7', 'AF8', 'AFz', 'C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'CP1', 'CP2', 'CP3', 'CP4', 'CP5', 'CP6', 'CPz', 'Cz', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'FC1', 'FC2', 'FC3', 'FC4', 'FC5', 'FC6', 'FCz', 'FT10', 'FT7', 'FT8', 'Fp1', 'Fp2', 'Fz', 'O1', 'O2', 'Oz', 'P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'PO7', 'PO8', 'POz', 'T7', 'T8', 'TP10', 'TP7', 'TP8', 'TP9']
   group   n  M  F           age          MoCA         UPDRS      EEG min                          Table 1: sex | age | MoCA | UPDRS | min
      PD 100 68 32 68.53 +- 8.06 24.31 +- 4.02 12.47 +- 7.17 2.60 +- 0.75 68 M 32 F | 68.53+-8.06 | 24.31+-4.02 | 12.47+-7.17 | 2.60+-0.75
 Control  49 26 23 70.92 +- 7.62 26.67 +- 1.86             - 2.83 +- 0.79           26 M 23 F | 70.91+-7.62 | 26.67+-1.86 | - | 2.83+-0.78
impaired  64 48 16 71.69 +- 7.80 22.00 +- 3.49 13.57 +- 7.46 2.70 +- 0.86      48 M 16 F | 71.68+-7.8 | 22+-3.49 | 13.57+-7.46 | 2.7+-0.86
  normal  85 46 39 67.53 +- 7.66 27.41 +- 1.18 11.23 +- 6.69 2.65 +- 0.70 46 M 39 F | 67.53+-7.66 | 27.41+-1.18 | 11.23+-6.69 | 2.65+-0.69
recording length 2.01 to 5.71 min; standard deviation of an electrode, median over electrodes: 22.8 (5th to 95th percentile of participants 13.1 to 98.0, range 5.3 to 3366.0)
1 s
--- 5
sub-121 and sub-133 at Cz, samples 2000 to 60000:
  correlation from 1 to 45 Hz: -0.029
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
p='entries/anjum-2024/README.md'; s=open(p).read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("""names against participants.tsv; no sign of a recording deposited twice, in whole or in part, by checksum and by
correlation at every lag (Cz); and group sizes, sex,
age, MoCA, UPDRS and recording lengths against Table 1, in PD and controls and in the two MoCA classes. All
agree.""","""names against participants.tsv; and group sizes, sex, age, MoCA, UPDRS and recording lengths against Table 1, in PD
and controls and in the two MoCA classes. All agree. No recording is deposited twice by checksum, and no run of 16
successive sample differences at Cz occurs in two recordings, so no stretch was copied exactly. A copy that was filtered or rescaled
was looked for by correlation at every lag (Cz). That check would find 60 s in every pair tried, 30 s in 84% of them and
10 s in none, so a short altered copy could be missed.""")
rep("""The attempt record, with""","""The LPC estimator matters. The paper does not name it, and the entry follows the group's 2020 code (Burg). With Yule-Walker,
the usual meaning of LPC, the combined correlation on all 60 electrodes is 0.623 on average over the schemes, against 0.656. It is within tolerance
under the deciding seed and falls just short under two of the four others. On the paper's eight electrodes alone it is 0.597, below the tolerance.
A filter of 6 poles was tried on the paper's eight electrodes only, so whether the outcome of fig2c-single-electrode-leapd would change
with it is not known.

The attempt record, with""")
rep("""- `filter_checks.ipynb`: the search on the paper's eight electrodes with a filter of lower order, narrower bands and
  Yule-Walker LPC. It takes about 11 minutes and decides no outcome.""","""- `lpc_estimator.ipynb`: the search on all 60 electrodes with Yule-Walker LPC, and with the last digit of the
  coefficients changed under all five seeds. It takes about 40 minutes and decides no outcome.
- `filter_checks.ipynb`: the search on the paper's eight electrodes with a filter of lower order, narrower bands and
  Yule-Walker LPC. It takes about 11 minutes and decides no outcome.""")
open(p,'w').write(s)
p='entries/anjum-2024/entry.yaml'; s=open(p).read()
rep("""helpers:
""","""- path: lpc_estimator.ipynb
  title: The LEAPD search with Yule-Walker LPC on all electrodes, and its sensitivity to rounding
  runtime_minutes: 45
helpers:
"""); open(p,'w').write(s)
p='entries/anjum-2024/leapd.py'; s=open(p).read()
rep("""the fold means are taken. The notebook shows what a change in the last digit does.""","""the fold means are taken. lpc_estimator.ipynb shows what a change in the last digit does under each seed.""")
rep("""6 poles, is run in filter_checks.ipynb.""","""6 poles, is run in filter_checks.ipynb. The Yule-Walker estimator is run in lpc_estimator.ipynb.""")
open(p,'w').write(s)
E
python3 $TMPDIR/edit3.py; python tools/entry.py check entries/anjum-2024; grep -rn "—\|rather" entries/anjum-2024/*.ipynb entries/anjum-2024/README.md | head; python3 - <<'E'
import json
for f in ('reproduce_anjum_2024','filter_checks','lpc_estimator'):
    for i,c in enumerate(json.load(open(f'entries/anjum-2024/{f}.ipynb'))['cells']):
        if c['cell_type']=='code': compile(''.join(c['source']),f+str(i),'exec')
E
ls entries/anjum-2024; grep -n "findings" tools/*.py schema/*.json 2>/dev/null | head; date -u
```

**Agent calls Bash**

```bash
cat .github/workflows/attempt.yml | grep -n "result.json\|executed" | head; for r in $(grep -l "^- date" attempts/*.yaml | head -40); do python3 - "$r" <<'E'
import sys,yaml
d=yaml.safe_load(open(sys.argv[1])); v=d.get('verifications') or []
if len(v)==2 and d['provenance']['agent'].get('protocol')=='pilot-20': print(sys.argv[1],[k for k in v[1]],{k:str(x)[:300] for k,x in v[1].items() if k not in('results',)}, v[1]['results'][0])
E
done | head -5
```

```
0 error(s)
README.md
entry.yaml
filter_checks.ipynb
leapd.py
lpc_estimator.ipynb
reproduce_anjum_2024.ipynb
requirements.in
requirements.lock.txt
tools/build_ebrains_targets.py:24:Many candidates are reference atlases and maps with no findings an agent could test, so the list is chosen from the
tools/build_physionet_targets.py:10:findings from the data, not PhysioNet's own citation and not only a data descriptor. Without a version the builder
tools/build_physionet_targets.py:217:                                          "paper that reports findings from its data.")
tools/build_reuse_targets.py:12:- a reuse whose claims are findings about the data: NOVEL_ANALYSIS or CONFIRMATORY (not a tool demonstration,
tools/build_reuse_targets.py:19:analyze the dandiset's data for findings of their own. The check stands in for the filters above, so a paper by
tools/build_reuse_targets.py:121:                       None if c.get("testable_alone") else "Its findings also rest on other data"
tools/build_site.py:87:SITE_DESCRIPTION = ("AI agents try to reproduce the key findings of papers from their open data, and record every "
tools/build_site.py:190:    in round 2; or, for an earlier attempt, the one a later review gave it (`findings_review` in the record), checked
tools/build_site.py:194:        said = [x for v in record.get("verifications") or [] for x in v.get("findings") or [] if x["finding"] == n]
tools/build_site.py:197:    review = next((x for x in (record.get("findings_review") or {}).get("findings") or [] if x["finding"] == n), {})
Wed Dec 30 00:51:38 UTC 2026
```

```
attempts/abramson-2023-01.yaml ['date', 'kind', 'by', 'reviewed', 'results'] {'date': '2026-12-27', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': 'Round 2: the full executed notebook, the helper module, the README, the claims file, the attempt record and the paper. The verifier did not download the data or re-run the notebook. It agreed with all 16 outcomes, found the seven assumptions stated and reasonable, no misreading of the paper in the c'} {'claim': 'fig1bc-session-types', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': '15 of 15 types hold, with 31 to 57 runs; 32 of 645 runs are too slow (cell 19).', 'response': 'No change.'}
attempts/adams-2017-01.yaml ['date', 'kind', 'by', 'reviewed', 'results'] {'date': '2026-12-03', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 2. The full executed notebook after the round-1 revision, with its conclusion cells and summary, the helper module tappy.py, the claims file, the attempt record, the README and the paper's full text. Its report is transcripts/adams-2017/verifier-2-report.md. No finding in the record is rated c"} {'claim': 'table3-all-participants', 'agrees': True, 'outcome': 'reproduced', 'reason': 'Cell 16: 217 / 162 / 55, Mild 64, Medium 70, Severe 24, all within tolerance.', 'response': 'No change.'}
attempts/agarwal-2018-01.yaml ['date', 'kind', 'by', 'reviewed', 'results', 'findings'] {'date': '2026-12-27', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "The full executed notebook after the first revision, with its conclusions and summary, the helper module, the claims file, the README and the attempt record, with the paper's text and supplement. The verifier recomputed part of the label test from the printed per-cell t
[... 32 more lines not kept]
```

**Agent**

Check passes. I'll write the record before the long run, since the numbers are deterministic and I already have them. First, the round-1 wording that the verifier wants restored.

**Agent calls Bash**

```bash
cat transcripts/anjum-2024/verifier-1-report.md | sed -n '/roblem/,$p' | cut -c1-1500; python3 - <<'E'
import yaml
t=open('attempts/anjum-2024-01.yaml').read(); d=yaml.safe_load(t)
for w in (100,105,110,95): print(w, yaml.safe_dump(d,sort_keys=False,width=w,allow_unicode=True)==t)
print(len(d['outcomes']), [ (r['claim'],r['reason'][:60]) for r in d['verifications'][0]['results'] if 'cannot detect' in r['reason']])
E
```

```
## B. Problems

1. **[affects a conclusion] The reproduced LEAPD-MoCA correlation is no better than chance once the search is counted (cells 33 and 43).**
   - Repeating the whole search on shuffled scores gives a combined LOOCV rho of 0.60 to 0.72 (mean 0.662) and an AUC of 0.81 to 0.88 (mean 0.836). The real data give 0.656 and 0.845.
   - Putting the search inside outer folds gives rho 0.22, AUC 0.62 and accuracy 53.7%, below the 57% from calling everyone normal.
   - This follows the paper's procedure, so the criterion outcomes stand. They must not be read as evidence that LEAPD indexes cognition. The same applies to every claim built on the combined index, including its advantage over beta power and the detection claims.
   - The paper's randomization test keeps the parameters fixed, so it cannot detect this. "Reproduced" on the shuffled claims does not rule out overfitting.
   - The null uses 10 shuffles and the nested estimate one split. That is enough for the direction, not for a precise p.

2. **[affects a conclusion] The reading labelled best supported for spectra (S-a) decides two outcomes against the evidence (cells 21 and 29).**
   - S-b gives 0.366, 0.286, 0.250, 0.249 and -0.170. The paper prints 0.37, 0.29, 0.25, 0.25 and -0.17.
   - S-a misses beta and theta. S-b would make both reproduced.
   - The claims file also takes its Welch settings from `display_psdB.m` but not the normalization that, by its own account, the function calls.
   - The preset rule should stand, since switching now would be choosing by outcome. The conclusion should say that the paper probably used S-b.

3. **[affects a conclusion] Several outcomes depend on the arbitrary fold seed (cells 35, 47 and 65).**
   - table2-detection-pd-and-controls: the claimed pattern holds in only one of five H-a seeds, the deciding one, and in 4 of 10 settings. At seed 0 the control AUC is lower by only 0.01.
   - table2-moca-pd-and-controls: H-a gives not_reproduced for seeds 0, 1 and 2, and par
[... 36 more lines not kept]
```

**Agent**

The record round-trips exactly as YAML, so I can edit it as data.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/anjum-2024-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}
def rep(o,k,a,b):
    assert o[k].count(a)==1,(o.get('claim'),o[k].count(a),a[:60]); o[k]=o[k].replace(a,b)
def add(c,s): O[c]['notes']+=' '+s
before={c:(o['outcome'],o.get('measured'),o.get('assumed'),o.get('seed_sensitive')) for c,o in O.items()}
rep(O['fig2a-delta-power'],'notes','0.232 and 0.221.','0.232 (S-a) and 0.221 (S-b). The last is below the tolerance (0.225), so that variant is only partially reproduced.')
rep(O['fig2c-single-electrode-leapd'],'notes','(p = 0.016), so single electrodes do carry some relation with MoCA.','(p = 0.016, the smallest that sixty shuffles can give), so single electrodes do seem to carry some relation with MoCA.')
rep(O['fig2c-single-electrode-leapd'],'notes','With Yule-Walker LPC six do.','With Yule-Walker LPC on all 60 electrodes (lpc_estimator.ipynb) six do, two of them are among the best eight, and the outcome is the same under all five seeds (H-a).')
rep(O['fig2d-frequency-ranges'],'notes','so the claim would not be reproduced with the last two.','so the claim would not be reproduced with the last two. Under H-b and the same seed butter(3, band) puts 7 on their side, which would be partially reproduced. With Yule-Walker 2 or 3 are on their side under every seed (H-a).')
rep(O['fig2e-spectral-differences'],'notes','Means of linear values and either scale of the LPC spectrum give the same.','Either scale of the LPC spectrum gives the same peaks. Means of linear values give other peaks, 8.35 to 8.40 Hz in impaired and 10.00 to 10.15 Hz in normal participants, in the same order and with the same outcome.')
O['fig2e-spectral-differences']['deviations']=['Group means are taken over dB values, as the axis of Figure 2e is in dB; means of linear values are shown and give the same outcome with the peaks at other frequencies.']
o=O['table2-leapd-moca']
rep(o,'notes','0.672 with butter(3, band) and 0.597 with Yule-Walker LPC.','0.672 with butter(3, band) and 0.597 with Yule-Walker LPC, which misses the tolerance for LOOCV (from 0.63), as do all five seeds with it (0.554 to 0.601). With Yule-Walker on all 60 electrodes and the best eight of them (lpc_estimator.ipynb) the mean is 0.623 and LOOCV 0.638 under the claim\'s seed, within tolerance (from 0.612 and 0.63). Over the five seeds they are 0.611 to 0.631 and 0.629 to 0.644, and the seeds plus 2000 and plus 4000 would be partially reproduced. The claims file calls Yule-Walker the usual meaning of LPC and has Burg\'s method decide, after the 2020 code. butter(3, band) was not run on all 60 electrodes.')
rep(o,'notes','(p = 0.004 to 0.013) and the AUC 0.61 to 0.63.','and the AUC 0.61 to 0.63. The p-values of these rho (0.004 to 0.013) come from the t formula, not from shuffles, and the three splits share the same participants, so they are a hint of a weaker relation and not a test.')
o['notes']+=' What was the LPC estimator, Burg\'s or Yule-Walker?'
rep(o,'notes','Question for the authors. What do','Questions for the authors. What do')
rep(O['results-leapd-stronger-than-beta'],'notes','in all 60 shuffles, so the advantage is no evidence for LEAPD.','in all 60 shuffles. That comparison is not a fair test, since shuffling also removes the real correlation of beta power. With beta power kept at 0.324 the null difference is 0.27 to 0.43 and p = 0.61. The LEAPD correlation itself is no better than its null, so the advantage is no evidence for LEAPD.')
add('table2-moca-pd-and-controls',"With Yule-Walker LPC (lpc_estimator.ipynb) the means are 0.573 in PD and 0.465 in controls under the claim's seed, which would be partially reproduced, and controls are not lower under the four other seeds (H-a).")
add('results-quadratic-better',"With Yule-Walker LPC (lpc_estimator.ipynb) p is just above 0.001 under the claim's seed and the claim would be partially reproduced.")
rep(O['table2-detection-all'],'notes','the same outcome each time, as is H-b.','the same outcome each time, as is H-b. Under the seed plus 1000 accuracy is only 0.1 point above its bound (72.50 against 72.40), so the agreement of the seeds is fragile there. Four changes in the last digit of the coefficients under each of the five seeds (lpc_estimator.ipynb) leave every outcome as it is, with accuracy at 72.50 under that seed.')
f=d['findings']
rep(f[3],'statement','Amplitudes are of a size that fits microvolts.','Amplitudes are of a size that fits microvolts (a median channel standard deviation of 41.6 in sub-001, and of 22.8 over participants).')
rep(f[4],'statement','The JSON files give AFz as the ground','The JSON files of all 149 recordings give AFz as the ground')
rep(f[4],'statement','The electrode coordinates are stated in mm and lie on a unit sphere.','The electrode coordinates of all recordings are stated in mm and lie on a unit sphere.')
rep(f[7],'statement',"and the LPC estimator?","and the LPC estimator (Burg's or Yule-Walker)?")
# round 1: wording the verifier asked to restore, and responses that were not backed by an output
v=d['verifications'][0]; R={r['claim']:r for r in v['results']}
v['reviewed']+=' Cell numbers in the reasons are those of that first notebook. Its cells 15, 17 and 49 are now 19, 22 and 69.'
n=[0,0,0]
for r in v['results']:
    a='gives rho 0.22, AUC 0.62 and accuracy 53.7%.'
    if a in r['reason']: r['reason']=r['reason'].replace(a,'gives rho 0.22, AUC 0.62 and accuracy 53.7%, below the 57% from calling everyone normal.'); n[0]+=1
    a='S-b would make both reproduced. The preset'
    if a in r['reason']: r['reason']=r['reason'].replace(a,'S-b would make both reproduced. The claims file also takes its Welch settings from display_psdB.m but not the normalization that, by its own account, the function calls. The preset'); n[1]+=1
    a="(Problem 1) The paper's randomization test"
    if a in r['reason']: r['reason']=r['reason'].replace(a,"(Problem 1) The reproduced LEAPD-MoCA correlation is no better than chance once the search is counted. The paper's randomization test"); n[2]+=1
print('restored',n)
rep(R['methods-impairment-counts'],'response','The highest correlation is 0.13, where 30 s copied from one recording into another would give 0.17.','The highest correlation is 0.13, where 30 s copied from one recording into another gave 0.17 in the one pair tried (round 2 tries more).')
s=R['table2-detection-all']['response']; k=s.index('Found while revising.')
R['table2-detection-all']['response']=s[:k]+'The code is now the same on every x86-64 processor, because the highest LPC orders work close to rounding precision, and a new cell shows what a change in the last digit does. All five seeds give this outcome. (Shortened in round 2, which found that a comparison of runs described here was not shown in any output.)'
# round 2
M="I agree with all 38 outcomes."
B=M+" All nine blocked claims are justified."
nih=B+" ds008875 has only participant_id and group in participants.tsv. ds007020 says it holds no clinical data beyond mortality. ds008768 refuses access. I did not check the deleted lab link."
SA=M+" The assumption S-a is acceptable only because it was fixed beforehand. The outputs favour S-b (cells 27, 30, 33, 36, 39, 89), and the entry says so."
HA=M+" The assumption H-a is defensible but debatable. The Methods twice word the maximized quantity as \"Spearman's rho correlation\" without age. The Summary now gives both arguments."
NC='No change.'
r2={}
for c,o in O.items(): r2[c]=[nih if o['outcome']=='blocked' else M,NC]
r2['results-moca-relation-with-confounds'][0]=B
r2['methods-impairment-counts']=[M+' (Section 2, item 3) The README says "no sign of a recording deposited twice, in whole or in part". Cell 5 tests one planted 30 s copy in one pair (0.173, against an observed maximum of 0.13). Shorter copies could be missed. Cell 6 states the 30 s limit. The README should too.',
 'No change to the claim. Copies of 10 to 60 s are now planted in 149 pairs. The correlation finds 60 s in all of them, 30 s in 84% and 10 s in none, so the 30 s limit of cell 6 was too favourable and is corrected. A new check looks for runs of 16 identical successive sample differences at Cz and finds none shared by two recordings, which rules out exact copies there but not altered ones. The README states these limits.']
r2['fig2a-beta-power']=[SA,'No change. The assumption and the result under S-b stay as they were stated.']
r2['fig2a-theta-power']=[SA,'No change. The assumption and the result under S-b stay as they were stated.']
r2['fig2a-delta-power']=[M+' (Section 2, item 6) The note gives 0.221 for S-b with the mean removed, but not that this variant is only partially reproduced (cell 36).','The note and the conclusion now say so.']
r2['fig2c-single-electrode-leapd']=[M+' What remains. butter(3) was not run on all 60 electrodes. It lifts all eight named electrodes above 0.369, so fig2c-single-electrode-leapd could change. The record says this. The single-electrode p of 0.016 is the smallest that 60 shuffles can give.',
 'Outcome kept. The conclusion and the note say that 0.016 is the smallest possible p. butter(3, band) was still not run on all 60 electrodes. It needs about half an hour more of encoding, which did not fit this run beside the Yule-Walker search, and the claims file has butter(6, band) decide. The README and the summary now state this limit. Yule-Walker LPC was run on all 60 (lpc_estimator.ipynb) and gives the same outcome.']
r2['fig2d-frequency-ranges']=[HA+' (Section 2, item 2) "fig2d-frequency-ranges would therefore not be reproduced with butter(3)" holds for H-a. Under H-b at the first seed, butter(3) over 4 Hz puts 7 electrodes on their side, which is partially reproduced (cell 7). The record\'s note states the H-a limit correctly.',
 'Outcome kept. The conclusion of filter_checks.ipynb now limits the sentence to H-a and gives the H-b result, and so does the note.']
r2['fig2e-spectral-differences']=[M+' (Section 2, item 5) "Means of linear values and either scale of the LPC spectrum give the same". The outcome is the same. The peaks are not, 8.35 to 8.40 and 10.00 to 10.15 Hz with linear means, against 9.55 and 10.75 Hz (cell 51).','The note, the deviation and the conclusion now give the peaks of the linear means.']
r2['table2-leapd-moca']=[M+' (Section 2, item 1) "The size of the correlations does not depend on these choices" is contradicted for Yule-Walker. Its LOOCV rho under H-a is 0.554 to 0.601, against 0.621 to 0.707 with the main setting. The first-seed value, 0.597, is below the LOOCV tolerance (0.63), and the record prints it without saying so. The claims file calls Yule-Walker "the usual meaning of LPC", so this should be said. It was not run on all 60 electrodes, so the effect on table2-leapd-moca is unknown. The nested p-values come from a standard t formula, not a shuffled null, and the three splits reuse the same participants. "Do point to a real relation" is fair as a hint, not as a test.',
 'Outcome kept. The sentence is corrected in filter_checks.ipynb and in the summary, and the note says that 0.597 misses the tolerance. A new notebook, lpc_estimator.ipynb, runs Yule-Walker on all 60 electrodes. The mean is 0.623 and LOOCV 0.638 under the claim\'s seed, within tolerance, and two of the four other seeds fall just short. The nested rho is now called a hint, with the reasons the verifier gives.']
r2['results-leapd-stronger-than-beta']=[M+' (Section 2, item 7) The sentence on 60 shuffles is correct (cell 63). Shuffling also removes beta power\'s real correlation, which widens the null difference, so p = 1.00 is not a fair test of the difference. The conclusion still stands, because the LEAPD rho itself is no better than its null.','The cell now also gives the comparison with beta power kept at its true correlation (p = 0.61), and the conclusion and the note say why the first one is not fair.']
r2['table2-moca-pd-and-controls']=[HA,'Outcome kept, resting on H-a. The note adds the result with Yule-Walker LPC, which would be partially reproduced under the claim\'s seed.']
for c in ('supptable2-shuffled-moca','supptable2-shuffled-regression','supptable2-shuffled-detection'):
    r2[c]=[M+' On my round-1 reason, "it cannot detect this" no longer has anything for "this" to refer to. It meant overfitting from the parameter search.','The sentence that came before it is restored in the round-1 reason. No change to the claim.']
r2['results-quadratic-better'][1]='No change of outcome. The note adds the result with Yule-Walker LPC, which would be partially reproduced under the claim\'s seed.'
r2['table2-detection-all']=[M+' (Section 2, item 4) The statement that two runs of the first-round code gave different numbers at the second seed is not shown in any output. The record\'s "two full runs of the revised entry agree in every result" is also not shown. What remains. The last-digit test covers one perturbation at the first seed. At the second seed this claim passes on accuracy by only 0.1 point (72.50 against a bound of 72.40, cell 86). "All seeds agree" is therefore fragile at that seed. The deciding seed is not affected.',
 'Outcome kept. Both statements are removed. lpc_estimator.ipynb now changes the last digit four times under each of the five seeds. None of the 180 outcomes moves, and accuracy under the second seed stays at 72.50. The conclusion and the note say that the margin there is 0.1 point.']
d['verifications'].append(dict(date='2026-12-30',kind='agent',by=v['by'],
 reviewed="Round 2. Both executed notebooks in full after the first revision, with their conclusions and summary, the helper module, the claims file, the attempt record, the README and the paper's text. The verifier did not run anything again or download EEG. It queried OpenNeuro's metadata for the datasets named in the blocked notes. It found no misreading of the paper that changes an outcome, and the round-1 points resolved. No finding is rated critical, and it would not raise any to critical, so there is no list of findings for this round. On the finding about the ground and the coordinates it noted that the cell read sub-001 only; the cell now reads all 149 recordings, and prints the durations and an amplitude. Its report is transcripts/anjum-2024/verifier-2-report.md.",
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=r2[c][0],response=r2[c][1]) for c in O]))
assert before=={c:(o['outcome'],o.get('measured'),o.get('assumed'),o.get('seed_sensitive')) for c,o in O.items()}
t=yaml.safe_dump(d,sort_keys=False,width=100,allow_unicode=True); assert '—' not in t and 'rather' not in t
open(p,'w').write(t)
E
python3 $TMPDIR/rec.py && python tools/entry.py check entries/anjum-2024; git diff --stat; grep -n "0.27 to 0.43\|plus 2000 and" attempts/anjum-2024-01.yaml | head; date -u
```

```
restored [4, 2, 3]
0 error(s)
 attempts/anjum-2024-01.yaml                   | 454 +++++++++++++++++++++-----
 entries/anjum-2024/README.md                  |  17 +-
 entries/anjum-2024/entry.yaml                 |   3 +
 entries/anjum-2024/filter_checks.ipynb        |  20 +-
 entries/anjum-2024/leapd.py                   |  74 ++++-
 entries/anjum-2024/reproduce_anjum_2024.ipynb |  86 +++--
 tools/runner/chain.sh                         |   9 +-
 7 files changed, 544 insertions(+), 119 deletions(-)
212:    Over the five seeds they are 0.611 to 0.631 and 0.629 to 0.644, and the seeds plus 2000 and plus 4000
242:    of beta power. With beta power kept at 0.324 the null difference is 0.27 to 0.43 and p = 0.61. The
Wed Dec 30 00:52:53 UTC 2026
```

**Agent calls Bash**

```bash
cp -r executed/anjum-2024/*.ipynb $TMPDIR/ 2>/dev/null; date -u; python tools/entry.py all entries/anjum-2024 2>&1 | tail -30; date -u; cat executed/anjum-2024/result.json
```

```
Wed Dec 30 00:52:58 UTC 2026
Installed kernelspec registry-anjum-2024 in executed/anjum-2024/.venv/share/jupyter/kernels/registry-anjum-2024
0 error(s)
pass  reproduce_anjum_2024.ipynb  (3287 s)
pass  filter_checks.ipynb  (613 s)
pass  lpc_estimator.ipynb  (2460 s)
Wed Dec 30 02:39:19 UTC 2026
{
 "entry": "anjum-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_anjum_2024.ipynb",
   "ok": true,
   "seconds": 3287,
   "error": null
  },
  {
   "notebook": "filter_checks.ipynb",
   "ok": true,
[... 11 more lines not kept]
```

**Agent**

All three notebooks pass. Next I'll compare the outputs with the previous run and with the numbers I wrote into the conclusions.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re,difflib
T=os.environ['TMPDIR']
def L(p): return json.load(open(p))['cells']
def out(c): return ''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
for f in ('reproduce_anjum_2024','filter_checks'):
    a,b=L(f'{T}/{f}.ipynb'),L(f'executed/anjum-2024/{f}.ipynb'); print('#####',f,len(a),len(b))
    for i,(x,y) in enumerate(zip(a,b)):
        if x['cell_type']=='code' and out(x)!=out(y):
            for l in difflib.unified_diff(out(x).split('\n'),out(y).split('\n'),lineterm='',n=0):
                if not l.startswith(('---','+++','@@')) and len(l)>1: print(i,l[:230])
print('##### lpc')
for i,c in enumerate(L('executed/anjum-2024/lpc_estimator.ipynb')):
    if i in(4,7,9) : print(out(c))
    if i==6: print(out(c)[out(c).index('outcome that'):])
E
executed/anjum-2024/.venv/bin/python - <<'E'
import json,os,pandas as pd,io
T=os.environ['TMPDIR']; D=pd.read_pickle(T+'/D.pkl')
o=''.join(''.join(x.get('text',[])) for x in json.load(open('executed/anjum-2024/lpc_estimator.ipynb'))['cells'][6]['outputs'])
num=["named_above_0369","in_top8","median_rho","eighth_rho","on_their_side","loocv_rho","mean_rho","PD_rho","control_rho","R2lin","R2quad","p_quad","auc","acc","sens","spec","rho_gain%"]
d=D.copy(); d['estimator']=d.estimator.replace('Burg','Burg (main)')
print('dev table equals final:', d[['estimator','seed','H']+num].to_string(index=False,float_format='%.4g') in o)
E
python tools/entry.py check entries/anjum-2024; git status --short | grep -v '^?? \.'; date -u
```

```
##### reproduce_anjum_2024 112 112
1 -149 participants, 60 electrodes, loaded in 54 s
1 +149 participants, 60 electrodes, loaded in 20 s
5 -for comparison, 30 s of one recording copied into another gives 0.173
5 +  a planted copy of 10 s gives 0.066 (median of 149 pairs, lowest 0.032); above the highest real pair in 0% of them
5 +  a planted copy of 20 s gives 0.131 (median of 149 pairs, lowest 0.049); above the highest real pair in 50% of them
5 +  a planted copy of 30 s gives 0.199 (median of 149 pairs, lowest 0.077); above the highest real pair in 84% of them
5 +  a planted copy of 45 s gives 0.305 (median of 149 pairs, lowest 0.111); above the highest real pair in 97% of them
5 +  a planted copy of 60 s gives 0.413 (median of 149 pairs, lowest 0.161); above the highest real pair in 100% of them
5 +exact runs shared by two recordings: (0, [])
5 +the same with 1 s of sub-011 written into sub-021 : (484, [('sub-011', 'sub-021')])
9 -stated ground: AFz | AFz is a recorded channel in 149 recordings | reference: Pz
9 -electrode coordinates: mm | Fp1	0.951057	0.309017	0.000000
9 +ground and reference stated in the JSON files: {('AFz', 'Pz'): 149} | AFz is a recorded channel in 149 recordings
9 +stated durations: 2.01 to 5.71 minutes
9 +electrode coordinates of 10 recordings: unit mm | distance from the origin 1.0 to 1.0 | 63 of 63 channels have coordinates
9 +electrode coordinates of 109 recordings: unit mm | distance from the origin 1.0 to 1.0 | 63 of 63 channels have coordinates
9 +electrode coordinates of 29 recordings: unit mm | distance from the origin 1.0 to 1.0 | 63 of 64 channels have coordinates
9 +electrode coordinates of 1 recordings: unit mm | distance from the origin 1.0 to 1.0 | 63 of 66 channels have coordinates
9 +sub-001: median standard deviation of a channel 41.6 (no unit given)
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la scripts; git diff --stat -- tools/runner/chain.sh; python3 -c "
import yaml;d=yaml.safe_load(open('attempts/anjum-2024-01.yaml'));import collections
print(collections.Counter(o['outcome'] for o in d['outcomes']),any('proposed' in o for o in d['outcomes']),[len(v['results']) for v in d['verifications']],len(d['findings']))"; grep -c "" .gitignore; git check-ignore executed
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 23:44 scripts
 tools/runner/chain.sh | 9 +++++++--
 1 file changed, 7 insertions(+), 2 deletions(-)
Counter({'reproduced': 17, 'blocked': 9, 'partially_reproduced': 9, 'not_reproduced': 3}) False [38, 38] 10
49
executed
```

**Agent**

The round-2 revision of `anjum-2024-01` is done. The full clean run passed (three notebooks, 55, 10 and 41 minutes) and `entry.py check` gives 0 errors. Apart from timings, every output that isn't new matches the previous run. Nothing is committed.

## Outcomes
No outcome changed and none is proposed. The verifier agreed with all 38: 17 reproduced, 9 partially reproduced, 3 not reproduced and 9 blocked. It reviewed no `critical` findings because there are none, and it reported no claims-file misreading that changes an outcome, so I added no reader questions.

## Added
- **Yule-Walker LPC on all 60 electrodes** (new notebook `lpc_estimator.ipynb`):
  - The combined correlation is lower: mean rho 0.623 and LOOCV 0.638, against 0.656 for both with Burg's method.
  - `table2-leapd-moca` stays within tolerance under the deciding seed, but falls just short under two of the other four.
- **Rounding test:** the last digit was changed four times under each of the five seeds, and none of the 180 outcomes moved.
- **Duplicate recordings:** no exact copy of any stretch was found at Cz. The old "30 s" limit was too favourable: the correlation check finds a planted 30 s copy in only 84% of pairs, and a 60 s copy in all.
- **LEAPD against beta power:** a fairer comparison with shuffled scores gives p = 0.61.
- **Channel metadata finding:** its cell now reads all 149 recordings, not just sub-001.

## Corrected
- The claim that the correlation size does not depend on the estimator is gone. The record now says that 0.597 on the paper's eight electrodes misses the tolerance.
- The `butter(3)` statement on `fig2d-frequency-ranges` is limited to the age-adjusted reading (H-a).
- The notes on `fig2e-spectral-differences` and `fig2a-delta-power` are more exact, and the nested correlation is now called a hint, not a test.
- Two statements about comparing earlier runs were removed because no output showed them.
- The wording the verifier missed in its round-1 reasons is restored.

## Not done
- **`butter(3)` on all 60 electrodes:** it needs about half an hour more encoding per run, and I judged that too risky for the time limit. The claims file has `butter(6)` decide, so no outcome depends on it. Whether `fig2c-single-electrode-leapd` would change with it is unknown, and the entry says so.
- **Nested correlation against shuffled scores:** not run, and stated as a limit.

`tools/runner/chain.sh` was already modified when I started, and I left it alone. The untracked `scripts` and dotfiles in `git status` are sandbox placeholders and should not be committed.

## End of run

35 turns, 162 minutes, $4.89 at API prices, result: success.
