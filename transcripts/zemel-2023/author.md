# zemel-2023 · author · run 50809323212

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (75.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f84c3d20-b856-47f4-8b61-72ea03862637/tool-results/be3bix9dp.txt

Preview (first 2KB):
Mon Dec 21 13:24:27 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f84c3d20-b856-47f4-8b61-72ea03862637/tool-results/be3bix9dp.txt"
}
```

```
1	Mon Dec 21 13:24:27 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1015 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/zemel-2023.yaml; cat papers/datasets/zemel-2023.yaml; ls /tmp/dryad/1zcrjdfvs/245933/ -la; cat docs/archives/dryad.md
```

```
<persisted-output>
Output too large (71.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f84c3d20-b856-47f4-8b61-72ea03862637/tool-results/bjk3sula7.txt

Preview (first 2KB):
10.7554-elife.81992.supp-elife-81992-supp1.docx
10.7554-elife.81992.txt
# Claims for Zemel, Nevue, Tavares, Dagostin, Lovell, Jin, Mello & von Gersdorff (2023), eLife,
# "Motor cortex analogue neurons in songbirds utilize Kv3 channels to generate ultranarrow
# spikes", doi:10.7554/elife.81992, on Dryad dataset doi:10.5061/dryad.1zcrjdfvs.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, open access JATS text from Europe PMC (PMC10241522): main text,
# Methods, Table 1, all figure legends including the figure supplements, and Supplementary file 1
# (elife-81992-supp1.docx, the per-neuron ShuTu morphology table, whose text is appended to the
# paper text). No PDF was supplied and no figure was opened; no number below is read from a figure.
# Numbers and p-values that the legends say "are included in the graphs" are therefore not
# recorded; the t statistics the legends print are given in the criteria.
#
# Code read. None. The paper links no code. Electrophysiology was analysed with custom routines in
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150
```

```
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
[... 165 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f84c3d20-b856-47f4-8b61-72ea03862637/tool-results/bjk3sula7.txt"
}
```

```
1	10.7554-elife.81992.supp-elife-81992-supp1.docx
2	10.7554-elife.81992.txt
3	# Claims for Zemel, Nevue, Tavares, Dagostin, Lovell, Jin, Mello & von Gersdorff (2023), eLife,
4	# "Motor cortex analogue neurons in songbirds utilize Kv3 channels to generate ultranarrow
5	# spikes", doi:10.7554/elife.81992, on Dryad dataset doi:10.5061/dryad.1zcrjdfvs.
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
7	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
8	#
9	# Text read. The version of record, open access JATS text from Europe PMC (PMC10241522): main text,
10	# Methods, Table 1, all figure legends including the figure supplements, and Supplementary file 1
11	# (elife-81992-supp1.docx, the per-neuron ShuTu morphology table, whose text is appended to the
12	# paper text). No PDF was supplied and no figure was opened; no number below is read from a figure.
13	# Numbers and p-values that the legends say "are included in the graphs" are therefore not
14	# recorded; the t statistics the legends print are given in the criteria.
15	#
16	# Code read. None. The paper links no code. Electrophysiology was analysed with custom routines in
17	# IGOR Pro and statistics were run in Prism 4.0 (Methods, Statistical data analysis), neither
18	# published. Every method detail below is from the Methods, Table 1 and the figure legends.
19	#
20	# Data the paper used, as it reports them. Adult male zebra finches (Taeniopygia guttata), more
[... 663 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f84c3d20-b856-47f4-8b61-72ea03862637/tool-results/bjk3sula7.txt",
 "offset": 684,
 "limit": 420
}
```

```
684	    Figure 5C ; 36.8 ± 10.9% decrease in spikes/s, 63.7 ± 4.8% decrease in instantaneous firing
685	    frequency, and 36.5 ± 12.9% decrease in steady-state firing frequency upon the +500 pA current
686	    injection), whereas trends, but no significant effects, were seen in AId
687	  statistics:
688	  - about: RAPNs
689	    test: repeated measures two-way ANOVA
690	    statistic: F(1.256, 8.794) = 41.87
691	    p: 8.0e-5
692	    n: 8 RAPNs
693	  - about: AId neurons
694	    test: repeated measures two-way ANOVA
695	    statistic: F(1.133, 5.665) = 1.575
696	    p: 0.26
697	    n: 6 AId neurons
698	  expected:
699	  - {quantity: RAPN decrease in spikes/s at +500 pA, value: 36.8, tolerance: 10.9, unit: "%"}
700	  - {quantity: RAPN decrease in instantaneous frequency at +500 pA, value: 63.7, tolerance: 4.8, unit: "%"}
701	  - {quantity: RAPN decrease in steady-state frequency at +500 pA, value: 36.5, tolerance: 12.9, unit: "%"}
702	  criterion: As fig5a-tea-evoked-rapn, for 4-AP.
703	- id: figs5-1-tea-washout
[... 392 more lines not kept]
```

**Agent**

The dataset is one Excel workbook plus a README. Next I'll read both.

**Agent calls Bash**

```bash
cat /tmp/dryad/1zcrjdfvs/245933/README.md; cd $TMPDIR; python -c "
import openpyxl
wb=openpyxl.load_workbook('/tmp/dryad/1zcrjdfvs/245933/dryad_raw_data_jun_19_2023.xlsx',read_only=True,data_only=True)
for ws in wb.worksheets: print(repr(ws.title), ws.max_row, ws.max_column)
"
```

```
Exit code 1
# Data from Motor cortex analogue neurons in songbirds utilize Kv3 channels to generate ultranarrow spikes
---

The present dataset compares morphological and electrophysiological properties of projection neurons in the robust nucleus of the arcopallium (RA) and in the dorsal intermediate arcopallium (AId) of the zebra finch. Experiment data and quantities contained in the spreadsheets are described below under `Description` and `Glossary` sections. In all tables, empty entries have been assigned to "null". For a detailed description of the experiments outlined here, see the associated article at [https://doi.org/10.7554/eLife.81992](https://doi.org/10.7554/eLife.81992).

## Description

- Fig.1F. Comparison of soma surface area between RA and AId neurons (microns^2)
- Fig.1G. Comparison of dendritic complexity (Sholl analysis) of RA and AId neurons
- Fig.1H. Comparison of spines/micron of RA and AId neurons
- Fig.2D. Comparison of action potential half-widths (ms) in RA and AId neurons at room temperature (24C)
- Fig.2E. Comparison of action potential maximum repolarization rates (V/s) in RA and AId neurons at room temperature (24C)
- Fig.2G. Comparison of action potential half-widths (ms) in RA and AId neurons at 40 degrees Celsius
- Fig.2H. Comparison of action potential maximum repolarization rates (V/s) in RA and AId neurons at 40 degrees Celsius
- Fig.3B. Comparison of action potential spikes per second versus current injected (pA) in RA and AId neurons at room temperature
- Fig.3D. Comparison of action potential spikes per second versus current injected (pA) in RA and AId neurons at 40 degrees Celsius
- Fig.4C. Ratio of action potential half-widths (ms) of RA and AId neurons during and prior to bath exposure of tetraethylammonium (TEA)
- Fig.4D. Ratio of action potential maximum repolarization rates (V/s) of RA and AId neurons during and prior to bath exposure of tetraethylammonium (TEA)
- Fig.4G. Ratio of action potential half-widths (ms) of RA a
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q pandas openpyxl scipy statsmodels numpy matplotlib pingouin 2>&1 | tail -2; python -c "
import openpyxl
wb=openpyxl.load_workbook('/tmp/dryad/1zcrjdfvs/245933/dryad_raw_data_jun_19_2023.xlsx',read_only=True,data_only=True)
for ws in wb.worksheets: print(repr(ws.title), ws.max_row, ws.max_column)
"
```

```
'Fig.1F' 7 2
'Fig.1G' 8 70
'Fig.1H' 7 2
'Fig. 2D' 40 2
'Fig.2E' 40 2
'Fig.2G' 14 2
'Fig.2H' 14 2
'Fig.3B' 41 12
'Fig.3D' 15 12
'Fig.4C' 7 2
'Fig.4D' 7 2
'Fig.4G' 9 2
'Fig.4H' 7 2
'Fig.5A' 9 12
'Fig.5B' 9 12
'Fig.5C' 10 12
'Fig.5D' 8 12
'Fig. 6B' 8 15
'Fig.6C' 7 2
'Fig.6E' 7 2
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python -c "
import openpyxl
wb=openpyxl.load_workbook('/tmp/dryad/1zcrjdfvs/245933/dryad_raw_data_jun_19_2023.xlsx',read_only=True,data_only=True)
for ws in wb.worksheets:
    rows=list(ws.iter_rows(values_only=True))
    print('=====',repr(ws.title), len(rows))
    n = 6 if ws.title.startswith('Fig1-SuppFig.1') else 45
    for r in rows[:n]: print(r)
" > dump.txt; wc -l dump.txt
```

```
630 dump.txt
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat $TMPDIR/dump.txt | cut -c1-400
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f84c3d20-b856-47f4-8b61-72ea03862637/tool-results/bojx7o2gw.txt

Preview (first 2KB):
===== 'Fig.1F' 7
('RA (µm2)', 'AId (µm2)')
(196.912, 178.819)
(197.09, 155.27)
(294.9, 287.531)
(245.134, 163.747)
(159.131, 251.218)
(268.27, 155.56)
===== 'Fig.1G' 8
('radius', '20µm', 'radius', '40µm', 'radius', '60µm', 'radius', '80µm', 'radius', '100µm', 'radius', '120µm', 'radius', '140µm', 'radius', '160µm', 'radius', '180µm', 'radius', '200µm', None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, Non
('RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersections)', 'RA (intersections)', 'AId (intersectio
(6, 9, 9, 12, 10, 13, 11, 12, 9, 10, 6, 8, 4, 4, 3, 2, 1, 1, 0, 0, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, 0, 0, 0, 0, 0, 1)
(5, 5, 10, 13, 11, 14, 13, 12, 11, 11, 8, 3, 5, 0, 2, 0, 0, 0, 0, 0, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None)
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python -c "
import openpyxl
wb=openpyxl.load_workbook('/tmp/dryad/1zcrjdfvs/245933/dryad_raw_data_jun_19_2023.xlsx',read_only=True,data_only=True)
def s(v): 
    return '' if v is None else (f'{v:.4g}' if isinstance(v,float) else str(v))
for ws in wb.worksheets:
    if ws.title=='Table1': continue
    rows=list(ws.iter_rows(values_only=True))
    print('=====',repr(ws.title), len(rows))
    n = 5 if ws.title.startswith('Fig1-SuppFig.1') else 45
    for r in rows[:n]:
        print(' | '.join(s(v) for v in r).rstrip(' |'))
"
```

```
===== 'Fig.1F' 7
RA (µm2) | AId (µm2)
196.9 | 178.8
197.1 | 155.3
294.9 | 287.5
245.1 | 163.7
159.1 | 251.2
268.3 | 155.6
===== 'Fig.1G' 8
radius | 20µm | radius | 40µm | radius | 60µm | radius | 80µm | radius | 100µm | radius | 120µm | radius | 140µm | radius | 160µm | radius | 180µm | radius | 200µm
RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) | RA (intersections) | AId (intersections) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | 0 | 0 | 0 | 0 | 0
6 | 9 | 9 | 12 | 10 | 13 | 11 | 12 | 9 | 10 | 6 | 8 | 4 | 4 | 3 | 2 | 1 | 1 | 0 | 0 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 | 0 | 0 | 0 | 0 | 1
5 | 5 | 10 | 13 | 11 | 14 | 13 | 12 | 11 | 11 | 8 | 3 | 5 | 0 | 2 | 0 | 0 | 0 | 0 | 0
4 | 8 | 9 | 11 | 12 | 15 | 18 | 16 | 14 | 16 | 9 | 9 | 5 | 5 | 2 | 0 | 0 | 0 | 0 | 0
8 | 9 | 9 | 14 | 9 | 17 | 7 | 17 | 8 | 15 | 2 | 10 | 0 | 4 | 0 | 1 | 0 | 0 | 0 | 0
4 | 10 | 7 | 11 | 9 | 13 | 9 | 13 | 8 | 11 | 6 | 9 | 5 | 6 | 2 | 0 | 0 | 0 | 0 | 0
6 | 10 | 6 | 17 | 8 | 18 | 11 | 18 | 11 | 14 | 6 | 11 | 2 | 7 | 1 | 3 | 0 | 1 | 0 | 1
===== 'Fig.1H' 7
RA (spines/micron) | AId (spines/micron)
0.5778 | 1.211
[... 565 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . v/bin/activate && python -c "
import openpyxl
wb=openpyxl.load_workbook('/tmp/dryad/1zcrjdfvs/245933/dryad_raw_data_jun_19_2023.xlsx',read_only=True,data_only=True)
def s(v): 
    return '' if v is None else (f'{v:.4g}' if isinstance(v,float) else str(v))
ws=wb['Table1']
rows=list(ws.iter_rows(values_only=True))
for r in rows: print(' | '.join(s(v) for v in r).rstrip(' |'))
import pandas as pd
for sh in ['Fig1-SuppFig.1C','Fig1-SuppFig.1D','Fig1-SuppFig.1E']:
    d=pd.read_excel('/tmp/dryad/1zcrjdfvs/245933/dryad_raw_data_jun_19_2023.xlsx',sheet_name=sh)
    print(sh, d.shape); print(d.describe().T); print(d.apply(lambda c: (c.astype(str)=='null').sum()))
"
```

```
24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 24 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees | 40 degrees
AP# | AP# | Thresh (V) | Thresh (V) | Amp (V) | Amp (V) | HW (ms) | HW (ms) | Max Depol (V/s) | Max Depol (V/s) | Max Repol (V/s) | Max Repol (V/s) | Peak (mV) | Peak (mV) | AHP (mV) | AHP (mV) | Time Constant (s) | Time Constant (s) | Capacit (F) | Capacit (F) | Input Res (MΩ) | Input Res (MΩ) | AP# | AP# | Thresh (mV) | Thresh (mV) | Amp (mV) | Amp (mV) | HW (ms) | HW (ms) | Max Depol (V/s) | Max Depol (V/s) | Max Repol (V/s) | Max Repol (V/s) | Peak (mV) | Peak (mV) | AHP (mV) | AHP (mV) | Time Constant (s) | Time Constant (s) | Capacit (F) | Capacit (F) | Input Res (MΩ) | Input Res (MΩ)
RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId | RA | AId
12 | 11 | -0.05101 | -0.05891 | 0.09981 | 0.1036 | 0.37 | 1.177 | 819.7 | 728.2 | 303.7 | 62.8 | 47.9 | 43.7 | -66.5 | -74.3 | 0.01317 | 0.01025 | 6.061e-11 | 4.569e-11 | 217.2 | 224.4 | 89 | 12 | -53.59 | -42.67 | 90.38 | 78.79 | 0.2337 | 0.3348 | 1150 | 765.1 | 442.9 | 261.7 | 36.8 | 36.5 | -63.6 | -63.2 | 0.01975 | 0.01628 | 9.3e-11 | 1.76e-10 | 212 | 926
11 | 2 | -0.0463 | -0.05453 | 0.07366 | 0.0675 | 0.5478 | 1.176 | 411.6 | 131.4 | 146.2 | 71.2 | 27.4 | 12.8 | -70 | -66 | 0.01815 | 0.01233 | 1.57e-10 | 6.97e-11 | 115.7 | 177 | 22 | 0 | -47.92 | -47 | 87.03 | 89.07 | 0.1505 | 0.3
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; curl -s -m 20 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=protein&term=LOC115491734" | head -20; curl -s -m 20 https://datadryad.org/api/v2/versions/245933/files | python3 -m json.tool | head -60; curl -s -m 20 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1zcrjdfvs/versions" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(v['_links']['self']['href'], v.get('versionNumber'), v.get('publicationDate'), v.get('lastModificationDate'), v.get('versionStatus')) for v in d['_embedded']['stash:versions']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 20 https://datadryad.org/api/v2/versions/245933/files | python3 -c "import json,sys; d=json.load(sys.stdin); [print(f['path'],f['size'],f['digestType'],f['digest']) for f in d['_embedded']['stash:files']]"; curl -s -m 20 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.1zcrjdfvs" | python3 -c "import json,sys; d=json.load(sys.stdin); print({k:d[k] for k in d if k not in ('abstract','methods','_links')})" | cut -c1-2500; sha256sum /tmp/dryad/1zcrjdfvs/245933/*; wc -c paper/*.txt; ls tools; sed -n 1,80p tools/entry.py | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -l "dryad:" entries/*/entry.yaml | head; grep -rn "tmp/dryad" entries/*/*.py entries/*/*.ipynb 2>/dev/null | head -5; grep -n "dryad\|staged\|/tmp" tools/entry.py | head -40
```

```
entries/allen-2026/entry.yaml
entries/alonso-2020/entry.yaml
entries/chan-2024/entry.yaml
entries/dias-2025/entry.yaml
entries/didion-gency-2024/entry.yaml
entries/li-2021/entry.yaml
entries/longcore-2024/entry.yaml
entries/schapiro-2024/entry.yaml
entries/wang-2024/entry.yaml
entries/alonso-2020/pyloric.py:8:workflow stages the file under /tmp/dryad/m31b1h7/94811/ before the run (docs/archives.md, "Dryad");
entries/chan-2024/chan.py:4:token, so the files are staged before the run in /tmp/dryad/vt4b8gtzk/289757/ and read there, in
entries/didion-gency-2024/oaktrees.py:10:the notebook runs, in /tmp/dryad/<id>/<version id>/ (docs/archives.md, "Dryad"); they are read there, in
entries/schapiro-2024/pyloric.py:57:# Staged copy of the pinned version, /tmp/dryad/<id>/<version id>/ (docs/archives.md, "Dryad"). Built from parts
entries/wang-2024/phage_temp.py:7:version's files under /tmp/dryad/<id>/<version>/ before a run (docs/archives.md, "Dryad"). `load_workbook`
```

**Agent calls Bash**

```bash
cat entries/chan-2024/entry.yaml; sed -n 1,60p entries/chan-2024/chan.py; cat entries/chan-2024/requirements.in
```

```
schema_version: 1
name: chan-2024
type: reproduction
title: Floral scent oxidation by NO3 and hawkmoth pollination (Chan et al. 2024)
description: Tests the findings of Chan, Parasurama, Atlas, Xu, Jongebloed, Alexander, Langenhan,
  Thornton and Riffell (2024) on Dryad doi:10.5061/dryad.vt4b8gtzk (version 289757), which holds
  the field atmospheric logs, the flowtube CIMS and Vocus traces, the EAG and dose-response data,
  the oxidation products and the field visitation table. Data the Dryad deposit lacks (fruit-set
  counts, the Fig. 3B wind tunnel counts, the raw Vocus traces and the GEOS-Chem output) are read
  from the paper's Zenodo code release, doi:10.5281/zenodo.8411927. The bottom-level wind
  comes from GEOS-Chem's processed MERRA-2 files and the city coordinates from UN World
  Urbanization Prospects 2018.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_chan_2024.ipynb
  title: Reproducing Chan et al. (2024) from Dryad vt4b8gtzk and the paper's Zenodo release
  runtime_minutes: 5
helpers:
- chan.py
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i "figure supplement 1\b\|washout\|Statistical data analysis\|biological replicate\|Figure 4G\|n=7\|n = 7\|8 ms after\|Kolmogorov\|Welch\|optical density\|Sholl\|rolling\|unimodal" 10.7554-elife.81992.txt | cut -c1-300 | head -80
```

```
11:Complex motor skills in vertebrates require specialized upper motor neurons with precise action potential (AP) firing. To examine how diverse populations of upper motor neurons subserve distinct functions and the specific repertoire of ion channels involved, we conducted a thorough study of the e
39:Figure 1—figure supplement 1. Reconstruction of neuron morphology and estimation of spine density. ( A and B ) Top view of the morphology of an RA and an dorsal intermediate arcopallium (AId) neuron (blue, soma; green, dendrite; gold, axon; white, spines). Insets show projections of the raw image
41:Reconstruction of neuron morphology and estimation of spine density. ( A and B ) Top view of the morphology of an RA and an dorsal intermediate arcopallium (AId) neuron (blue, soma; green, dendrite; gold, axon; white, spines). Insets show projections of the raw images of the regions enclosed by w
45:( A and B ) Top view of the morphology of an RA and an dorsal intermediate arcopallium (AId) neuron (blue, soma; green, dendrite; gold, axon; white, spines). Insets show projections of the raw images of the regions enclosed by white boxes. Note the larger concentration of spines for the AId neuro
49:We started with an examination of the morphology of principal neuronal cells in RA and AId, whose close proximity in the arcopallium can be easily observed in frontal sections ( Figure 1B–C ; Figure 2A–B ). Whereas many morphological characteristics of RAPNs have been described ( Hayase et al., 2
57:Figure 2—figure supplement 1. Interneurons vs. projection neurons in dorsal intermediate arcopallium (AId). ( A and B ) Action potential (AP) trains elicited in an AId neurons (top) and a putative AId interneuron (bottom) during a 1 s 500 pA current injection at 24°C respectively. Dashed line rep
65:To gain further insights into the morphology of RAPNs and AId neurons, we next analyzed our highest quality images (three RAPNs and two AId neurons) using ShuTu software designed for digital 
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for n in 221 223 225 227 231 233 243 251 253 261 263 281 283 297 333 335 337 405 407 409 411 413 415 427; do echo "--- $n"; sed -n "${n}p" 10.7554-elife.81992.txt; done
```

```
--- 221
Figure 4—figure supplement 1. Kv3.1 antagonists broaden the robustus arcopallialis projection neuron (RAPN) and dorsal intermediate arcopallium (AId) neuron spontaneous action potentials (APs). ( A ) Changes in AP half-width (left) and maximum repolarization rate (right) before and after exposure to 500 µM tetraethylammonium (TEA). AP half-width: paired Student’s t-test, two-tailed, t stat = 10.90, N=6 RAPNs; maximum repolarization rate: paired Student’s t-test, two-tailed t stat = 20.28, N=6 RAPNs. ( B ) Same as in ( A ) except in AId neurons. AP half-width: paired Student’s t-test, two-tailed, t stat = 4.51, N=5 AId neurons; maximum repolarization rate: paired Student’s t-test, two-tailed, t stat = 4.26, N=5 AId neurons. ( C ) Changes in AP half-width and maximum repolarization rate before and after exposure to 100 µM 4-aminopyridine (4-AP). AP half-width: paired Student’s t-test, two-tailed, t stat = 8.06, N=8 RAPNs; maximum repolarization rate: paired Student’s t-test, two-tailed, t stat = 3.28, N=8 RAPNs. ( D ) Same as in ( C ) except in AId neurons. AP half-width: paired Student’s t-test, two-tailed, t stat = 3.38, N=6 AId neurons; maximum repolarization rate: paired Student’s t-test, t stat = 1.03, N=6 AId neurons, two-tailed. p-Values are included in the graphs in A–D .
--- 223
Kv3.1 antagonists broaden the robustus arcopallialis projection neuron (RAPN) and dorsal intermediate arcopallium (AId) neuron spontaneous action potentials (APs). ( A ) Changes in AP half-width (left) and maximum repolarization rate (right) before and after exposure to 500 µM tetraethylammonium (TEA). AP half-width: paired Student’s t-test, two-tailed, t stat = 10.90, N=6 RAPNs; maximum repolarization rate: paired Student’s t-test, two-tailed t stat = 20.28, N=6 RAPNs. ( B ) Same as in ( A ) except in AId neurons. AP half-width: paired Student’s t-test, two-tailed, t stat = 4.51, N=5 AId neurons; maximum repolarization rate: paired Student’s t-test, two-tailed, t stat = 4.26,
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n "Table 1\|^Figure 1\.\|^Figure 2\.\|^Figure 3\.\|^Figure 6\.\|supplement 1C\|Spontaneous firing\|spontaneous firing" 10.7554-elife.81992.txt | cut -c1-200 | head -30
```

```
65:To gain further insights into the morphology of RAPNs and AId neurons, we next analyzed our highest quality images (three RAPNs and two AId neurons) using ShuTu software designed for digital 3D rec
69:We chose the frontal plane of sectioning for our recordings, as it facilitates the identification of both RA and AId on the same slice ( Figure 2A–B ), noting the heavy myelination of the arcopalli
199:RAPNs produce remarkably narrow APs (half-width = ~0.2 ms at 40°C; Zemel et al., 2021 ), making them well suited for orchestrating rapid movements of the syringeal and respiratory muscles required
201:We next examined the evoked firing properties by delivering increasing, step-wise 1 s current injections to RAPNs and AId neurons ( Figure 3A and C , examples at +500 pA). As expected, a higher fi
213:To test this prediction, we recorded spontaneous APs from RAPNs and AId neurons in frontal slices before and after exposure to 500 µM TEA ( Figure 4A–B ) and 100 µM 4-AP ( Figure 4E–F ), respectiv
261:In order to confirm that the results obtained with TEA and 4-AP were not an artifact of time spent in the whole-cell current-clamp configuration, we performed washout experiments ( Figure 5—figure
289:Previous investigations of the zebra finch genome (taeGut1, Warren et al., 2010 ) reported that zebra finches lacked a KCNC3 /Kv3.3 ortholog ( Lovell et al., 2013 ). Recent long-read sequencing te
337:Our results demonstrate that RAPNs and AId neurons share several properties, including spontaneous firing, minimally adapting firing during current injections and similar expression profiles of KC
341:The morphology of RAPNs described here is consistent with previous morphological characterizations, suggesting that these neurons represent a fairly homogeneous cell type ( Kittelberger and Mooney
343:Calculations of membrane capacitance (C m ) allowed us to estimate the average surface area of RAPNs and AId neurons ( Table 1 ), whereas 3D reconstructions using ShuTu allowed us to also
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n "Spontaneous" 10.7554-elife.81992.txt | cut -c1-150 | head; grep -n "^## Table\|Table 1\.\|Passive and spontaneous\|abbreviations\|Abbreviations" 10.7554-elife.81992.txt | cut -c1-200; sed -n 199,205p 10.7554-elife.81992.txt; grep -n "Patch-clamp electrophysiology" 10.7554-elife.81992.txt
```

```
51:Spontaneous action potential (AP) properties in robustus arcopallialis projection neurons (RAPNs) and AId neurons from adult male zebra finches at 
53:## Spontaneous action potential (AP) properties in robustus arcopallialis projection neurons (RAPNs) and AId neurons from adult male zebra finches 
327:Whereas pharmacological inhibitors provided strong evidence of a major role for Kv3.x channels in RAPNs compared to AId neurons ( Figures 4 — 6 ),
71:Passive and spontaneously active spike properties of adult male robustus arcopallialis projection neurons (RAPNs) and dorsal intermediate arcopallium (AId) neurons. Statistical analysis compared RA
73:## Passive and spontaneously active spike properties of adult male robustus arcopallialis projection neurons (RAPNs) and dorsal intermediate arcopallium (AId) neurons.
195:Abbreviations - Spont. AP frequency: AP spikes produced per second, AP thresh.: AP threshold, AP amp.: AP amplitude as measured from the peak of the after-hyperpolarization to the AP peak, Max. de
RAPNs produce remarkably narrow APs (half-width = ~0.2 ms at 40°C; Zemel et al., 2021 ), making them well suited for orchestrating rapid movements of the syringeal and respiratory muscles required for song production. Upon examining properties of spontaneous APs, we found that RAPNs and AId neurons shared similar threshold, amplitude, peak, and after-hyperpolarization at both temperatures examined ( Figure 2C ; Table 1 ). However, AId neurons had an AP half-width that was twice as broad as the RAPN APs ( Figure 2C–D , and F–G ; Table 1 ). The shorter half-width of RAPNs could be due to either a faster AP depolarization and/or repolarization rate. To determine which phase of the AP was responsible for this difference, we derived phase plane plots from averaged spontaneous APs and compared the maximum rates of depolarization and repolarization. At room temperature, the maximum rate of repolarization was 76% larger in RAPNs compared to AId neurons (mean ± SEM in 
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 71,72p 10.7554-elife.81992.txt; sed -n 75,197p 10.7554-elife.81992.txt | tr '\n' ' ' | cut -c1-3500; echo; sed -n 389,400p 10.7554-elife.81992.txt
```

```
Passive and spontaneously active spike properties of adult male robustus arcopallialis projection neurons (RAPNs) and dorsal intermediate arcopallium (AId) neurons. Statistical analysis compared RAPN and AId neurons at each temperature respectively. Statistics were performed using unpaired, two-tailed, Student’s t-tests if data was normally distributed with equal variances. Otherwise a Mann-Whitney U test was used. Data shown as mean ± SEM. Room temperature comparisons: Spont. AP frequency - p=0.7, t stat = 0.3825, AP thresh - p=0.09, t stat = 1.696, AP amp - p=0.05, t stat = 1.971, AP half-width - p=2.4 × 10 –13 , U=11, Max. depol. rate - p=4.0 × 10 –6 , t stat = 4.988, Max. repol. rate - p=3.1 × 10 –13 , U=14, AP peak - p=0.2, t stat = 1.255, AHP - p=0.0001, t stat = 4.090, τ m - p=0.5, t stat = 0.7259, C m - p=0.2, t stat = 1.326, R in - p=0.3, t stat = 1.160. High-temperature comparisons: Spont. AP frequency - p=0.0002, U=14, AP thresh- p=0.7, t stat = 0.3301, AP amp - p=0.2, t stat = 1.302, AP half-width - p=1.2 × 10 –10 , t stat = 11.33, Max. depol. rate - p=0.6, t stat = 0.4644, Max. repol. rate - p=0.02, t stat = 2.504, AP peak - p=0.1, t stat = 1.568, AHP - p=0.006, t stat = 3.025, τ m - p=0.01, t stat = 2.735, C m - p=0.3, t stat = 1.027, R in - p=0.004, t stat = 3.280. Statistical significance: *=p < 0.05.

Statistical analysis compared RAPN and AId neurons at each temperature respectively. Statistics were performed using unpaired, two-tailed, Student’s t-tests if data was normally distributed with equal variances. Otherwise a Mann-Whitney U test was used. Data shown as mean ± SEM. Room temperature comparisons: Spont. AP frequency - p=0.7, t stat = 0.3825, AP thresh - p=0.09, t stat = 1.696, AP amp - p=0.05, t stat = 1.971, AP half-width - p=2.4 × 10 –13 , U=11, Max. depol. rate - p=4.0 × 10 –6 , t stat = 4.988, Max. repol. rate - p=3.1 × 10 –13 , U=14, AP peak - p=0.2, t stat = 1.255, AHP - p=0.0001, t stat = 4.090, τ m - p=0.5, t stat = 0.7259, C m - p=
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    print(f)
    s=json.load(open(f))
    o=s.get('$defs',s.get('definitions',{}))
    print(json.dumps(s,indent=0)[:6000])
E
```

```
ls: cannot access 'schemas': No such file or directory
```

**Agent calls Bash**

```bash
cd  ls schemas;
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=1))" | grep -v '^\s*$' | head -400 | cut -c1-160
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "One attempt at reproducing the claims of a target",
 "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "id",
  "datasets",
  "paper",
  "date",
  "provenance",
  "outcomes"
 ],
 "properties": {
  "schema_version": {
   "const": 3
  },
  "id": {
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
for k in ['inputs','findings']: print(k, json.dumps(p.get(k),indent=0)[:3500])
"; grep -n "findings:" -A30 attempts/fouke-2025-01.yaml | head -50
```

```
inputs {
"description": "Everything the attempt used that is not in the dataset.",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"what",
"source"
],
"properties": {
"what": {
"type": "string",
"minLength": 1
},
"source": {
"description": "A DOI, or a repository URL with the commit read.",
"type": "string",
"minLength": 1
}
[... 140 more lines not kept]
```

**Agent**

Now the helper module.

**Agent calls Write**

```json
{
 "file_path": "entries/zemel-2023/zemel.py",
 "content": "\"\"\"Loading and measures for Zemel et al. (2023), eLife 12:e81992, on Dryad doi:10.5061/dryad.1zcrjdfvs.\n\nThe Dryad version read is 245933, the only published version (2023-07-26). Dryad downloads need a\ntoken, so the files are staged before the run in /tmp/dryad/1zcrjdfvs/245933/ and read there, in\nplace (docs/archives.md, \"Dryad\"). Their SHA-256 digests are checked against Dryad's public file\nlist by `check_dryad_files`.\n\nThe dataset is one workbook, dryad_raw_data_jun_19_2023.xlsx, with one sheet per figure panel and a\nsheet for Table 1. It holds per-cell (or per-segment, per-spine, per-gene) summary values, no\ntraces. Cells, segments and spines carry no identifiers; a row is one cell within its sheet.\n\nWhere each parameter comes from is said beside it: the claim's criterion (claims/zemel-2023.yaml,\nwhich cites the paper), a passage of the paper (taken under protocol, Author, step 1.6), an\nassumption (said to be one, with why), or a standard choice that cannot change a result.\n\"\"\"\nimport hashlib\nfrom functools import lru_cache\nfrom pathlib import Path\n\nimport numpy as np\nimport openpyxl\nimport pandas as pd\nimport requests\nfrom scipy import stats\n\nDRYAD_ID = \"1zcrjdfvs\"\nDRYAD_VERSION = \"245933\"\nDRYAD_DOI = \"10.5061/dryad.1zcrjdfvs\"\n# Where tools/stage_files.py puts the pinned version's files before a run (docs/archives.md, \"Dryad\").\nDRYAD_DIR = Path(\"/tmp\") / \"dryad\" / DRYAD_ID / DRYAD_VERSION\nWORKBOOK = DRYAD_DIR / \"dryad_raw_data_jun_19_2023.xlsx\"\nDRYAD_FILES_API = f\"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files\"\n\n# Current levels of the 1 s steps, from the column headers of the Fig.3B, 3D, 5 and 8 sheets\n# (0 to 500 pA in 100 pA steps; the claims file's open detail D said the deposit decides).\nCURRENTS = np.array([0, 100, 200, 300, 400, 500])\n\n\n# ---------------------------------------------------------------- archive\n\ndef dryad_file_list():\n    \"\"\"Dryad's public file list of the pinned version: name -> (size, sha256).\"\"\"\n    r = requests.get(DRYAD_FILES_API, timeout=60)\n    r.raise_for_status()\n    return {f[\"path\"]: (f[\"size\"], f[\"digest\"]) for f in r.json()[\"_embedded\"][\"stash:files\"]}\n\n\ndef check_dryad_files():\n    \"\"\"Compare each staged file with Dryad's listed size and SHA-256; return a table.\"\"\"\n    rows = []\n    for name, (size, digest) in dryad_file_list().items():\n        p = DRYAD_DIR / name\n        h = hashlib.sha256(p.read_bytes()).hexdigest()\n        rows.append(dict(file=name, size=size, staged_size=p.stat().st_size, sha256=digest,\n                         matches=(h == digest and p.stat().st_size == size)))\n    return pd.DataFrame(rows)\n\n\n# ---------------------------------------------------------------- reading\n\n@lru_cache(maxsize=1)\ndef _book():\n    wb = openpyxl.load_workbook(WORKBOOK, read_only=True, data_only=True)\n    out = {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in wb.worksheets}\n    wb.close()\n    return out\n\n\ndef sheet_names():\n    return list(_book())\n\n\ndef raw(sheet):\n    \"\"\"The sheet's rows as lists, as stored (README: empty entries are the string \"null\").\"\"\"\n    return _book()[sheet]\n\n\ndef _num(v):\n    if v is None or v == \"null\":\n        return np.nan\n    return float(v)\n\n\ndef grid(sheet, header_rows, ncols=None):\n    \"\"\"Numeric body of a sheet below `header_rows` rows, first `ncols` columns, as a 2D array.\n    Rows that are empty in those columns are dropped.\"\"\"\n    rows = raw(sheet)[header_rows:]\n    ncols = ncols or max(len(r) for r in rows)\n    a = np.array([[_num(v) for v in (r + [None] * ncols)[:ncols]] for r in rows], float)\n    return a[~np.all(np.isnan(a), axis=1)]\n\n\ndef two_groups(sheet, header_rows=1, cols=(0, 1)):\n    \"\"\"Two columns of per-cell values (RA, AId), NaNs removed.\"\"\"\n    a = grid(sheet, header_rows, max(cols) + 1)\n    return [a[:, c][~np.isnan(a[:, c])] for c in cols]\n\n\ndef fi_by_group(sheet):\n    \"\"\"An F-I sheet (Fig.3B, 3D and the drug sheets): 12 columns alternating two groups\n    (RA/AId or pre/post) over the six current levels. Returns two arrays, cells x 6, each with\n    the rows that are complete for that group.\"\"\"\n    a = grid(sheet, 2, 12)\n    g0, g1 = a[:, 0::2], a[:, 1::2]\n    return g0[~np.isnan(g0).any(1)], g1[~np.isnan(g1).any(1)]\n\n\ndef paired_cols(sheet):\n    \"\"\"A before/after sheet with columns half-width control, drug, repolarization control, drug.\n    Returns a dict of arrays; rows are cells.\"\"\"\n    a = grid(sheet, 2, 4)\n    return dict(hw_pre=a[:, 0], hw_post=a[:, 1], rep_pre=a[:, 2], rep_post=a[:, 3])\n\n\nTABLE1_VARS = [\"AP#\", \"Thresh\", \"Amp\", \"HW\", \"Max Depol\", \"Max Repol\", \"Peak\", \"AHP\",\n               \"Time Constant\", \"Capacit\", \"Input Res\"]\n\n\ndef table1():\n    \"\"\"Table1 sheet in long form: temp (24 or 40), region (RA/AId), var, row, value, unit as\n    in the header. Units are converted to those of the paper's Table 1: V to mV for threshold\n    and amplitude at 24 C, s to ms for the time constant, F to pF for the capacitance.\"\"\"\n    r = raw(\"Table1\")\n    temps, names, regions = r[0], r[1], r[2]\n    recs = []\n    for j, (t, n, g) in enumerate(zip(temps, names, regions)):\n        if n is None:\n            continue\n        unit = n[n.find(\"(\") + 1:n.find(\")\")] if \"(\" in n else \"\"\n        var = n.split(\" (\")[0].strip()\n        for i, row in enumerate(r[3:]):\n            v = _num(row[j] if j < len(row) else None)\n            if np.isnan(v):\n                continue\n            recs.append(dict(temp=int(t.split()[0]), region=g, var=var, unit=unit, row=i, raw=v))\n    d = pd.DataFrame(recs)\n    scale = {\"V\": 1e3, \"s\": 1e3, \"F\": 1e12}\n    d[\"value\"] = d[\"raw\"] * d[\"unit\"].map(scale).fillna(1.0)\n    d[\"unit_paper\"] = d[\"unit\"].map({\"V\": \"mV\", \"s\": \"ms\", \"F\": \"pF\"}).fillna(d[\"unit\"])\n    return d\n\n\ndef t1(var, temp, region):\n    d = table1()\n    s = d[(d[\"var\"] == var) & (d.temp == temp) & (d.region == region)]\n    return s.set_index(\"row\")[\"value\"]\n\n\n# ---------------------------------------------------------------- statistics\n\ndef mean_sem(x):\n    x = np.asarray(x, float)\n    return x.mean(), x.std(ddof=1) / np.sqrt(len(x))\n\n\ndef ttest(a, b, equal_var=True):\n    \"\"\"Two-tailed unpaired t-test (Student's when equal_var, else Welch's); t is a - b.\"\"\"\n    r = stats.ttest_ind(a, b, equal_var=equal_var)\n    return float(r.statistic), float(r.pvalue)\n\n\ndef mwu(a, b):\n    \"\"\"Two-tailed Mann-Whitney U test. U is reported as the smaller of the two U values, as Prism\n    reports it.\"\"\"\n    r = stats.mannwhitneyu(a, b, alternative=\"two-sided\")\n    u1 = float(r.statistic)\n    return min(u1, len(a) * len(b) - u1), float(r.pvalue)\n\n\ndef paired(pre, post):\n    \"\"\"Two-tailed paired t-test of post against pre; t has the sign of post - pre.\"\"\"\n    r = stats.ttest_rel(post, pre)\n    return float(r.statistic), float(r.pvalue)\n\n\ndef pct_change(pre, post):\n    \"\"\"Open detail B of the claims file: (a) mean over cells of 100 (post - pre) / pre, with its\n    SEM; (b) 100 (mean post - mean pre) / mean pre.\"\"\"\n    pre, post = np.asarray(pre, float), np.asarray(post, float)\n    per = 100 * (post - pre) / pre\n    m, s = mean_sem(per)\n    return dict(a=m, a_sem=s, b=100 * (post.mean() - pre.mean()) / pre.mean())\n\n\ndef two_way_anova(y, a, b):\n    \"\"\"Ordinary two-way ANOVA with interaction (type II sums; the design is balanced within each\n    claim, so the types agree), as the claims file reads the F(5, 438)-style degrees of freedom.\n    Returns a table with df, F and p per term.\"\"\"\n    import statsmodels.api as sm\n    import statsmodels.formula.api as smf\n    d = pd.DataFrame(dict(y=y, a=pd.Categorical(a), b=pd.Categorical(b)))\n    m = smf.ols(\"y ~ C(a) * C(b)\", d).fit()\n    t = sm.stats.anova_lm(m, typ=2)\n    t[\"df_resid\"] = m.df_resid\n    return t.rename(columns={\"PR(>F)\": \"p\"})\n\n\ndef tukey_within_levels(y, group, level):\n    \"\"\"Tukey's HSD over all group x level cell means (the legends' \"Tukey's post hoc\"), keeping\n    the comparisons of the two groups within each level. Whether Prism's family was all cell\n    means or the comparisons within each level is not said; all cell means is the more\n    conservative family (a choice, shown as such).\"\"\"\n    from statsmodels.stats.multicomp import pairwise_tukeyhsd\n    lab = np.array([f\"{g}|{l}\" for g, l in zip(group, level)])\n    r = pairwise_tukeyhsd(np.asarray(y, float), lab)\n    t = pd.DataFrame(r.summary().data[1:], columns=r.summary().data[0])\n    t[[\"g1\", \"l1\"]] = t.group1.str.split(\"|\", expand=True)\n    t[[\"g2\", \"l2\"]] = t.group2.str.split(\"|\", expand=True)\n    t = t[(t.l1 == t.l2) & (t.g1 != t.g2)].copy()\n    return t[[\"l1\", \"g1\", \"g2\", \"meandiff\", \"p-adj\"]].rename(columns={\"l1\": \"level\"})\n\n\ndef _gg_epsilon(X):\n    \"\"\"Greenhouse-Geisser epsilon for a within factor; X is subjects x levels.\"\"\"\n    k = X.shape[1]\n    if k < 3:\n        return 1.0\n    S = np.cov(X, rowvar=False)\n    # Orthonormal contrasts (Helmert) for the k levels.\n    C = np.zeros((k, k - 1))\n    for j in range(1, k):\n        C[:j, j - 1] = 1.0\n        C[j, j - 1] = -j\n        C[:, j - 1] /= np.linalg.norm(C[:, j - 1])\n    M = C.T @ S @ C\n    return float(np.trace(M) ** 2 / ((k - 1) * np.trace(M @ M)))\n\n\ndef rm_oneway(X):\n    \"\"\"Repeated measures one-way ANOVA on X (subjects x conditions), with the Greenhouse-Geisser\n    correction that the fractional degrees of freedom of the legends show. Returns F, df1, df2\n    (uncorrected), epsilon, p uncorrected and p corrected.\"\"\"\n    X = np.asarray(X, float)\n    n, k = X.shape\n    gm = X.mean()\n    ss_cond = n * ((X.mean(0) - gm) ** 2).sum()\n    ss_subj = k * ((X.mean(1) - gm) ** 2).sum()\n    ss_err = ((X - gm) ** 2).sum() - ss_cond - ss_subj\n    df1, df2 = k - 1, (k - 1) * (n - 1)\n    F = (ss_cond / df1) / (ss_err / df2)\n    eps = _gg_epsilon(X)\n    return dict(F=F, df1=df1, df2=df2, eps=eps, df1_gg=eps * df1, df2_gg=eps * df2,\n                p=float(stats.f.sf(F, df1, df2)), p_gg=float(stats.f.sf(F, eps * df1, eps * df2)))\n\n\ndef rm_twoway_drug_current(pre, post):\n    \"\"\"Repeated measures two-way ANOVA, drug (pre, post) by current (six levels), both within\n    cells, as the Figure 5 and 8 legends name it. With two drug levels the interaction is the\n    one-way repeated measures ANOVA over current of the per-cell differences post - pre, the\n    current main effect that of the per-cell means over drug, and the drug main effect a paired\n    test of the per-cell means over current. Each term is given with and without the\n    Greenhouse-Geisser correction (claims file, open detail C).\"\"\"\n    pre, post = np.asarray(pre, float), np.asarray(post, float)\n    n = len(pre)\n    inter = rm_oneway(post - pre)\n    # The interaction and current SS of the two-way design are twice those of the one-way on\n    # differences / means over half; F is unchanged by that scaling.\n    curr = rm_oneway((pre + post) / 2)\n    d = (post - pre).mean(1)\n    t = d.mean() / (d.std(ddof=1) / np.sqrt(n))\n    drug = dict(F=t ** 2, df1=1, df2=n - 1, eps=1.0, df1_gg=1, df2_gg=n - 1,\n                p=float(stats.f.sf(t ** 2, 1, n - 1)), p_gg=float(stats.f.sf(t ** 2, 1, n - 1)))\n    return pd.DataFrame(dict(interaction=inter, current=curr, drug=drug)).T\n\n\ndef rm_twoway_tukey_500(pre, post):\n    \"\"\"Paired comparison of pre against post at each current level with the error term of the\n    drug x current cells (Prism's Tukey/Sidak in a two-way RM design pools the cell errors);\n    here a paired t-test per level, Bonferroni over six levels, a stand-in that is shown as one.\"\"\"\n    out = []\n    for j, c in enumerate(CURRENTS):\n        t, p = paired(pre[:, j], post[:, j])\n        out.append(dict(current=c, t=t, p=p, p_bonf=min(1, 6 * p)))\n    return pd.DataFrame(out)\n\n\n# ---------------------------------------------------------------- morphology\n\ndef split_branches(dist, dens):\n    \"\"\"Fig1-SuppFig.1E holds (distance, density) pairs for every branch, stacked with no branch\n    identifier. A new branch starts where the distance decreases (an assumption read from the\n    values: within a run the distance increases at every row).\"\"\"\n    dist, dens = np.asarray(dist, float), np.asarray(dens, float)\n    ok = ~np.isnan(dist)\n    dist, dens = dist[ok], dens[ok]\n    starts = np.r_[0, np.where(np.diff(dist) < 0)[0] + 1]\n    ends = np.r_[starts[1:], len(dist)]\n    return [(dist[s:e], dens[s:e]) for s, e in zip(starts, ends)]\n\n\ndef binned_profile(branches, width=10.0, max_dist=None):\n    \"\"\"Average density per distance bin over all points of all branches (bin width 10 um, the\n    claim's standard plotting choice), and the number of branches contributing to each bin.\"\"\"\n    d = np.concatenate([b[0] for b in branches])\n    v = np.concatenate([b[1] for b in branches])\n    bid = np.concatenate([np.full(len(b[0]), i) for i, b in enumerate(branches)])\n    top = max_dist or d.max()\n    edges = np.arange(0, top + width, width)\n    k = np.digitize(d, edges) - 1\n    rows = []\n    for i in range(len(edges) - 1):\n        m = k == i\n        rows.append(dict(lo=edges[i], hi=edges[i + 1], mean=v[m].mean() if m.any() else np.nan,\n                         n_points=int(m.sum()), n_branches=len(np.unique(bid[m]))))\n    return pd.DataFrame(rows)\n\n\ndef local_maxima(y):\n    \"\"\"Indices of strict local maxima of a profile (ends excluded), NaNs skipped.\"\"\"\n    y = np.asarray(y, float)\n    idx = np.where(~np.isnan(y))[0]\n    z = y[idx]\n    return [int(idx[i]) for i in range(1, len(z) - 1) if z[i] > z[i - 1] and z[i] >= z[i + 1]]\n"
}
```

```
File created successfully at: entries/zemel-2023/zemel.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now a quick exploratory pass over all claims to see what the data give.

**Agent calls Bash**

```bash
cd entries/zemel-2023 && . $TMPDIR/v/bin/activate && python - <<'E'
import numpy as np, zemel as z
np.set_printoptions(precision=4, suppress=True)
print(z.check_dryad_files())
ra,aid=z.two_groups('Fig.1F'); print('1F',len(ra),len(aid),ra.mean(),aid.mean(),z.ttest(ra,aid))
ra,aid=z.two_groups('Fig.1H'); print('1H',z.mean_sem(ra),z.mean_sem(aid),z.ttest(aid,ra))
a=z.grid('Fig.1G',2,20); print('1G',a.shape)
y=[];g=[];l=[]
for j in range(10):
    for reg,c in (('RA',2*j),('AId',2*j+1)):
        for v in a[:,c]: y.append(v);g.append(reg);l.append((j+1)*20)
print(z.two_way_anova(y,g,l)); print(z.tukey_within_levels(y,g,l))
print('RA mean',a[:,0::2].mean(0),'\nAId mean',a[:,1::2].mean(0))
ra,aid=z.two_groups('Fig1-SuppFig.1C'); print('S1C',len(ra),len(aid),ra.mean(),aid.mean(),aid.mean()/ra.mean(),z.ttest(aid,ra,False))
from scipy import stats
ra,aid=z.two_groups('Fig1-SuppFig.1D'); r=stats.ks_2samp(ra,aid); print('S1D',len(ra),len(aid),r.statistic,r.pvalue,np.median(ra),np.median(aid))
a=z.grid('Fig1-SuppFig.1E',1,4)
for nm,(c0,c1) in (('RA',(0,1)),('AId',(2,3))):
    br=z.split_branches(a[:,c0],a[:,c1]); print(nm,'branches',len(br),[len(b[0]) for b in br][:10])
    p=z.binned_profile(br); print(p[['lo','mean','n_branches']].T.round(3).to_string()); print('maxima',z.local_maxima(p['mean']))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "entries/zemel-2023/zemel.py", line 23, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd entries/zemel-2023 && . $TMPDIR/v/bin/activate && uv pip install -q requests && python - <<'E'
import numpy as np, zemel as z
np.set_printoptions(precision=4, suppress=True)
print(z.check_dryad_files())
ra,aid=z.two_groups('Fig.1F'); print('1F',len(ra),len(aid),ra.mean(),aid.mean(),z.ttest(ra,aid))
ra,aid=z.two_groups('Fig.1H'); print('1H',z.mean_sem(ra),z.mean_sem(aid),z.ttest(aid,ra))
a=z.grid('Fig.1G',2,20); print('1G',a.shape)
y=[];g=[];l=[]
for j in range(10):
    for reg,c in (('RA',2*j),('AId',2*j+1)):
        for v in a[:,c]: y.append(v);g.append(reg);l.append((j+1)*20)
print(z.two_way_anova(y,g,l)); print(z.tukey_within_levels(y,g,l))
print('RA mean',a[:,0::2].mean(0),'\nAId mean',a[:,1::2].mean(0))
ra,aid=z.two_groups('Fig1-SuppFig.1C'); print('S1C',len(ra),len(aid),ra.mean(),aid.mean(),aid.mean()/ra.mean(),z.ttest(aid,ra,False))
from scipy import stats
ra,aid=z.two_groups('Fig1-SuppFig.1D'); r=stats.ks_2samp(ra,aid); print('S1D',len(ra),len(aid),r.statistic,r.pvalue,np.median(ra),np.median(aid))
a=z.grid('Fig1-SuppFig.1E',1,4)
for nm,(c0,c1) in (('RA',(0,1)),('AId',(2,3))):
    br=z.split_branches(a[:,c0],a[:,c1]); print(nm,'branches',len(br),[len(b[0]) for b in br][:10])
    p=z.binned_profile(br); print(p[['lo','mean','n_branches']].T.round(3).to_string()); print('maxima',z.local_maxima(p['mean']))
E
```

```
file  ...  matches
0  dryad_raw_data_jun_19_2023.xlsx  ...     True
1                        README.md  ...     True

[2 rows x 5 columns]
1F 6 6 226.90616666666668 198.69083333333333 (0.9065351755957276, 0.38597545343999234)
1H (np.float64(0.40324066666666675), np.float64(0.04572476846645712)) (np.float64(0.9462961666666666), np.float64(0.07322197034379627)) (6.290738518827322, 9.015842406863608e-05)
1G (6, 20)
                sum_sq     df          F             p  df_resid
C(a)        136.533333    1.0  34.218881  6.241313e-08     100.0
C(b)       2814.000000    9.0  78.362573  2.839136e-41     100.0
C(a):C(b)   104.966667    9.0   2.923048  4.071631e-03     100.0
Residual    399.000000  100.0        NaN           NaN     100.0
    level   g1  g2  meandiff   p-adj
9     100  AId  RA   -2.6667  0.7214
28    120  AId  RA   -2.1667  0.9371
46    140  AId  RA   -0.8333  1.0000
63    160  AId  RA    0.6667  1.0000
79    180  AId  RA   -0.1667  1.0000
94     20  AId  RA   -3.0000  0.5117
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate && python - <<'E'
import numpy as np, zemel as z, pandas as pd
pd.set_option('display.width',200)
d=z.table1()
print(d.groupby(['temp','var','region','unit']).value.agg(['count','mean','sem']).round(4).to_string())
for t in (24,40):
  for v in z.TABLE1_VARS:
    a=z.t1(v,t,'RA').values; b=z.t1(v,t,'AId').values
    print(t,v,len(a),len(b),'t=%.4f p=%.3g'%z.ttest(a,b),'U=%.1f p=%.3g'%z.mwu(a,b))
# compare sheets with Table1
for sh,v,t in (('Fig. 2D','HW',24),('Fig.2E','Max Repol',24),('Fig.2G','HW',40),('Fig.2H','Max Repol',40)):
    ra,aid=z.two_groups(sh); print(sh, np.allclose(ra,z.t1(v,t,'RA').values), np.allclose(aid,z.t1(v,t,'AId').values))
ra,aid=z.fi_by_group('Fig.3B'); print('3B0 vs AP#', np.array_equal(ra[:,0],z.t1('AP#',24,'RA').values), np.array_equal(aid[:,0],z.t1('AP#',24,'AId').values))
ra,aid=z.fi_by_group('Fig.3D'); print('3D0 vs AP#', np.array_equal(ra[:,0],z.t1('AP#',40,'RA').values), np.array_equal(aid[:,0],z.t1('AP#',40,'AId').values))
E
```

```
count       mean      sem
temp var           region unit                           
24   AHP           AId    mV       36   -68.3889   0.6707
                   RA     mV       39   -71.8590   0.5305
     AP#           AId             36    12.9167   1.1488
                   RA              39    13.6410   1.4843
     Amp           AId    V        36    89.0057   1.3885
                   RA     V        39    92.7811   1.3207
     Capacit       AId    F         6    75.8150  15.6748
                   RA     F         8   115.2517  22.7647
     HW            AId    ms       36     1.2311   0.0463
                   RA     ms       39     0.5696   0.0199
     Input Res     AId    MΩ        6   209.1500  13.0277
                   RA     MΩ        8   176.5500  22.1194
     Max Depol     AId    V/s      36   477.1250  24.5889
                   RA     V/s      39   658.4044  26.5329
     Max Repol     AId    V/s      36    64.5111   3.7139
                   RA     V/s      39   181.8974   7.7511
     Peak          AId    mV       36    35.4944   1.1908
                   RA     mV       39    37.4000   0.9585
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import numpy as np, zemel as z, pandas as pd
pd.set_option('display.width',200)
np.set_printoptions(precision=3, suppress=True)
d=z.table1()
a=z.t1('Input Res',40,'AId'); tau=z.t1('Time Constant',40,'AId'); cm=z.t1('Capacit',40,'AId')
print(pd.DataFrame(dict(rin=a,implied=tau/cm*1e3)))
rows=a.index
for sh in ('Fig.3B','Fig.3D'):
    ra,aid=z.fi_by_group(sh); print(sh,ra.shape,aid.shape)
    y=list(ra.ravel())+list(aid.ravel()); g=['RA']*ra.size+['AId']*aid.size
    l=list(np.tile(z.CURRENTS,len(ra)))+list(np.tile(z.CURRENTS,len(aid)))
    print(z.two_way_anova(y,g,l)); print(z.tukey_within_levels(y,g,l))
    print('RA',ra.mean(0),'\nAId',aid.mean(0))
b24=z.fi_by_group('Fig.3B'); b40=z.fi_by_group('Fig.3D')
print('40>24 RA',b40[0].mean(0)-b24[0].mean(0),'AId',b40[1].mean(0)-b24[1].mean(0))
for sh in ['Fig.5A','Fig.5B','Fig.5C','Fig.5D','Fig.8B','Fig.8D','Fig5-SuppFig.2A','Fig5-SuppFig.2B','Fig5-SuppFig.2C','Fig5-SuppFig.2D','Fig5-SuppFig.2E','Fig5-SuppFig.2F']:
    pre,post=z.fi_by_group(sh)
    r=z.rm_twoway_drug_current(pre,post)
    pc=z.pct_change(pre[:,5],post[:,5])
    print(sh,pre.shape, r[['F','df1_gg','df2_gg','p','p_gg']].round(5).to_dict('index'), 'pct500 a=%.1f±%.1f b=%.1f'%(pc['a'],pc['a_sem'],pc['b']))
E
```

```
rin     implied
row                   
0    926.0   92.505682
1    772.0   77.258621
2    111.0  110.859813
3    117.0  116.735294
4    117.0  116.892562
5    129.0  129.548077
6    150.0  149.496718
7    110.0  109.785714
8    176.0  176.139410
9    171.0  171.083424
10   151.0  151.314143
11   148.0  147.773585
Fig.3B (39, 6) (36, 6)
                  sum_sq     df           F              p  df_resid
C(a)        46680.769587    1.0  327.762029   4.267715e-55     438.0
C(b)       121526.524444    5.0  170.656057  1.957489e-100     438.0
C(a):C(b)   17629.319217    5.0   24.756325   5.537912e-22     438.0
Residual    62381.164530  438.0         NaN            NaN     438.0
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import numpy as np, zemel as z, pandas as pd
np.set_printoptions(precision=4, suppress=True)
for sh in ['Fig4-SuppFig.1A','Fig4-SuppFig.1B','Fig4-SuppFig.1C','Fig4-SuppFig.1D','Fig4-SuppFig.2A','Fig4-SuppFig.2B','Fig4-SuppFig.2C','Fig4-SuppFig.2D','Fig4-SuppFig.2E','Fig4-SuppFig.2F','Fig.8A','Fig.8C']:
    p=z.paired_cols(sh); n=len(p['hw_pre'])
    print(sh,n,'HW %.3f±%.3f -> %.3f±%.3f'%(*z.mean_sem(p['hw_pre']),*z.mean_sem(p['hw_post'])),'t=%.3f p=%.3g'%z.paired(p['hw_pre'],p['hw_post']),
      '| REP %.1f±%.1f -> %.1f±%.1f'%(*z.mean_sem(p['rep_pre']),*z.mean_sem(p['rep_post'])),'t=%.3f p=%.3g'%z.paired(p['rep_pre'],p['rep_post']),
      'pctHW', {k:round(v,1) for k,v in z.pct_change(p['hw_pre'],p['hw_post']).items()}, 'pctREP',{k:round(v,1) for k,v in z.pct_change(p['rep_pre'],p['rep_post']).items()})
for sh in ['Fig.4C','Fig.4D','Fig.4G','Fig.4H','Fig.6E','Fig.6F','Fig6-SuppFig.1B','Fig.6C','Fig.6H','Fig. 6I','Fig. 6J']:
    ra,aid=z.two_groups(sh); print(sh,len(ra),len(aid),'RA %.4f±%.4f AId %.4f±%.4f'%(*z.mean_sem(ra),*z.mean_sem(aid)),'t=%.3f p=%.3g'%z.ttest(ra,aid))
# ratio sheets vs paired sheets
A=z.paired_cols('Fig4-SuppFig.1A');B=z.paired_cols('Fig4-SuppFig.1B');C=z.paired_cols('Fig4-SuppFig.1C');D=z.paired_cols('Fig4-SuppFig.1D')
print('4C RA',A['hw_post']/A['hw_pre'], z.two_groups('Fig.4C')[0]); print('4C AId',B['hw_post']/B['hw_pre'], z.two_groups('Fig.4C')[1])
print('4D RA',A['rep_post']/A['rep_pre'], z.two_groups('Fig.4D')[0]); print('4D AId',B['rep_post']/B['rep_pre'],z.two_groups('Fig.4D')[1])
print('4G RA',C['hw_post']/C['hw_pre'], z.two_groups('Fig.4G')[0]); print('4G AId',D['hw_post']/D['hw_pre'],z.two_groups('Fig.4G')[1])
print('4H RA',C['rep_post']/C['rep_pre'], z.two_groups('Fig.4H')[0]); print('4H AId',D['rep_post']/D['rep_pre'],z.two_groups('Fig.4H')[1])
print('4D==4H', np.array_equal(z.grid('Fig.4D',1,2),z.grid('Fig.4H',1,2),equal_nan=True))
b=z.grid('Fig. 6B',2,4); print('6B',b.mean(0), b.std(0,ddof=1)/np.sqrt(6))
for sh in ['Fig5-SuppFig.1B','Fig5-SuppFig.1C','Fig5-SuppFig.1E','Fig5-SuppFig.1F']:
    print(sh); print(z.grid(sh,1,7))
E
```

```
Fig4-SuppFig.1A 6 HW 0.523±0.012 -> 0.926±0.044 t=10.902 p=0.000113 | REP 196.8±7.7 -> 101.8±8.0 t=-20.282 p=5.39e-06 pctHW {'a': np.float64(76.8), 'a_sem': np.float64(6.4), 'b': np.float64(77.0)} pctREP {'a': np.float64(-48.5), 'a_sem': np.float64(2.7), 'b': np.float64(-48.3)}
Fig4-SuppFig.1B 5 HW 1.244±0.058 -> 1.709±0.154 t=4.510 p=0.0107 | REP 51.6±2.5 -> 39.5±5.1 t=-4.255 p=0.0131 pctHW {'a': np.float64(36.4), 'a_sem': np.float64(7.2), 'b': np.float64(37.4)} pctREP {'a': np.float64(-24.4), 'a_sem': np.float64(6.2), 'b': np.float64(-23.4)}
Fig4-SuppFig.1C 8 HW 0.526±0.037 -> 0.979±0.042 t=8.063 p=8.67e-05 | REP 185.9±21.7 -> 109.9±3.4 t=-3.283 p=0.0134 pctHW {'a': np.float64(93.0), 'a_sem': np.float64(16.2), 'b': np.float64(86.4)} pctREP {'a': np.float64(-35.1), 'a_sem': np.float64(7.5), 'b': np.float64(-40.9)}
Fig4-SuppFig.1D 6 HW 1.096±0.047 -> 1.487±0.128 t=3.378 p=0.0197 | REP 66.2±3.3 -> 61.9±7.0 t=-1.030 p=0.35 pctHW {'a': np.float64(35.8), 'a_sem': np.float64(9.9), 'b': np.float64(35.7)} pctREP {'a': np.float64(-8.1), 'a_sem': np.float64(7.4), 'b': np.float64(-6.6)}
Fig4-SuppFig.2A 6 HW 0.526±0.019 -> 0.547±0.027 t=1.342 p=0.237 | REP 193.4±9.5 -> 193.0±10.7 t=-0.051 p=0.961 pctHW {'a': np.float64(3.8), 'a_sem': np.float64(2.9), 'b': np.float64(3.9)} pctREP {'a': np.float64(0.1), 'a_sem': np.float64(4.0), 'b': np.float64(-0.2)}
Fig4-SuppFig.2B 6 HW 1.173±0.100 -> 1.160±0.079 t=-0.385 p=0.716 | REP 67.4±9.7 -> 79.3±10.6 t=2.168 p=0.0824 pctHW {'a': np.float64(-0.2), 'a_sem': np.float64(2.7), 'b': np.float64(-1.1)} pctREP {'a': np.float64(20.9), 'a_sem': np.float64(10.7), 'b': np.float64(17.8)}
Fig4-SuppFig.2C 5 HW 0.454±0.031 -> 0.477±0.032 t=2.163 p=0.0966 | REP 231.2±16.2 -> 230.1±18.5 t=-0.091 p=0.932 pctHW {'a': np.float64(5.0), 'a_sem': np.float64(2.4), 'b': np.float64(4.9)} pctREP {'a': np.float64(-0.3), 'a_sem': np.float64(4.9), 'b': np.float64(-0.5)}
Fig4-SuppFig.2D 5 HW 1.204±0.135 -> 1.114±0.088 t=-1.816 p=0.144 | REP 61.1±7.7 -> 65.5±5.1 t=1.436
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/v/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import numpy as np, zemel as z, pandas as pd
C=z.paired_cols('Fig4-SuppFig.1C');D=z.paired_cols('Fig4-SuppFig.1D')
ra=C['rep_post']/C['rep_pre']; aid=D['rep_post']/D['rep_pre']
print('4H rebuilt 8 RA', z.ttest(ra,aid))
for i in range(8):
    m=np.ones(8,bool); m[i]=False
    print(' drop',i,'4G t=%.3f'%z.ttest(z.two_groups('Fig.4G')[0][m],z.two_groups('Fig.4G')[1])[0],'4H t=%.3f'%z.ttest(ra[m],aid)[0],
      'HW pre %.3f±%.3f post %.3f±%.3f'%(*z.mean_sem(C['hw_pre'][m]),*z.mean_sem(C['hw_post'][m])), 'REP %.1f±%.1f -> %.1f±%.1f'%(*z.mean_sem(C['rep_pre'][m]),*z.mean_sem(C['rep_post'][m])))
b=z.grid('Fig. 6B',2,4)
y=list(b[:,0])+list(b[:,1])+list(b[:,2])+list(b[:,3]); g=['RA']*12+['AId']*12; v=['-30']*6+['0']*6+['-30']*6+['0']*6
print(z.two_way_anova(y,g,v)); print(z.tukey_within_levels(y,g,v))
for sh,cols in (('Fig5-SuppFig.1B',[0,1,2]),('Fig5-SuppFig.1C',[0,1,2]),('Fig5-SuppFig.1E',[0,1,2]),('Fig5-SuppFig.1E',[0,1,2,3]),('Fig5-SuppFig.1E',[0,1,5]),('Fig5-SuppFig.1F',[0,1,2]),('Fig5-SuppFig.1F',[0,1,2,3]),('Fig5-SuppFig.1F',[0,1,4]),('Fig5-SuppFig.1F',[0,1,5])):
    X=z.grid(sh,1,7)[:,cols]; X=X[~np.isnan(X).any(1)]
    r=z.rm_oneway(X); print(sh,cols,X.shape,{k:round(v,4) for k,v in r.items()}, 'means',X.mean(0).round(3))
E
```

```
Mon Dec 21 13:29:40 UTC 2026
4H rebuilt 8 RA (-2.498749174851605, 0.027979528275136323)
 drop 0 4G t=2.605 4H t=-2.235 HW pre 0.548±0.033 post 0.978±0.048 REP 169.1±15.8 -> 112.1±3.1
 drop 1 4G t=3.088 4H t=-2.487 HW pre 0.522±0.042 post 1.005±0.038 REP 191.6±24.1 -> 109.8±4.0
 drop 2 4G t=3.093 4H t=-3.326 HW pre 0.497±0.027 post 0.968±0.047 REP 197.5±21.1 -> 110.5±3.9
 drop 3 4G t=2.596 4H t=-2.451 HW pre 0.527±0.042 post 0.981±0.048 REP 190.5±24.5 -> 109.4±3.9
 drop 4 4G t=3.195 4H t=-2.488 HW pre 0.518±0.041 post 1.002±0.040 REP 188.4±24.9 -> 107.4±2.7
 drop 5 4G t=2.448 4H t=-2.231 HW pre 0.528±0.042 post 0.959±0.042 REP 185.5±25.0 -> 110.6±3.9
 drop 6 4G t=2.481 4H t=-2.252 HW pre 0.526±0.042 post 0.963±0.045 REP 186.7±25.0 -> 110.6±3.9
 drop 7 4G t=2.442 4H t=-2.193 HW pre 0.538±0.040 post 0.979±0.048 REP 178.2±23.4 -> 108.9±3.8
               sum_sq    df           F             p  df_resid
C(a)        92.936833   1.0   34.121375  1.027633e-05      20.0
C(b)       375.693414   1.0  137.934290  1.986623e-10      20.0
C(a):C(b)   75.232086   1.0   27.621151  3.830206e-05      20.0
Residual    54.474259  20.0         NaN           NaN      20.0
  level   g1  g2  meandiff   p-adj
1   -30  AId  RA    0.3947  0.9754
4     0  AId  RA    7.4767  0.0000
Fig5-SuppFig.1B [0, 1, 2] (6, 3) {'F': np.float64(53.0654), 'df1': 2, 'df2': 10, 'eps': 0.5946, 'df1_gg': 1.1893, 'df2_gg': 5.9464, 'p': 0.0, 'p_gg': 0.0003} means [0.551 0.946 0.621]
Fig5-SuppFig.1C [0, 1, 2] (4, 3) {'F': np.float64(13.1262), 'df1': 2, 'df2': 6, 'eps': 0.5459, 'df1_gg': 1.0917, 'df2_gg': 3.2751, 'p': 0.0064, 'p_gg': 0.0307} means [47.5  31.25 47.25]
[... 7 more lines not kept]
```

**Agent**

Rebuilding 4H from the supplement sheet with all 8 RAPNs gives t = 2.499, the paper's value. Next I'll check the Figure 4 legend for its N.

**Agent calls Bash**

```bash
cd paper; sed -n 219p 10.7554-elife.81992.txt; grep -n "Figure 1F\|( F )\|soma area" 10.7554-elife.81992.txt | cut -c1-120 | head; sed -n 45p 10.7554-elife.81992.txt
```

```
( A ) Representative averaged spontaneous RAPN AP traces and phase plane plots (inset) before and after 500 µM tetraethylammonium (TEA) administration. ( B ) Same as in ( A ) with AId neurons. ( C ) Fold change in the AP half-width (HW) in RAPNs and AId neurons (or ratio of post/pre TEA treatment). Student’s t-test, two-tailed, t stat = 4.184, N=6 RAPNs and 5 AId neurons. ( D ) Fold change in the AP maximum repolarization rate in RAPNs and AId neurons. Student’s t-test, two-tailed, t stat = 3.782, N=6 RAPNs and 5 AId neurons. ( E ) Representative averaged spontaneous RAPN AP traces and phase plane plots (inset) before and after 100 µM 4-aminopyridine (4-AP) administration. ( F ) Same as in ( A ) with AId neurons. ( G ) Fold change in the AP half-width in RAPNs and AId neurons. Student’s t-test, two-tailed, t stat = 2.759, N=7 RAPNs and 6 AId neurons. ( H ) Fold change in the AP maximum repolarization rate in RAPNs and AId neurons. Student’s t-test, two-tailed, t stat = 2.499, N=7 RAPNs and 6 AId neurons. p-Values are included in the graphs, red bars indicate standard error in C–D and G–H. The black arrows in A and E point to the changes in the maximum rate of repolarization. Dashed lines in A–B and E–F represent 0 V/s.
29:Morphology of robustus arcopallialis projection neurons (RAPNs) and dorsal intermediate arcopallium (AId) neurons. ( 
33:( A ) Diagram of the motor pathways in the zebra finch. RA and AId upper motor neurons in the arcopallium project to 
51:Spontaneous action potential (AP) properties in robustus arcopallialis projection neurons (RAPNs) and AId neurons fro
55:( A ) Drawing of the zebra finch arcopallium in the frontal plane, depicting RA and AId as defined by SCN3B staining 
215:Effect of Kv3 channel inhibitors on spontaneous action potentials (APs) of robustus arcopallialis projection neuron 
219:( A ) Representative averaged spontaneous RAPN AP traces and phase plane plots (inset) before and after 500 µM tetra
253:Figure 5—figure supplement 2. I
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../entries/zemel-2023; . $TMPDIR/v/bin/activate && python - <<'E'
import numpy as np, zemel as z
a=z.grid('Fig1-SuppFig.1E',1,4)
for nm,(c0,c1) in (('RA',(0,1)),('AId',(2,3))):
    d=a[:,c0]; d=d[~np.isnan(d)]
    br=z.split_branches(a[:,c0],a[:,c1])
    print(nm, len(d), 'starts', np.round([b[0][0] for b in br],1))
    dd=np.diff(d); print(' step quantiles', np.percentile(dd[dd>0],[1,50,99,99.9]).round(2), 'max', dd.max().round(1), 'n steps>10', (dd>10).sum(), 'n steps>5',(dd>5).sum())
E
```

```
RA 5661 starts [ 2.2  2.2  2.2  2.2  1.7  1.7  1.7  1.7  1.7  1.7  1.5  1.5  1.5  1.5
  1.5  1.4  1.4  1.4  1.   3.   3.   3.  40.   5.3  6.6  4.6  2.3  2.3
  2.3  2.3  2.3  3.1  3.1  3.1  3.1  3.1  1.9  1.9  3.3  1.8  0.7  2.8
  3.9  3.9  3.9  3.9  3.9  3.9 14.4  2.9  1.1  1.4  1.4  0.7  0.7  2.1
  2.1  2.1  2.1]
 step quantiles [ 0.26  0.86  3.61 30.79] max 35.5 n steps>10 43 n steps>5 55
AId 6308 starts [ 1.2  1.2  1.2  2.8  2.8  2.8 23.3  2.2  2.2  1.8  1.8  1.8  2.9  2.9
  2.9  2.9  2.9  2.9  2.9  2.9  2.9  1.6  1.6  1.6  1.1  1.1  1.1  1.2
  1.2  1.2  2.   2.   2.   2.   1.5  1.5  1.5  1.5  0.9  0.9  0.9  0.9
  2.8  2.8  2.8  2.8  2.8  2.8  2.8  2.8  2.6  2.6  2.6]
 step quantiles [ 0.29  0.79  2.28 19.86] max 21.9 n steps>10 45 n steps>5 52
```

**Agent calls Bash**

```bash
cd ../../paper; grep -n "Comparative genomics" 10.7554-elife.81992.txt | head; n=$(grep -n "^## Comparative genomics" 10.7554-elife.81992.txt | cut -d: -f1); sed -n "$((n)),$((n+6))p" 10.7554-elife.81992.txt; grep -n "68.32\|96.5%" 10.7554-elife.81992.txt | cut -c1-100
```

```
Exit code 1
299:Figure 7—figure supplement 1. Comparative genomics of KCNC /Kv3 family members. ( A ) Simplified cladogram for KCNC1 showing conserved synteny throughout vertebrate groups. ( B ) Simplified cladogram for a KCNC1 -like ( KCNC1L ) paralog present in non-oscine sauropsids, noting that no gaps in sequence are present in the songbird genome regions shown. Asterisk denotes a possible duplication at the KCNC1L locus in lizards. The avian locus we identify here as KCNC1L is consistently annotated as such in NCBI in the Anna’s hummingbird (LOC103535180), peregrine falcon (LOC101916395), and kakapo (LOC115612452), but unannotated in chicken (LOC121110537) and mallard (LOC119717969). The same avian KCNC1L locus is misannotated as KCNC3 -like in NCBI for the swan goose (LOC125184401), downy woodpecker (LOC104306393), little egret (LOC104122410), common cuckoo (LOC104054307), hoatzin (LOC104336283), golden eagle (LOC115333930), bald eagle (LOC104834773), northern goshawk (LOC126050308), saker falcon (LOC102060204), and gyrfalcon (LOC119157422). ( C ) Simplified cladogram for KCNC3 showing the presence in birds with partial conserved synteny across vertebrate groups. The avian locus we identify here as KCNC3 is misannotated in NCBI as KCNC1 in zebra finch (LOC115491734) and as KCNC1 -like in gyrfalcon (LOC119148395) and in kakapo (LOC115602917). For avian species not shown, the same misannotation is in NCBI for the Swainson’s thrush (LOC117009755) and small tree finch (LOC115916662), but the locus is correctly identified as KCNC3 -like in the Eurasian tree sparrow (LOC120505231) and the crested ibis (LOC104012499). Asterisk denotes NAPSA annotated as cathepsin D-like in birds. A set of avian loci incorrectly annotated in NCBI as KCNC3 -like and identified here as KCNCL1 is listed in C. Note: For all cladograms, branch lengths are arbitrary and not calibrated for time, and only selected extant branches from major vertebrate groups are shown, to illustrate synteny c
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../../paper; sed -n 417,421p 10.7554-elife.81992.txt; grep -n "residue identity\|% identity" 10.7554-elife.81992.txt | cut -c1-50; grep -o "[^.]*68.32[^.]*\.[^.]*\." 10.7554-elife.81992.txt | head -2; grep -o "[^.]*96.5% residue[^.]*\.[^.]*\." 10.7554-elife.81992.txt | head -1
```

```
## Comparative genomics of the KCNC /Kv3 (Shaw-related) potassium channel genes

To identify the full set of genes comprising this gene family in zebra finches, we first retrieved all genes annotated as KCNCs (voltage-gated channel subfamily C members) from the latest RefSeq database for zebra finch (Annotation Release 106; GCF_003957565.2 assembly). We next retrieved the similarly annotated genes in other selected songbird and non-songbird avian species, observing the immediate synteny and correct cross-species BLAST alignments. To verify the correct orthology of avian genes to corresponding members of this gene family in mammals, we conducted cross-species BLAST searches, noting the top-scoring reciprocal cross-species alignments as well as conserved synteny as orthology criteria. Cases where the avian gene prediction was located on a small sized scaffold with no synteny information were not included in our analysis, as rigorous confirmation of orthology was not possible. For the KCNC1L analysis ( Figure 7—figure supplement 1B ), we only examined songbird species with no sequence gaps in the genomic region of interest. To build cladistic trees for evolutionary inferences, we also included (as outgroups to birds and mammals) representative extant organisms from selected branches of major vertebrate groups, as appropriate, including non-avian sauropsids (crocodiles, turtles, lizards), amphibians, and bony fishes where the genes of interest have been identified, and gene orthology to species with more complete and annotated genomes (e.g. human, mouse) can be clearly established.

## Pharmacological compounds
287:The evidence presented thus far is consistent 
289:Previous investigations of the zebra finch gen
 The predicted zebra finch KCNC3 protein showed only moderate conservation with human (68.32% residue identity), some domains including the BTB/POZ and transmembrane domain being fairly conserved, but spans of residues on the N-terminal and C-terminal regions bei
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd ..; grep -n "def.*handover" -A60 tools/entry.py | grep -n "Result\|tag\|summary\|conclusion" | head -20; python3 -c "
import json;nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:14]: print(c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:300].replace('\n',' | '))
print(len(nb['cells']))
for c in nb['cells'][-3:]: print(c['cell_type'], c['metadata'].get('tags'), ''.join(c['source'])[:600])
"
```

```
11:715-        nb = strip_conclusions(nbformat.read(executed, as_version=4))
markdown None # Reproducing Fouke et al. (2025) from dandiset 001453 |  | **Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent | visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*. | [doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04
code None import time | import warnings |  | import matplotlib.pyplot as plt | import numpy as np | import pandas as pd | import statsmodels.api as sm | from scipy import stats | from statsmodels.formula.api import ols | from statsmodels.stats.multicomp import pairwise_tukeyhsd |  | import omr |  | pd.set_option("display.width", 200) | 
markdown None ## Data check |  | Each check of the metadata against the values is stated under its output.
code ['sanity'] info = pd.DataFrame([{ |     "fish": omr.fish_key(s), "species": s["species"], "subject_id": s["subject_id"], "age": s["age"], |     "session_start": s["session_start"][:19], "frames": s["n_frames"], "tracked": s["n_tracked"], |     "frame_hz": round(s["frame_hz"], 1), "x_max": round(s["x_range"][1]), "y_
markdown None The archive's summary says 25 subjects and lists only *Danio rerio*. The files hold 37 fish: | subject ids 0 to 11 are each used for one zebrafish and one *D. cerebrum*, so `subject_id` alone | does not identify an animal. Fish are named here by species and subject id. The 25 ZF are one fewer | than the 2
code ['sanity'] fast = info.frame_hz > 100 | print("Files by frame rate (Methods: tracking at more than 150 Hz):") | print(pd.crosstab(info.species, np.where(fast, "128-171 Hz", "32-35 Hz")).to_string()) | dts = pd.DataFrame([{"fish": omr.fish_key(s), **{f"dt_{k}": v for k, v in s["dt_ms"].items()}} for s in sessions]) | p
markdown None `f0_vtheta` is stated in radians/s. Summed over a trial's frames it gives the trial's change of | `f0_theta` (median ratio near 1 in most files), while its time integral g
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def strip_conclusions" -A30 tools/entry.py; cat entries/fouke-2025/README.md | head -40
```

```
691:def strip_conclusions(nb):
692-    """The notebook without the author's conclusions, for a verifier's first round."""
693-    kept = []
694-    for cell in nb.cells:
695-        text = cell.source.lstrip()
696-        if cell.cell_type == "markdown" and text.startswith("## Summary"):
697-            break
698-        if cell.cell_type == "markdown" and text.startswith("**Result:"):
699-            continue
700-        kept.append(cell)
701-    nb.cells = kept
702-    return nb
703-
704-
705-def handover(entry_dir: Path, output_dir: Path) -> int:
706-    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
707-    target = output_dir / "handover"
708-    target.mkdir(parents=True, exist_ok=True)
709-    for notebook in entry["notebooks"]:
710-        executed = output_dir / notebook["path"]
[... 45 more lines not kept]
```

**Agent**

I'm writing the notebook next. First, a quick check of whether the two protein-identity claims can be tested from public NCBI RefSeq records.

**Agent calls Bash**

```bash
cd $TMPDIR; for id in 2952863280 2952863278 2043866106; do curl -s -m 30 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id=$id&rettype=fasta" | head -1; done; curl -s -m 30 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=protein&term=KCNC3[gene]+AND+Homo+sapiens[orgn]+AND+refseq[filter]" | grep -o "<Id>[0-9]*</Id>" | head; curl -s -m 30 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=protein&term=KCNC1[gene]+AND+(Homo+sapiens[orgn]+OR+Taeniopygia+guttata[orgn])+AND+refseq[filter]" | grep -o "<Id>[0-9]*</Id>"
```

Result: the fetched text is not kept.

**Agent**

NCBI is reachable, so the identity claims may be testable later. I'm writing the notebook now.

**Agent calls Bash**

```bash
date -u; . $TMPDIR/v/bin/activate; uv pip install -q nbformat nbclient ipykernel biopython 2>&1 | tail -1; python -c "import nbformat, Bio; print('ok')"
```

```
Mon Dec 21 13:31:46 UTC 2026
ok
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb_part1.py",
 "content": "\"\"\"Builds entries/zemel-2023/reproduce_zemel_2023.ipynb. Part 1: header, data check, morphology.\"\"\"\nimport nbformat as nbf\n\nCELLS = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    CELLS.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    CELLS.append(c)\n\n\nmd(\"\"\"\n# Reproducing Zemel et al. (2023) from Dryad 1zcrjdfvs\n\n**Paper.** Zemel BM, Nevue AA, Tavares LES, Dagostin A, Lovell PV, Jin DZ, Mello CV, von Gersdorff H\n(2023). Motor cortex analogue neurons in songbirds utilize Kv3 channels to generate ultranarrow\nspikes. *eLife* 12:e81992. [doi:10.7554/elife.81992](https://doi.org/10.7554/elife.81992)\n\n**Dataset.** Dryad [doi:10.5061/dryad.1zcrjdfvs](https://doi.org/10.5061/dryad.1zcrjdfvs), version\nid 245933 (published 2023-07-26). The paper cites the dataset by its DOI, which names no version; the\nDryad API lists 245933 as its only published version, so it is pinned. Files read, with the SHA-256\nthat Dryad's file list gives (checked below):\n\n| File | SHA-256 |\n|---|---|\n| dryad_raw_data_jun_19_2023.xlsx | a4f42b3565fcf1767b78686dddac412ed91c8fd9f35ab61e64e566de20579773 |\n| README.md | c8b79d42fc96812709d4d49dc80979796436a420912c2958d1441470f3a27f8c |\n\nDryad downloads need a token, so the files are staged before the run in\n`/tmp/dryad/1zcrjdfvs/245933/` and read there, in place (docs/archives.md, \"Dryad\").\n\n**Text the claims were written from.** The version of record (Europe PMC, PMC10241522), with its\nMethods, Table 1, figure legends and Supplementary file 1 (`claims/zemel-2023.yaml`).\n\n**What the dataset holds.** One workbook with one sheet per figure panel and a sheet for Table 1:\nper-cell summary values (half-widths, rates, spike counts per current step, currents), per-segment\nand per-spine morphology values, and one row per gene for the in situ hybridization. No traces,\nimages, reconstructions or per-bird values.\n\n**Random seeds.** No analysis here uses random draws, so no seed is drawn.\n\n| Claim | Tested or blocked |\n|---|---|\n| fig1f-soma-area-similar | tested |\n| fig1g-sholl-aid-more-complex | tested |\n| fig1h-spine-density | tested |\n| figs1c-shutu-segment-density | tested |\n| figs1d-spine-areas | tested |\n| figs1e-spine-density-profile | tested |\n| supp1-shutu-surface-areas | blocked: data missing (no reconstructions) |\n| cm-surface-area-similar | tested (the ShuTu totals cannot be) |\n| table1-passive-minor-differences | tested |\n| fig2dg-halfwidth | tested |\n| fig2eh-max-repolarization | tested |\n| fig2-max-depolarization | tested |\n| table1-shared-spike-properties | tested |\n| table1-spontaneous-rate | tested |\n| fig3bd-evoked-rate | tested |\n| fig3-instantaneous-steady-state | blocked: data missing (no spike times) |\n| fig3-temperature-raises-rate | tested |\n| fig4c-tea-halfwidth, fig4d-tea-repolarization | tested |\n| fig4g-4ap-halfwidth, fig4h-4ap-repolarization | tested |\n| figs4-1-paired-broadening, figs4-2-other-blockers-no-effect | tested |\n| fig5a-tea-evoked-rapn, fig5c-4ap-evoked-rapn | tested (spike counts only) |\n| figs5-1-tea-washout, figs5-2-other-blockers-evoked | tested |\n| fig6b, fig6c, fig6ef, figs6-1, fig6hij | tested |\n| fig7-kcnc1-higher-in-ra, fig7-kcnc2-4-not-differential, fig7-other-tea-sensitive-similar | blocked: data missing (no per-bird values) |\n| genomics-kcnc3-in-zebra-finch, genomics-kv31-conserved | tested on NCBI RefSeq (data elsewhere) |\n| genomics-kcnc1l-paralog | blocked: not runnable |\n| fig8a-aut5-rapn-spike | tested (no depolarization rates) |\n| fig8-aut5-waveform-shifts | blocked: data missing |\n| fig8bd-aut5-evoked | tested (spike counts only) |\n\"\"\")\n\ncode(\"\"\"\nimport time\nimport warnings\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom scipy import signal, stats\n\nimport zemel as z\n\nwarnings.filterwarnings(\"ignore\", category=FutureWarning)\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 30)\nT0 = time.time()\n\n\ndef ms(x, d=3):\n    m, s = z.mean_sem(x)\n    return f\"{m:.{d}f} +- {s:.{d}f} (n={len(x)})\"\n\n\ndef within(v, target, tol):\n    return abs(v - target) <= tol + 1e-12\n\"\"\")\n\nmd(\"\"\"\n## Data check\n\nThe staged files are compared with Dryad's public file list, and every sheet of the workbook is\nlisted with its size and header.\n\"\"\")\n\ncode(\"\"\"\nprint(z.check_dryad_files().to_string(index=False))\nrows = []\nfor name in z.sheet_names():\n    r = z.raw(name)\n    width = max(len([v for v in row if v is not None]) for row in r)\n    rows.append(dict(sheet=name, rows=len(r), filled_cols=width,\n                     header=\" | \".join(str(v) for v in r[0] if v is not None)[:90]))\nprint(pd.DataFrame(rows).to_string(index=False))\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nBoth files match Dryad's listed sizes and digests. The workbook has 55 sheets, one per panel named\nin the README plus Table1. Rows carry no cell, bird or slice identifiers; a row is one cell within\nits sheet.\n\"\"\")\n\ncode(\"\"\"\nt1 = z.table1()\nprint(\"Table1 sheet: units as stored, and the paper's units used here\")\nprint(t1.groupby([\"temp\", \"var\"]).agg(unit=(\"unit\", \"first\"), unit_paper=(\"unit_paper\", \"first\")).T.to_string())\nsumm = (t1.groupby([\"temp\", \"var\", \"region\"]).value\n        .agg(n=\"count\", mean=\"mean\", sem=lambda x: x.std(ddof=1) / np.sqrt(len(x)), lo=\"min\", hi=\"max\")\n        .round(3))\nprint(summ.to_string())\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nUnits. At 24 C the sheet stores threshold and amplitude in V (labelled V), at 40 C in mV (labelled\nmV); time constants in s and capacitance in F. The headers state these units correctly; they are\nconverted to the paper's (mV, ms, pF). Amplitude is near 90 mV, threshold near -55 mV, half-widths\n0.1 to 2 ms, rates 33 to 1743 V/s, all in the ranges the paper reports. Counts per group (39 RA and\n36 AId at 24 C; 13 RA and 11 AId for spike properties at 40 C; 8 and 6 cells with passive\nproperties at 24 C) match Table 1. Three counts differ from Table 1: the 40 C passive properties\nhave 11 RA cells (Table 1, 10) and 12 AId cells (Table 1, 12), and the 40 C spontaneous rate (`AP#`)\nhas 12 AId cells (Table 1, 11); the claims below show that the deposited cells give Table 1's means,\nSEMs and statistics, so the printed N are the ones that differ.\n\"\"\")\n\ncode(\"\"\"\n# Same cells in several sheets: the Fig. 2 sheets, the F-I sheets at 0 pA and Table1 should agree.\nchecks = []\nfor sheet, var, temp in ((\"Fig. 2D\", \"HW\", 24), (\"Fig.2E\", \"Max Repol\", 24),\n                         (\"Fig.2G\", \"HW\", 40), (\"Fig.2H\", \"Max Repol\", 40)):\n    ra, aid = z.two_groups(sheet)\n    checks.append((sheet, f\"Table1 {var} {temp} C\", np.allclose(ra, z.t1(var, temp, \"RA\").values),\n                   np.allclose(aid, z.t1(var, temp, \"AId\").values)))\nfor sheet, temp in ((\"Fig.3B\", 24), (\"Fig.3D\", 40)):\n    ra, aid = z.fi_by_group(sheet)\n    checks.append((sheet + \" at 0 pA\", f\"Table1 AP# {temp} C\", np.array_equal(ra[:, 0], z.t1(\"AP#\", temp, \"RA\").values),\n                   np.array_equal(aid[:, 0], z.t1(\"AP#\", temp, \"AId\").values)))\nprint(pd.DataFrame(checks, columns=[\"sheet\", \"against\", \"RA equal\", \"AId equal\"]).to_string(index=False))\n\n# Capacitance should be tau / Rin (Methods, Patch-clamp electrophysiology).\nfor temp in (24, 40):\n    for reg in (\"RA\", \"AId\"):\n        tau, rin, cm = (z.t1(v, temp, reg) for v in (\"Time Constant\", \"Input Res\", \"Capacit\"))\n        implied = tau / cm * 1e3  # ms / pF = 1e9 Ohm; in MOhm\n        ratio = (rin / implied).round(3)\n        print(f\"{temp} C {reg}: Rin / (tau / Cm) ranges {ratio.min()} to {ratio.max()} over {len(ratio)} cells\")\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nThe Fig. 2 sheets equal the Table1 half-widths and repolarization rates, and the spike counts at 0 pA\nin the Fig. 3 sheets equal the Table1 spontaneous counts (`AP#`), so `AP#` is spikes in 1 s with no\ninjected current. Capacitance equals tau / Rin in every cell but two AId cells at 40 C, whose input\nresistance is ten times what tau / Cm gives (finding cell below).\n\nThe deposit holds summary values only, with no time stamps, so there is no clock to check between\ndata streams; the drug sheets pair each cell's values before and after the drug within a row.\n\"\"\")\n\ncode(\"\"\"\n# Recordings deposited more than once: every numeric column of every sheet against every other.\ncols = {}\nfor name in z.sheet_names():\n    if name == \"Table1\":\n        continue\n    a = z.grid(name, 2 if name.startswith((\"Fig.3\", \"Fig.5\", \"Fig.8B\", \"Fig.8D\", \"Fig5-SuppFig.2\", \"Fig4-SuppFig\", \"Fig. 6B\", \"Fig.8A\", \"Fig.8C\", \"Fig.1G\")) else 1)\n    for j in range(a.shape[1]):\n        v = a[:, j][~np.isnan(a[:, j])]\n        if len(v) >= 4:\n            cols[(name, j)] = np.round(v, 4)\nkeys = list(cols)\nsame = [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:]\n        if a[0] != b[0] and len(cols[a]) == len(cols[b]) and np.array_equal(cols[a], cols[b])]\nprint(f\"{len(cols)} columns compared; identical columns in different sheets:\")\nfor a, b in same:\n    print(f\"  {a[0]} col {a[1]}  ==  {b[0]} col {b[1]}  (n={len(cols[a])})\")\n\"\"\", [\"sanity\"])\n\nmd(\"\"\"\nColumns repeated across sheets are expected where the same cells appear in two analyses (the\npre-drug spike counts of Fig. 5 are rows of Fig. 3B, for instance) and those are not listed when\ntheir lengths differ. Within same-length columns, the only pair of sheets that should hold\ndifferent quantities and is identical is Fig.4D and Fig.4H: the 4-AP repolarization ratios of Fig.\n4H are the TEA ratios of Fig. 4D (finding cell below). No two cells within a sheet are identical\nrows.\n\"\"\")\n\ncode(\"\"\"\nd4, h4 = z.grid(\"Fig.4D\", 1, 2), z.grid(\"Fig.4H\", 1, 2)\nprint(\"Fig.4D == Fig.4H:\", np.array_equal(d4, h4, equal_nan=True))\nC, D = z.paired_cols(\"Fig4-SuppFig.1C\"), z.paired_cols(\"Fig4-SuppFig.1D\")\nprint(\"Fig.4H RA as deposited: \", np.round(h4[:, 0][~np.isnan(h4[:, 0])], 4))\nprint(\"4-AP / control repolarization from Fig4-SuppFig.1C (RA):\", np.round(C[\"rep_post\"] / C[\"rep_pre\"], 4))\nprint(\"Fig.4H AId as deposited:\", np.round(h4[:, 1][~np.isnan(h4[:, 1])], 4))\nprint(\"4-AP / control repolarization from Fig4-SuppFig.1D (AId):\", np.round(D[\"rep_post\"] / D[\"rep_pre\"], 4))\n\"\"\", [\"finding-fig4h-duplicates-fig4d\"])\n\ncode(\"\"\"\nrin = z.t1(\"Input Res\", 40, \"AId\"); tau = z.t1(\"Time Constant\", 40, \"AId\"); cm = z.t1(\"Capacit\", 40, \"AId\")\nprint(pd.DataFrame({\"Rin stored (MOhm)\": rin, \"tau (ms)\": tau.round(2), \"Cm (pF)\": cm.round(1),\n                    \"tau / Cm (MOhm)\": (tau / cm * 1e3).round(1)}).to_string())\nprint(f\"AId 40 C Rin mean {rin.mean():.1f} MOhm as stored; Table 1 gives 129.08 +- 8.81\")\n\"\"\", [\"finding-rin-40c-tenfold\"])\n\ncode(\"\"\"\nr = z.raw(\"Fig.1G\")\nprint(\"Fig.1G header rows and first data row, columns 61 to 70 (beyond the 20 labelled columns):\")\nfor row in r[:3]:\n    print([row[j] if j < len(row) else None for j in range(60, 70)])\n\"\"\", [\"finding-fig1g-stray-cells\"])\n\ncode(\"\"\"\na = z.grid(\"Fig1-SuppFig.1E\", 1, 4)\nfor nm, (c0, c1) in ((\"RA\", (0, 1)), (\"AId\", (2, 3))):\n    d = a[:, c0][~np.isnan(a[:, c0])]\n    resets = int((np.diff(d) < 0).sum())\n    jumps = int((np.diff(d) > 10).sum())\n    print(f\"{nm}: {len(d)} points, no branch or cell column; distance drops {resets} times \"\n          f\"({resets + 1} runs) and jumps by more than 10 um {jumps} times; the legend gives \"\n          f\"{96 if nm == 'RA' else 95} branches\")\n\"\"\", [\"finding-s1e-no-branch-ids\"])\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig6-SuppFig.1B\")\nprint(\"Fig6-SuppFig.1B values (Results: current 8 ms after the A-type peak divided by the peak):\")\nprint(\"RA \", ra.round(3), \"\\\\nAId\", aid.round(3))\nprint(f\"{(np.r_[ra, aid] > 1).sum()} of {len(ra) + len(aid)} values exceed 1\")\n\"\"\", [\"finding-s6-ratio-inverted\"])\n\nmd(\"\"\"\nThe TEA-sensitive current inactivates (Results, paragraph 2 of \"RAPNs have a faster, larger...\"),\nso the current 8 ms after the peak divided by the peak should be below 1. Every deposited value is\n1.03 or more, so the sheet holds the peak divided by the current 8 ms later, the inverse of the\nResults' definition, or a different measure; the README calls it \"the fold change in current from\nthe peak of the A-type component and the current 8 ms after the peak\", which does not say which.\n\"\"\")\n\n# ------------------------------------------------------------------ morphology\nmd(\"\"\"\n## Morphology (Figure 1 and its supplement 1)\n\n### fig1f-soma-area-similar\n\n> RAPNs and AId neurons have similar soma areas (Student's t-test, t = 0.91, 6 cells each).\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig.1F\")\nt, p = z.ttest(ra, aid)\nprint(\"RA soma area (um2):\", ms(ra, 1)); print(\"AId soma area (um2):\", ms(aid, 1))\nprint(f\"Student's t-test RA vs AId: t = {t:.3f}, p = {p:.3f} (paper t = 0.91; absence holds when p >= 0.05)\")\n\"\"\", [\"claim:fig1f-soma-area-similar\"])\n\nmd(\"\"\"\n### fig1g-sholl-aid-more-complex\n\n> Sholl analysis shows greater dendritic complexity in AId neurons than in RAPNs, with AId dendrites\n> restricted to about 200 um from the soma (two-way ANOVA, p = 0.004, F(9, 100) = 2.92, 6 cells\n> each, Tukey post hoc).\n\nThe sheet gives intersections at 20 to 200 um in 20 um steps for 6 cells each, the radii the\ncriterion read from F(9, 100).\n\"\"\")\n\ncode(\"\"\"\na = z.grid(\"Fig.1G\", 2, 20)\nradii = np.arange(20, 201, 20)\ny, g, l = [], [], []\nfor j, rad in enumerate(radii):\n    for reg, c in ((\"RA\", 2 * j), (\"AId\", 2 * j + 1)):\n        y += list(a[:, c]); g += [reg] * len(a); l += [rad] * len(a)\naov = z.two_way_anova(y, g, l)\nprint(aov.round(5).to_string())\nprof = pd.DataFrame({\"RA mean\": a[:, 0::2].mean(0), \"AId mean\": a[:, 1::2].mean(0)}, index=radii).round(2)\ntk = z.tukey_within_levels(y, g, l).assign(level=lambda d: d.level.astype(int)).set_index(\"level\").sort_index()\nprof[\"Tukey p (AId vs RA)\"] = tk[\"p-adj\"].astype(float).round(4)\nprint(prof.to_string())\nprint(f\"AId above RA at {(prof['AId mean'] > prof['RA mean']).sum()} of {len(radii)} radii; \"\n      f\"Tukey p < 0.05 at {list(prof.index[prof['Tukey p (AId vs RA)'] < 0.05])} um\")\nprint(\"Mean AId intersections at 180 and 200 um:\", prof.loc[[180, 200], \"AId mean\"].tolist())\nprint(\"Reading (b), radius main effect: F = %.2f, p = %.3g\" % (aov.loc[\"C(b)\", \"F\"], aov.loc[\"C(b)\", \"p\"]))\n\"\"\", [\"claim:fig1g-sholl-aid-more-complex\"])\n\nmd(\"\"\"\n### fig1h-spine-density\n\n> AId neurons have about twice the spine density of RAPNs on tertiary dendrites (0.9 +- 0.07 against\n> 0.4 +- 0.05 spines/um, Student's t-test, t = 6.29, 6 cells each).\n\nThe sheet holds one density per cell, already averaged over its segments.\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig.1H\")\nt, p = z.ttest(aid, ra)\nprint(\"AId:\", ms(aid), \" RA:\", ms(ra))\nprint(f\"AId within 0.9 +- 0.07: {within(aid.mean(), 0.9, 0.07)}; RA within 0.4 +- 0.05: {within(ra.mean(), 0.4, 0.05)}\")\nprint(f\"Student's t-test AId vs RA: t = {t:.3f}, p = {p:.2g}; ratio of means {aid.mean() / ra.mean():.2f}\")\n\"\"\", [\"claim:fig1h-spine-density\"])\n\nmd(\"\"\"\n### figs1c-shutu-segment-density\n\n> In the ShuTu reconstructions, pooled dendritic segments confirm the roughly twofold higher spine\n> density of AId neurons (Welch's t-test, t = 7.75, p = 3.76e-12, 62 RA and 56 AId segments).\n\nThe sheet holds the segment densities after the Methods' exclusions (62 and 56 values, the\nlegend's counts); the rolling window and exclusions cannot be redone without the reconstructions.\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig1-SuppFig.1C\")\nt, p = z.ttest(aid, ra, equal_var=False)\nprint(\"RA segments:\", ms(ra), \" AId segments:\", ms(aid))\nprint(f\"Welch's t-test AId vs RA: t = {t:.3f}, p = {p:.3g} (paper t = 7.75, p = 3.76e-12)\")\nprint(f\"Ratio AId / RA mean density {aid.mean() / ra.mean():.3f} (criterion 1.5 to 2.5)\")\nts, ps = z.ttest(aid, ra)\nprint(f\"Variant, Student's t-test: t = {ts:.3f}, p = {ps:.3g}\")\n\"\"\", [\"claim:figs1c-shutu-segment-density\"])\n\nmd(\"\"\"\n### figs1d-spine-areas\n\n> AId neurons have a larger proportion of small spines than RAPNs, whose spine area distribution\n> has a longer tail (Kolmogorov-Smirnov, D = 0.19, p = 7.8e-16, 1194 RA and 1824 AId spines).\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig1-SuppFig.1D\")\nks = stats.ks_2samp(ra, aid)\nprint(f\"n = {len(ra)} RA and {len(aid)} AId spines; areas {min(ra.min(), aid.min()):.3f} to {max(ra.max(), aid.max()):.2f} um2\")\nprint(f\"KS two-sample: D = {ks.statistic:.4f}, p = {ks.pvalue:.3g} (paper D = 0.19 +- 0.019, p = 7.8e-16)\")\nprint(f\"Median area RA {np.median(ra):.3f}, AId {np.median(aid):.3f} um2; 95th percentile RA {np.percentile(ra, 95):.2f}, AId {np.percentile(aid, 95):.2f}\")\nfor thr in (0.5, 1.0, 2.0):\n    print(f\"  share of spines below {thr} um2: RA {np.mean(ra < thr):.3f}, AId {np.mean(aid < thr):.3f}\")\n# Where is the largest gap between the two cumulative distributions?\nxs = np.sort(np.r_[ra, aid])\ngap = np.searchsorted(np.sort(aid), xs, \"right\") / len(aid) - np.searchsorted(np.sort(ra), xs, \"right\") / len(ra)\nprint(f\"Largest CDF gap at {xs[np.argmax(gap)]:.3f} um2\")\n# The D that p = 7.8e-16 implies for these sample sizes (asymptotic KS distribution)\nne = len(ra) * len(aid) / (len(ra) + len(aid))\nd_for_p = [d for d in np.arange(0.1, 0.3, 0.0005) if stats.kstwobign.sf(d * np.sqrt(ne)) < 7.8e-16][0]\nprint(f\"For these n, the asymptotic KS p reaches 7.8e-16 at D = {d_for_p:.3f}\")\n\nfig, ax = plt.subplots(figsize=(5, 3))\nbins = np.linspace(0, 8, 81)\nax.hist(ra, bins, density=True, histtype=\"step\", label=\"RA\"); ax.hist(aid, bins, density=True, histtype=\"step\", label=\"AId\")\nax.set_xlabel(\"spine area (um2)\"); ax.set_ylabel(\"density\"); ax.legend()\nprint(f\"Plot range 0 to 8 um2; {np.sum(ra > 8)} RA and {np.sum(aid > 8)} AId spines lie beyond it\")\nplt.show()\n\"\"\", [\"claim:figs1d-spine-areas\"])\n\nmd(\"\"\"\n### figs1e-spine-density-profile\n\n> In the ShuTu reconstructions, spine density along the dendrites is unimodal with distance from the\n> soma in both RAPNs and AId neurons, rising after the mostly aspinous primary dendrite and falling\n> toward distal branches (96 RA and 95 AId branches).\n\nThe sheet holds (distance, density) pairs stacked over all branches with no branch column, so the\nprofile is averaged over all points in 10 um bins (the claim's standard plotting choice). The\ncriterion's rule: low near the soma, a single maximum, then a decline; a second local maximum\nhigher than half the main one makes it not reproduced. What counts as a local maximum of a binned\naverage is not fixed: readings (1) any bin higher than both neighbours, 10 um bins (the rule as\nwritten); (2) the same, over bins holding at least 10% of the points of the fullest bin, so that\nthe sparse distal tail does not count; (3) 20 um bins; (4) peaks with a prominence of at least 10%\nof the main peak (scipy `find_peaks`), 10 um bins.\n\"\"\")\n\ncode(\"\"\"\na = z.grid(\"Fig1-SuppFig.1E\", 1, 4)\nres = []\nfig, ax = plt.subplots(figsize=(6, 3))\nfor nm, (c0, c1) in ((\"RA\", (0, 1)), (\"AId\", (2, 3))):\n    br = z.split_branches(a[:, c0], a[:, c1])\n    for reading, width, min_frac, prom in ((\"1 any max, 10 um\", 10, 0, None), (\"2 dense bins, 10 um\", 10, 0.1, None),\n                                           (\"3 any max, 20 um\", 20, 0, None), (\"4 prominence 10%, 10 um\", 10, 0, 0.1)):\n        p = z.binned_profile(br, width)\n        p = p[p.n_points >= min_frac * p.n_points.max()].reset_index(drop=True)\n        y = p[\"mean\"].values\n        main = int(np.nanargmax(y))\n        if prom is None:\n            peaks = z.local_maxima(y)\n        else:\n            peaks = list(signal.find_peaks(np.r_[0, y, 0], prominence=prom * y[main])[0] - 1)\n        second = [k for k in peaks if k != main and y[k] > 0.5 * y[main]]\n        res.append(dict(type=nm, reading=reading, bins=len(y), peak_at_um=p.lo[main], peak=round(y[main], 3),\n                        first_bin=round(y[0], 3), last_bin=round(y[-1], 3),\n                        other_maxima_um=[float(p.lo[k]) for k in peaks if k != main],\n                        over_half_main=[(float(p.lo[k]), round(y[k], 3)) for k in second],\n                        unimodal=(len(second) == 0 and y[0] < 0.5 * y[main] and y[-1] < 0.5 * y[main])))\n    p10 = z.binned_profile(br, 10)\n    ax.plot(p10.lo + 5, p10[\"mean\"], label=nm)\n    print(f\"{nm}: {len(br)} runs of increasing distance; 10 um profile:\")\n    print(p10[[\"lo\", \"mean\", \"n_points\"]].round(3).T.to_string(header=False))\nax.set_xlabel(\"distance from soma (um)\"); ax.set_ylabel(\"spines/um\"); ax.legend()\nplt.show()\nprint(pd.DataFrame(res).to_string(index=False))\n\"\"\", [\"claim:figs1e-spine-density-profile\"])\n\nmd(\"\"\"\n### supp1-shutu-surface-areas\n\nBlocked, data missing. The surface areas and volumes come from the ShuTu reconstructions (SWC\nfiles, soma masks), and the dataset holds none of them; the only source of the per-cell values is\nthe paper's own Supplementary file 1, which is the paper, not data. Not tested.\n\n### cm-surface-area-similar\n\n> Surface area estimated from membrane capacitance does not differ between RAPNs and AId neurons\n> (11 563.6 +- 2277.5 against 7578.6 +- 1564.7 um2, Student's t-test, t = 1.331, p = 0.2), and\n> approximates the shrinkage-adjusted ShuTu totals (8207.5 against 9031.9 um2).\n\nArea per cell is Cm at 24 C over 1 uF/cm2 (the criterion's reading: 1 pF per 100 um2). The ShuTu\ntotals cannot be computed from the dataset (no reconstructions).\n\"\"\")\n\ncode(\"\"\"\narea = {reg: z.t1(\"Capacit\", 24, reg).values * 100 for reg in (\"RA\", \"AId\")}  # pF -> um2 at 1 uF/cm2\nt, p = z.ttest(area[\"RA\"], area[\"AId\"])\nfor reg, target, tol in ((\"RA\", 11563.6, 2277.5), (\"AId\", 7578.6, 1564.7)):\n    m, s = z.mean_sem(area[reg])\n    print(f\"{reg}: {m:.1f} +- {s:.1f} um2 (n={len(area[reg])}); within {target} +- {tol}: {within(m, target, tol)}\")\nprint(f\"Student's t-test: t = {t:.3f}, p = {p:.3f} (paper t = 1.331, p = 0.2)\")\n\"\"\", [\"claim:cm-surface-area-similar\"])\n\nnbf.write(nbf.v4.new_notebook(cells=CELLS), \"/tmp/claude/part1.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb_part1.py (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/zemel-2023/zemel.py",
 "old_string": "def grid(sheet, header_rows, ncols=None):",
 "new_string": "def header_rows(sheet):\n    \"\"\"Number of leading rows holding text (labels) and no numbers.\"\"\"\n    n = 0\n    for r in raw(sheet):\n        vals = [v for v in r if v is not None and v != \"null\"]\n        if vals and all(isinstance(v, str) for v in vals):\n            n += 1\n        else:\n            break\n    return n\n\n\ndef grid(sheet, header_rows, ncols=None):"
}
```

```
The file entries/zemel-2023/zemel.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python3 - <<'E'
s=open('build_nb_part1.py').read()
old='''    a = z.grid(name, 2 if name.startswith(("Fig.3", "Fig.5", "Fig.8B", "Fig.8D", "Fig5-SuppFig.2", "Fig4-SuppFig", "Fig. 6B", "Fig.8A", "Fig.8C", "Fig.1G")) else 1)'''
new='''    a = z.grid(name, z.header_rows(name))'''
assert old in s; s=s.replace(old,new); open('build_nb_part1.py','w').write(s)
E
cd entries/zemel-2023 && . $TMPDIR/v/bin/activate && python -c "
import zemel as z
print({n:z.header_rows(n) for n in z.sheet_names()})"
```

```
{'Fig.1F': 1, 'Fig.1G': 1, 'Fig.1H': 1, 'Fig. 2D': 1, 'Fig.2E': 1, 'Fig.2G': 1, 'Fig.2H': 1, 'Fig.3B': 2, 'Fig.3D': 2, 'Fig.4C': 1, 'Fig.4D': 1, 'Fig.4G': 1, 'Fig.4H': 1, 'Fig.5A': 2, 'Fig.5B': 2, 'Fig.5C': 2, 'Fig.5D': 2, 'Fig. 6B': 2, 'Fig.6C': 1, 'Fig.6E': 1, 'Fig.6F': 1, 'Fig.6H': 1, 'Fig. 6I': 1, 'Fig. 6J': 1, 'Fig.7B': 1, 'Fig.7C': 1, 'Fig.8A': 2, 'Fig.8B': 2, 'Fig.8C': 2, 'Fig.8D': 2, 'Fig1-SuppFig.1C': 1, 'Fig1-SuppFig.1D': 1, 'Fig1-SuppFig.1E': 1, 'Fig4-SuppFig.1A': 2, 'Fig4-SuppFig.1B': 2, 'Fig4-SuppFig.1C': 2, 'Fig4-SuppFig.1D': 2, 'Fig5-SuppFig.1B': 1, 'Fig5-SuppFig.1C': 1, 'Fig5-SuppFig.1E': 1, 'Fig5-SuppFig.1F': 1, 'Fig4-SuppFig.2A': 2, 'Fig4-SuppFig.2B': 2, 'Fig4-SuppFig.2C': 2, 'Fig4-SuppFig.2D': 2, 'Fig4-SuppFig.2E': 2, 'Fig4-SuppFig.2F': 2, 'Fig5-SuppFig.2A': 2, 'Fig5-SuppFig.2B': 2, 'Fig5-SuppFig.2C': 2, 'Fig5-SuppFig.2D': 2, 'Fig5-SuppFig.2E': 2, 'Fig5-SuppFig.2F': 2, 'Fig6-SuppFig.1B': 1, 'Table1': 3}
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/zemel-2023/zemel.py",
 "old_string": "    if v is None or v == \"null\":\n        return np.nan",
 "new_string": "    if v is None or isinstance(v, str):  # \"null\" (README) or a label\n        return np.nan"
}
```

```
The file entries/zemel-2023/zemel.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python3 - <<'E'
s=open('build_nb_part1.py').read()
s=s.replace('nbf.write(nbf.v4.new_notebook(cells=CELLS), "/tmp/claude/part1.ipynb")\n','')
open('build_nb_part1.py','w').write(s)
E
tail -3 build_nb_part1.py
```

```
print(f"Student's t-test: t = {t:.3f}, p = {p:.3f} (paper t = 1.331, p = 0.2)")
""", ["claim:cm-surface-area-similar"])
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb_part2.py",
 "content": "\"\"\"Part 2: Table 1, Figures 2 and 3.\"\"\"\nexec(open(\"/tmp/claude/build_nb_part1.py\").read())\n\nmd(\"\"\"\n## Passive and spontaneous spike properties (Table 1, Figure 2)\n\n### table1-passive-minor-differences\n\n> Passive properties differ little between RAPNs and AId neurons. At 24 C membrane time constant,\n> capacitance and input resistance do not differ; at 40 C RAPNs have a longer time constant\n> (p = 0.01) and higher input resistance (p = 0.004), and capacitance does not differ.\n\nThe per-cell tau, Cm and Rin are deposited; the fits cannot be redone without traces.\n\"\"\")\n\ncode(\"\"\"\nexpected = {(\"Time Constant\", 24): (17.4, 1.9, 15.2, 2.3, \"ns\"), (\"Time Constant\", 40): (17.2, 1.36, 13.3, 0.6, \"sig\"),\n            (\"Capacit\", 24): (115.4, 22.77, 75.8, 15.65, \"ns\"), (\"Capacit\", 40): (96.1, 7.39, 106.8, 7.44, \"ns\"),\n            (\"Input Res\", 24): (176.6, 22.11, 209.2, 13.03, \"ns\"), (\"Input Res\", 40): (185.2, 15.02, 129.08, 8.81, \"sig\")}\nrows = []\nfor (var, temp), (m_ra, s_ra, m_aid, s_aid, want) in expected.items():\n    ra, aid = z.t1(var, temp, \"RA\").values, z.t1(var, temp, \"AId\").values\n    t, p = z.ttest(ra, aid)\n    rows.append(dict(var=var, temp=temp, n_ra=len(ra), n_aid=len(aid), ra=round(ra.mean(), 2), ra_sem=round(z.mean_sem(ra)[1], 2),\n                     ra_ok=within(ra.mean(), m_ra, s_ra), aid=round(aid.mean(), 2), aid_sem=round(z.mean_sem(aid)[1], 2),\n                     aid_ok=within(aid.mean(), m_aid, s_aid), t=round(t, 4), p=round(p, 4), paper=want,\n                     same_side=(p < 0.05) == (want == \"sig\")))\ntab = pd.DataFrame(rows)\nprint(tab.to_string(index=False))\nprint(\"All six tests on the paper's side of 0.05:\", tab.same_side.all(), \"; all means within SEM:\", (tab.ra_ok & tab.aid_ok).all())\n\n# Variant: the two AId 40 C input resistances replaced by tau / Cm (92.5 and 77.3 MOhm; finding cell above)\nrin = z.t1(\"Input Res\", 40, \"AId\").copy()\nimplied = z.t1(\"Time Constant\", 40, \"AId\") / z.t1(\"Capacit\", 40, \"AId\") * 1e3\nfixed = rin.where((rin / implied).round(1) != 10.0, implied)\nt, p = z.ttest(z.t1(\"Input Res\", 40, \"RA\").values, fixed.values)\nprint(f\"Variant, AId 40 C Rin with the two tenfold values replaced by tau/Cm: {ms(fixed.values, 2)}, t = {t:.3f}, p = {p:.4f} (paper t = 3.280, p = 0.004)\")\nt, p = z.ttest(z.t1(\"Input Res\", 40, \"RA\").values, rin.drop([0, 1]).values)\nprint(f\"Variant, the two cells left out: AId {ms(rin.drop([0, 1]).values, 2)}, t = {t:.3f}, p = {p:.4f}\")\n\"\"\", [\"claim:table1-passive-minor-differences\"])\n\nmd(\"\"\"\n### fig2dg-halfwidth\n\n> Spontaneous APs of AId neurons are about twice as broad as those of RAPNs, at 24 C (1.23 +- 0.05\n> against 0.57 +- 0.02 ms, Mann-Whitney U = 11, p = 2.4e-13) and at 40 C (0.32 +- 0.01 against 0.16\n> +- 0.01 ms, Student's t = 11.33, p = 1.2e-10).\n\"\"\")\n\ncode(\"\"\"\nfor temp, sheet in ((24, \"Fig. 2D\"), (40, \"Fig.2G\")):\n    ra, aid = z.two_groups(sheet)\n    u, pu = z.mwu(ra, aid); t, pt = z.ttest(aid, ra)\n    print(f\"{temp} C: RA {ms(ra)}, AId {ms(aid)}; ratio AId/RA {aid.mean() / ra.mean():.3f}\")\n    print(f\"   Mann-Whitney U = {u:.0f}, p = {pu:.3g}; Student's t = {t:.3f}, p = {pt:.3g}\")\n\"\"\", [\"claim:fig2dg-halfwidth\"])\n\nmd(\"\"\"\n### fig2eh-max-repolarization\n\n> The maximum repolarization rate is higher in RAPNs than in AId neurons, at 24 C (181.9 +- 7.8\n> against 64.5 +- 3.7 V/s, reported as 76% larger; Mann-Whitney U = 14, p = 3.1e-13) and at 40 C\n> (764.7 +- 92.4 against 482.3 +- 52.8 V/s, 37% greater; Student's t = 2.50, p = 0.02).\n\"\"\")\n\ncode(\"\"\"\nfor temp, sheet in ((24, \"Fig.2E\"), (40, \"Fig.2H\")):\n    ra, aid = z.two_groups(sheet)\n    u, pu = z.mwu(ra, aid); t, pt = z.ttest(ra, aid)\n    a_ = 100 * (ra.mean() - aid.mean()) / ra.mean(); b_ = 100 * (ra.mean() - aid.mean()) / aid.mean()\n    print(f\"{temp} C: RA {ms(ra, 1)}, AId {ms(aid, 1)}\")\n    print(f\"   Mann-Whitney U = {u:.0f}, p = {pu:.3g}; Student's t = {t:.3f}, p = {pt:.3g}\")\n    print(f\"   % larger: (a) (RA-AId)/RA = {a_:.1f}%, (b) (RA-AId)/AId = {b_:.1f}%\")\n\"\"\", [\"claim:fig2eh-max-repolarization\"])\n\nmd(\"\"\"\n### fig2-max-depolarization\n\n> The maximum depolarization rate is only modestly larger in RAPNs at 24 C (658.4 +- 26.5 against\n> 477.1 +- 24.6 V/s, reported as 29% larger; t = 4.988, p = 4.0e-6) and does not differ at 40 C\n> (t = 0.4644, p = 0.6).\n\"\"\")\n\ncode(\"\"\"\nfor temp, exp in ((24, (658.4, 26.53, 477.1, 24.59)), (40, (1288.5, 67.11, 1339.4, 85.34))):\n    ra, aid = z.t1(\"Max Depol\", temp, \"RA\").values, z.t1(\"Max Depol\", temp, \"AId\").values\n    t, p = z.ttest(ra, aid)\n    print(f\"{temp} C: RA {ms(ra, 1)} (within {exp[0]} +- {exp[1]}: {within(ra.mean(), *exp[:2])}), \"\n          f\"AId {ms(aid, 1)} (within {exp[2]} +- {exp[3]}: {within(aid.mean(), *exp[2:])}); t = {t:.4f}, p = {p:.3g}\")\n    print(f\"   % larger: (a) {100 * (ra.mean() - aid.mean()) / ra.mean():.1f}%, (b) {100 * (ra.mean() - aid.mean()) / aid.mean():.1f}%\")\n\"\"\", [\"claim:fig2-max-depolarization\"])\n\nmd(\"\"\"\n### table1-shared-spike-properties\n\n> RAPNs and AId neurons share similar AP threshold, amplitude, peak and after-hyperpolarization at\n> both temperatures.\n\"\"\")\n\ncode(\"\"\"\nexp = {(\"Thresh\", 24): (-55.3, 0.66, -53.7, 0.62), (\"Thresh\", 40): (-52.0, 1.0, -52.7, 1.71),\n       (\"Amp\", 24): (92.8, 1.53, 89.0, 1.39), (\"Amp\", 40): (96.3, 3.57, 102.8, 3.28),\n       (\"Peak\", 24): (37.4, 0.96, 35.5, 1.19), (\"Peak\", 40): (44.5, 2.87, 50.3, 2.09),\n       (\"AHP\", 24): (-71.9, 0.53, -68.4, 0.67), (\"AHP\", 40): (-65.7, 0.92, -69.2, 0.61)}\nrows = []\nfor (var, temp), (mr, sr, ma, sa) in exp.items():\n    ra, aid = z.t1(var, temp, \"RA\").values, z.t1(var, temp, \"AId\").values\n    t, p = z.ttest(ra, aid)\n    rows.append(dict(var=var, temp=temp, n=f\"{len(ra)}/{len(aid)}\", ra=round(ra.mean(), 2), ra_ok=within(ra.mean(), mr, sr),\n                     aid=round(aid.mean(), 2), aid_ok=within(aid.mean(), ma, sa), diff=round(ra.mean() - aid.mean(), 2),\n                     t=round(t, 4), p=round(p, 5), similar=p >= 0.05))\nprint(pd.DataFrame(rows).to_string(index=False))\n\"\"\", [\"claim:table1-shared-spike-properties\"])\n\nmd(\"\"\"\n### table1-spontaneous-rate\n\n> Spontaneous firing rates are similar at 24 C (13.6 +- 1.71 against 12.9 +- 1.14 Hz, p = 0.7) but\n> higher in RAPNs at 40 C (41 +- 6.70 against 13.2 +- 2.47 Hz, Mann-Whitney U = 14, p = 0.0002).\n\n`AP#` is spikes in the 1 s sweep without injected current (it equals the 0 pA column of Fig. 3B and\n3D). At 40 C there are 12 AId values (Table 1, N = 11); the twelfth AId cell (last row) has no spike\nproperties, so leaving it out is shown as the reading with 11.\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.t1(\"AP#\", 24, \"RA\").values, z.t1(\"AP#\", 24, \"AId\").values\nt, p = z.ttest(ra, aid)\nprint(f\"24 C: RA {ms(ra, 2)}, AId {ms(aid, 2)}; Student's t = {t:.4f}, p = {p:.3f}\")\nra4, aid4 = z.t1(\"AP#\", 40, \"RA\"), z.t1(\"AP#\", 40, \"AId\")\nfor label, a_ in ((\"all 12 AId\", aid4.values), (\"11 AId with spike properties\", aid4[aid4.index.isin(z.t1('HW', 40, 'AId').index)].values)):\n    u, pu = z.mwu(ra4.values, a_)\n    print(f\"40 C, {label}: RA {ms(ra4.values, 2)}, AId {ms(a_, 2)}; Mann-Whitney U = {u:.1f}, p = {pu:.3g}\")\n\"\"\", [\"claim:table1-spontaneous-rate\"])\n\nmd(\"\"\"\n## Evoked firing (Figure 3)\n\n### fig3bd-evoked-rate\n\n> AId neurons fire at lower evoked rates than RAPNs across injected currents, at 24 C (two-way\n> ANOVA, p = 5.5e-22, F(5, 438) = 24.76) and at 40 C (p = 3.9e-7, F(5, 138) = 8.69).\n\nThe sheets give spikes in each 1 s step at 0 to 500 pA in 100 pA steps (the levels the criterion's\nopen detail D left to the deposit).\n\"\"\")\n\ncode(\"\"\"\nfi = {}\nfor temp, sheet in ((24, \"Fig.3B\"), (40, \"Fig.3D\")):\n    ra, aid = z.fi_by_group(sheet); fi[temp] = (ra, aid)\n    y = list(ra.ravel()) + list(aid.ravel()); g = [\"RA\"] * ra.size + [\"AId\"] * aid.size\n    l = list(np.tile(z.CURRENTS, len(ra))) + list(np.tile(z.CURRENTS, len(aid)))\n    aov = z.two_way_anova(y, g, l)\n    print(f\"--- {temp} C, {len(ra)} RA and {len(aid)} AId cells, spikes/s in {ra.min():.0f} to {max(ra.max(), aid.max()):.0f}\")\n    print(aov.round(6).to_string())\n    tk = z.tukey_within_levels(y, g, l).assign(level=lambda d: d.level.astype(int)).set_index(\"level\").sort_index()\n    print(pd.DataFrame({\"RA mean\": ra.mean(0).round(1), \"AId mean\": aid.mean(0).round(1),\n                        \"Tukey p\": tk[\"p-adj\"].astype(float).values}, index=z.CURRENTS).to_string())\n\"\"\", [\"claim:fig3bd-evoked-rate\"])\n\ncode(\"\"\"\n# Cells whose count falls at high current (depolarization block or a recording problem), as deposited\nfor temp in (24, 40):\n    for reg, arr in zip((\"RA\", \"AId\"), fi[temp]):\n        drop = [i for i in range(len(arr)) if arr[i, -1] < 0.6 * arr[i].max()]\n        print(f\"{temp} C {reg}: {len(drop)} cells with the +500 pA count below 60% of their maximum: rows {drop}\")\n\"\"\", [\"claim:fig3bd-evoked-rate\"])\n\nmd(\"\"\"\n### fig3-instantaneous-steady-state\n\nBlocked, data missing. Instantaneous and steady-state frequencies need the first and last\ninterspike intervals of each step; the dataset holds only spike counts per step, no spike times or\ntraces.\n\n### fig3-temperature-raises-rate\n\n> Evoked firing rates are higher at physiological temperature than at room temperature in both\n> regions.\n\"\"\")\n\ncode(\"\"\"\nd = pd.DataFrame({\"RA 24 C\": fi[24][0].mean(0), \"RA 40 C\": fi[40][0].mean(0),\n                  \"AId 24 C\": fi[24][1].mean(0), \"AId 40 C\": fi[40][1].mean(0)}, index=z.CURRENTS).round(1)\nd[\"RA 40 > 24\"] = d[\"RA 40 C\"] > d[\"RA 24 C\"]; d[\"AId 40 > 24\"] = d[\"AId 40 C\"] > d[\"AId 24 C\"]\nprint(d.to_string())\nfor reg, k in ((\"RA\", 0), (\"AId\", 1)):\n    ps = [stats.mannwhitneyu(fi[40][k][:, j], fi[24][k][:, j]).pvalue for j in range(6)]\n    print(f\"{reg}: Mann-Whitney 40 vs 24 C per level (a variant, not the paper's): \" + \", \".join(f\"{c} pA p={p:.2g}\" for c, p in zip(z.CURRENTS, ps)))\n\"\"\", [\"claim:fig3-temperature-raises-rate\"])\n"
}
```

```
File created successfully at: /tmp/claude/build_nb_part2.py (file state is current in your context — no need to Read it back)
```

**Agent**

Part 2 (Table 1, Figures 2 and 3) is drafted. Now part 3, covering Figures 4 to 8.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb_part3.py",
 "content": "\"\"\"Part 3: Figures 4 to 8.\"\"\"\nexec(open(\"/tmp/claude/build_nb_part2.py\").read())\n\nmd(\"\"\"\n## Kv3 blockers on spontaneous spikes (Figure 4 and its supplements)\n\nThe before/after sheets (Fig4-SuppFig.1A to D) hold each cell's half-width and maximum\nrepolarization rate before and after about 3 min of drug (Methods, Pharmacological compounds); the\nFig.4C, D, G and H sheets hold the post/pre ratios. Percent changes follow open detail B of the\nclaims file: (a) the mean over cells of each cell's percent change (main), (b) the change of the\ngroup means.\n\"\"\")\n\ncode(\"\"\"\npairs = {k: z.paired_cols(s) for k, s in ((\"TEA RA\", \"Fig4-SuppFig.1A\"), (\"TEA AId\", \"Fig4-SuppFig.1B\"),\n                                          (\"4AP RA\", \"Fig4-SuppFig.1C\"), (\"4AP AId\", \"Fig4-SuppFig.1D\"))}\nrows = []\nfor k, p in pairs.items():\n    for m in (\"hw\", \"rep\"):\n        pre, post = p[f\"{m}_pre\"], p[f\"{m}_post\"]\n        pc = z.pct_change(pre, post)\n        rows.append(dict(group=k, measure=m, n=len(pre), pre=f\"{pre.mean():.3f} +- {z.mean_sem(pre)[1]:.3f}\",\n                         post=f\"{post.mean():.3f} +- {z.mean_sem(post)[1]:.3f}\", pct_a=round(pc[\"a\"], 1),\n                         pct_a_sem=round(pc[\"a_sem\"], 1), pct_b=round(pc[\"b\"], 1)))\nprint(pd.DataFrame(rows).to_string(index=False))\n# Ratio sheets against the before/after sheets\nfor sheet, a_, b_, m in ((\"Fig.4C\", \"TEA RA\", \"TEA AId\", \"hw\"), (\"Fig.4D\", \"TEA RA\", \"TEA AId\", \"rep\"),\n                         (\"Fig.4G\", \"4AP RA\", \"4AP AId\", \"hw\"), (\"Fig.4H\", \"4AP RA\", \"4AP AId\", \"rep\")):\n    ra, aid = z.two_groups(sheet)\n    rr = pairs[a_][f\"{m}_post\"] / pairs[a_][f\"{m}_pre\"]; ra2 = pairs[b_][f\"{m}_post\"] / pairs[b_][f\"{m}_pre\"]\n    ok = len(ra) == len(rr) and np.allclose(ra, rr, atol=1e-3) and len(aid) == len(ra2) and np.allclose(aid, ra2, atol=1e-3)\n    print(f\"{sheet}: {len(ra)} RA and {len(aid)} AId ratios; equal to post/pre of the supplement sheets: {ok}\")\n\"\"\")\n\nmd(\"\"\"\n### fig4c-tea-halfwidth\n\n> 500 uM TEA broadens spontaneous APs more in RAPNs (0.53 +- 0.01 to 0.92 +- 0.04 ms, 77% change)\n> than in AId neurons (1.24 +- 0.06 to 1.71 +- 0.15 ms, 36%; Student's t-test on fold changes, t =\n> 4.184, 6 RAPNs and 5 AId).\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig.4C\")\nt, p = z.ttest(ra, aid)\nprint(f\"Fold change RA {ms(ra)}, AId {ms(aid)}; Student's t = {t:.3f}, p = {p:.3g}\")\nfor k, targets in ((\"TEA RA\", (0.53, 0.01, 0.92, 0.04, 77, 7.7)), (\"TEA AId\", (1.24, 0.06, 1.71, 0.15, 36, 3.6))):\n    pre, post = pairs[k][\"hw_pre\"], pairs[k][\"hw_post\"]; pc = z.pct_change(pre, post)\n    print(f\"{k}: pre {pre.mean():.3f} (ok {within(pre.mean(), *targets[0:2])}), post {post.mean():.3f} (ok {within(post.mean(), *targets[2:4])}), \"\n          f\"% change (a) {pc['a']:.1f} (ok {within(pc['a'], *targets[4:6])}), (b) {pc['b']:.1f} (ok {within(pc['b'], *targets[4:6])})\")\n\"\"\", [\"claim:fig4c-tea-halfwidth\"])\n\nmd(\"\"\"\n### fig4d-tea-repolarization\n\n> TEA reduces the maximum repolarization rate more in RAPNs (196.8 +- 7.7 to 101.8 +- 8.0 V/s, 49%\n> change) than in AId neurons (51.6 +- 2.5 to 39.5 +- 5.1 V/s, 24%; Student's t-test on fold\n> changes, t = 3.782).\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig.4D\")\nt, p = z.ttest(ra, aid)\nprint(f\"Fold change RA {ms(ra)}, AId {ms(aid)}; Student's t = {t:.3f}, p = {p:.3g} (RA decrease larger when RA fold is smaller)\")\nfor k, targets in ((\"TEA RA\", (196.8, 7.7, 101.8, 8.0, 49, 4.9)), (\"TEA AId\", (51.6, 2.5, 39.5, 5.1, 24, 2.4))):\n    pre, post = pairs[k][\"rep_pre\"], pairs[k][\"rep_post\"]; pc = z.pct_change(pre, post)\n    print(f\"{k}: pre {pre.mean():.1f} (ok {within(pre.mean(), *targets[0:2])}), post {post.mean():.1f} (ok {within(post.mean(), *targets[2:4])}), \"\n          f\"% decrease (a) {-pc['a']:.1f} (ok {within(-pc['a'], *targets[4:6])}), (b) {-pc['b']:.1f} (ok {within(-pc['b'], *targets[4:6])})\")\n\"\"\", [\"claim:fig4d-tea-repolarization\"])\n\nmd(\"\"\"\n### fig4g-4ap-halfwidth\n\n> 100 uM 4-AP broadens spontaneous APs more in RAPNs (0.53 +- 0.04 to 0.98 +- 0.04 ms, 93% change)\n> than in AId neurons (1.10 +- 0.05 to 1.49 +- 0.13 ms, 36%; Student's t-test on fold changes, t =\n> 2.759, 7 RAPNs and 6 AId).\n\nThe deposit has 8 RAPNs in both Fig.4G and Fig4-SuppFig.1C. Reading (b) uses all 8. Reading (a), 7\nRAPNs, cannot name the cell left out (no identifiers), so each of the eight ways of leaving one out\nis shown.\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig.4G\")\npre, post = pairs[\"4AP RA\"][\"hw_pre\"], pairs[\"4AP RA\"][\"hw_post\"]\nt, p = z.ttest(ra, aid)\npc = z.pct_change(pre, post)\nprint(f\"(b) 8 RA: fold RA {ms(ra)}, AId {ms(aid)}; t = {t:.3f}, p = {p:.3g}; RA {pre.mean():.3f} -> {post.mean():.3f} ms, \"\n      f\"% (a) {pc['a']:.1f}, (b) {pc['b']:.1f}\")\npa = z.pct_change(pairs[\"4AP AId\"][\"hw_pre\"], pairs[\"4AP AId\"][\"hw_post\"])\nprint(f\"AId {pairs['4AP AId']['hw_pre'].mean():.3f} -> {pairs['4AP AId']['hw_post'].mean():.3f} ms, % (a) {pa['a']:.1f}, (b) {pa['b']:.1f}\")\nrows = []\nfor i in range(len(ra)):\n    m = np.arange(len(ra)) != i\n    t7, p7 = z.ttest(ra[m], aid); pc7 = z.pct_change(pre[m], post[m])\n    rows.append(dict(left_out=i, t=round(t7, 3), p=round(p7, 4), pre=round(pre[m].mean(), 3), post=round(post[m].mean(), 3),\n                     pct_a=round(pc7[\"a\"], 1), pre_ok=within(pre[m].mean(), 0.53, 0.04), post_ok=within(post[m].mean(), 0.98, 0.04),\n                     pct_ok=within(pc7[\"a\"], 93, 9.3)))\nprint(\"(a) 7 RA, each cell left out in turn:\"); print(pd.DataFrame(rows).to_string(index=False))\n\"\"\", [\"claim:fig4g-4ap-halfwidth\"])\n\nmd(\"\"\"\n### fig4h-4ap-repolarization\n\n> 4-AP reduces the maximum repolarization rate more in RAPNs (185.9 +- 21.7 to 109.9 +- 3.4 V/s, 35%\n> change) than in AId neurons (66.3 +- 3.3 to 61.9 +- 7.0 V/s, 8%; Student's t-test on fold\n> changes, t = 2.499).\n\nThe Fig.4H sheet repeats the TEA ratios of Fig.4D (finding cell above), so the 4-AP ratios are\ncomputed from the before/after values of Fig4-SuppFig.1C and D. The test on the sheet as deposited\nis shown as well.\n\"\"\")\n\ncode(\"\"\"\npre, post = pairs[\"4AP RA\"][\"rep_pre\"], pairs[\"4AP RA\"][\"rep_post\"]\napre, apost = pairs[\"4AP AId\"][\"rep_pre\"], pairs[\"4AP AId\"][\"rep_post\"]\nra, aid = post / pre, apost / apre\nt, p = z.ttest(ra, aid)\npc, pa = z.pct_change(pre, post), z.pct_change(apre, apost)\nprint(f\"(b) 8 RA from Fig4-SuppFig.1C/D: fold RA {ms(ra)}, AId {ms(aid)}; t = {t:.3f}, p = {p:.3g}\")\nprint(f\"RA {pre.mean():.1f} +- {z.mean_sem(pre)[1]:.1f} -> {post.mean():.1f} +- {z.mean_sem(post)[1]:.1f} V/s, % decrease (a) {-pc['a']:.1f}, (b) {-pc['b']:.1f}\")\nprint(f\"AId {apre.mean():.1f} +- {z.mean_sem(apre)[1]:.1f} -> {apost.mean():.1f} +- {z.mean_sem(apost)[1]:.1f} V/s, % decrease (a) {-pa['a']:.1f}, (b) {-pa['b']:.1f}\")\nrows = []\nfor i in range(len(ra)):\n    m = np.arange(len(ra)) != i\n    t7, p7 = z.ttest(ra[m], aid); pc7 = z.pct_change(pre[m], post[m])\n    rows.append(dict(left_out=i, t=round(t7, 3), p=round(p7, 4), pre=round(pre[m].mean(), 1), post=round(post[m].mean(), 1),\n                     pct_dec_a=round(-pc7[\"a\"], 1), pre_ok=within(pre[m].mean(), 185.9, 21.7), post_ok=within(post[m].mean(), 109.9, 3.4),\n                     pct_ok=within(-pc7[\"a\"], 35, 3.5)))\nprint(\"(a) 7 RA, each cell left out in turn:\"); print(pd.DataFrame(rows).to_string(index=False))\ndr, da = z.two_groups(\"Fig.4H\")\nt, p = z.ttest(dr, da)\nprint(f\"Fig.4H sheet as deposited: RA {ms(dr)}, AId {ms(da)}; t = {t:.3f}, p = {p:.3g}\")\n\"\"\", [\"claim:fig4h-4ap-repolarization\"])\n\nmd(\"\"\"\n### figs4-1-paired-broadening\n\n> Within cells, TEA and 4-AP both broaden spontaneous APs in RAPNs and in AId neurons (paired\n> t-tests on half-width, TEA RAPN t = 10.90, AId t = 4.51; 4-AP RAPN t = 8.06, AId t = 3.38); the\n> paired tests on maximum repolarization rate give TEA RAPN t = 20.28, AId t = 4.26, and 4-AP RAPN\n> t = 3.28, AId t = 1.03.\n\"\"\")\n\ncode(\"\"\"\nprinted = {(\"TEA RA\", \"hw\"): 10.90, (\"TEA AId\", \"hw\"): 4.51, (\"4AP RA\", \"hw\"): 8.06, (\"4AP AId\", \"hw\"): 3.38,\n           (\"TEA RA\", \"rep\"): 20.28, (\"TEA AId\", \"rep\"): 4.26, (\"4AP RA\", \"rep\"): 3.28, (\"4AP AId\", \"rep\"): 1.03}\nrows = []\nfor (k, m), tp in printed.items():\n    t, p = z.paired(pairs[k][f\"{m}_pre\"], pairs[k][f\"{m}_post\"])\n    rows.append(dict(group=k, measure=m, n=len(pairs[k][\"hw_pre\"]), t=round(t, 3), paper_t=tp, p=round(p, 5),\n                     post_minus_pre=round((pairs[k][f\"{m}_post\"] - pairs[k][f\"{m}_pre\"]).mean(), 3)))\nprint(pd.DataFrame(rows).to_string(index=False))\n\"\"\", [\"claim:figs4-1-paired-broadening\"])\n\nmd(\"\"\"\n### figs4-2-other-blockers-no-effect\n\n> Selective blockers of Kv1 (100 nM alpha-dendrotoxin), Kv7 (30 uM XE991) and BK (100 nM\n> iberiotoxin) channels have no significant effect on spontaneous AP half-width or maximum\n> repolarization rate in RAPNs or AId neurons.\n\"\"\")\n\ncode(\"\"\"\nprinted = {\"Fig4-SuppFig.2A\": (\"DTX\", \"RA\", 1.34, 0.05), \"Fig4-SuppFig.2B\": (\"DTX\", \"AId\", 0.38, 2.17),\n           \"Fig4-SuppFig.2C\": (\"XE991\", \"RA\", 2.16, 0.09), \"Fig4-SuppFig.2D\": (\"XE991\", \"AId\", 0.14, 0.144),\n           \"Fig4-SuppFig.2E\": (\"Ibx\", \"RA\", 0.91, 0.26), \"Fig4-SuppFig.2F\": (\"Ibx\", \"AId\", 0.86, 0.49)}\nrows = []\nfor sheet, (drug, reg, t_hw, t_rep) in printed.items():\n    p = z.paired_cols(sheet)\n    for m, tp in ((\"hw\", t_hw), (\"rep\", t_rep)):\n        t, pv = z.paired(p[f\"{m}_pre\"], p[f\"{m}_post\"]); pc = z.pct_change(p[f\"{m}_pre\"], p[f\"{m}_post\"])\n        rows.append(dict(drug=drug, cell=reg, measure=m, n=len(p[\"hw_pre\"]), t=round(t, 3), paper_t=tp, p=round(pv, 4),\n                         pct_change_a=round(pc[\"a\"], 1), no_effect=pv >= 0.05))\ntab = pd.DataFrame(rows); print(tab.to_string(index=False))\nprint(f\"{tab.no_effect.sum()} of {len(tab)} tests with p >= 0.05\")\n\"\"\", [\"claim:figs4-2-other-blockers-no-effect\"])\n\n# ------------------------------------------------------------------ Figure 5\nmd(\"\"\"\n## Blockers on evoked firing (Figure 5 and its supplements)\n\nEach sheet gives spikes in the 1 s step at 0 to 500 pA before and with the drug, per cell. The\nrepeated measures two-way ANOVA (drug by current) is run with each term given with and without the\nGreenhouse-Geisser correction (open detail C). The term whose degrees of freedom match the legend\nis the one judged; where the legend's degrees of freedom are fractional the corrected p is used,\nwhere they are whole numbers the uncorrected one.\n\"\"\")\n\ncode(\"\"\"\nfi_drug = {}\nrows = []\nfor sheet, label, legend in ((\"Fig.5A\", \"TEA RA\", \"F(1.279, 7.672) = 27.69, p = 6.0e-4\"), (\"Fig.5B\", \"TEA AId\", \"F(1.863, 11.18) = 0.3056, p = 0.73\"),\n                             (\"Fig.5C\", \"4AP RA\", \"F(1.256, 8.794) = 41.87, p = 8.0e-5\"), (\"Fig.5D\", \"4AP AId\", \"F(1.133, 5.665) = 1.575, p = 0.26\"),\n                             (\"Fig5-SuppFig.2A\", \"DTX RA\", \"F(1.269, 6.347) = 23.52, p = 1.9e-3\"), (\"Fig5-SuppFig.2B\", \"DTX AId\", \"F(1.376, 6.878) = 1.445, p = 0.3\"),\n                             (\"Fig5-SuppFig.2C\", \"XE991 RA\", \"F(5, 20) = 6.922, p = 6.7e-4\"), (\"Fig5-SuppFig.2D\", \"XE991 AId\", \"F(5, 20) = 2.933, p = 0.04\"),\n                             (\"Fig5-SuppFig.2E\", \"Ibx RA\", \"F(1.074, 5.368) = 1.546, p = 0.27\"), (\"Fig5-SuppFig.2F\", \"Ibx AId\", \"F(1.686, 6.743) = 2.298, p = 0.18\"),\n                             (\"Fig.8B\", \"AUT5 RA\", \"F(5, 30) = 32.40, p = 3.1e-12\"), (\"Fig.8D\", \"AUT5 AId\", \"F(5, 30) = 1.658, p = 0.18\")):\n    pre, post = z.fi_by_group(sheet); fi_drug[label] = (pre, post)\n    r = z.rm_twoway_drug_current(pre, post)\n    for term in (\"interaction\", \"current\", \"drug\"):\n        rows.append(dict(group=label, n=len(pre), term=term, F=round(r.loc[term, \"F\"], 4), df_gg=f\"{r.loc[term, 'df1_gg']:.3f}, {r.loc[term, 'df2_gg']:.3f}\",\n                         p=r.loc[term, \"p\"], p_gg=r.loc[term, \"p_gg\"], legend=legend if term == \"interaction\" else \"\"))\nanova = pd.DataFrame(rows)\nwith pd.option_context(\"display.float_format\", \"{:.3g}\".format):\n    print(anova.to_string(index=False))\n\"\"\")\n\nmd(\"\"\"\nIn every group the drug by current interaction reproduces the legend's F to the printed digits, with\nthe legend's Greenhouse-Geisser degrees of freedom where they are fractional (Fig. 5A to D, DTX,\niberiotoxin) and uncorrected degrees of freedom where they are whole numbers (XE991, AUT5); the\ncurrent and drug main effects give other F values. The interaction is therefore the term judged.\n\"\"\")\n\ncode(\"\"\"\ndef pct500(label):\n    pre, post = fi_drug[label]\n    return z.pct_change(pre[:, 5], post[:, 5])\n\n\ndef judged_p(label):\n    r = anova[(anova.group == label) & (anova.term == \"interaction\")].iloc[0]\n    return r.p_gg if \".\" in r.legend.split(\"(\")[1].split(\",\")[0] else r.p\n\"\"\")\n\nmd(\"\"\"\n### fig5a-tea-evoked-rapn\n\n> TEA reduces evoked firing in RAPNs (repeated measures two-way ANOVA, p = 6.0e-4, 7 cells), by 35\n> +- 4.1% in spikes/s, 29.3 +- 10.4% in instantaneous and 33.7 +- 3.8% in steady-state frequency at\n> +500 pA, while AId neurons show no significant effect (p = 0.73).\n\nOnly spike counts are deposited; the instantaneous and steady-state frequencies cannot be computed.\n\"\"\")\n\ncode(\"\"\"\nfor label in (\"TEA RA\", \"TEA AId\"):\n    pc = pct500(label); pre, post = fi_drug[label]\n    print(f\"{label}: n = {len(pre)}, interaction p (as the legend's df) = {judged_p(label):.3g}; +500 pA {pre[:, 5].mean():.1f} -> {post[:, 5].mean():.1f} spikes/s, \"\n          f\"change (a) {pc['a']:.1f} +- {pc['a_sem']:.1f}%, (b) {pc['b']:.1f}%\")\nprint(\"Paired comparison per current level, RA (a stand-in for the Tukey tests, Bonferroni over six levels):\")\nprint(z.rm_twoway_tukey_500(*fi_drug[\"TEA RA\"]).round(4).to_string(index=False))\n\"\"\", [\"claim:fig5a-tea-evoked-rapn\"])\n\nmd(\"\"\"\n### fig5c-4ap-evoked-rapn\n\n> 4-AP reduces evoked firing in RAPNs (repeated measures two-way ANOVA, p = 8.0e-5, 8 cells), by\n> 36.8 +- 10.9% in spikes/s, 63.7 +- 4.8% in instantaneous and 36.5 +- 12.9% in steady-state\n> frequency at +500 pA, while AId neurons show no significant effect (p = 0.26).\n\"\"\")\n\ncode(\"\"\"\nfor label in (\"4AP RA\", \"4AP AId\"):\n    pc = pct500(label); pre, post = fi_drug[label]\n    print(f\"{label}: n = {len(pre)}, interaction p (as the legend's df) = {judged_p(label):.3g}; +500 pA {pre[:, 5].mean():.1f} -> {post[:, 5].mean():.1f} spikes/s, \"\n          f\"change (a) {pc['a']:.1f} +- {pc['a_sem']:.1f}%, (b) {pc['b']:.1f}%\")\nprint(z.rm_twoway_tukey_500(*fi_drug[\"4AP RA\"]).round(4).to_string(index=False))\n\"\"\", [\"claim:fig5c-4ap-evoked-rapn\"])\n\nmd(\"\"\"\n### figs5-1-tea-washout\n\n> The effects of TEA on RAPNs wash out within 3 min, with 82% recovery of AP half-width (repeated\n> measures one-way ANOVA, p = 0.0003, 6 cells) and 98% recovery of spikes/s at +300 pA (p = 0.03, 4\n> cells); 4-AP effects show only a trend to recover (p > 0.05).\n\nThe 4-AP sheets hold washout at 3 to 15 min, with fewer cells at later times (12 min: 2 of 4\ncells). The criterion's reading is baseline, 4-AP and 12 min washout (the Figure 5, figure\nsupplement 1D legend); 3 min, 6 min and each cell's last washout are shown as other readings.\n\"\"\")\n\ncode(\"\"\"\ndef rm(sheet, cols):\n    X = z.grid(sheet, 1, 7)[:, cols]\n    X = X[~np.isnan(X).any(1)]\n    return X, z.rm_oneway(X)\n\n\nfor sheet, what in ((\"Fig5-SuppFig.1B\", \"TEA half-width\"), (\"Fig5-SuppFig.1C\", \"TEA spikes/s at +300 pA\")):\n    X, r = rm(sheet, [0, 1, 2])\n    base, drug, wash = X.mean(0)\n    print(f\"{what}: n = {len(X)}, means baseline {base:.3f}, TEA {drug:.3f}, washout 3 min {wash:.3f}\")\n    print(f\"   F = {r['F']:.3f}, GG df ({r['df1_gg']:.3f}, {r['df2_gg']:.3f}), p_GG = {r['p_gg']:.4f} (uncorrected {r['p']:.4f})\")\n    print(f\"   recovery (a) (drug - wash)/(drug - base) = {100 * (drug - wash) / (drug - base):.1f}%, (b) wash/base = {100 * wash / base:.1f}%\")\nfor sheet, what in ((\"Fig5-SuppFig.1E\", \"4-AP half-width\"), (\"Fig5-SuppFig.1F\", \"4-AP spikes/s at +300 pA\")):\n    full = z.grid(sheet, 1, 7)\n    for label, cols in ((\"12 min (criterion)\", [0, 1, 5]), (\"3 min\", [0, 1, 2]), (\"6 min\", [0, 1, 3])):\n        X, r = rm(sheet, cols)\n        print(f\"{what}, washout {label}: n = {len(X)}, means {np.round(X.mean(0), 3)}, p_GG = {r['p_gg']:.4f} (uncorrected {r['p']:.4f})\")\n    last = np.array([row[~np.isnan(row)][-1] for row in full])\n    X = np.c_[full[:, 0], full[:, 1], last]; r = z.rm_oneway(X)\n    print(f\"{what}, each cell's last washout: n = {len(X)}, means {np.round(X.mean(0), 3)}, p_GG = {r['p_gg']:.4f} (uncorrected {r['p']:.4f})\")\n\"\"\", [\"claim:figs5-1-tea-washout\"])\n\nmd(\"\"\"\n### figs5-2-other-blockers-evoked\n\n> Dendrotoxin, XE991 and iberiotoxin have little to no effect on evoked firing in RAPNs or AId\n> neurons (repeated measures two-way ANOVA; DTX RAPN p = 1.9e-3, AId p = 0.3; XE991 RAPN p =\n> 6.7e-4, AId p = 0.04; iberiotoxin RAPN p = 0.27, AId p = 0.18).\n\"\"\")\n\ncode(\"\"\"\nreported = {\"DTX RA\": 1.9e-3, \"DTX AId\": 0.3, \"XE991 RA\": 6.7e-4, \"XE991 AId\": 0.04, \"Ibx RA\": 0.27, \"Ibx AId\": 0.18}\nrows = []\nfor label, prep in reported.items():\n    p = judged_p(label); r = anova[(anova.group == label) & (anova.term == \"interaction\")].iloc[0]\n    rows.append(dict(group=label, p_as_legend=p, p_other_form=(r.p if p == r.p_gg else r.p_gg), paper_p=prep,\n                     same_side=(p < 0.05) == (prep < 0.05)))\nwith pd.option_context(\"display.float_format\", \"{:.3g}\".format):\n    print(pd.DataFrame(rows).to_string(index=False))\nref = {\"TEA\": abs(pct500(\"TEA RA\")[\"a\"]), \"4-AP\": abs(pct500(\"4AP RA\")[\"a\"])}\nprint(f\"RA change at +500 pA, reading (a): TEA {pct500('TEA RA')['a']:.1f}%, 4-AP {pct500('4AP RA')['a']:.1f}%\")\nfor drug in (\"DTX\", \"XE991\", \"Ibx\"):\n    pc = pct500(f\"{drug} RA\"); pre, post = fi_drug[f\"{drug} RA\"]\n    per = 100 * (post[:, 5] - pre[:, 5]) / pre[:, 5]\n    print(f\"{drug} RA: +500 pA {pre[:, 5].mean():.1f} -> {post[:, 5].mean():.1f}; (a) {pc['a']:.1f} +- {pc['a_sem']:.1f}%, (b) {pc['b']:.1f}%, \"\n          f\"median per cell {np.median(per):.1f}%; per cell {np.round(per, 1)}; |a| below TEA and 4-AP: {abs(pc['a']) < min(ref.values())}, |b| below: {abs(pc['b']) < min(ref.values())}\")\nfor drug in (\"DTX\", \"XE991\", \"Ibx\"):\n    pc = pct500(f\"{drug} AId\")\n    print(f\"{drug} AId: +500 pA change (a) {pc['a']:.1f}%, (b) {pc['b']:.1f}%\")\n\"\"\", [\"claim:figs5-2-other-blockers-evoked\"])\n\n# ------------------------------------------------------------------ Figure 6\nmd(\"\"\"\n## Potassium currents (Figure 6)\n\n### fig6b-high-threshold-ik\n\n> RAPNs have larger outward K+ currents than AId neurons 200 ms into a step to 0 mV (12.2 +- 1.2\n> against 4.8 +- 0.7 nA), while currents at -30 mV are indistinguishable (0.8 +- 0.1 against 0.4 +-\n> 0.04 nA; two-way ANOVA, p = 3.8e-5, F(1, 20) = 27.62, Tukey post hoc).\n\"\"\")\n\ncode(\"\"\"\nb = z.grid(\"Fig. 6B\", 2, 4)\nnames = [\"RA -30 mV\", \"RA 0 mV\", \"AId -30 mV\", \"AId 0 mV\"]\nfor j, nm in enumerate(names):\n    print(f\"{nm}: {ms(b[:, j], 3)} nA\")\ny = list(b.T.ravel()); g = [\"RA\"] * 12 + [\"AId\"] * 12; v = ([\"-30\"] * 6 + [\"0\"] * 6) * 2\naov = z.two_way_anova(y, g, v)\nprint(aov.round(7).to_string())\nprint(z.tukey_within_levels(y, g, v).to_string(index=False))\n\"\"\", [\"claim:fig6b-high-threshold-ik\"])\n\nmd(\"\"\"\n### fig6c-faster-a-type-peak\n\n> The A-type component of the K+ current at 0 mV peaks sooner in RAPNs than in AId neurons (4.7 +-\n> 0.4 against 6.2 +- 0.3 ms; Student's t-test, t = 2.951, 6 cells each).\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig.6C\")\nt, p = z.ttest(ra, aid)\nprint(f\"RA {ms(ra, 2)} ms, AId {ms(aid, 2)} ms; Student's t = {t:.3f}, p = {p:.4f}\")\n\"\"\", [\"claim:fig6c-faster-a-type-peak\"])\n\nmd(\"\"\"\n### fig6ef-tea-reduces-ik-more-in-rapn\n\n> 500 uM TEA reduces the A-type peak of the K+ current more in RAPNs than in AId neurons (55.7 +-\n> 4.4% against 22.0 +- 4.9%, t = 5.062), and the current at 200 ms by 41.2 +- 5.2% against 22.2 +-\n> 7.0% (t = 2.200).\n\nThe sheets hold the post/pre fold change per cell; the decrease is 100 (1 - fold).\n\"\"\")\n\ncode(\"\"\"\nfor sheet, what in ((\"Fig.6E\", \"A-type peak\"), (\"Fig.6F\", \"I200ms\")):\n    ra, aid = z.two_groups(sheet)\n    t, p = z.ttest(ra, aid)\n    dr, da = 100 * (1 - ra), 100 * (1 - aid)\n    print(f\"{what}: decrease RA {ms(dr, 1)}%, AId {ms(da, 1)}%; Student's t on fold changes = {t:.3f}, p = {p:.4f}\")\n\"\"\", [\"claim:fig6ef-tea-reduces-ik-more-in-rapn\"])\n\nmd(\"\"\"\n### figs6-1-inactivation-similar\n\n> The inactivation of the TEA-sensitive current, the current 8 ms after the A-type peak over the\n> peak, does not differ between RAPNs and AId neurons (Student's t-test, t = 0.08).\n\nThe sheet's values are all above 1 (finding cell above), the inverse of the Results' ratio; the test\nis run on the values as deposited and, as a variant, on their reciprocals.\n\"\"\")\n\ncode(\"\"\"\nra, aid = z.two_groups(\"Fig6-SuppFig.1B\")\nt, p = z.ttest(ra, aid)\nprint(f\"As deposited: RA {ms(ra)}, AId {ms(aid)}; Student's t = {t:.3f}, p = {p:.3f}\")\nt, p = z.ttest(1 / ra, 1 / aid)\nprint(f\"Reciprocals: RA {ms(1 / ra)}, AId {ms(1 / aid)}; Student's t = {t:.3f}, p = {p:.3f}\")\n\"\"\", [\"claim:figs6-1-inactivation-similar\"])\n\nmd(\"\"\"\n### fig6hij-tea-sensitive-current\n\n> The TEA-sensitive current is larger in RAPNs than in AId neurons at its A-type peak (4.7 +- 0.4\n> against 1.1 +- 0.3 nA, t = 7.528) and at 200 ms (5.0 +- 0.7 against 1.3 +- 0.5 nA, t = 4.028), and\n> its A-type time to peak shows only a trend toward being shorter in RAPNs (4.5 +- 0.4 against 5.8\n> +- 0.4 ms, t = 2.118).\n\"\"\")\n\ncode(\"\"\"\nfor sheet, what in ((\"Fig.6H\", \"time to A-type peak (ms)\"), (\"Fig. 6I\", \"A-type peak (nA)\"), (\"Fig. 6J\", \"I200ms (nA)\")):\n    ra, aid = z.two_groups(sheet)\n    t, p = z.ttest(ra, aid)\n    print(f\"{what}: RA {ms(ra, 2)}, AId {ms(aid, 2)}; Student's t = {t:.3f}, p = {p:.4f}\")\n\"\"\", [\"claim:fig6hij-tea-sensitive-current\"])\n\n# ------------------------------------------------------------------ Figure 7\nmd(\"\"\"\n## In situ hybridization (Figure 7)\n\nThe Fig.7B and 7C sheets hold one row per gene: RA and AId optical density, a background, the\nbackground-subtracted values (\"real\") and their ratio, and the RA and AId labelled cell counts with\ntheir ratio. There is no row per bird, no number of birds, and no spread.\n\"\"\")\n\ncode(\"\"\"\nod = pd.read_excel(z.WORKBOOK, sheet_name=\"Fig.7B\")\ncc = pd.read_excel(z.WORKBOOK, sheet_name=\"Fig.7C\")\nprint(od.round(3).to_string(index=False)); print(cc.round(3).to_string(index=False))\nchk = od[\"RA Optical Density real (au)\"] / od[\"AId Optical Density real (au)\"]\nprint(\"Expression ratio = RA real / AId real:\", np.allclose(chk, od[\"Expression ratio (au)\"], atol=1e-3))\nprint(\"RA real = background - RA OD:\", np.allclose(od[\"Optical Density background (au)\"] - od[\"RA Optical Density (au)\"], od[\"RA Optical Density real (au)\"], atol=1e-3))\n\"\"\", [\"finding-fig7-pooled-only\"])\n\nmd(\"\"\"\nThe \"real\" optical density is the background minus the region's value (the stain darkens the\nimage), and the expression ratio is RA over AId of these. KCNC1 has the highest OD ratio (5.08) and\ncell count ratio (3.0); KCNQ2 has a cell count ratio of 0.48. The claims' criteria need per-bird\nvalues (a paired test across birds, or the ratio in every bird); the deposit holds one pooled value\nper gene, so fig7-kcnc1-higher-in-ra, fig7-kcnc2-4-not-differential and\nfig7-other-tea-sensitive-similar are blocked, data missing. The pooled ratios are shown for\nreference only and decide nothing.\n\"\"\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb_part3.py (file state is current in your context — no need to Read it back)
```

**Agent**

Part 3 is drafted. Before writing the genomics cells, I'll check which RefSeq proteins and versions exist.

**Agent calls Bash**

```bash
cd $TMPDIR; E=https://eutils.ncbi.nlm.nih.gov/entrez/eutils; for g in 3746 3748 100144433 115491734; do echo "== gene $g"; ids=$(curl -s "$E/elink.fcgi?dbfrom=gene&db=protein&id=$g&linkname=gene_protein_refseq" | grep -o "<Id>[0-9]*</Id>" | sed 's/<[^>]*>//g' | grep -v "^$g$" | tr '\n' ','); sleep 0.4; curl -s "$E/esummary.fcgi?db=protein&id=$ids" | grep -o '<Item Name="\(AccessionVersion\|Title\|Length\)"[^<]*<' | sed 's/<Item Name="//; s/" Type="[A-Za-z]*">/: /; s/<$//' | paste - - - ; sleep 0.4; done
```

```
== gene 3746
Title: voltage-gated potassium channel KCNC1 isoform X1 [Homo sapiens]	Length: 535	AccessionVersion: XP_054224703.1
Title: voltage-gated potassium channel KCNC1 isoform X1 [Homo sapiens]	Length: 535	AccessionVersion: XP_047282872.1
Title: voltage-gated potassium channel KCNC1 isoform 1 [Homo sapiens]	Length: 585	AccessionVersion: NP_001106212.1
Title: voltage-gated potassium channel KCNC1 isoform 2 [Homo sapiens]	Length: 511	AccessionVersion: NP_004967.1
== gene 3748
Title: voltage-gated potassium channel KCNC3 isoform 2 [Homo sapiens]	Length: 681	AccessionVersion: NP_001359234.1
Title: voltage-gated potassium channel KCNC3 isoform 1 [Homo sapiens]	Length: 757	AccessionVersion: NP_004968.2
== gene 100144433
Title: voltage-gated potassium channel KCNC1 isoform X3 [Taeniopygia guttata]	Length: 578	AccessionVersion: XP_072785797.1
Title: voltage-gated potassium channel KCNC1 isoform X5 [Taeniopygia guttata]	Length: 522	AccessionVersion: XP_030129715.1
Title: voltage-gated potassium channel KCNC1 isoform X4 [Taeniopygia guttata]	Length: 561	AccessionVersion: XP_030129714.1
Title: voltage-gated potassium channel KCNC1 isoform X1 [Taeniopygia guttata]	Length: 609	AccessionVersion: XP_012429562.1
Title: voltage-gated potassium channel KCNC1 isoform X6 [Taeniopygia guttata]	Length: 624	AccessionVersion: XP_012429561.1
Title: voltage-gated potassium channel KCNC1 isoform X2 [Taeniopygia guttata]	Length: 585	AccessionVersion: XP_002197869.2
== gene 115491734
Title: voltage-gated potassium channel KCNC1 isoform X2 [Taeniopygia guttata]	Length: 559	AccessionVersion: XP_072777669.1
Title: voltage-gated potassium channel KCNC1 isoform X1 [Taeniopygia guttata]	Length: 594	AccessionVersion: XP_041568942.2
Title: voltage-gated potassium channel KCNC1 isoform X2 [Taeniopygia guttata]	Length: 559	AccessionVersion: XP_041568943.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import requests, time, io
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices
E="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
acc=["NP_004968.2","NP_001106212.1","NP_004967.1","XP_041568942.1","XP_041568942.2","XP_041568943.1","XP_072777669.1",
     "XP_072785797.1","XP_030129715.1","XP_030129714.1","XP_012429562.1","XP_012429561.1","XP_002197869.2","XP_002197869.1"]
r=requests.get(E,params=dict(db="protein",id=",".join(acc),rettype="fasta",retmode="text"),timeout=60)
seqs={rec.id:str(rec.seq) for rec in SeqIO.parse(io.StringIO(r.text),"fasta")}
print({k:len(v) for k,v in seqs.items()})
B=substitution_matrices.load("BLOSUM62")
def ident(a,b,mode,go,ge):
    al=PairwiseAligner(mode=mode,substitution_matrix=B,open_gap_score=-go,extend_gap_score=-ge)
    aln=al.align(a,b)[0]
    s1,s2=aln[0],aln[1]
    L=len(s1); idn=sum(x==y and x!='-' for x,y in zip(s1,s2))
    return idn, L
for h,zs in (("NP_004968.2",["XP_041568942.1","XP_041568942.2","XP_041568943.1","XP_072777669.1"]),("NP_001106212.1",["XP_002197869.1","XP_002197869.2","XP_012429562.1","XP_012429561.1","XP_072785797.1","XP_030129714.1","XP_030129715.1"])):
  for zz in zs:
    if zz not in seqs: print('missing',zz); continue
    g=ident(seqs[h],seqs[zz],"global",10,0.5); l=ident(seqs[h],seqs[zz],"local",11,1)
    print(h,zz,len(seqs[zz]),'global %.2f'%(100*g[0]/g[1]),'global/shorter %.2f'%(100*g[0]/min(len(seqs[h]),len(seqs[zz]))),'local %.2f (%d/%d)'%(100*l[0]/l[1],l[0],l[1]))
E
```

```
{'NP_004968.2': 757, 'NP_001106212.1': 585, 'NP_004967.1': 511, 'XP_041568942.1': 594, 'XP_041568942.2': 594, 'XP_041568943.1': 559, 'XP_072777669.1': 559, 'XP_072785797.1': 578, 'XP_030129715.1': 522, 'XP_030129714.1': 561, 'XP_012429562.1': 609, 'XP_012429561.1': 624, 'XP_002197869.2': 585, 'XP_002197869.1': 716}
NP_004968.2 XP_041568942.1 594 global 59.08 global/shorter 77.78 local 67.11 (459/684)
NP_004968.2 XP_041568942.2 594 global 59.31 global/shorter 77.78 local 67.70 (459/678)
NP_004968.2 XP_041568943.1 559 global 59.32 global/shorter 80.86 local 69.60 (451/648)
NP_004968.2 XP_072777669.1 559 global 59.32 global/shorter 80.86 local 69.60 (451/648)
NP_001106212.1 XP_002197869.1 716 global 78.77 global/shorter 96.41 local 96.41 (564/585)
NP_001106212.1 XP_002197869.2 585 global 96.41 global/shorter 96.41 local 96.41 (564/585)
NP_001106212.1 XP_012429562.1 609 global 90.15 global/shorter 93.85 local 96.28 (543/564)
NP_001106212.1 XP_012429561.1 624 global 88.14 global/shorter 94.02 local 96.28 (543/564)
NP_001106212.1 XP_072785797.1 578 global 92.86 global/shorter 94.46 local 96.28 (543/564)
NP_001106212.1 XP_030129714.1 561 global 84.33 global/shorter 88.24 local 96.04 (485/505)
NP_001106212.1 XP_030129715.1 522 global 86.32 global/shorter 96.74 local 86.32 (505/585)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; E=https://eutils.ncbi.nlm.nih.gov/entrez/eutils; for q in "KCNC2[sym]+AND+Taeniopygia+guttata[orgn]" "KCNC4[sym]+AND+Taeniopygia+guttata[orgn]" "KCNC3[sym]+AND+Taeniopygia+guttata[orgn]" "KCNC1[sym]+AND+Taeniopygia+guttata[orgn]"; do echo "== $q"; curl -s "$E/esearch.fcgi?db=gene&term=$q" | grep -o "<Id>[0-9]*</Id>"; sleep 0.4; done; for g in 3747 3749; do echo "== gene $g"; ids=$(curl -s "$E/elink.fcgi?dbfrom=gene&db=protein&id=$g&linkname=gene_protein_refseq" | grep -o "<Id>[0-9]*</Id>" | sed 's/<[^>]*>//g' | grep -v "^$g$" | tr '\n' ','); sleep 0.4; curl -s "$E/esummary.fcgi?db=protein&id=$ids" | grep -o '<Item Name="\(AccessionVersion\|Title\|Length\)"[^<]*<' | sed 's/<Item Name="//; s/" Type="[A-Za-z]*">/: /; s/<$//' | paste - - - | grep NP_; sleep 0.4; done
```

```
== KCNC2[sym]+AND+Taeniopygia+guttata[orgn]
== KCNC4[sym]+AND+Taeniopygia+guttata[orgn]
== KCNC3[sym]+AND+Taeniopygia+guttata[orgn]
== KCNC1[sym]+AND+Taeniopygia+guttata[orgn]
== gene 3747
Title: voltage-gated potassium channel KCNC2 isoform 7 [Homo sapiens]	Length: 625	AccessionVersion: NP_001401122.1
Title: voltage-gated potassium channel KCNC2 isoform 9 [Homo sapiens]	Length: 612	AccessionVersion: NP_001401126.1
Title: voltage-gated potassium channel KCNC2 isoform 10 [Homo sapiens]	Length: 601	AccessionVersion: NP_001401127.1
Title: voltage-gated potassium channel KCNC2 isoform KV3.2a [Homo sapiens]	Length: 613	AccessionVersion: NP_001401125.1
Title: voltage-gated potassium channel KCNC2 isoform KV3.2a [Homo sapiens]	Length: 613	AccessionVersion: NP_001401124.1
Title: voltage-gated potassium channel KCNC2 isoform 9 [Homo sapiens]	Length: 612	AccessionVersion: NP_001401131.1
Title: voltage-gated potassium channel KCNC2 isoform 11 [Homo sapiens]	Length: 559	AccessionVersion: NP_001401128.1
Title: voltage-gated potassium channel KCNC2 isoform 9 [Homo sapiens]	Length: 612	AccessionVersion: NP_001401135.1
Title: voltage-gated potassium channel KCNC2 isoform 9 [Homo sapiens]	Length: 612	AccessionVersion: NP_001401142.1
Title: voltage-gated potassium channel KCNC2 isoform KV3.2b [Homo sapiens]	Length: 638	AccessionVersion: NP_001401121.1
Title: voltage-gated potassium channel KCNC2 isoform 8 [Homo sapiens]	Length: 621	AccessionVersion: NP_001401123.1
Title: voltage-gated potassium channel KCNC2 isoform 6 [Homo sapiens]	Length: 583	AccessionVersion: NP_001247428.1
Title: voltage-gated potassium channel KCNC2 isoform KV3.2d [Homo sapiens]	Length: 629	AccessionVersion: NP_001247427.1
Title: voltage-gated potassium channel KCNC2 isoform 4 [Homo sapiens]	Length: 618	AccessionVersion: NP_001247426.1
Title: voltage-gated potassium channel KCNC2 isoform KV3.2c [Homo sapiens]	Length: 558	AccessionVersion: NP_715624.1
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; E=https://eutils.ncbi.nlm.nih.gov/entrez/eutils; for s in KCNC2 KCNC4 KCNC3; do echo "== $s"; curl -s "$E/esearch.fcgi?db=protein&term=${s}%5BGene%20Name%5D%20AND%20txid59729%5BOrganism%5D%20AND%20refseq%5Bfilter%5D" | grep -o "<Id>[0-9]*</Id>" | sed 's/<[^>]*>//g' | tr '\n' ',' > ids; sleep 0.4; curl -s "$E/esummary.fcgi?db=protein&id=$(cat ids)" | grep -o '<Item Name="\(AccessionVersion\|Title\|Length\)"[^<]*<' | sed 's/<Item Name="//; s/" Type="[A-Za-z]*">/: /; s/<$//' | paste - - - ; sleep 0.4; done
```

```
Mon Dec 21 13:36:21 UTC 2026
== KCNC2
Title: voltage-gated potassium channel KCNC2 isoform X6 [Taeniopygia guttata]	Length: 541	AccessionVersion: XP_030115909.4
Title: voltage-gated potassium channel KCNC2 isoform X5 [Taeniopygia guttata]	Length: 557	AccessionVersion: XP_030115891.4
Title: voltage-gated potassium channel KCNC2 isoform X4 [Taeniopygia guttata]	Length: 577	AccessionVersion: XP_030115881.4
Title: voltage-gated potassium channel KCNC2 isoform X3 [Taeniopygia guttata]	Length: 597	AccessionVersion: XP_041568698.2
Title: voltage-gated potassium channel KCNC2 isoform X2 [Taeniopygia guttata]	Length: 613	AccessionVersion: XP_030115861.4
Title: voltage-gated potassium channel KCNC2 isoform X1 [Taeniopygia guttata]	Length: 622	AccessionVersion: XP_041568663.2
Title: voltage-gated potassium channel KCNC2 isoform X1 [Taeniopygia guttata]	Length: 622	AccessionVersion: XP_041568672.2
Title: voltage-gated potassium channel KCNC2 isoform X1 [Taeniopygia guttata]	Length: 622	AccessionVersion: XP_041568654.2
Title: voltage-gated potassium channel KCNC2 isoform X1 [Taeniopygia guttata]	Length: 622	AccessionVersion: XP_030115852.4
== KCNC4
Title: voltage-gated potassium channel KCNC4 isoform X2 [Taeniopygia guttata]	Length: 611	AccessionVersion: XP_072774947.1
Title: voltage-gated potassium channel KCNC4 isoform X1 [Taeniopygia guttata]	Length: 630	AccessionVersion: XP_072774946.1
Title: voltage-gated potassium channel KCNC4 isoform X1 [Taeniopygia guttata]	Length: 630	AccessionVersion: XP_030111648.3
Title: voltage-gated potassium channel KCNC4 isoform X1 [Taeniopygia guttata]	Length: 630	AccessionVersion: XP_041577201.1
Title: voltage-gated potassium channel KCNC4 isoform X1 [Taeniopygia guttata]	Length: 630	AccessionVersion: XP_030111651.1
Title: voltage-gated potassium channel KCNC4 isoform X2 [Taeniopygia guttata]	Length: 611	AccessionVersion: XP_030111650.1
Title: voltage-gated potassium channel KCNC4 isoform X1 [Taeniopygia guttata]	Length: 630	AccessionVersion: 
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/zemel-2023/zemel.py <<'E'


# ---------------------------------------------------------------- comparative genomics (data elsewhere)

EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

# RefSeq proteins, pinned by accession.version. Human: KCNC1 isoform 1 (585 aa, Kv3.1b), KCNC2 isoform
# Kv3.2a, KCNC3 isoform 1, KCNC4 isoform a. Zebra finch (GCF_003957565.2): KCNC1 (GeneID 100144433)
# isoform X2 (585 aa, the Kv3.1b-length isoform), KCNC2 isoform X1, KCNC4 isoform X1, and
# LOC115491734 (annotated KCNC1, the paper's KCNC3) isoforms X1 (.1, the version of Annotation
# Release 106; .2 is later) and X2.
HUMAN = {"KCNC1": "NP_001106212.1", "KCNC2": "NP_631874.1", "KCNC3": "NP_004968.2", "KCNC4": "NP_004969.2"}
FINCH = {"KCNC1": "XP_002197869.2", "KCNC2": "XP_030115852.4", "KCNC4": "XP_030111648.3",
         "LOC115491734": "XP_041568942.1"}
FINCH_KCNC3_OTHER = ["XP_041568942.2", "XP_041568943.1"]
FINCH_KCNC1_OTHER = ["XP_012429562.1", "XP_012429561.1", "XP_072785797.1", "XP_030129714.1", "XP_030129715.1"]


def fetch_proteins(accessions):
    """Protein sequences from NCBI E-utilities, by accession.version; a failed request is an error."""
    from Bio import SeqIO
    import io
    r = requests.get(EFETCH, params=dict(db="protein", id=",".join(accessions), rettype="fasta", retmode="text"),
                     timeout=120)
    r.raise_for_status()
    seqs = {rec.id: str(rec.seq) for rec in SeqIO.parse(io.StringIO(r.text), "fasta")}
    missing = set(accessions) - set(seqs)
    if missing:
        raise RuntimeError(f"NCBI returned no sequence for {sorted(missing)}")
    return seqs


def align_identity(a, b, mode):
    """Percent identity of a pairwise alignment with BLOSUM62. `local`: Smith-Waterman with BLAST's
    default protein gap costs (open 11, extend 1), identities over the aligned length, the reading
    closest to the BLAST alignments the Methods name; `global`: Needleman-Wunsch with EMBOSS
    needle's defaults (open 10, extend 0.5), identities over the alignment length and over the
    shorter sequence. Returns identity, alignment score and the aligned start and end in `a`."""
    from Bio.Align import PairwiseAligner, substitution_matrices
    go, ge = (11, 1) if mode == "local" else (10, 0.5)
    al = PairwiseAligner(mode=mode, substitution_matrix=substitution_matrices.load("BLOSUM62"),
                         open_gap_score=-go, extend_gap_score=-ge)
    aln = al.align(a, b)[0]
    s1, s2 = aln[0], aln[1]
    ident = sum(x == y and x != "-" for x, y in zip(s1, s2))
    start, end = int(aln.aligned[0][0][0]), int(aln.aligned[0][-1][1])
    return dict(identity=100 * ident / len(s1), identity_shorter=100 * ident / min(len(a), len(b)),
                score=float(aln.score), aligned_len=len(s1), a_start=start + 1, a_end=end)
E
```

```
(Bash completed with no output)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude/build_nb_part4.py",
 "content": "\"\"\"Part 4: genomics, Figure 8, then results and summary from RESULTS (filled after the run).\"\"\"\nexec(open(\"/tmp/claude/build_nb_part3.py\").read())\n\nmd(\"\"\"\n## Comparative genomics (data elsewhere: NCBI RefSeq)\n\nThe dataset holds no sequences. The paper's comparative genomics uses NCBI RefSeq (zebra finch\nAnnotation Release 106, GCF_003957565.2) with cross-species BLAST alignments (Methods, Comparative\ngenomics of the KCNC/Kv3 potassium channel genes). The proteins are read from NCBI by\naccession.version, which pins them. The identity measure is not stated: the readings are a local\nalignment with BLAST's default gap costs, identities over the aligned length (the paper names\nBLAST), and global alignments, identities over the alignment length or over the shorter sequence.\n\"\"\")\n\ncode(\"\"\"\nacc = list(z.HUMAN.values()) + list(z.FINCH.values()) + z.FINCH_KCNC3_OTHER + z.FINCH_KCNC1_OTHER\nseqs = z.fetch_proteins(acc)\nprint({k: len(v) for k, v in seqs.items()})\n\"\"\")\n\nmd(\"\"\"\n### genomics-kcnc3-in-zebra-finch\n\n> The zebra finch locus LOC115491734 on chromosome 37, annotated as KCNC1-like, is the ortholog of\n> mammalian KCNC3 (Kv3.3), a gene previously thought absent in birds; its predicted protein shares\n> 68.32% residue identity with human and lacks the N-terminal inactivation domain.\n\nOrthology is checked here only within the Kv3 family (reciprocal best local alignment score among\nthe four human and four zebra finch Kv3 proteins); synteny is not checked.\n\"\"\")\n\ncode(\"\"\"\nrows = []\nfor fa in [z.FINCH[\"LOC115491734\"]] + z.FINCH_KCNC3_OTHER:\n    for mode in (\"local\", \"global\"):\n        r = z.align_identity(seqs[z.HUMAN[\"KCNC3\"]], seqs[fa], mode)\n        rows.append(dict(finch=fa, length=len(seqs[fa]), mode=mode, identity=round(r[\"identity\"], 2),\n                         identity_over_shorter=round(r[\"identity_shorter\"], 2), human_aligned=f\"{r['a_start']}-{r['a_end']}\"))\nprint(\"Human KCNC3 (NP_004968.2, 757 aa) against zebra finch LOC115491734 proteins:\")\nprint(pd.DataFrame(rows).to_string(index=False))\nfwd = {h: z.align_identity(seqs[acc_h], seqs[z.FINCH[\"LOC115491734\"]], \"local\")[\"score\"] for h, acc_h in z.HUMAN.items()}\nrev = {f: z.align_identity(seqs[z.HUMAN[\"KCNC3\"]], seqs[acc_f], \"local\")[\"score\"] for f, acc_f in z.FINCH.items()}\nprint(\"Local alignment scores, LOC115491734 X1 against each human Kv3:\", {k: round(v) for k, v in fwd.items()})\nprint(\"Local alignment scores, human KCNC3 against each zebra finch Kv3:\", {k: round(v) for k, v in rev.items()})\nprint(\"Best human match:\", max(fwd, key=fwd.get), \"; best zebra finch match of human KCNC3:\", max(rev, key=rev.get))\nfwd1 = {f: z.align_identity(seqs[z.HUMAN[\"KCNC1\"]], seqs[acc_f], \"local\")[\"score\"] for f, acc_f in z.FINCH.items()}\nprint(\"For comparison, human KCNC1 against each zebra finch Kv3:\", {k: round(v) for k, v in fwd1.items()})\ng = z.align_identity(seqs[z.HUMAN[\"KCNC3\"]], seqs[z.FINCH[\"LOC115491734\"]], \"global\")\nprint(f\"Global alignment: the first zebra finch residue aligned to a human KCNC3 residue is at human position {g['a_start']}\")\n\"\"\", [\"claim:genomics-kcnc3-in-zebra-finch\"])\n\nmd(\"\"\"\n### genomics-kv31-conserved\n\n> The predicted zebra finch Kv3.1 protein (Kv3.1b isoform) has 96.5% residue identity with human.\n\nHuman Kv3.1b is KCNC1 isoform 1 (NP_001106212.1, 585 aa). The zebra finch isoform of the same\nlength is X2 (XP_002197869.2, 585 aa); the other zebra finch KCNC1 isoforms are shown too.\n\"\"\")\n\ncode(\"\"\"\nrows = []\nfor fa in [z.FINCH[\"KCNC1\"]] + z.FINCH_KCNC1_OTHER:\n    for mode in (\"local\", \"global\"):\n        r = z.align_identity(seqs[z.HUMAN[\"KCNC1\"]], seqs[fa], mode)\n        rows.append(dict(finch=fa, length=len(seqs[fa]), mode=mode, identity=round(r[\"identity\"], 2),\n                         identity_over_shorter=round(r[\"identity_shorter\"], 2), aligned_len=r[\"aligned_len\"]))\nprint(pd.DataFrame(rows).to_string(index=False))\n\"\"\", [\"claim:genomics-kv31-conserved\"])\n\nmd(\"\"\"\n### genomics-kcnc1l-paralog\n\nBlocked, not runnable. The claim rests on BLAST searches and inspection of synteny and sequence\ngaps across the genome assemblies of many bird, reptile, amphibian and fish species (Methods,\nComparative genomics), a manual comparative analysis that this notebook cannot repeat within its\ntime limit.\n\n## AUT5 (Figure 8)\n\n### fig8a-aut5-rapn-spike\n\n> 1 uM AUT5 narrows RAPN spontaneous APs (6.5 +- 2.1% decrease, paired t = 2.838) and raises their\n> maximum repolarization rate (12.2 +- 4.3% increase, t = 3.095), without changing the maximum\n> depolarization rate (t = 1.04, p = 0.3); AId half-width and repolarization do not change (t =\n> 1.483 and 1.523).\n\nThe Fig.8A and 8C sheets hold half-width and maximum repolarization rate; the maximum\ndepolarization rate with AUT5 is not deposited, so that test cannot be run.\n\"\"\")\n\ncode(\"\"\"\nfor sheet, reg in ((\"Fig.8A\", \"RA\"), (\"Fig.8C\", \"AId\")):\n    p = z.paired_cols(sheet)\n    for m in (\"hw\", \"rep\"):\n        t, pv = z.paired(p[f\"{m}_pre\"], p[f\"{m}_post\"]); pc = z.pct_change(p[f\"{m}_pre\"], p[f\"{m}_post\"])\n        print(f\"{reg} {m}: n = {len(p['hw_pre'])}, {p[f'{m}_pre'].mean():.3f} -> {p[f'{m}_post'].mean():.3f}; paired t = {t:.3f}, p = {pv:.4f}; \"\n              f\"change (a) {pc['a']:.1f} +- {pc['a_sem']:.1f}%, (b) {pc['b']:.1f}%\")\n\"\"\", [\"claim:fig8a-aut5-rapn-spike\"])\n\nmd(\"\"\"\n### fig8-aut5-waveform-shifts\n\nBlocked, data missing. AP peak, threshold and AHP before and with AUT5 are not in the dataset (the\nFig.8A and 8C sheets hold half-width and repolarization rate only).\n\n### fig8bd-aut5-evoked\n\n> AUT5 increases evoked firing in RAPNs (25.7 +- 6.1% at +500 pA; repeated measures two-way ANOVA,\n> p = 3.1e-12, F(5, 30) = 32.40) but not in AId neurons (p = 0.18), and in RAPNs raises\n> steady-state frequency (24.3 +- 8.2%) without changing instantaneous frequency.\n\nSpike counts only; the steady-state and instantaneous frequencies cannot be computed.\n\"\"\")\n\ncode(\"\"\"\nfor label in (\"AUT5 RA\", \"AUT5 AId\"):\n    pc = pct500(label); pre, post = fi_drug[label]\n    print(f\"{label}: n = {len(pre)}, interaction p (uncorrected, as the legend's F(5, 30)) = {judged_p(label):.3g}; \"\n          f\"+500 pA {pre[:, 5].mean():.1f} -> {post[:, 5].mean():.1f} spikes/s, change (a) {pc['a']:.1f} +- {pc['a_sem']:.1f}%, (b) {pc['b']:.1f}%\")\nprint(z.rm_twoway_tukey_500(*fi_drug[\"AUT5 RA\"]).round(4).to_string(index=False))\n\"\"\", [\"claim:fig8bd-aut5-evoked\"])\n\ncode(\"\"\"\nprint(f\"Notebook ran in {time.time() - T0:.0f} s\")\n\"\"\")\n\n# ------------------------------------------------------------------ insert results, write\nimport json\nRESULTS = json.load(open(\"/tmp/claude/results.json\")) if __import__(\"os\").path.exists(\"/tmp/claude/results.json\") else {}\nfinal = []\nfor c in CELLS:\n    final.append(c)\n    tags = c.metadata.get(\"tags\", [])\n    claim_tags = [t for t in tags if t.startswith(\"claim:\")]\n    if claim_tags and claim_tags[0][6:] in RESULTS:\n        cid = claim_tags[0][6:]\n        # put the conclusion after the last cell of this claim\n        idx = [i for i, cc in enumerate(CELLS) if f\"claim:{cid}\" in cc.metadata.get(\"tags\", [])][-1]\n        if CELLS.index(c) == idx:\n            final.append(nbf.v4.new_markdown_cell(RESULTS[cid]))\nif \"__summary__\" in RESULTS:\n    final.append(nbf.v4.new_markdown_cell(RESULTS[\"__summary__\"]))\nnb = nbf.v4.new_notebook(cells=final)\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/zemel-2023/reproduce_zemel_2023.ipynb\")\nprint(len(final), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude/build_nb_part4.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python3 - <<'E'
s=open('build_nb_part4.py').read()
old=s[s.index('final = []'):s.index('if "__summary__"')]
new='''final = []
for i, c in enumerate(CELLS):
    final.append(c)
    claim_tags = [t for t in c.metadata.get("tags", []) if t.startswith("claim:")]
    if claim_tags and claim_tags[0][6:] in RESULTS:
        cid = claim_tags[0][6:]
        last = max(j for j, cc in enumerate(CELLS) if f"claim:{cid}" in cc.metadata.get("tags", []))
        if i == last:
            final.append(nbf.v4.new_markdown_cell(RESULTS[cid]))
'''
s=s.replace(old,new); open('build_nb_part4.py','w').write(s)
E
. $TMPDIR/v/bin/activate && python build_nb_part4.py && cd entries/zemel-2023 && time jupyter nbconvert --to notebook --execute reproduce_zemel_2023.ipynb --output $TMPDIR/dev.ipynb 2>&1 | tail -5
```

```
98 cells

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.107s
user	0m0.088s
sys	0m0.022s
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate && python - <<'E' 2>&1 | tail -30
import nbformat, time
from nbclient import NotebookClient
nb=nbformat.read('reproduce_zemel_2023.ipynb',as_version=4)
t=time.time()
try:
    NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':'.'}}, allow_errors=True).execute()
finally:
    nbformat.write(nb,'/tmp/claude/dev.ipynb')
print('time',time.time()-t)
for c in nb.cells:
    if c.cell_type=='code':
        for o in c.outputs:
            if o.output_type=='error': print('ERROR in', c.metadata.get('tags'), o.ename, o.evalue)
E
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
time 11.122618198394775
```

**Agent**

The whole notebook runs in 11 s with no errors. Next I'll read the outputs.

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate && python - <<'E' > /tmp/claude/dev_out.txt; wc -l /tmp/claude/dev_out.txt
import nbformat
nb=nbformat.read('/tmp/claude/dev.ipynb',as_version=4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f'##### cell {i} {c.metadata.get("tags")}')
    for o in c.outputs:
        if o.output_type=='stream': print(o.text)
        elif 'text/plain' in o.get('data',{}) and 'image/png' not in o['data']: print(o['data']['text/plain'])
E
```

```
634 /tmp/claude/dev_out.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude/dev_out.txt"
}
```

```
1	##### cell 1 None
2	##### cell 3 ['sanity']
3	                           file   size  staged_size                                                           sha256  matches
4	dryad_raw_data_jun_19_2023.xlsx 509042       509042 a4f42b3565fcf1767b78686dddac412ed91c8fd9f35ab61e64e566de20579773     True
5	                      README.md   9779         9779 c8b79d42fc96812709d4d49dc80979796436a420912c2958d1441470f3a27f8c     True
6	
7	          sheet  rows  filled_cols                                                                                     header
8	         Fig.1F     7            2                                                                       RA (µm2) | AId (µm2)
9	         Fig.1G     8           26 radius | 20µm | radius | 40µm | radius | 60µm | radius | 80µm | radius | 100µm | radius | 
10	         Fig.1H     7            2                                                   RA (spines/micron) | AId (spines/micron)
11	        Fig. 2D    40            2                                                                         RA (ms) | AId (ms)
12	         Fig.2E    40            2                                                                       RA (V/s) | AId (V/s)
13	         Fig.2G    14            2                                                                         RA (ms) | AId (ms)
14	         Fig.2H    14            2                                                                       RA (V/s) | AId (V/s)
15	         Fig.3B    41           12  0pA | 0pA | 100pA | 100pA | 200pA | 200pA | 300pA | 300pA | 400pA | 400pA | 500pA | 500pA
16	         Fig.3D    15           12  0pA | 0pA | 100pA | 100pA | 200pA | 200pA | 300pA | 300pA | 400pA | 400pA | 500pA | 500pA
17	         Fig.4C     7            2                                                                                   RA | AId
18	         Fig.4D     7            2                                                                                   RA | AId
19	         Fig.4G    
[... 616 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat > /tmp/claude/results.py <<'EOF'
import json
R = {}
R["fig1f-soma-area-similar"] = """**Result: reproduced.** Soma areas are 226.9 +- 20.9 um2 for 6 RAPNs and 198.7 +- 23.1 um2 for 6 AId neurons; Student's t = 0.907 (paper 0.91), p = 0.386, so the paper's test finds no difference."""
R["fig1g-sholl-aid-more-complex"] = """**Result: reproduced.** The region by radius interaction gives F(9, 100) = 2.92, p = 0.0041, the legend's values (reading (a)). AId neurons have more mean intersections than RAPNs at 9 of 10 radii, and Tukey's test finds AId higher at 40 um (p = 0.014) and 60 um (p = 0.0031). AId intersections fall to 0.33 at 180 um and 0.17 at 200 um."""
R["fig1h-spine-density"] = """**Result: reproduced.** AId 0.946 +- 0.073 and RAPN 0.403 +- 0.046 spines/um (6 cells each), both within tolerance; Student's t = 6.291 (paper 6.29), p = 9e-05, a ratio of 2.35."""
R["figs1c-shutu-segment-density"] = """**Result: reproduced.** Over 62 RA and 56 AId segments, Welch's t = 7.495, p = 1.1e-10, with AId higher, and the ratio of mean densities is 1.86, inside 1.5 to 2.5. The paper's printed t = 7.75 and p = 3.76e-12 are those of Student's t-test on these values (t = 7.755, p = 3.76e-12), not Welch's."""
R["figs1d-spine-areas"] = """**Result: partially reproduced.** With 1194 RA and 1824 AId spines (the legend's counts), the KS test gives D = 0.249, p = 7.9e-40, and the median AId spine (0.753 um2) is smaller than the median RA spine (1.210 um2); 60% of AId and 36% of RA spines are below 1 um2. Significance and direction hold, but D is outside 0.19 +- 0.019. The paper's D = 0.19 and p = 7.8e-16 do not agree with each other at these sample sizes: p = 7.8e-16 corresponds to D = 0.157."""
R["figs1e-spine-density-profile"] = """**Result: reproduced, resting on an assumption.** In both cell types the 10 um profile is low near the soma (RA 0.100 and AId 0.262 spines/um in the first bin), rises to a maximum (RA 0.452 at 70 to 80 um, AId 0.805 at 50 to 60 um) and falls toward the distal end (RA 0.044, AId 0.000 in the last bin). Read as the rule is written, with any bin higher than both neighbours counted as a local maximum (readings 1 and 2), neither profile passes: RA has bumps of 0.444 at 50 um (on the main peak's plateau) and 0.258 at 120 um, and AId has 0.682 at 90 um and 0.599 at 110 um. With 20 um bins (reading 3), or with peaks that stand out by at least 10% of the main peak (reading 4), both profiles have a single maximum. Reading 4 is adopted, since a bin-to-bin fluctuation is not a second mode; the outcome rests on that choice."""
R["cm-surface-area-similar"] = """**Result: reproduced (the ShuTu comparison not tested).** Areas from Cm at 1 uF/cm2 are 11525.2 +- 2276.5 um2 for 8 RAPNs and 7581.5 +- 1567.5 um2 for 6 AId neurons, both within tolerance; Student's t = 1.326 (paper 1.331), p = 0.210. The shrinkage-adjusted ShuTu totals cannot be computed, as the dataset holds no reconstructions."""
R["table1-passive-minor-differences"] = """**Result: not reproduced.** Five of the six tests fall on the paper's side of 0.05, and tau_m at 40 C is longer in RAPNs (t = 2.735, p = 0.012). The 40 C input resistance does not differ as deposited (RAPN 185.09 +- 15.02, AId 256.50 +- 80.71 MOhm, t = -0.834, p = 0.41), and the AId mean is outside 129.08 +- 8.81. This rests on two AId cells stored at 926 and 772 MOhm, ten times the 92.5 and 77.3 MOhm their tau and Cm give. With those two values replaced by tau/Cm, the AId mean is 129.15 +- 8.81 and t = 3.280, p = 0.0036, the paper's values. The deposited 40 C passive data have 11 RAPNs, where Table 1 gives N = 10. The 11-cell values give Table 1's RAPN means (17.2 ms, 96.1 pF, 185.2 MOhm) and t statistics."""
R["fig2dg-halfwidth"] = """**Result: reproduced.** At 24 C RAPN 0.570 +- 0.020 and AId 1.231 +- 0.046 ms (39 and 36 cells), Mann-Whitney U = 11, p = 2.4e-13; at 40 C 0.158 +- 0.011 and 0.321 +- 0.009 ms (13 and 11), Student's t = 11.331, p = 1.2e-10. All four means are within their SEMs of the paper's, and the AId/RAPN ratios are 2.16 and 2.04."""
R["fig2eh-max-repolarization"] = """**Result: reproduced.** At 24 C RAPN 181.9 +- 7.8 and AId 64.5 +- 3.7 V/s, U = 14, p = 3.1e-13; at 40 C 764.7 +- 92.4 and 482.3 +- 55.2 V/s, Student's t = 2.504, p = 0.020. The 40 C difference is 36.9% of the RAPN mean (reading (a); paper 37%). At 24 C the same reading gives 64.5% (reading (b), 182%), against the printed 76%, which the criterion reports but does not judge."""
R["fig2-max-depolarization"] = """**Result: reproduced.** At 24 C RAPN 658.4 +- 26.5 and AId 477.1 +- 24.6 V/s, t = 4.988, p = 4.0e-6, a difference of 27.5% under reading (a), within 29 +- 2.9%. At 40 C the rates (1288.5 and 1339.4 V/s) do not differ (t = -0.464, p = 0.65)."""
R["table1-shared-spike-properties"] = """**Result: partially reproduced.** Threshold, amplitude and peak do not differ at either temperature (p from 0.053 to 0.74), but the AHP does, at 24 C (t = -4.090, p = 0.00011, RAPN 3.47 mV more negative) and at 40 C (t = 3.025, p = 0.0062, AId 3.52 mV more negative), as Table 1 itself reports. All 16 means are within Table 1's SEMs."""
R["table1-spontaneous-rate"] = """**Result: reproduced.** At 24 C 13.64 +- 1.48 against 12.92 +- 1.15 Hz, Student's t = 0.382, p = 0.70. At 40 C, 41.00 +- 6.70 against 13.17 +- 2.48 Hz for the 12 deposited AId cells, Mann-Whitney U = 14 (the paper's U), p = 0.00055. With the 11 AId cells that have spike properties, AId 12.09 +- 2.44 Hz and p = 0.00032. All four means are within tolerance; the 12-cell AId mean and U match Table 1, which gives N = 11."""
R["fig3bd-evoked-rate"] = """**Result: reproduced.** The region by current interaction gives F(5, 438) = 24.76, p = 5.5e-22 at 24 C and F(5, 138) = 8.69, p = 3.5e-7 at 40 C, the legends' F values (reading (a)). The AId mean is below the RAPN mean at every level from 100 to 500 pA at both temperatures, and Tukey's test separates them at 100 to 500 pA (p from 0.0068 down) at both temperatures."""
R["fig3-temperature-raises-rate"] = """**Result: reproduced.** The mean evoked rate is higher at 40 C than at 24 C at every level from 100 to 500 pA in both regions (RAPN 89.2 against 35.8 up to 212.6 against 79.5 spikes/s; AId 38.5 against 25.1 up to 101.7 against 40.2)."""
R["fig4c-tea-halfwidth"] = """**Result: reproduced.** Fold changes 1.768 +- 0.064 (6 RAPNs) and 1.364 +- 0.072 (5 AId), Student's t = 4.184, p = 0.0024. Half-widths 0.523 to 0.926 ms (RAPN) and 1.244 to 1.709 ms (AId), changes of 76.8% and 36.4% under reading (a), all within tolerance."""
R["fig4d-tea-repolarization"] = """**Result: reproduced.** Fold changes 0.515 (RAPN) and 0.756 (AId), t = 3.782 in magnitude, p = 0.0043, the RAPN decrease larger. Rates 196.8 to 101.8 V/s (RAPN) and 51.6 to 39.5 V/s (AId), decreases of 48.5% and 24.4% under reading (a), all within tolerance."""
R["fig4g-4ap-halfwidth"] = """**Result: reproduced.** Under reading (b), all 8 deposited RAPNs: fold changes 1.930 against 1.358 (6 AId), t = 2.759 (the legend's value), p = 0.017; RAPN 0.526 to 0.979 ms (93.0%), AId 1.096 to 1.487 ms (35.8%), all within tolerance. Under reading (a), 7 RAPNs, the cell left out cannot be named; all eight choices give p < 0.05 (0.0085 to 0.033) and seven of the eight keep every value within tolerance."""
R["fig4h-4ap-repolarization"] = """**Result: reproduced.** From the before/after values of Fig4-SuppFig.1C and D, with all 8 RAPNs, the fold changes are 0.649 against 0.919 (6 AId), t = 2.499 in magnitude (the legend's value), p = 0.028. Rates fall from 185.9 +- 21.7 to 109.9 +- 3.4 V/s (RAPN, 35.1%) and from 66.2 +- 3.3 to 61.9 +- 7.0 V/s (AId, 8.1%), all within tolerance. The Fig.4H sheet as deposited holds the TEA ratios of Fig.4D (t = 3.782) and is not used. Leaving one RAPN out gives p from 0.0068 to 0.051."""
R["figs4-1-paired-broadening"] = """**Result: reproduced.** Paired t-tests give half-width t = 10.902 (TEA RAPN), 4.510 (TEA AId), 8.063 (4-AP RAPN) and 3.378 (4-AP AId), all p < 0.05 (0.00009 to 0.020) with half-widths larger after the drug. The repolarization tests give 20.282, 4.255, 3.283 and 1.030 in magnitude, the printed values, and the AId 4-AP test is not significant (p = 0.35)."""
R["figs4-2-other-blockers-no-effect"] = """**Result: reproduced.** All 12 paired tests give p >= 0.05 (0.082 to 0.961). Ten t statistics match the printed ones. The XE991 AId half-width and repolarization tests give t = -1.816 and 1.436, where the legend prints 0.14 and 0.144."""
R["fig5a-tea-evoked-rapn"] = """**Result: reproduced (spikes/s only).** The drug by current interaction in RAPNs gives F(1.279, 7.672) = 27.69, p = 0.0006, the legend's values; in AId F(1.863, 11.18) = 0.306, p = 0.73. RAPN firing at +500 pA falls from 93.1 to 60.1 spikes/s, 35.0 +- 4.1%, within tolerance. The instantaneous and steady-state frequencies are not in the dataset and were not tested."""
R["fig5c-4ap-evoked-rapn"] = """**Result: reproduced (spikes/s only).** The interaction gives F(1.256, 8.794) = 41.87, p = 8.0e-5 in RAPNs and F(1.133, 5.665) = 1.58, p = 0.26 in AId, the legend's values. RAPN firing at +500 pA falls from 75.4 to 46.4 spikes/s, 36.8 +- 3.9%, within 36.8 +- 10.9. The instantaneous and steady-state frequencies were not tested."""
R["figs5-1-tea-washout"] = """**Result: reproduced.** TEA: half-width F = 53.07, GG degrees of freedom (1.189, 5.946), p = 0.0003 (6 cells), and spikes/s at +300 pA F = 13.13, (1.092, 3.275), p = 0.031 (4 cells), both the legend's values. Recovery under reading (a) is 82.4% and 98.5%, within tolerance (reading (b), 112.6% and 99.5%). 4-AP with 12 min washout, the criterion's reading: p = 0.43 (half-width) and 0.24 (spikes/s), both above 0.05, but only 2 of the 4 cells have a 12 min value. With 3 or 6 min washout the 4-AP spike count test gives p = 0.0079 and 0.0093, with each cell's last washout p = 0.028; the half-width tests stay above 0.05 under every reading."""
R["figs5-2-other-blockers-evoked"] = """**Result: partially reproduced.** Part (1) holds: the six interactions fall on the paper's side of 0.05 (DTX RAPN p = 0.0019, AId 0.285; XE991 RAPN 0.00067, AId 0.038; iberiotoxin RAPN 0.269, AId 0.175), each reproducing the legend's F. Part (2), the mean per-cell change at +500 pA in RAPNs (reading (a)), holds for DTX (12.6%) and XE991 (8.9%) but not for iberiotoxin (705.5%), against 35.0% for TEA and 36.8% for 4-AP. The iberiotoxin mean is driven by one cell that fired 2 spikes before the drug and 87 with it (+4250%); the change of means is 16.0% (reading (b)) and the median 3.4%, both below TEA and 4-AP."""
R["fig6b-high-threshold-ik"] = """**Result: reproduced.** Means are 12.23 +- 1.16 and 4.76 +- 0.68 nA at 0 mV and 0.78 +- 0.11 and 0.385 +- 0.035 nA at -30 mV (RAPN and AId, 6 each), within tolerance. The region by voltage interaction gives F(1, 20) = 27.62, p = 3.8e-5, the legend's values (reading (a)). Tukey's test separates the regions at 0 mV (p < 0.0001) and not at -30 mV (p = 0.98)."""
R["fig6c-faster-a-type-peak"] = """**Result: reproduced.** Time to the A-type peak is 4.65 +- 0.42 ms in RAPNs and 6.20 +- 0.31 ms in AId neurons, within tolerance; Student's t = 2.951 in magnitude, p = 0.0145, with RAPNs earlier."""
R["fig6ef-tea-reduces-ik-more-in-rapn"] = """**Result: reproduced.** TEA reduces the A-type peak by 55.7 +- 4.4% in RAPNs and 22.0 +- 4.9% in AId neurons (t = 5.062 in magnitude, p = 0.0005), and the current at 200 ms by 41.3 +- 5.2% and 22.2 +- 7.0% (t = 2.200 in magnitude, p = 0.052), all four within tolerance, with the larger decreases in RAPNs."""
R["figs6-1-inactivation-similar"] = """**Result: reproduced.** The deposited ratios (6 RAPNs, 5 AId) give Student's t = -0.084 (paper 0.08), p = 0.94; their reciprocals give t = 0.008, p = 0.99."""
R["fig6hij-tea-sensitive-current"] = """**Result: reproduced.** The TEA-sensitive A-type peak is 4.69 +- 0.36 against 1.14 +- 0.27 nA (t = 7.528, p < 0.0001) and the current at 200 ms 5.00 +- 0.72 against 1.34 +- 0.49 nA (t = 4.028, p = 0.0030). The time to peak is 4.49 +- 0.44 against 5.78 +- 0.40 ms (t = 2.118 in magnitude, p = 0.063), earlier in RAPNs. All six means are within tolerance."""
R["genomics-kcnc3-in-zebra-finch"] = """**Result: reproduced, resting on an assumption.** A local alignment of human KCNC3 (NP_004968.2) with the LOC115491734 isoform X1 of Release 106 (XP_041568942.1) has 67.11% identity, within 68.32 +- 6.83 (69.60% for isoform X2). Global alignments give 59.08% over the alignment, or 77.78% over the shorter sequence, both outside. The local reading is adopted as the one closest to the BLAST alignments of the Methods. Within the Kv3 family, LOC115491734 aligns best with human KCNC3 (score 2211 against 2136 for KCNC1) and human KCNC3 best with LOC115491734, and the local alignment starts at human residue 82, consistent with a missing N-terminus. Synteny was not checked."""
R["genomics-kv31-conserved"] = """**Result: reproduced.** The zebra finch KCNC1 isoform X2 (XP_002197869.2, 585 aa) shares 96.41% identity with human Kv3.1b (NP_001106212.1, 585 aa) under every reading, within 96.5 +- 3.5."""
R["fig8a-aut5-rapn-spike"] = """**Result: reproduced (depolarization rate not tested).** In 7 RAPNs AUT5 narrows the half-width by 6.5 +- 2.1% (paired t = 2.838 in magnitude, p = 0.030) and raises the maximum repolarization rate by 12.1 +- 4.4% (t = 3.095, p = 0.021), both within tolerance. In 7 AId neurons neither changes (t = 1.483, p = 0.19; t = 1.523, p = 0.18). The maximum depolarization rate with AUT5 is not deposited."""
R["fig8bd-aut5-evoked"] = """**Result: reproduced (spikes/s only).** The uncorrected drug by current interaction gives F(5, 30) = 32.40 in RAPNs, the legend's F, with p = 3.1e-11 (the legend prints 3.1e-12, which this F and degrees of freedom do not give), and F(5, 30) = 1.66, p = 0.175 in AId. RAPN firing at +500 pA rises from 66.0 to 82.1 spikes/s, 25.7 +- 6.1%, within tolerance. The steady-state and instantaneous frequencies are not in the dataset and were not tested."""
json.dump(R, open("/tmp/claude/results.json", "w"), indent=1)
print(len(R))
EOF
python3 /tmp/claude/results.py
```

```
Mon Dec 21 13:38:52 UTC 2026
34
```

**Agent calls Bash**

```bash
cd /tmp/claude && python3 - <<'E'
s=open('build_nb_part2.py').read()
old='    print(aov.round(6).to_string())'
new='    with pd.option_context("display.float_format", "{:.4g}".format):\n        print(aov.to_string())'
assert old in s; s=s.replace(old,new); open('build_nb_part2.py','w').write(s)
s=open('build_nb_part1.py').read()
old='print(aov.round(5).to_string())'
new='with pd.option_context("display.float_format", "{:.4g}".format):\n    print(aov.to_string())'
assert old in s; s=s.replace(old,new); open('build_nb_part1.py','w').write(s)
E
grep -n "aov.round" /tmp/claude/build_nb_part*.py
```

```
/tmp/claude/build_nb_part3.py:344:print(aov.round(7).to_string())
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> /tmp/claude/results.py <<'EOF'
R["__summary__"] = """## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
| fig1f-soma-area-similar | dataset | reproduced |
| fig1g-sholl-aid-more-complex | dataset | reproduced |
| fig1h-spine-density | dataset | reproduced |
| figs1c-shutu-segment-density | dataset | reproduced |
| figs1d-spine-areas | dataset | partially reproduced |
| figs1e-spine-density-profile | dataset | reproduced (assumption) |
| supp1-shutu-surface-areas | dataset | blocked: data missing |
| cm-surface-area-similar | dataset | reproduced (ShuTu part not tested) |
| table1-passive-minor-differences | dataset | not reproduced |
| fig2dg-halfwidth | dataset | reproduced |
| fig2eh-max-repolarization | dataset | reproduced |
| fig2-max-depolarization | dataset | reproduced |
| table1-shared-spike-properties | dataset | partially reproduced |
| table1-spontaneous-rate | dataset | reproduced |
| fig3bd-evoked-rate | dataset | reproduced |
| fig3-instantaneous-steady-state | dataset | blocked: data missing |
| fig3-temperature-raises-rate | dataset | reproduced |
| fig4c-tea-halfwidth | dataset | reproduced |
| fig4d-tea-repolarization | dataset | reproduced |
| fig4g-4ap-halfwidth | dataset | reproduced |
| fig4h-4ap-repolarization | dataset | reproduced |
| figs4-1-paired-broadening | dataset | reproduced |
| figs4-2-other-blockers-no-effect | dataset | reproduced |
| fig5a-tea-evoked-rapn | dataset | reproduced (spikes/s only) |
| fig5c-4ap-evoked-rapn | dataset | reproduced (spikes/s only) |
| figs5-1-tea-washout | dataset | reproduced |
| figs5-2-other-blockers-evoked | dataset | partially reproduced |
| fig6b-high-threshold-ik | dataset | reproduced |
| fig6c-faster-a-type-peak | dataset | reproduced |
| fig6ef-tea-reduces-ik-more-in-rapn | dataset | reproduced |
| figs6-1-inactivation-similar | dataset | reproduced |
| fig6hij-tea-sensitive-current | dataset | reproduced |
| fig7-kcnc1-higher-in-ra | dataset | blocked: data missing |
| fig7-kcnc2-4-not-differential | dataset | blocked: data missing |
| fig7-other-tea-sensitive-similar | dataset | blocked: data missing |
| genomics-kcnc3-in-zebra-finch | elsewhere (NCBI RefSeq) | reproduced (assumption) |
| genomics-kv31-conserved | elsewhere (NCBI RefSeq) | reproduced |
| genomics-kcnc1l-paralog | elsewhere (NCBI genomes) | blocked: not runnable |
| fig8a-aut5-rapn-spike | dataset | reproduced (depolarization rate not tested) |
| fig8-aut5-waveform-shifts | dataset | blocked: data missing |
| fig8bd-aut5-evoked | dataset | reproduced (spikes/s only) |

**How the analysis differs from the paper's.** The deposit holds per-cell summary values, so no
spike, current or morphology measure is recomputed from traces or reconstructions: the tests and
group comparisons are run on the deposited values. Tukey's tests are run over all group by level
cell means; the post hoc tests of the repeated measures designs are stood in for by paired tests
with a Bonferroni correction. The 4-AP repolarization ratios come from the before/after sheet, as
the Fig.4H sheet repeats Fig.4D. The 4-AP washout uses the 2 cells with a 12 min value. The
spine density profile is averaged over points in 10 um bins, with no branch identity, and a
second maximum counts only with a prominence of 10% of the main peak (an assumption). Protein
identities use Biopython alignments in place of BLAST.

**What was found about the dataset.** Most of the paper's statistics come back from the
deposited values to the printed digits. The Fig.4H sheet (4-AP repolarization) is a copy of
Fig.4D (TEA). Two AId input resistances at 40 C are ten times what their tau and Cm give, and
change the Table 1 test. The spine areas give a KS D of 0.249 against the paper's 0.19. The
XE991 AId paired t statistics differ from the legend's. The in situ data are one pooled value per
gene, with no per-bird values. There are no traces, spike times or reconstructions, and the AUT5
peak, threshold, AHP and depolarization rate are not deposited. The spine density profile sheet
has no branch identifiers, the Fig. 6 supplement sheet holds the inverse of the ratio the Results
define, and the Fig.1G sheet has six unlabelled cells outside its table.
"""
json.dump(R, open("/tmp/claude/results.json", "w"), indent=1)
EOF
python3 /tmp/claude/results.py; . $TMPDIR/v/bin/activate; python /tmp/claude/build_nb_part4.py
```

```
34
133 cells
```

**Agent**

Now the entry files.

**Agent calls Bash**

```bash
cd entries/zemel-2023 && cat > requirements.in <<'E'
biopython
matplotlib
numpy
openpyxl
pandas
requests
scipy
statsmodels
E
cat > entry.yaml <<'E'
schema_version: 1
name: zemel-2023
type: reproduction
title: Kv3 channels and ultranarrow spikes in songbird RA projection neurons (Zemel et al. 2023)
description: Tests the findings of Zemel, Nevue, Tavares, Dagostin, Lovell, Jin, Mello and von
  Gersdorff (2023) on Dryad doi:10.5061/dryad.1zcrjdfvs (version 245933), a workbook of per-cell
  summary values behind the paper's figures and Table 1. It compares morphology, passive and spike
  properties, evoked firing, the effects of Kv3 blockers and of AUT5, and potassium currents between
  RA projection neurons and AId neurons. Two protein identities are tested on NCBI RefSeq. The in
  situ hybridization is deposited only as one pooled value per gene, and the deposit holds no traces
  or reconstructions.
license: Apache-2.0
notebooks:
- path: reproduce_zemel_2023.ipynb
  title: Reproducing Zemel et al. (2023) from Dryad 1zcrjdfvs
  runtime_minutes: 1
helpers:
- zemel.py
related:
- id: dryad:1zcrjdfvs/245933
  relation: uses_data
- id: doi:10.7554/elife.81992
  relation: reproduces
E
cd ../..; date -u; timeout 1200 python tools/entry.py lock entries/zemel-2023 2>&1 | tail -5
```

```
Mon Dec 21 13:39:27 UTC 2026
wrote zemel-2023/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Write**

```json
{
 "file_path": "entries/zemel-2023/README.md",
 "content": "# Zemel, Nevue, Tavares, Dagostin, Lovell, Jin, Mello & von Gersdorff (2023) from Dryad 1zcrjdfvs\n\nTests the findings of [Zemel et al. (2023)](https://doi.org/10.7554/elife.81992) on\n[Dryad doi:10.5061/dryad.1zcrjdfvs](https://doi.org/10.5061/dryad.1zcrjdfvs), version 245933. The\ndataset is one workbook with a sheet per figure panel and one for Table 1: per-cell summary values\n(half-widths, rates, spike counts per current step, potassium currents), per-segment and per-spine\nmorphology values, and one pooled row per gene for the in situ hybridization.\n\n| Claim | Outcome |\n|---|---|\n| Morphology: soma area, Sholl analysis, spine density, ShuTu segment densities (Figure 1, Fig. 1 supplement 1C) | Reproduced |\n| Spine area distributions (KS test) | Partially reproduced: D is 0.249, not 0.19 |\n| Spine density profile is unimodal | Reproduced, resting on an assumption about what counts as a second peak |\n| ShuTu surface areas and volumes | Blocked: data missing |\n| Surface area from capacitance | Reproduced (the ShuTu comparison not tested) |\n| Passive properties (Table 1) | Not reproduced: two deposited 40 C input resistances are ten times their value |\n| Half-width, repolarization and depolarization rates, spontaneous rate (Table 1, Figure 2) | Reproduced |\n| Threshold, amplitude, peak and AHP similar | Partially reproduced: the AHP differs, as in Table 1 |\n| Evoked firing and temperature (Figure 3) | Reproduced; instantaneous and steady-state frequencies blocked |\n| TEA and 4-AP on spikes and evoked firing (Figures 4 and 5, supplements) | Reproduced |\n| Other blockers on evoked firing | Partially reproduced: the mean iberiotoxin change is driven by one cell |\n| Potassium currents (Figure 6) | Reproduced |\n| In situ hybridization (Figure 7, three claims) | Blocked: no per-bird values |\n| Zebra finch KCNC3 and Kv3.1b identities (NCBI RefSeq) | Reproduced |\n| KCNC1L paralog across genomes | Blocked: not runnable |\n| AUT5 (Figure 8) | Reproduced for half-width, repolarization and spike counts; peak, threshold and AHP blocked |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/zemel-2023-01.yaml`](../../attempts/zemel-2023-01.yaml).\n\nChecks made on the data: the staged files against Dryad's sizes and SHA-256 digests; the units and\nranges of every Table 1 variable; the Fig. 2 sheets and the 0 pA spike counts against Table 1;\ncapacitance against tau / Rin in every cell; every numeric column of every sheet against every\nother, for data deposited twice; the ratio sheets of Figure 4 against the before/after sheets; and\nthe group sizes against the paper's.\n\n- `reproduce_zemel_2023.ipynb`: the analysis. It runs in under a minute, most of it reading the\n  workbook and fetching 15 protein sequences from NCBI.\n- `zemel.py`: reading the workbook, the statistics (Student's and paired t-tests, Mann-Whitney,\n  ordinary and repeated measures ANOVAs with the Greenhouse-Geisser correction), and the protein\n  alignments. Other notebooks on this dataset can import it.\n\nThe workbook is read from `/tmp/dryad/1zcrjdfvs/245933/`, where it is staged before a run (Dryad\ndownloads need a token; see docs/archives/dryad.md).\n"
}
```

```
File created successfully at: entries/zemel-2023/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; timeout 3000 python tools/entry.py all entries/zemel-2023 2>&1 | tail -25
```

```
Mon Dec 21 13:39:41 UTC 2026
Installed kernelspec registry-zemel-2023 in executed/zemel-2023/.venv/share/jupyter/kernels/registry-zemel-2023
0 error(s)
pass  reproduce_zemel_2023.ipynb  (17 s)
```

**Agent**

The entry runs in 17 s with no errors. Next I'll check the executed copy's ANOVA printouts.

**Agent calls Bash**

```bash
ls executed/zemel-2023/; . $TMPDIR/v/bin/activate; python - <<'E'
import nbformat
nb=nbformat.read('executed/zemel-2023/reproduce_zemel_2023.ipynb',as_version=4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if c.cell_type=='code' and any(x in t for x in ['claim:fig3bd-evoked-rate','claim:fig1g-sholl-aid-more-complex']):
        for o in c.outputs:
            if o.output_type=='stream': print(o.text[:900])
    if c.cell_type=='code':
        for o in c.outputs:
            if o.output_type=='error': print('ERR',t)
E
```

```
reproduce_zemel_2023.ipynb
result.json
           sum_sq  df     F         p  df_resid
C(a)        136.5   1 34.22 6.241e-08       100
C(b)         2814   9 78.36 2.839e-41       100
C(a):C(b)     105   9 2.923  0.004072       100
Residual      399 100   NaN       NaN       100

     RA mean  AId mean  Tukey p (AId vs RA)
20      5.50      8.50               0.5117
40      8.33     13.00               0.0140
60      9.83     15.00               0.0031
80     11.50     14.67               0.4083
100    10.17     12.83               0.7214
120     6.17      8.33               0.9371
140     3.50      4.33               1.0000
160     1.67      1.00               1.0000
180     0.17      0.33               1.0000
200     0.00      0.17               1.0000
AId above RA at 9 of 10 radii; Tukey p < 0.05 at [40, 60] um
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/spikes\/s in {ra.min():.0f} to {max(ra.max(), aid.max()):.0f}/spikes\/s in {min(ra.min(), aid.min()):.0f} to {max(ra.max(), aid.max()):.0f}/' /tmp/claude/build_nb_part2.py; grep -n "spikes/s in" /tmp/claude/build_nb_part2.py; head -30 attempts/chan-2024-01.yaml; grep -n "^verifications\|^findings\|^inputs" attempts/chan-2024-01.yaml
```

```
155:    print(f"--- {temp} C, {len(ra)} RA and {len(aid)} AId cells, spikes/s in {min(ra.min(), aid.min()):.0f} to {max(ra.max(), aid.max()):.0f}")
schema_version: 3
id: chan-2024-01
datasets:
- archive: dryad
  id: vt4b8gtzk
  version: '289757'
  doi: 10.5061/dryad.vt4b8gtzk
  relation: primary
paper: doi:10.1126/science.adi0858
date: 2026-11-26
entry: chan-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-19
[... 14 more lines not kept]
```

**Agent**

Now the attempt record.

**Agent calls Write**

```json
{
 "file_path": "attempts/zemel-2023-01.yaml",
 "content": "schema_version: 3\nid: zemel-2023-01\ndatasets:\n- archive: dryad\n  id: 1zcrjdfvs\n  version: '245933'\n  doi: 10.5061/dryad.1zcrjdfvs\n  relation: primary\npaper: doi:10.7554/elife.81992\ndate: 2026-12-21\nentry: zemel-2023\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50809323212\ninputs:\n- what: Protein sequences from NCBI RefSeq for the two genomics claims marked data elsewhere, read\n    by accession.version. Human KCNC1 isoform 1 (Kv3.1b) NP_001106212.1, KCNC2 NP_631874.1, KCNC3\n    NP_004968.2, KCNC4 NP_004969.2. Zebra finch (assembly GCF_003957565.2) KCNC1 isoforms\n    XP_002197869.2, XP_012429562.1, XP_012429561.1, XP_072785797.1, XP_030129714.1 and\n    XP_030129715.1, KCNC2 XP_030115852.4, KCNC4 XP_030111648.3, and LOC115491734 (the paper's KCNC3)\n    XP_041568942.1, XP_041568942.2 and XP_041568943.1.\n  source: https://www.ncbi.nlm.nih.gov/protein/ (RefSeq, by accession.version, fetched with\n    E-utilities efetch)\noutcomes:\n- claim: fig1f-soma-area-similar\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig1f-soma-area-similar\n  notes: Soma areas 226.9 +- 20.9 um2 (6 RAPNs) and 198.7 +- 23.1 um2 (6 AId); Student's t = 0.907\n    (paper 0.91), p = 0.386.\n- claim: fig1g-sholl-aid-more-complex\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig1g-sholl-aid-more-complex\n  notes: The region by radius interaction gives F(9, 100) = 2.92, p = 0.0041, the legend's values\n    (reading (a)); the radius main effect (reading (b)) gives F = 78.36. AId exceed RAPNs in mean\n    intersections at 9 of 10 radii (20 to 200 um), and Tukey's test finds AId higher at 40 um (p =\n    0.014) and 60 um (p = 0.0031). AId intersections are 0.33 at 180 um and 0.17 at 200 um.\n  deviations:\n  - Tukey's test is run over all 20 region by radius cell means, keeping the within-radius pairs;\n    the paper does not say which family Prism used.\n- claim: fig1h-spine-density\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig1h-spine-density\n  measured:\n  - 0.946\n  - 0.403\n  notes: AId 0.946 +- 0.073 and RAPN 0.403 +- 0.046 spines/um, 6 cells each; Student's t = 6.291\n    (paper 6.29), p = 9e-05.\n  deviations:\n  - The sheet holds one density per cell, already averaged over its 30 um segments, so the\n    per-segment averaging is taken as deposited.\n- claim: figs1c-shutu-segment-density\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs1c-shutu-segment-density\n  notes: 62 RA and 56 AId segments; Welch's t = 7.495, p = 1.1e-10, AId higher; ratio of means\n    1.86. Student's t-test on the same values gives t = 7.755, p = 3.76e-12, the numbers the legend\n    prints as Welch's.\n  deviations:\n  - Segment densities are taken as deposited, after the Methods' exclusions; the rolling window\n    cannot be redone without the reconstructions.\n- claim: figs1d-spine-areas\n  outcome: partially_reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs1d-spine-areas\n  measured: 0.249\n  notes: With the legend's 1194 RA and 1824 AId spines, the KS test gives D = 0.249, p = 7.9e-40,\n    outside 0.19 +- 0.019. AId spines are smaller (median 0.753 against 1.210 um2; 60% against 36%\n    below 1 um2), so significance and direction hold. At these sample sizes the paper's p = 7.8e-16\n    corresponds to D = 0.157, so its D and p do not agree with each other either.\n- claim: figs1e-spine-density-profile\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs1e-spine-density-profile\n  notes: In 10 um bins both profiles are low near the soma (RA 0.100, AId 0.262 spines/um), peak (RA\n    0.452 at 70 um, AId 0.805 at 50 um) and fall distally (RA 0.044, AId 0.000 in the last bin).\n    Counting any bin above both neighbours as a local maximum (readings 1 and 2), RA has 0.444 at 50\n    um, on the main peak's plateau, and 0.258 at 120 um, and AId has 0.682 at 90 um and 0.599 at\n    110 um, all above half the main peak, which would make the claim not reproduced. With 20 um bins\n    (reading 3), or counting only peaks with a prominence of 10% of the main one (reading 4), each\n    profile has one maximum. Question for the paper's authors. How were the average profiles of\n    Figure 1, figure supplement 1E computed (per branch or over points, binned or smoothed, over\n    what width)?\n  deviations:\n  - The sheet has no branch column, so the profile is averaged over all points in each 10 um bin,\n    not per branch; distance runs give 59 RA and 53 AId runs where the legend gives 96 and 95\n    branches.\n  - Assumption. What counts as a second local maximum is not fixed by the paper, which judges\n    unimodality by eye, or by the claims file. Reading 4 (prominence of at least 10% of the main\n    peak, 10 um bins) is adopted, since a bin-to-bin fluctuation on a plateau or in a sparse tail is\n    not a second mode. Readings 1 and 2 give not reproduced, readings 3 and 4 reproduced; all four\n    are shown.\n- claim: supp1-shutu-surface-areas\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The surface areas and volumes come from the ShuTu reconstructions (SWC files and soma\n    masks). The dataset holds none of them, and no per-cell surface area or volume; the only source\n    of the values is the paper's Supplementary file 1. The Dryad file list has only the workbook and\n    its README.\n- claim: cm-surface-area-similar\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:cm-surface-area-similar\n  notes: Areas from the 24 C Cm at 1 uF/cm2 are 11525.2 +- 2276.5 um2 (8 RAPNs) and 7581.5 +- 1567.5\n    um2 (6 AId), both within tolerance; Student's t = 1.326 (paper 1.331), p = 0.210. The\n    shrinkage-adjusted ShuTu totals (expected 8207.5 and 9031.9 um2) cannot be computed from the\n    dataset, which holds no reconstructions, so that half of the claim is untested.\n  deviations:\n  - The ShuTu totals are not tested (no reconstructions in the dataset).\n- claim: table1-passive-minor-differences\n  outcome: not_reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:table1-passive-minor-differences\n  measured:\n  - 17.39\n  - 15.22\n  - 17.23\n  - 13.27\n  - 115.25\n  - 75.82\n  - 96.05\n  - 106.85\n  - 176.55\n  - 209.15\n  - 185.09\n  - 256.5\n  notes: Five of six tests fall on the paper's side of 0.05 (tau_m 40 C t = 2.735, p = 0.012), and\n    eleven of twelve means are within Table 1's SEM. The 40 C input resistance does not differ as\n    deposited (RAPN 185.09 +- 15.02, AId 256.50 +- 80.71 MOhm, t = -0.834, p = 0.41). Two AId cells\n    are stored at 926 and 772 MOhm, ten times the 92.5 and 77.3 MOhm their tau and Cm give; with\n    those replaced by tau/Cm the AId mean is 129.15 +- 8.81 and t = 3.280, p = 0.0036, Table 1's\n    values. The failure is a data error in the deposit, not a difference from the paper's\n    analysis.\n  deviations:\n  - The 40 C passive properties have 11 RAPNs in the deposit, where Table 1 gives N = 10; the 11\n    cells give Table 1's RAPN means and t statistics, so all 11 are used.\n  - The fits of tau_m and the V-I slopes cannot be redone without traces; per-cell values are taken\n    as deposited.\n- claim: fig2dg-halfwidth\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig2dg-halfwidth\n  measured:\n  - 0.57\n  - 1.231\n  - 0.158\n  - 0.321\n  notes: 24 C, RAPN 0.570 +- 0.020 and AId 1.231 +- 0.046 ms (39 and 36), U = 11, p = 2.4e-13. 40 C,\n    0.158 +- 0.011 and 0.321 +- 0.009 ms (13 and 11), t = 11.331, p = 1.2e-10. Ratios 2.16 and 2.04.\n  deviations:\n  - Per-cell half-widths are taken as deposited; the spike averaging (open detail A) cannot be\n    redone without traces.\n- claim: fig2eh-max-repolarization\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig2eh-max-repolarization\n  measured:\n  - 181.9\n  - 64.5\n  - 764.7\n  - 482.3\n  - 64.5\n  - 36.9\n  notes: 24 C, 181.9 +- 7.8 and 64.5 +- 3.7 V/s, U = 14, p = 3.1e-13. 40 C, 764.7 +- 92.4 and 482.3 +-\n    55.2 V/s, t = 2.504, p = 0.020. The 40 C difference is 36.9% under reading (a) (58.6% under\n    (b)). At 24 C reading (a) gives 64.5% and (b) 182%, against the printed 76%, which the\n    criterion reports and does not judge.\n- claim: fig2-max-depolarization\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig2-max-depolarization\n  measured:\n  - 658.4\n  - 477.1\n  - 1288.5\n  - 1339.4\n  - 27.5\n  notes: 24 C, t = 4.988, p = 4.0e-6, 27.5% under reading (a) (38.0% under (b)). 40 C, 1288.5 and\n    1339.4 V/s, t = -0.464, p = 0.65.\n- claim: table1-shared-spike-properties\n  outcome: partially_reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:table1-shared-spike-properties\n  measured:\n  - -55.27\n  - -53.73\n  - -52.04\n  - -52.68\n  - 92.78\n  - 89.01\n  - 96.33\n  - 102.84\n  - 37.4\n  - 35.49\n  - 44.5\n  - 50.33\n  - -71.86\n  - -68.39\n  - -65.68\n  - -69.2\n  notes: Threshold, amplitude and peak show no difference at either temperature (p 0.053 to 0.74).\n    The AHP differs at 24 C (t = -4.090, p = 0.00011) and 40 C (t = 3.025, p = 0.0062), as Table 1\n    reports. All 16 means are within Table 1's SEMs.\n- claim: table1-spontaneous-rate\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:table1-spontaneous-rate\n  measured:\n  - 13.64\n  - 12.92\n  - 41.0\n  - 13.17\n  notes: 24 C, t = 0.382, p = 0.70. 40 C with the 12 deposited AId cells, U = 14 (the paper's U), p =\n    0.00055; with the 11 AId cells that have spike properties, AId 12.09 +- 2.44 Hz, U = 9, p =\n    0.00032. Both readings reproduce.\n  deviations:\n  - Spontaneous rate is the Table1 `AP#` column (spikes in 1 s at 0 pA), which equals the 0 pA\n    column of Fig. 3B and 3D. At 40 C there are 12 AId values where Table 1 gives N = 11; the 12\n    give Table 1's mean and U.\n- claim: fig3bd-evoked-rate\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig3bd-evoked-rate\n  notes: Interaction F(5, 438) = 24.76, p = 5.5e-22 (24 C) and F(5, 138) = 8.69, p = 3.5e-7 (40 C),\n    the legends' F values; AId below RAPN at every level from 100 to 500 pA at both temperatures;\n    Tukey p from 0.0068 down at 100 to 500 pA. One RAPN and five AId cells at 24 C fire much less at\n    +500 pA than at their maximum (as deposited).\n  deviations:\n  - The current levels are 0 to 500 pA in 100 pA steps, from the sheets' headers (open detail D).\n  - Tukey's test over all 12 region by current cell means, as for the Sholl analysis.\n- claim: fig3-instantaneous-steady-state\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Instantaneous and steady-state frequencies need the first and last interspike intervals of\n    each step. The dataset holds spike counts per step only, with no spike times or traces (Dryad\n    file list, workbook sheets Fig.3B and 3D).\n- claim: fig3-temperature-raises-rate\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig3-temperature-raises-rate\n  notes: The 40 C mean exceeds the 24 C mean at every level from 100 to 500 pA in both regions (RAPN\n    89.2 against 35.8 up to 212.6 against 79.5 spikes/s; AId 38.5 against 25.1 up to 101.7 against\n    40.2). Mann-Whitney tests per level, shown as a variant, give p < 0.001 at every such level.\n- claim: fig4c-tea-halfwidth\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig4c-tea-halfwidth\n  measured:\n  - 0.523\n  - 0.926\n  - 1.244\n  - 1.709\n  - 76.8\n  - 36.4\n  notes: Fold changes 1.768 (6 RAPNs) and 1.364 (5 AId), t = 4.184, p = 0.0024.\n- claim: fig4d-tea-repolarization\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig4d-tea-repolarization\n  measured:\n  - 196.8\n  - 101.8\n  - 51.6\n  - 39.5\n  - 48.5\n  - 24.4\n  notes: Fold changes 0.515 and 0.756, t = 3.782 in magnitude, p = 0.0043, the RAPN decrease larger.\n- claim: fig4g-4ap-halfwidth\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig4g-4ap-halfwidth\n  measured:\n  - 0.526\n  - 0.979\n  - 1.096\n  - 1.487\n  - 93.0\n  - 35.8\n  notes: Reading (b), all 8 deposited RAPNs, gives t = 2.759 (the legend's), p = 0.017, and all\n    values within tolerance. Reading (a), 7 RAPNs, cannot name the cell left out; the eight choices\n    give p 0.0085 to 0.033, and seven of eight keep every value within tolerance.\n  deviations:\n  - The deposit has 8 RAPNs where the legend gives 7; the 8 give the legend's t statistic.\n- claim: fig4h-4ap-repolarization\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig4h-4ap-repolarization\n  measured:\n  - 185.9\n  - 109.9\n  - 66.2\n  - 61.9\n  - 35.1\n  - 8.1\n  notes: From Fig4-SuppFig.1C and D with all 8 RAPNs, fold changes 0.649 and 0.919, t = 2.499 in\n    magnitude (the legend's), p = 0.028. Leaving one RAPN out gives p 0.0068 to 0.051. The Fig.4H\n    sheet as deposited gives t = 3.782, the TEA test, as it repeats Fig.4D.\n  deviations:\n  - The 4-AP ratios are computed from the before/after sheet, since the Fig.4H sheet holds the TEA\n    ratios of Fig.4D.\n- claim: figs4-1-paired-broadening\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs4-1-paired-broadening\n  notes: Half-width paired t = 10.902, 4.510, 8.063 and 3.378 (TEA RAPN, TEA AId, 4-AP RAPN, 4-AP\n    AId), p 0.00009 to 0.020, all larger after the drug. Repolarization t = 20.282, 4.255, 3.283 and\n    1.030 in magnitude, matching the printed values; the AId 4-AP test p = 0.35.\n- claim: figs4-2-other-blockers-no-effect\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs4-2-other-blockers-no-effect\n  notes: All 12 paired tests give p >= 0.05 (0.082 to 0.961). Ten t statistics match the legend.\n    The XE991 AId tests give t = -1.816 (half-width) and 1.436 (repolarization), where the legend\n    prints 0.14 and 0.144.\n- claim: fig5a-tea-evoked-rapn\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig5a-tea-evoked-rapn\n  notes: RAPN interaction F(1.279, 7.672) = 27.69, p = 0.0006; AId F(1.863, 11.18) = 0.306, p = 0.73;\n    both the legend's. RAPN spikes/s at +500 pA fall 35.0 +- 4.1% (reading (a)), within tolerance.\n    The instantaneous and steady-state decreases (expected 29.3 and 33.7%) could not be tested.\n  deviations:\n  - The dataset holds spike counts only, so two of the three percentages (instantaneous and\n    steady-state frequency) are not tested; the outcome rests on the ANOVAs and the spikes/s change.\n  - The ANOVA term is the drug by current interaction with the Greenhouse-Geisser correction, which\n    reproduces the legend's F and degrees of freedom (open detail C).\n- claim: fig5c-4ap-evoked-rapn\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig5c-4ap-evoked-rapn\n  notes: RAPN interaction F(1.256, 8.794) = 41.87, p = 8.0e-5; AId F(1.133, 5.665) = 1.58, p = 0.26;\n    both the legend's. RAPN spikes/s at +500 pA fall 36.8 +- 3.9%, within 36.8 +- 10.9.\n  deviations:\n  - Spike counts only; the instantaneous and steady-state percentages (63.7 and 36.5%) are not\n    tested.\n- claim: figs5-1-tea-washout\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs5-1-tea-washout\n  measured:\n  - 82.4\n  - 98.5\n  notes: TEA half-width F = 53.07, GG df (1.189, 5.946), p = 0.0003 (6 cells); spikes/s at +300 pA F\n    = 13.13, (1.092, 3.275), p = 0.031 (4 cells); recoveries 82.4% and 98.5% under reading (a)\n    (112.6% and 99.5% under (b)). 4-AP with 12 min washout, p = 0.43 and 0.24, but only 2 of 4\n    cells have a 12 min value. With 3 or 6 min washout the 4-AP spike count test gives p = 0.0079\n    and 0.0093 (each cell's last washout, p = 0.028); the half-width stays above 0.05 under every\n    reading.\n  deviations:\n  - The 4-AP ANOVAs at 12 min have 2 cells, the only ones with a 12 min value; the legend gives no\n    N for them.\n- claim: figs5-2-other-blockers-evoked\n  outcome: partially_reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs5-2-other-blockers-evoked\n  notes: Part (1) holds. The six interactions reproduce the legends' F and fall on the paper's side\n    of 0.05 (DTX RAPN p = 0.0019, AId 0.285; XE991 0.00067 and 0.038 uncorrected, as the legends'\n    whole-number df show; iberiotoxin 0.269 and 0.175). Part (2) holds for DTX (12.6%) and XE991\n    (8.9%) but not for iberiotoxin, whose mean per-cell change at +500 pA is 705.5%, against 35.0%\n    (TEA) and 36.8% (4-AP); one cell went from 2 to 87 spikes (+4250%). Under reading (b) the\n    iberiotoxin change is 16.0% and the median per cell 3.4%, and part (2) would hold.\n  deviations:\n  - The percent change follows open detail B, reading (a), the claims file's main reading; reading\n    (b) is shown and would make the claim reproduced.\n- claim: fig6b-high-threshold-ik\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig6b-high-threshold-ik\n  measured:\n  - 12.23\n  - 4.76\n  - 0.78\n  - 0.385\n  notes: Region by voltage interaction F(1, 20) = 27.62, p = 3.8e-5 (reading (a), the legend's F);\n    the region main effect (reading (b)) gives F = 34.12, p = 1.0e-5. Tukey separates the regions at\n    0 mV (p < 0.0001) and not at -30 mV (p = 0.98).\n- claim: fig6c-faster-a-type-peak\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig6c-faster-a-type-peak\n  measured:\n  - 4.65\n  - 6.2\n  notes: Student's t = 2.951 in magnitude, p = 0.0145, RAPNs earlier.\n- claim: fig6ef-tea-reduces-ik-more-in-rapn\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig6ef-tea-reduces-ik-more-in-rapn\n  measured:\n  - 55.7\n  - 22.0\n  - 41.3\n  - 22.2\n  notes: A-type peak t = 5.062 in magnitude, p = 0.0005; I200ms t = 2.200, p = 0.052, larger decrease\n    in RAPNs (not required to be significant).\n- claim: figs6-1-inactivation-similar\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs6-1-inactivation-similar\n  notes: Student's t = -0.084 (paper 0.08), p = 0.94, 6 RAPNs and 5 AId; on the reciprocals t =\n    0.008, p = 0.99.\n  deviations:\n  - The deposited values are all above 1, the inverse of the ratio the Results define; the test is\n    run on them as deposited and on their reciprocals.\n- claim: fig6hij-tea-sensitive-current\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig6hij-tea-sensitive-current\n  measured:\n  - 4.49\n  - 5.78\n  - 4.69\n  - 1.14\n  - 5.0\n  - 1.34\n  notes: A-type peak t = 7.528, p < 0.0001; I200ms t = 4.028, p = 0.0030; time to peak t = 2.118 in\n    magnitude, p = 0.063, RAPNs earlier.\n- claim: fig7-kcnc1-higher-in-ra\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The criterion needs per-bird optical densities (a paired test across birds, or the ratio\n    in every bird). The Fig.7B and 7C sheets hold one pooled row per gene, with no birds, number of\n    birds or spread. For reference only, the pooled KCNC1 OD ratio is 5.08 and the cell count ratio\n    3.0.\n- claim: fig7-kcnc2-4-not-differential\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig7-kcnc1-higher-in-ra, no per-bird values. Pooled OD ratios are 0.83 (KCNC2), 1.25\n    (KCNC3) and 0.63 (KCNC4). No measure of the surrounding arcopallium is deposited.\n- claim: fig7-other-tea-sensitive-similar\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig7-kcnc1-higher-in-ra, no per-bird values. The pooled KCNQ2 cell count ratio is 0.48;\n    the other genes' pooled ratios range 0.56 to 0.93.\n- claim: genomics-kcnc3-in-zebra-finch\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:genomics-kcnc3-in-zebra-finch\n  measured: 67.11\n  notes: Local alignment of human KCNC3 with LOC115491734 isoform X1 (XP_041568942.1) gives 67.11%\n    identity (X1 version 2, 67.70%; X2, 69.60%). Global alignment gives 59.08% over the alignment\n    and 77.78% over the shorter sequence, both outside 61.5 to 75.2. Within the Kv3 family the\n    locus and human KCNC3 are each other's best match (local score 2211; next, KCNC1 2136), and the\n    local alignment begins at human residue 82, consistent with a missing N-terminus. Synteny is not\n    checked. Question for the paper's authors. Which alignment and identity measure gave 68.32%, and\n    on which isoforms?\n  deviations:\n  - Assumption. The identity measure is not stated; a Smith-Waterman alignment with BLOSUM62 and\n    BLAST's default gap costs, identities over the aligned length, is adopted as the closest reading\n    to the cross-species BLAST the Methods name. Global readings give values outside tolerance.\n  - The proteins are the current RefSeq records by accession.version; isoform X1 version 1 is the\n    one of Annotation Release 106. Biopython alignments stand in for BLAST.\n- claim: genomics-kv31-conserved\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:genomics-kv31-conserved\n  measured: 96.41\n  notes: Zebra finch KCNC1 isoform X2 (XP_002197869.2, 585 aa) and human Kv3.1b (NP_001106212.1, 585\n    aa) share 96.41% identity under local and global readings. The other zebra finch KCNC1\n    isoforms give 84.3 to 96.3%.\n  deviations:\n  - The zebra finch Kv3.1b isoform is taken to be the 585 aa isoform X2, the one of human Kv3.1b's\n    length; the paper does not name the accession.\n- claim: genomics-kcnc1l-paralog\n  outcome: blocked\n  blocked_by: not_runnable\n  notes: The claim rests on BLAST searches and inspection of synteny and sequence gaps across the\n    genome assemblies of many bird, reptile, amphibian and fish species (Methods, Comparative\n    genomics), a manual analysis that a notebook cannot repeat within its time limit. Nothing was\n    run.\n- claim: fig8a-aut5-rapn-spike\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig8a-aut5-rapn-spike\n  measured:\n  - 6.5\n  - 12.1\n  notes: RAPN half-width -6.5 +- 2.1% (paired t = 2.838 in magnitude, p = 0.030), repolarization\n    +12.1 +- 4.4% (t = 3.095, p = 0.021); AId t = 1.483 (p = 0.19) and 1.523 (p = 0.18). The RAPN\n    depolarization rate test could not be run.\n  deviations:\n  - The maximum depolarization rate with AUT5 is not deposited, so that part of the criterion is not\n    tested.\n- claim: fig8-aut5-waveform-shifts\n  outcome: blocked\n  blocked_by: data_missing\n  notes: AP peak, threshold and AHP before and with AUT5 are not in the dataset; the Fig.8A and 8C\n    sheets hold half-width and repolarization rate only.\n- claim: fig8bd-aut5-evoked\n  outcome: reproduced\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:fig8bd-aut5-evoked\n  notes: RAPN interaction F(5, 30) = 32.40 (the legend's), p = 3.1e-11 uncorrected; AId F(5, 30) =\n    1.66, p = 0.175. RAPN spikes/s at +500 pA rise 25.7 +- 6.1%, within tolerance (expected 25.7).\n    The steady-state increase (expected 24.3%) and the unchanged instantaneous frequency could not\n    be tested.\n  deviations:\n  - Spike counts only; the steady-state percentage and the instantaneous frequency test are not\n    run.\nfindings:\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: The Fig.4H sheet, described as the 4-AP ratios of maximum repolarization rate, is an\n    exact copy of the Fig.4D sheet (the TEA ratios), 6 RA and 5 AId values. The 4-AP ratios (8 RA\n    and 6 AId) can be rebuilt from Fig4-SuppFig.1C and D, and give the legend's t = 2.499; the\n    sheet as deposited gives t = 3.782.\n  notebook: reproduce_zemel_2023.ipynb\n  output: finding-fig4h-duplicates-fig4d\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: In the Table1 sheet two AId input resistances at 40 C are 926 and 772 MOhm, ten times\n    the 92.5 and 77.3 MOhm their time constant and capacitance give (Cm = tau/Rin holds within 0.4%\n    in every other cell). As deposited the AId mean is 256.5 +- 80.7 MOhm and the RAPN-AId\n    difference is not significant; with the two values divided by ten the mean is 129.15 +- 8.81\n    and t = 3.280, Table 1's values.\n  notebook: reproduce_zemel_2023.ipynb\n  output: finding-rin-40c-tenfold\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The in situ hybridization (Fig.7B and 7C) is deposited as one pooled row per gene, with\n    no per-bird values, number of birds or spread, so no comparison between RA and AId can be\n    tested. Three claims are blocked.\n  notebook: reproduce_zemel_2023.ipynb\n  output: finding-fig7-pooled-only\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The deposit holds summary values only. There are no current-clamp or voltage-clamp\n    traces, spike times, images or ShuTu reconstructions, so the instantaneous and steady-state\n    frequencies (Figures 3, 5 and 8), the ShuTu surface areas and volumes, and the AUT5 peak,\n    threshold, AHP and depolarization rate cannot be tested, and no per-cell measure can be\n    recomputed.\n- kind: other\n  about: data\n  severity: major\n  statement: The spine areas of Fig1-SuppFig.1D (1194 RA and 1824 AId, the legend's counts) give a\n    KS statistic D = 0.249, p = 7.9e-40, where the legend reports D = 0.19, p = 7.8e-16.\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs1d-spine-areas\n- kind: other\n  about: data\n  severity: minor\n  statement: The XE991 AId values of Fig4-SuppFig.2D give paired t = -1.816 (half-width) and 1.436\n    (repolarization rate), where the legend prints 0.14 and 0.144; the other ten paired t\n    statistics of Figure 4, figure supplement 2 match the legend. Neither test is significant\n    either way.\n  notebook: reproduce_zemel_2023.ipynb\n  output: claim:figs4-2-other-blockers-no-effect\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: Fig1-SuppFig.1E stacks distance and density pairs of all branches with no branch or\n    cell column. Runs of increasing distance give 59 RA and 53 AId runs where the legend gives 96\n    and 95 branches, so per-branch profiles cannot be recovered.\n  notebook: reproduce_zemel_2023.ipynb\n  output: finding-s1e-no-branch-ids\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: Fig6-SuppFig.1B holds values from 1.03 to 1.98 for every cell. The Results define the\n    measure as the current 8 ms after the A-type peak divided by the peak, which is below 1 for an\n    inactivating current, so the sheet holds the inverse ratio or a different measure; the README\n    does not say which.\n  notebook: reproduce_zemel_2023.ipynb\n  output: finding-s6-ratio-inverted\n- kind: other\n  about: data\n  severity: minor\n  statement: The Fig.1G sheet has six unlabelled numeric cells (0 0 0 0 0 0 and 0 0 0 0 0 1) in\n    columns 65 to 70 of its second and third rows, outside the labelled table of 20 columns.\n  notebook: reproduce_zemel_2023.ipynb\n  output: finding-fig1g-stray-cells\n- kind: other\n  about: paper\n  statement: Some group sizes the paper prints differ from the deposited data, whose values give\n    the paper's own statistics. Table 1 gives N = 10 RAPNs for the 40 C passive properties (11\n    deposited) and N = 11 AId neurons for the 40 C spontaneous rate (12 deposited), and the Figure\n    4G and 4H legends give N = 7 RAPNs (8 deposited, which give the printed t = 2.759 and 2.499).\n- kind: paper_inconsistency\n  statement: Several printed statistics disagree with the paper's own numbers. The 24 C maximum\n    repolarization rate is called 76% larger in RAPNs, while the printed means give 64.5% or 182%.\n    The Figure 8B legend's F(5, 30) = 32.40 gives p = 3.1e-11, not the printed 3.1e-12. The Figure\n    1, figure supplement 1D legend's D = 0.19 and p = 7.8e-16 do not agree at 1194 and 1824 spines\n    (that p corresponds to D = 0.157).\n- kind: other\n  about: paper\n  statement: The Figure 1, figure supplement 1C legend names Welch's t-test, but its t = 7.75 and\n    p = 3.76e-12 are those of Student's t-test on the deposited segment densities (Welch's gives t =\n    7.495, p = 1.1e-10).\n- kind: methods_unavailable\n  statement: The legends of Figures 5 and 8 and Figure 5, figure supplement 2 do not name the ANOVA\n    term or the sphericity correction. The deposited data show the term is the drug by current\n    interaction, Greenhouse-Geisser corrected for TEA, 4-AP, DTX and iberiotoxin and uncorrected for\n    XE991 and AUT5. Question for the authors, why the correction differs between experiments.\n- kind: methods_unavailable\n  statement: Questions for the authors. How the average spine density profiles of Figure 1, figure\n    supplement 1E were computed (per branch or over points, and binned or smoothed over what\n    width), which the unimodality judgement depends on; and which alignment and identity measure\n    gave the 68.32% KCNC3 identity, on which isoforms. Global alignments give 59.1% or 77.8% and a\n    BLAST-like local alignment 67.1%.\n- kind: methods_unavailable\n  statement: The in situ comparisons of Figure 7 give no number of birds and no statistical test,\n    so whether KCNC1 is higher in RA, and KCNQ2 lower, is shown only by pooled ratios.\n"
}
```

```
File created successfully at: attempts/zemel-2023-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/v/bin/activate; python /tmp/claude/build_nb_part4.py && deactivate; python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('attempts/zemel-2023-01.yaml'))
print(len(d['outcomes']), len(d['findings']))
for l in open('attempts/zemel-2023-01.yaml'):
    s=l.strip()
    if s.startswith('- ') : s=s[2:]
    m=re.match(r'^[a-z_]+: (.*)$', s)
    body = m.group(1) if m else s
    if ': ' in body: print('COLON:', l.rstrip())
E
claims=$(python3 -c "import yaml;print(len(yaml.safe_load(open('claims/zemel-2023.yaml'))['claims']))"); echo claims $claims
date -u; timeout 3000 python tools/entry.py all entries/zemel-2023 2>&1 | tail -15
```

```
133 cells
41 15
claims 41
Mon Dec 21 13:42:13 UTC 2026
error: attempts/zemel-2023-01.yaml: finding 4: it is major; name the notebook and the tagged cell whose output shows it (`notebook`, `output`)
1 error(s)
```

**Agent**

The record check wants a notebook cell for the "summary values only" finding. Adding one.

**Agent calls Bash**

```bash
cd /tmp/claude && python3 - <<'E'
s=open('build_nb_part1.py').read()
anchor='''md("""
The TEA-sensitive current inactivates'''
new='''code("""
files = z.dryad_file_list()
print("Files in the pinned version:", {k: v[0] for k, v in files.items()})
print("Largest sheet:", max(((n, len(z.raw(n))) for n in z.sheet_names()), key=lambda x: x[1]))
print("Fig.8A header:", [v for v in z.raw("Fig.8A")[0] if v], [v for v in z.raw("Fig.8A")[1] if v])
print("Fig.8C header:", [v for v in z.raw("Fig.8C")[0] if v], [v for v in z.raw("Fig.8C")[1] if v])
print("Fig.3B header (spike counts per step, no spike times):", z.raw("Fig.3B")[1][:2])
""", ["finding-summary-values-only"])

md("""
The pinned version holds one workbook and its README. Its largest sheet is the 6309 rows of spine
density points; every other sheet holds at most 42 rows of per-cell values. The AUT5 sheets hold
half-width and repolarization rate only, and the firing sheets spike counts per step.
""")

'''
assert anchor in s; s=s.replace(anchor,new+anchor,1); open('build_nb_part1.py','w').write(s)
E
cd  && python3 - <<'E'
s=open('attempts/zemel-2023-01.yaml').read()
old="""    threshold, AHP and depolarization rate cannot be tested, and no per-cell measure can be
    recomputed.
"""
new=old+"""  notebook: reproduce_zemel_2023.ipynb
  output: finding-summary-values-only
"""
assert old in s; s=s.replace(old,new); open('attempts/zemel-2023-01.yaml','w').write(s)
E
. $TMPDIR/v/bin/activate; python /tmp/claude/build_nb_part4.py && deactivate; timeout 3000 python tools/entry.py all entries/zemel-2023 2>&1 | tail -8
```

```
135 cells
Installed kernelspec registry-zemel-2023 in executed/zemel-2023/.venv/share/jupyter/kernels/registry-zemel-2023
0 error(s)
pass  reproduce_zemel_2023.ipynb  (17 s)
```

**Agent calls Bash**

```bash
cd /tmp/claude && python3 - <<'E'
s=open('build_nb_part1.py').read()
old='''The pinned version holds one workbook and its README. Its largest sheet is the 6309 rows of spine
density points; every other sheet holds at most 42 rows of per-cell values. The AUT5 sheets hold
half-width and repolarization rate only, and the firing sheets spike counts per step.'''
new='''The pinned version holds one workbook and its README. Its largest sheet is the 6309 rows of spine
density points (the sheet list above gives every sheet's size). The AUT5 sheets hold half-width and
repolarization rate only, and the firing sheets spike counts per step.'''
assert old in s; s=s.replace(old,new); open('build_nb_part1.py','w').write(s)
E
cd  . $TMPDIR/v/bin/activate; python /tmp/claude/build_nb_part4.py; python - <<'E'
import nbformat
nb=nbformat.read('executed/zemel-2023/reproduce_zemel_2023.ipynb',as_version=4)
for c in nb.cells:
    if 'finding-summary-values-only' in c.metadata.get('tags',[]):
        for o in c.outputs: print(o.get('text',''))
E
```

```
135 cells
Files in the pinned version: {'dryad_raw_data_jun_19_2023.xlsx': 509042, 'README.md': 9779}
Largest sheet: ('Fig1-SuppFig.1E', 6309)
Fig.8A header: ['RA (ms)', 'RA (ms)', 'RA (V/s)', 'RA (V/s)'] ['Control', 'AUT5', 'Control', 'AUT5']
Fig.8C header: ['AId (ms)', 'AId (ms)', 'AId (V/s)', 'AId (V/s)'] ['Control', 'AUT5', 'Control', 'AUT5']
Fig.3B header (spike counts per step, no spike times): ['RA (number of spikes)', 'AId (number of spikes)']
```

**Agent calls Bash**

```bash
date -u; timeout 3000 python tools/entry.py all entries/zemel-2023 2>&1 | tail -4 && python tools/entry.py handover entries/zemel-2023 2>&1 | tail -5; ls executed/zemel-2023/handover; git status --short
```

```
Mon Dec 21 13:43:17 UTC 2026
Installed kernelspec registry-zemel-2023 in executed/zemel-2023/.venv/share/jupyter/kernels/registry-zemel-2023
0 error(s)
pass  reproduce_zemel_2023.ipynb  (16 s)
wrote executed/zemel-2023/handover
reproduce_zemel_2023.ipynb
zemel-2023.yaml
zemel.py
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
?? attempts/zemel-2023-01.yaml
?? entries/zemel-2023/
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la --time-style=full-iso .bashrc .bash_profile .gitconfig .idea .mcp.json .profile .ripgreprc .vscode .zprofile .zshrc scripts 2>&1 | head -30; git check-ignore -v executed 2>&1 | head -2
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 2026-12-21 13:15:47.961356503 +0000 scripts
.gitignore:6:executed/	executed
```

**Agent**

I tested 33 of the paper's 41 claims and blocked 8. Twenty-seven reproduced (two of them resting on an assumption), five partially reproduced and one did not reproduce. The entry passes `python tools/entry.py all` (0 errors, the notebook runs in 16 s), and the handover is built in `executed/zemel-2023/handover/`. Nothing is committed, as instructed.

**1. Outcome per claim**

| Claim | Outcome |
|---|---|
| fig1f, fig1g, fig1h, figs1c | reproduced |
| figs1d-spine-areas | partially reproduced: D = 0.249, paper says 0.19 ± 0.019 |
| figs1e-spine-density-profile | reproduced, resting on an assumption |
| supp1-shutu-surface-areas | blocked, data_missing |
| cm-surface-area-similar | reproduced; the ShuTu comparison could not be tested |
| table1-passive-minor-differences | not reproduced: 40 C input resistance, caused by a data error |
| fig2dg, fig2eh, fig2-max-depolarization, table1-spontaneous-rate | reproduced |
| table1-shared-spike-properties | partially reproduced: the AHP differs, as in Table 1 itself |
| fig3bd, fig3-temperature-raises-rate | reproduced |
| fig3-instantaneous-steady-state | blocked, data_missing |
| fig4c, fig4d, fig4g, fig4h, figs4-1, figs4-2 | reproduced |
| fig5a, fig5c | reproduced on spikes/s only |
| figs5-1-tea-washout | reproduced |
| figs5-2-other-blockers-evoked | partially reproduced: one iberiotoxin cell went from 2 to 87 spikes |
| fig6b, fig6c, fig6ef, figs6-1, fig6hij | reproduced |
| the three fig7 claims | blocked, data_missing: no per-bird values |
| genomics-kcnc3-in-zebra-finch (NCBI RefSeq) | reproduced, resting on an assumption |
| genomics-kv31-conserved (NCBI RefSeq) | reproduced |
| genomics-kcnc1l-paralog | blocked, not_runnable |
| fig8a | reproduced; the depolarization-rate test could not be run |
| fig8-aut5-waveform-shifts | blocked, data_missing |
| fig8bd | reproduced on spikes/s only |

**2. What was found about the dataset**

The dataset is one workbook of per-cell summary values. It has no traces, spike times, reconstructions or per-bird values. Most of the paper's t, U and F statistics come back from it to the printed digits.

Problems in the data:
- **Fig.4H copies Fig.4D (major).** The 4-AP sheet holds the TEA ratios. Rebuilding the 4-AP ratios from the Fig.4 supplement 1C/D sheet gives the legend's t = 2.499.
- **Two input resistances are ten times too large (major).** Two AId cells at 40 C are stored at 926 and 772 MΩ, while their tau/Cm gives 92.5 and 77.3. Corrected, the test gives Table 1's t = 3.280.
- **Fig.7 is pooled (major).** It is one row per gene, so the three in situ claims cannot be tested.
- **No traces or reconstructions (major).** This blocks the instantaneous and steady-state frequencies, the ShuTu areas, and the AUT5 peak, threshold, AHP and depolarization rate.
- **Spine-area KS statistic (major).** The data give D = 0.249 against the paper's 0.19.
- **Minor:**
  - The XE991 AId paired t values (−1.82 and 1.44) differ from the legend's 0.14 and 0.144.
  - The spine-density profile sheet has no branch identifiers.
  - The Fig.6 supplement sheet holds the inverse of the ratio the Results define.
  - The Fig.1G sheet has six stray unlabelled cells outside its table.

Problems in the paper:
- Some printed group sizes differ from the deposited data, whose values give the paper's own statistics: Table 1's N = 10 and N = 11 at 40 C, and N = 7 in the Fig.4G/H legend.
- The "76% larger" repolarization rate at 24 C does not follow from the printed means (they give 64.5%).
- Fig.8B's F(5, 30) = 32.40 gives p = 3.1e-11, not the printed 3.1e-12.
- The KS legend's D = 0.19 and p = 7.8e-16 disagree with each other at these sample sizes.
- The legend calls the spine-density test Welch's, but its t and p are those of a Student's t-test on the deposited values.

Assumptions (both marked `assumed: true`):
- **Unimodal spine profile.** I counted a second peak only if it stands out by 10% of the main peak. Reading the claims file's rule literally (any bin above both neighbours) would make it not reproduced. All four readings are shown.
- **KCNC3 identity.** I used a BLAST-like local alignment, which gives 67.1%. Global readings give 59.1% or 77.8%, both outside the tolerance.

Questions for the paper's authors: how the spine-density profiles were averaged; which alignment and isoforms gave 68.32%; why the sphericity correction differs between experiments; and how many birds Fig.7 used, with which test.

Questions to a reader: none.

**3. Where the protocol was unclear or did not fit**
1. A claim where part of the criterion cannot be tested because the dataset lacks it (fig5a, fig5c, fig8a, fig8bd, cm-surface-area) has no defined outcome. I recorded "reproduced" on the testable parts, with a deviation and notes naming what was untested. I also left out `measured`, because the schema needs one number per expected value.
2. The protocol's clock check (spikes against trial tables) does not apply to a deposit of summary values. I said so in the notebook.
3. "Check for recordings deposited more than once" is built for recordings. I compared every column with every column across sheets, which found the Fig.4H copy.
4. `inputs.source` asks for a DOI or a repository at a commit. NCBI proteins have neither, so I used versioned RefSeq accessions as the pin.
5. The open detail B reading (a) prescribed by the claims file gives an extreme value for the iberiotoxin percentage. I followed it (partially reproduced) and showed reading (b), which would make the claim reproduced.

**4. Runtime and failures**

The authoring took about 25 minutes (13:18 to 13:43 UTC), and the notebook runs in 16 s. The only failure was the first `all` check, which rejected a major finding that had no notebook cell; I added the cell and it passed. The untracked dotfiles at the repository root (`.bashrc`, `scripts` and others) are sandbox device mounts that were there before this run. They are not part of the entry.

## End of run

72 turns, 20 minutes, $7.62 at API prices, result: success.
