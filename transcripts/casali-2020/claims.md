# casali-2020 · claims · run 50170550816

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/casali-2020.yaml; grep -l "archive: ebrains" claims/*.yaml | head -3; f=$(grep -l "archive: ebrains" claims/*.yaml | head -1); head -40 $f; ls datasets 2>/dev/null | grep -i XMPH; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt",
 "offset": 30,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt",
 "offset": 30,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "(?i)xmph-mts",
 "glob": "!claims/**",
 "head_limit": 20
}
```

```
Found 8 files
transcripts/match/ebrains-xmph-mts/paper-match.md
transcripts/match/ebrains-xmph-mts/paper-match-report.md
transcripts/chen-2018/claims.md
targets/ebrains_choices.yaml
targets/ebrains.json
papers/match/ebrains-xmph-mts.yaml
papers/manifest.yaml
papers/datasets/casali-2020.yaml
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-xmph-mts.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    s=json.dumps(t)
    if 'XMPH' in s.upper() and 'MTS' in s.upper(): print(json.dumps(t,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:xmph-mts names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: xmph-mts
date: '2026-12-17'
papers:
- doi: 10.1038/s42003-020-01360-y
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: partial
  by: agent
  reason: The checks verdict was primary, but the paper says the dataset holds only examples of its SLM-2PM recordings, with the rest available on request; its VSDi recordings and network simulations are not in it. Only findings on the SLM-2PM calcium recordings can be tested, and only on the example sessions.
  evidence:
  - source: Data availability
    quote: The data can be requested to the Authors and examples of SLM-2PM recordings are available on the Knowledge Graph
[... 116 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt",
 "offset": 120,
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; sed -n '240,1025p' 10.1038-s42003-020-01360-y.txt | grep -n "^## \|^=\|^---" | head -60; pdfinfo *MOESM1*.pdf | head -5; pdfinfo *MOESM3*.pdf | head -5; pdftotext -l 2 *MOESM3*.pdf - | head -20
```

```
30:## Acknowledgements
34:## Author contributions
38:## Data availability
42:## Code availability
46:## Competing interests
50:## Footnotes
56:## Supplementary information
60:## References
62:## Associated Data
64:## Supplementary Materials
102:## Data Availability Statement
110:=== page 1 ===
141:=== page 2 ===
171:=== page 3 ===
200:=== page 4 ===
231:=== page 5 ===
263:=== page 6 ===
274:= 0.35, τREC = 36 ms, τfacil = 58.5 ms and τI = 0.1 ms, respectively 30.  
292:=== page 7 ===
321:=== page 8 ===
[... 16 more lines not kept]
```

**Agent**

The supplement is in the text file too. Reading the rest.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt",
 "offset": 265,
 "limit": 360
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-01360-y.txt",
 "offset": 625,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd ..; sed -n '1,80p' tools/claims_check.py; grep -n "elsewhere" -B2 -A6 claims/masoli-2020.yaml | head -60
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=0)[:6000])"
```

```
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "Claims proposed for one target (a dataset and one of its papers)",
"description": "Draft. To be revised after the pilot.",
"type": "object",
"additionalProperties": false,
"required": [
"schema_version",
"paper",
"claims"
],
"properties": {
"schema_version": {
"const": 2
},
"dataset": {
"description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
"type": "object",
"additionalProperties": false,
"required": [
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python model && cd model && git log -3 --format='%H %ad %s' && find . -path ./.git -prune -o -type f -print | head -100 && cat README* 2>/dev/null | head -60
```

```
89feae73351446fb9fa95b19bd66f0376cbd148e Thu Sep 24 16:03:02 2020 +0200 First commit
b823697cf32e6a8a83a7f2763be414e61411864c Thu Sep 24 15:52:54 2020 +0200 Initial commit
./order_spk.py
./__init__.py
./templates/glom/__init__.py
./templates/glom/Glom_t.py
./templates/glom/Glom_t.pyc
./templates/glom/test.py
./templates/glom/__init__.pyc
./templates/mossy_old/MF_old.hoc
./templates/mossy_old/__init__.py
./templates/mossy_old/Release_site.mod
./templates/mossy_old/Cellfr_test.hoc
./templates/mossy_old/MF_test.py
./templates/mossy_old/NetStim_priority.mod
./templates/mossy_old/__init__.pyc
./templates/mossy_old/Cellfr.mod
./templates/mossy_old/mf_old.pyc
./templates/mossy_old/mf_old.py
./templates/__init__.py
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/model && find . -path ./.git -prune -o -path '*/x86_64' -prune -o -path ./templates -prune -o -type f -print; ls; grep -rIl -i "deltaF\|dF/F\|E-I\|E_I\|gabazine\|calcium imag\|fura\|bear\|lisman\|cutoff\|sigmoid\|logistic" --include=*.py --include=*.m . | head -30
```

```
./order_spk.py
./__init__.py
./simulation_setup.pyc
./simulations.txt
./spike_analysis.sh
./qsub_postprocess.sh
./LICENSE
./toolbox.pyc
./toolbox.py
./network_structure_file.hdf5
./simulation_setup.py
./.gitattributes
./weasel_run.py
./setup.py
./plastDistroFinal.npy
./original_scriptdir.txt
./set_up.py
./neuron_compile.sh
./qsub_weasel.sh
./preprocess.py
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/model && cat simulations.txt original_scriptdir.txt | head -40; wc -l *.py; grep -n "def \|plast\|glom\|50\b" simulation_setup.py | head -60; grep -n "def " toolbox.py preprocess.py order_spk.py | head -60
```

```
/mnt/scratch2/test/sim_dir_1600869133_461566595/weasel
/mnt/scratch2/test/sim_dir_1600873411_875478857/weasel
/mnt/scratch2/test/sim_dir_1600873715_828872016/weasel
[removed: a home directory path]/projects/rete/control_sims/granular_layer_model
    0 __init__.py
  106 order_spk.py
  774 preprocess.py
    7 set_up.py
    9 setup.py
  230 simulation_setup.py
  615 toolbox.py
  594 weasel_run.py
 2335 total
22:netsize['glom'] = netsize['goc'] + 800e-6
43:cells_on['glom'] = 1 # cells_on['grc'] or cells_on['goc']
48:cells_on['mossy2glom'] = 1
49:cells_on['glom2grc'] = cells_on['grc'] and cells_on['glom']
55:cells_on['glom2goc'] = 1
65:cells_on['mossy2glom'] = cells_on['mossy2glom'] and cells_on['mossy'] and cells_on['glom']
66:cells_on['glom2goc'] = cells_on['glom2goc'] and cells_on['goc'] and cells_on['glom']
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/model && sed -n 120,230p simulation_setup.py; sed -n 364,420p toolbox.py
```

```
pf_background = 0.0 # from test_syn.py stellate or golgi test_fr.py
pf_conduction_speed = 0.4 # m/s or mm/ms as all distances are expressed in m (SI)

mf_background = 0 # OLD -- DON'T CHANGE THIS VALUE

# For background acivity over glomeruli, set new_background to 1
new_background = 0
if new_background:
    rate = 4
    totalTime = 480
    tau = 0.01
    all_gloms = 1



stl_background = 0
plot_on = 0
save_on = 1
simtime = 480 # ms
simstep = 60 # ms
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import openpyxl
wb=openpyxl.load_workbook('paper/10.1038-s42003-020-01360-y.supp-42003_2020_1360_MOESM4_ESM.xlsx',data_only=True)
for name in ['Fig. 1','Fig. 2','Fig.3','Fig.4','Fig. 7']:
    ws=wb[name]; print('=====',name)
    for r in ws.iter_rows(values_only=True):
        if any(c is not None for c in r): print([c for c in r if c is not None][:34])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x && cd $TMPDIR/x && unzip -o -q paper/*MOESM4_ESM.xlsx && ls xl/worksheets && python3 - <<'EOF'
import re,xml.etree.ElementTree as ET
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
ss=[ ''.join(t.text or '' for t in si.iter('{%s}t'%ns['m'])) for si in ET.parse('xl/sharedStrings.xml').getroot()]
wb=ET.parse('xl/workbook.xml').getroot()
names=[s.get('name') for s in wb.iter('{%s}sheet'%ns['m'])]
for i,n in enumerate(names,1):
    if n in ('Fig.5','Fig.6'): continue
    print('=====',n)
    for row in ET.parse(f'xl/worksheets/sheet{i}.xml').getroot().iter('{%s}row'%ns['m']):
        vals=[]
        for c in row.iter('{%s}c'%ns['m']):
            v=c.find('m:v',ns)
            if v is None: continue
            vals.append(c.get('r')+'='+(ss[int(v.text)] if c.get('t')=='s' else v.text[:8]))
        if vals: print(' | '.join(vals))
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -s -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7599228/fullTextXML" -o jats.xml; ls -la jats.xml; grep -o '<disp-formula[^>]*>.\{0,1500\}' jats.xml | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && head -c 600 jats.xml; echo; curl -sL -m 30 "https://www.nature.com/articles/s42003-020-01360-y" -o art.html; ls -la art.html; grep -o 'Equ1[^§]\{0,1200\}' art.html | head -3 | sed 's/<[^>]*>/ /g' | head -c 2500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -o 'id="Equ[0-9]*"[^§]\{0,400\}' art.html | sed 's/<[^>]*>/ /g' | grep -o '\$\$.*\$\$'
```

```
$$E - I = (E_{{\mathrm{norm}}} - I_{{\mathrm{norm}}})/E_{{\mathrm{norm}}}$$
$$g\left( f \right) = \frac{{A_1 - A_2}}{{1 + \left( {f/f_c} \right)^p}} + A_2$$
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs']['statistic'],indent=0))"
```

```
{
"type": "object",
"additionalProperties": false,
"anyOf": [
{
"required": [
"p"
]
},
{
"required": [
"ci"
]
}
],
"properties": {
"about": {
"description": "What the test compares or the interval bounds, when the claim has more than one, e.g. 'GPi against VLa onset times'.",
"type": "string"
},
[... 57 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/casali-2020.yaml",
 "content": "# Claims for Casali, Tognolina, Gandolfi, Mapelli & D'Angelo (2020), \"Cellular-resolution mapping\n# uncovers spatial adaptive filtering at the rat cerebellum input stage\", Communications Biology 3,\n# 635, on EBRAINS dataset 10.25493/XMPH-MTS.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-17,\n# protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read: the version of record (open access), as Europe PMC JATS (PMC7599228) flattened to\n# paper/10.1038-s42003-020-01360-y.txt: main text, figure legends and Methods; the Supplementary\n# Information PDF (Supplementary Note 1 on model construction and the plasticity rule,\n# Supplementary Table s1, Supplementary Figures s1 to s5); the Description of Additional\n# Supplementary Files. Supplementary Data 1 (source data for Figures 1 to 8, xlsx) was read from the\n# file under paper/. The two display equations of the Methods (the E-I balance and the sigmoidal\n# gain function) are images missing from the text; they were read from the HTML version of record\n# at nature.com (Equations 1 and 2). The Supplementary Movies were not read.\n#\n# Code read: github.com/dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n# (\"First commit\", 2020-09-24), the link in Code availability. It holds the NEURON + Python network\n# model (cell and synapse templates and .mod files, network_structure_file.hdf5, simulation_setup.py,\n# preprocess.py, weasel_run.py), a plasticity distribution (plastDistroFinal.npy) and a 3D\n# excitatory/inhibitory mapping routine (toolbox.get_ex_inh_balance). Its default setup stimulates\n# a spot of glomeruli of radius 27.7 um with 10 spikes at 50 Hz starting at 180 ms (plast = 0). It\n# holds no code for the SLM-2PM or VSDi analyses (peak amplitudes, E-I maps, cumulative maps, radial\n# profiles, gain fits), so those methods come from the Methods and the figure legends alone.\n#\n# Data the paper used (as it reports them). Acute parasagittal or coronal cerebellar slices (230\n# um, vermis central lobe) from Wistar rats aged 18 to 25 days, either sex.\n# SLM-2PM calcium imaging: Fura-2 AM bulk loading, depth about 50 to 60 um, x20 objective; up to 200\n# granule cells selected per slice; signals from a CMOS camera (MICAM Ultima) at 20 Hz, pixel 4.6 x\n# 4.6 um. Mossy fiber bundle stimulation of 10 pulses at 50 Hz, repeated 3 times at 0.08 Hz to\n# improve S/N. Fura-2 fluorescence falls when calcium rises, so responses are dF/F0 reductions;\n# dF/F0 = (F(n) - F0)/F0 with F0 the mean over 1400 ms before the stimulus. Experiments (a) before\n# and after 10 uM gabazine, 5 sagittal and 4 coronal slices (Figure 1d); (b) before and after HFS\n# (100 pulses at 100 Hz), in control (7 sagittal slices, 140 cells) and in gabazine (5 sagittal\n# slices, 375 cells), sampled every 5 min from 25 min before to 32 (control) or 47 (gabazine) min\n# after HFS (Figure 2a; Supplementary Data 1, sheet Fig. 2).\n# VSDi: Di-4-ANEPPS, parasagittal slices, 1 kHz, 2.5 um pixels, 5 pulses at 10 to 500 Hz repeated\n# 10 times at 0.1 Hz, before and after HFS, 5 slices (Figure 7).\n# Simulations: the network model of an 800 x 800 x 150 um granular layer (384000 granule cells, 914\n# Golgi cells, 29415 glomeruli), 50 contiguous glomeruli stimulated; plasticity by the Bear-Lisman\n# rule applied to mossy fiber release probability (0.42 before).\n#\n# The dataset. The paper's Data availability says only examples of the SLM-2PM recordings are on\n# the Knowledge Graph and that the rest can be requested from the authors. The dataset's description\n# names control and blocked-inhibition experiments (Gandolfi et al. 2014, Pozzi et al. 2015). The\n# VSDi recordings are not deposited; the simulations can be rerun from the model code. Claims on the\n# SLM-2PM recordings are data dataset; those on simulations name the model repository and those on\n# VSDi name that the data are not deposited.\n#\n# Method details fixed here from the paper. Peak response is the peak dF/F0 (a reduction) after the\n# stimulus, with F0 the 1400 ms before it (Methods); responses peak about 150 ms after the stimulus\n# (Methods). E-I balance per cell is (E_norm - I_norm)/E_norm, E_norm the control response and I_norm\n# the response change after gabazine, each normalized to its maximum (Methods, Equation 1).\n# Cumulative maps are centred on the cell with maximum control response (response maps) or maximum\n# potentiation (plasticity maps), aligned along the mossy fiber bundle, smoothed 3 x 3 pixels\n# (Methods). Long-term change is a persistent dF/F0 change beyond +-20% after HFS (Methods). The\n# CaR-P, CaR-D and no-change values the Results report equal the mean, over the post-HFS time points\n# of Figure 2a, of each category's average percent change, with the SEM across those time points\n# (Supplementary Data 1, sheet Fig. 2; for example the seven control CaR-P points 2 to 32 min average\n# 99.8%). Tests are two-tailed Student's t-tests unless stated (Statistics and reproducibility).\nschema_version: 2\npaper: doi:10.1038/s42003-020-01360-y\nclaims:\n- id: dataset-recordings-link\n  kind: link\n  statement: The dataset's SLM-2PM recordings are examples of the paper's own calcium imaging\n    experiments, recorded with the protocol the Methods describe.\n  source: Data availability; Methods, Two-photon data acquisition and analysis; Supplementary Data 1,\n    sheets Fig. 1 and Fig. 2\n  quote: The data can be requested to the Authors and examples of SLM-2PM recordings are available on\n    the Knowledge Graph\n  criterion: For each recording, the frame rate (20 Hz), the stimulus (10 pulses at 50 Hz) and the\n    pairing of conditions (control and gabazine, or before and after HFS) are compared with the\n    Methods. A slice is linked to Figure 1d when its per-slice E and I sums (claim\n    fig1d-sagittal-coronal-similar) fall within 10% of one row of Supplementary Data 1, sheet Fig. 1,\n    and to Figure 2 when its category counts and post-HFS percent changes fit the Figure 2a series.\n    Reproduced (linked) when every recording has the paper's protocol and at least one slice matches\n    a source data row; partially when the protocol matches but no slice matches a row; not\n    reproduced when the protocol differs. The dataset's description also names Gandolfi et al. 2014,\n    so recordings from that study are reported as such.\n- id: fig1-recorded-and-responding-cells\n  statement: Up to 200 granule cells were recorded simultaneously per slice, of which normally 100 or\n    fewer responded to the 10 pulse, 50 Hz mossy fiber burst.\n  source: Results, Multi-neuron responses of the granular layer following mossy fiber stimulation,\n    paragraph 1; Figure 1a to c\n  quote: We recorded up to 200 granule cells simultaneously, many of which (normally <=100) responded\n    with fluorescence changes following the delivery of short stimulus bursts (10 pulses at 50 Hz)\n  expected:\n  - quantity: maximum number of granule cells recorded in one slice\n    value: 200\n    tolerance: 20\n  - quantity: usual maximum number of responding granule cells in one slice\n    value: 100\n    tolerance: 10\n  criterion: Counts per recording in control. The paper gives no rule for a responding cell; readings\n    (a) a peak dF/F0 reduction larger than 3 times the standard deviation of the 1400 ms baseline,\n    (b) a peak reduction of at least 0.2, the lower end of the peak range in the Methods. Reproduced\n    when no recording has more than 220 cells and, under one reading, most recordings have 110\n    responding cells or fewer.\n- id: methods-signal-to-noise\n  statement: Granule cell peak dF/F0 responses were 0.2 to 0.9 with a noise standard error of 0.05 to\n    0.08, an S/N of about 8.\n  source: Methods, Two-photon data acquisition and analysis, paragraph 2\n  quote: Given a peak amplitude of 0.2–0.9 and a noise standard error of 0.05–0.08, the ∆ F/F 0 S/N was\n    about 8-fold\n  expected:\n  - quantity: peak dF/F0 amplitude of responding cells, lower bound\n    value: 0.2\n    tolerance: 0.02\n  - quantity: peak dF/F0 amplitude of responding cells, upper bound\n    value: 0.9\n    tolerance: 0.09\n  - quantity: noise standard error of dF/F0, lower bound\n    value: 0.05\n    tolerance: 0.005\n  - quantity: noise standard error of dF/F0, upper bound\n    value: 0.08\n    tolerance: 0.008\n  - quantity: S/N of peak dF/F0\n    value: 8\n    tolerance: 0.8\n  criterion: Peak amplitude as the magnitude of the dF/F0 reduction after the stimulus; noise as the\n    standard deviation of dF/F0 over the 1400 ms baseline (the Methods say standard error and do not\n    define it further; the standard deviation of the baseline samples is the reading taken, and their\n    standard error over the 3 stimulus repetitions is shown as a variant). Responding cells as in\n    fig1-recorded-and-responding-cells. Reproduced when the 10th to 90th percentiles of peak amplitude\n    and of noise across responding control cells fall within the ranges widened by 10% of each bound\n    and the median S/N is within tolerance.\n  depends_on:\n  - fig1-recorded-and-responding-cells\n- id: methods-response-peak-time\n  statement: Granule cell calcium signals peak about 150 ms after the stimulus.\n  source: Methods, Two-photon data acquisition and analysis, paragraph 2\n  quote: Granule cells showed calcium signal variations peaking around 150 ms after the stimulus\n  expected:\n    quantity: median time of peak dF/F0 after the stimulus onset, responding control cells\n    value: 150\n    tolerance: 50\n    unit: ms\n  criterion: The tolerance is one frame at 20 Hz (50 ms), since 10% of 150 ms is less than the\n    sampling interval. Whether the time is from the first pulse or from the end of the 200 ms burst\n    is not stated; readings (a) from the first pulse, (b) from the last pulse. Reproduced when the\n    median peak time is within tolerance under one reading.\n  depends_on:\n  - fig1-recorded-and-responding-cells\n- id: fig1b-gabazine-increases-responses\n  statement: Blocking GABA-A receptors with 10 uM gabazine increased granule cell responses to mossy\n    fiber stimulation, showing that Golgi cell inhibition limits their extent and intensity.\n  source: Results, Multi-neuron responses of the granular layer following mossy fiber stimulation,\n    paragraph 1; Figure 1b\n  quote: After applying the 10 μM of the GABA-A receptor blocker gabazine, the responses increased,\n    indicating that Golgi cell synaptic inhibition limited the extension and intensity of granule cell\n    activation\n  criterion: Peak dF/F0 reduction per cell in control and after gabazine, in the slices recorded in\n    both. No test is reported for this finding; the paper's default test is used (Statistics and\n    reproducibility, paired two-tailed t-test, p < 0.05). Readings (a) over all recorded cells, (b)\n    over cells responding in either condition (fig1-recorded-and-responding-cells), (c) per slice on\n    the mean over cells. Reproduced when the gabazine response is larger with p < 0.05 under one\n    reading, and the number of responding cells is also larger in gabazine in most slices.\n  depends_on:\n  - fig1-recorded-and-responding-cells\n- id: fig1b-core-excitation-peripheral-inhibition\n  statement: E-I balance maps show excitation prevailing in the core of the responding area (E-I >\n    0) and inhibition prevailing in the periphery (E-I < 0), in sagittal and coronal slices.\n  source: Results, Multi-neuron responses of the granular layer following mossy fiber stimulation,\n    paragraph 2; Figure 1b and 1d\n  quote: The multi-neuron maps revealed evident core excitation ( E – I > 0) and widespread peripheral\n    inhibition ( E – I < 0), confirming initial observations\n  criterion: E-I per cell as (E_norm - I_norm)/E_norm (Methods, Equation 1), E_norm the control peak\n    and I_norm the gabazine minus control peak, each divided by its maximum over the slice's cells.\n    The text says E-I ranges from 1 to -1, which this formula does not bound; reading (b)\n    E_norm - I_norm, which matches that range, is shown as well. The core is the cell with maximum\n    control response (Methods, cumulative response maps). The paper reports no test; per slice, the\n    median distance from the core of cells with E-I > 0 is compared with that of cells with E-I < 0.\n    Reproduced when it is smaller for E-I > 0 cells in most slices under one reading. Cells with\n    no response in either condition are left out.\n  depends_on:\n  - fig1-recorded-and-responding-cells\n- id: fig1d-sagittal-coronal-similar\n  statement: The summed activity of regions with E-I > 0 and of regions with E-I < 0 is similar in\n    sagittal and coronal slices (p = 0.8 and p = 0.3, unpaired t-test, 5 sagittal and 4 coronal\n    slices).\n  source: Results, Multi-neuron responses of the granular layer following mossy fiber stimulation,\n    paragraph 3; Figure 1d\n  quote: The global activities (summing up the contribution of all active cells) in regions with\n    either E – I > 0 or E – I < 0 were similar when comparing sagittal and coronal slices ( p = 0.8 and\n    p = 0.3, respectively; unpaired t -test; Fig. 1d )\n  statistics:\n  - about: E (E-I > 0) global activity, sagittal against coronal\n    test: unpaired t-test\n    p: 0.8\n    n: 5 sagittal and 4 coronal slices\n  - about: I (E-I < 0) global activity, sagittal against coronal\n    test: unpaired t-test\n    p: 0.3\n    n: 5 sagittal and 4 coronal slices\n  criterion: A claim of absence, judged on the paper's test, a two-tailed unpaired t-test at p > 0.05\n    (Statistics and reproducibility), separately for E and I. Per slice, E is the sum of E-I over\n    active cells with E-I > 0 and I the sum over those with E-I < 0 (Results, \"summing up the\n    contribution of all active cells\"; the negative I values of Supplementary Data 1, sheet Fig. 1,\n    fit sums of E-I). Reproduced when neither test finds a difference. The effect sizes and both\n    E-I readings of fig1b-core-excitation-peripheral-inhibition are reported. If the dataset holds\n    fewer slices than 5 and 4, the test is run on those it holds and the claim is marked as resting\n    on a subset.\n  depends_on:\n  - fig1b-core-excitation-peripheral-inhibition\n- id: fig2-control-carp-card\n  statement: With inhibition intact (7 slices, 140 cells), HFS induced calcium-related potentiation\n    in 26 cells (99.8 +- 6.5%) and depression in 67 cells (-35.1 +- 3.9%), while 47 cells changed by\n    20% or less (-3.7 +- 1.6%).\n  source: Results, Spatial organization of long-term synaptic plasticity in the granular layer,\n    paragraph 2; Figure 2a\n  quote: HFS induced rapid and persistent changes in ∆F/F 0 of granule cell responses configuring\n    either calcium-related potentiation (CaR-P) (99.8 ± 6.5%, n = 26 cells; p < 0.01 ( p = 2.37e −7 ,\n    Cohen’s d = 2.05), unpaired t -test) or calcium-related depression (CaR-D) (−35.1 ± 3.9%, n = 67\n    cells; p < 0.01 ( p = 3.54e −5 , Cohen’s d = 0.33), unpaired t -test)\n  statistics:\n  - about: CaR-P, control\n    test: unpaired t-test\n    statistic: Cohen's d = 2.05\n    p: 2.37e-7\n    n: 26 cells\n  - about: CaR-D, control\n    test: unpaired t-test\n    statistic: Cohen's d = 0.33\n    p: 3.54e-5\n    n: 67 cells\n  - about: no-change cells, control\n    test: unpaired t-test\n    p: 0.1\n    n: 47 cells\n  expected:\n  - quantity: CaR-P cells, control\n    value: 26\n    tolerance: 2.6\n  - quantity: CaR-D cells, control\n    value: 67\n    tolerance: 6.7\n  - quantity: no-change cells, control\n    value: 47\n    tolerance: 4.7\n  - quantity: CaR-P mean change, control\n    value: 99.8\n    tolerance: 6.5\n    unit: '%'\n  - quantity: CaR-D mean change, control\n    value: -35.1\n    tolerance: 3.9\n    unit: '%'\n  - quantity: no-change mean change, control\n    value: -3.7\n    tolerance: 1.6\n    unit: '%'\n  criterion: Per cell, the percent change of peak dF/F0 at each post-HFS time point from the mean of\n    the pre-HFS points (-25 to -5 min, Supplementary Data 1, sheet Fig. 2). A cell is CaR-P or CaR-D\n    when its change persistently exceeds +20% or -20% (Methods); \"persistently\" is not defined,\n    readings (a) the mean change over all post-HFS points, (b) the mean over the last 10 min, (c)\n    every post-HFS point beyond the threshold. Each category's value is the mean over post-HFS time\n    points of the category-average change, +- SEM across time points, which is how the reported\n    values arise from Supplementary Data 1. What the unpaired t-test compares is not stated;\n    readings (i) the cells' pre-HFS against post-HFS peak amplitudes, (ii) the category-average\n    pre-HFS against post-HFS time points. Reproduced when, under one classification reading, the\n    counts and means are within tolerance and CaR-P and CaR-D have p < 0.01 under one test reading;\n    partially reproduced when the signs and the p < 0.01 hold but a value is out of tolerance. The\n    counts are judged on the paper's 7 slices; on fewer slices the proportions of fig2c are judged\n    instead.\n- id: fig2-gabazine-carp-card\n  statement: With inhibition blocked by gabazine (5 slices, 375 cells), HFS induced potentiation in\n    216 cells (86.8 +- 4.7%) and depression in 51 cells (-48.6 +- 2.3%), while 108 cells changed by\n    20% or less (-3.1 +- 1.7%).\n  source: Results, Spatial organization of long-term synaptic plasticity in the granular layer,\n    paragraph 3; Figure 2a\n  quote: As in the control experiment, HFS induced rapid and persistent changes in ∆F/F 0 of granule\n    cell responses configuring either CaR-P (86.8 ± 4.7%, n = 216 cells; p < 0.01 ( p = 3.98e −8 ,\n    Cohen’s d = 6.28), unpaired t -test) or CaR-D (−48.6 ± 2.3%, n = 51 cells\n  statistics:\n  - about: CaR-P, gabazine\n    test: unpaired t-test\n    statistic: Cohen's d = 6.28\n    p: 3.98e-8\n    n: 216 cells\n  - about: CaR-D, gabazine\n    test: unpaired t-test\n    statistic: Cohen's d = 0.24\n    p: 4.72e-9\n    n: 51 cells\n  - about: no-change cells, gabazine\n    test: unpaired t-test\n    p: 0.1\n    n: 108 cells\n  expected:\n  - quantity: CaR-P cells, gabazine\n    value: 216\n    tolerance: 21.6\n  - quantity: CaR-D cells, gabazine\n    value: 51\n    tolerance: 5.1\n  - quantity: no-change cells, gabazine\n    value: 108\n    tolerance: 10.8\n  - quantity: CaR-P mean change, gabazine\n    value: 86.8\n    tolerance: 4.7\n    unit: '%'\n  - quantity: CaR-D mean change, gabazine\n    value: -48.6\n    tolerance: 2.3\n    unit: '%'\n  - quantity: no-change mean change, gabazine\n    value: -3.1\n    tolerance: 1.7\n    unit: '%'\n  criterion: As for fig2-control-carp-card, with the post-HFS points from 2 to 47 min (Supplementary\n    Data 1, sheet Fig. 2), and the same classification and test readings.\n  depends_on:\n  - fig2-control-carp-card\n- id: fig2c-gabazine-inverts-carp-card-ratio\n  statement: About 20% of granule cells showed CaR-P and about 50% CaR-D with inhibition intact, and\n    gabazine almost inverted these proportions (Figure 2c bars, 18.6%, 33.6% and 47.9% for CaR-P, no\n    change and CaR-D in control; 57.7%, 28.7% and 13.6% in gabazine).\n  source: Discussion, paragraph 2; Results, Spatial organization of long-term synaptic plasticity in\n    the granular layer, paragraph 5; Figure 2c and Supplementary Data 1, sheet Fig. 2\n  quote: Interestingly, approximately 20% of the granule cells underwent CaR-P and 50% underwent CaR-D,\n    but this proportion was almost inverted when synaptic inhibition was blocked by gabazine\n  expected:\n  - quantity: fraction CaR-P, control\n    value: 0.1857\n    tolerance: 0.0186\n  - quantity: fraction no change, control\n    value: 0.3357\n    tolerance: 0.0336\n  - quantity: fraction CaR-D, control\n    value: 0.4786\n    tolerance: 0.0479\n  - quantity: fraction CaR-P, gabazine\n    value: 0.5771\n    tolerance: 0.0577\n  - quantity: fraction no change, gabazine\n    value: 0.2872\n    tolerance: 0.0287\n  - quantity: fraction CaR-D, gabazine\n    value: 0.1356\n    tolerance: 0.0136\n  criterion: Fractions of all cells pooled over slices in each condition, under the classification\n    readings of fig2-control-carp-card. The paper reports no test. Reproduced when, under one\n    reading, CaR-D exceeds CaR-P in control and CaR-P exceeds CaR-D in gabazine, and the fractions are\n    within tolerance; partially reproduced when the inversion holds and a fraction is out of\n    tolerance.\n  depends_on:\n  - fig2-control-carp-card\n  - fig2-gabazine-carp-card\n- id: fig2bd-carp-core-card-periphery\n  statement: With inhibition intact CaR-P is confined to a sharp central area surrounded by CaR-D,\n    while in gabazine CaR-P outnumbers CaR-D and extends beyond it to the edge of the unit.\n  source: Results, Spatial organization of long-term synaptic plasticity in the granular layer,\n    paragraphs 4 and 5; Figure 2b and 2d; Discussion, paragraph 2\n  quote: When synaptic inhibition was intact, the map showed a sharp CaR-P area surrounded by areas\n    exhibiting CaR-D\n  criterion: Radial profiles as in Figure 2d and Supplementary Data 1, sheet Fig. 2: the percentage\n    of the condition's cells in each category in 36 um distance bins (centres 18, 54, 90, 126, 162\n    and 198 um). The centre is not fixed for the radial profiles; readings (a) the cell of maximum\n    potentiation (Methods, cumulative plasticity maps), (b) the cell of maximum control response\n    (Methods, cumulative response maps). Classification as in fig2-control-carp-card. The paper\n    reports no test. Reproduced when, pooled over slices under one reading, the outermost bin with\n    CaR-P cells is nearer than the outermost bin with CaR-D cells in control, and in gabazine CaR-P\n    exceeds CaR-D in most bins and reaches at least as far. The source data have control CaR-P out to\n    the 126 um bin and CaR-D to 198 um, and gabazine CaR-P to 198 um and CaR-D to 162 um; these are\n    reported beside the result.\n  depends_on:\n  - fig2-control-carp-card\n  - fig2-gabazine-carp-card\n- id: fig3c-model-cs-needs-10-glomeruli\n  statement: In the network model a center/surround response structure emerges when more than 10\n    neighbouring glomeruli are activated, and its size grows with the number of glomeruli.\n  source: Results, Simulation of multi-neuron responses in a model of the cerebellar granular layer\n    microcircuit, paragraph 2; Figure 3c\n  quote: A C/S structure clearly emerged with >10 glomeruli, and the size of the structure increased\n    with the number of glomeruli\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7 (the network\n    model; simulation outputs are not deposited)\n  criterion: Simulations of 2, 5, 10, 20, 50 and 120 contiguous glomeruli (Supplementary Data 1, sheet\n    Fig.3), 10 pulses at 50 Hz, inhibition ON and OFF, with E-I computed from average membrane\n    potential as for the recordings (Methods, Data analysis). Reproduced when the surround (E-I < 0)\n    area is a minor part at 10 glomeruli or fewer and both centre and surround areas are larger at 50\n    and 120 than at 20 glomeruli. How glomeruli are chosen as contiguous is not stated beyond the\n    code's spot of radius 27.7 um; the code's spot selection is used.\n- id: fig4-model-unit-matches-imaging\n  statement: Activating about 50 contiguous glomeruli in the model gives response units matching the\n    SLM-2PM maps, with E-I > 0 and E-I < 0 activity similar in sagittal and coronal sections (p = 0.75\n    and p = 0.57, 10 simulations each).\n  source: Results, Simulation of multi-neuron responses in a model of the cerebellar granular layer\n    microcircuit, paragraph 3; Figure 4c\n  quote: The global activity of regions with either E – I > 0 or E – I < 0 was comparable in sagittal\n    and coronal slices ( p = 0.75 and p = 0.57, respectively; unpaired t -test)\n  statistics:\n  - about: E areas, sagittal against coronal sections\n    test: unpaired t-test\n    p: 0.75\n    n: 10 sagittal and 10 coronal simulations\n  - about: I areas, sagittal against coronal sections\n    test: unpaired t-test\n    p: 0.57\n    n: 10 sagittal and 10 coronal simulations\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: A claim of absence, judged on the paper's unpaired t-test at p > 0.05, on 10 simulated\n    sagittal and 10 coronal sections. How the 10 independent simulations differ (seeds, unit\n    position) and the section thickness are not stated; readings (a) different random seeds, (b)\n    different unit positions. Reproduced when neither test finds a difference under one reading.\n- id: fig4b-firing-patterns-by-position\n  statement: With inhibition ON, simulated granule cells show varied first-spike delays and spike\n    numbers that depend on their position in the unit; with inhibition OFF firing is more\n    stereotyped, with short delays and high frequencies.\n  source: Results, Simulation of multi-neuron responses in a model of the cerebellar granular layer\n    microcircuit, paragraph 3; Figure 4b; Supplementary Figure s3\n  quote: in the inhibition ON condition, granule cells showed a variety of firing patterns, with\n    different first-spike delays and numbers of spikes, which were clearly correlated with their\n    position in the unit\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: 50 glomeruli, 10 pulses at 50 Hz. The paper reports no test; Spearman correlation of\n    first-spike delay and of spike number with distance from the unit centre, with inhibition ON.\n    Reproduced when, with inhibition ON, delay rises and spike number falls with distance (p <\n    0.05), and with inhibition OFF the spread (interquartile range) of first-spike delays is smaller\n    and the median spike number larger than with inhibition ON (Supplementary Figure s3, delays over\n    0 to 50 ms and 1 to 2 spikes ON; up to 20 spikes OFF).\n- id: model-unit-size\n  statement: In the model, a mossy fiber bundle of about 50 adjacent glomeruli (48) contacts 1378\n    granule cells and 23 Golgi cells, and about 300 granule cells fire, in a responding area about 100\n    um across.\n  source: Supplementary Note 1, Experimental validation against existing data; Supplementary Figure\n    s2; Discussion, paragraph 3\n  quote: In the model, a MF bundle activating 48 adjacent GLOMs contacted 1378 GrCs and 23GoCs ...\n    caused about 300 of these GrCs to generate action potentials\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7 (including\n    network_structure_file.hdf5)\n  expected:\n  - quantity: granule cells contacted by 48 glomeruli\n    value: 1378\n    tolerance: 137.8\n  - quantity: Golgi cells contacted by 48 glomeruli\n    value: 23\n    tolerance: 2.3\n  - quantity: granule cells firing\n    value: 300\n    tolerance: 30\n  criterion: On the deposited network structure, glomeruli chosen by the code's spot (radius 27.7 um\n    at the network centre), stimulated with 10 pulses at 50 Hz, inhibition ON. The note gives 48\n    glomeruli, Supplementary Figure s2 42 and the main text 50; each count is reported for the\n    number the spot selects. Reproduced when the three counts are within tolerance.\n- id: fig6a-model-ltp-core-ltd-periphery\n  statement: In simulations with the Bear-Lisman rule, LTP dominates in the core of the unit and LTD\n    in the periphery, and turning inhibition OFF raises the LTP/LTD ratio and extends LTP towards the\n    edge, as in the experiments.\n  source: Results, Simulation of plastic changes, paragraph 2; Figure 6a\n  quote: Similar to experiments, LTP was dominant in the core and LTD was dominant in the periphery,\n    and when inhibition was turned OFF, the LTP/LTD ratio increased and the core area extended\n    towards the edge of the unit\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n    (plastDistroFinal.npy holds a plasticity distribution)\n  criterion: Plasticity from the rule of Supplementary Note 1 (W_pre 0.5, P_pre 0.42, P_post = 0.42\n    W_post / 0.5) on the voltage traces of 100 spikes at 100 Hz to 50 glomeruli. LTP is P_post >\n    P_pre and LTD P_post < P_pre. Reproduced when the median distance from the unit centre of LTP\n    cells is smaller than that of LTD cells with inhibition ON, and with inhibition OFF the\n    LTP/LTD count ratio is higher and the outermost LTP cell is farther out than with inhibition ON.\n    plastDistroFinal.npy is compared as a check.\n- id: fig6b-plasticity-speeds-and-boosts-firing\n  statement: After simulated plasticity more granule cells fire, with shorter delay, more spikes and\n    higher frequency, and these changes in gain and lag are larger in the core than in the periphery.\n  source: Results, Simulation of plastic changes, paragraph 3; Figure 6b; Supplementary Figure s4\n  quote: After plasticity, the number of firing granule cells increased, and they responded with a\n    shorter delay, with more spikes and at a higher frequency\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: Test bursts of 5 pulses at 10 Hz and 100 Hz (Figure 6b legend), before and after the\n    plasticity of fig6a-model-ltp-core-ltd-periphery, inhibition ON. Reproduced when the post/pre\n    ratio exceeds 1 for firing cells, spike frequency and spike number and is below 1 for first-spike\n    delay at both frequencies, and the frequency and delay changes are larger within the inner than\n    the outer half of the unit radius. The radial bins of the gain plot are not stated; halves of\n    the radius are a standard choice.\n  depends_on:\n  - fig6a-model-ltp-core-ltd-periphery\n- id: discussion-core-10-to-100-hz\n  statement: In the core of the simulated unit, raising mossy fiber frequency from 10 to 100 Hz\n    almost doubled the number of firing granule cells and halved the first-spike delay, with only\n    small increases in spike frequency and number.\n  source: Discussion, paragraph 5; Figure 6b\n  quote: In the core, raising the mossy fiber frequency from 10 Hz to 100 Hz almost doubled the number\n    of firing granule cells and halved the first spike delay but only slightly increased the frequency\n    and number of emitted spikes\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  expected:\n  - quantity: ratio of firing cells, 100 Hz to 10 Hz, core\n    value: 2\n    tolerance: 0.2\n  - quantity: ratio of first-spike delay, 100 Hz to 10 Hz, core\n    value: 0.5\n    tolerance: 0.05\n  criterion: Five-pulse bursts at 10 and 100 Hz. The core is not given a radius here; readings (a)\n    the inner half of the unit radius, (b) within 20 um of the centre (the dotted core of Figure 7b is\n    not dimensioned). Whether the figures are before or after plasticity is not stated; both are\n    shown. Reproduced when both ratios are within tolerance and the spike frequency and number ratios\n    are between 1 and 1.5 under one reading.\n- id: fig6d-excitation-core-inhibition-periphery\n  statement: In simulations, excitatory (NMDA and AMPA) currents prevail over GABA-A currents in the\n    core and inhibitory currents prevail in the periphery, and the changes after plasticity are\n    larger in the core.\n  source: Figure 6d legend; Results, Simulation of plastic changes, paragraph 4\n  quote: Note that synaptic current density changes after plasticity are more marked in the core of\n    the unit ... The balance is such that excitatory currents prevail in the core and inhibitory\n    currents prevail in the periphery of the unit\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: Test bursts of 10 pulses at 50 Hz, inhibition ON, before and after plasticity; current\n    densities in 5 um concentric spherical crowns from the unit centre (Figure 6d legend). Reproduced\n    when the ratio of AMPA plus NMDA to GABA-A charge is above 1 in the innermost crowns and below 1\n    in the outermost, and the post/pre change in AMPA and NMDA density is largest in the inner crowns.\n- id: fig7b-model-gain-cutoff-map\n  statement: In the model, granular layer pixels have different gain curves, with higher gain and\n    lower cutoff frequency in the centre of the unit; after plasticity, gain and cutoff frequency rise\n    in the core.\n  source: Results, Model prediction and experimental validation of spatiotemporal recoding of mossy\n    fiber inputs, paragraphs 2 and 3; Figure 7a and 7b\n  quote: These properties were spatially distributed, with higher gain and lower cutoff in the center\n    of the response unit\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: Five-pulse bursts at 10, 20, 50, 100, 200 and 500 Hz (Supplementary Data 1, sheet Fig.\n    7); voltage summed over granule cells in 2.5 x 2.5 um pixels and averaged in 1 ms windows\n    (Results); gain is the maximum response normalized to that of a single stimulus, fitted per\n    pixel with g(f) = (A1 - A2)/(1 + (f/fc)^p) + A2 (Methods, Equation 2), 5 slice simulations.\n    The projection of the 3D unit to pixels (depth range) is not stated; readings (a) the full\n    150 um depth, (b) a 10 um slab at the unit centre (the VSDi light scatter sphere, Methods).\n    Reproduced when, under one reading, fc correlates positively and gain negatively with distance\n    from the centre before plasticity (Spearman p < 0.05), and gain and fc rise in the core after\n    plasticity.\n- id: fig7-vsdi-matches-model\n  statement: VSDi recordings matched the model's prediction of plasticity-induced changes in the core,\n    with gain changes of +2.9 +- 0.3% (VSD) and +2.9 +- 0.4% (model) and cutoff changes of +36.7 +-\n    .8% (VSD) and +27.1 +- 14.5% (model), not different (p = 0.95 and 0.52).\n  source: Results, Model prediction and experimental validation of spatiotemporal recoding of mossy\n    fiber inputs, paragraph 4; Figure 7a and 7b\n  quote: gain VSD + 2.9 ± 0.3% vs. gain model +2.9 ± 0.4% ( n = 50, p = 0.95; unpaired t -test), cutoff\n    VSD + 36.7 ± .8% vs. cutoff model +27.1 ± 14.5% ( n = 50, p = 0.52; unpaired t -test)\n  statistics:\n  - about: core gain change, VSD against model\n    test: unpaired t-test\n    p: 0.95\n    n: '50'\n  - about: core cutoff change, VSD against model\n    test: unpaired t-test\n    p: 0.52\n    n: '50'\n  data: elsewhere\n  where: The VSDi recordings are not deposited (Data availability, on request from the authors); the\n    model is GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  expected:\n  - quantity: VSD core gain change after plasticity\n    value: 2.9\n    tolerance: 0.3\n    unit: '%'\n  - quantity: model core gain change after plasticity\n    value: 2.9\n    tolerance: 0.4\n    unit: '%'\n  - quantity: VSD core cutoff change after plasticity\n    value: 36.7\n    tolerance: 0.8\n    unit: '%'\n  - quantity: model core cutoff change after plasticity\n    value: 27.1\n    tolerance: 14.5\n    unit: '%'\n  criterion: Change as (post - pre)/pre in the core, the dotted circle of Figure 7b, whose radius is\n    not stated. What the n = 50 counts (pixels, or pixels per slice) is not stated. A claim of\n    absence for the comparison, judged on the paper's unpaired t-test at p > 0.05. The VSD values\n    cannot be tested without the recordings; the model values are tested on simulations as in\n    fig7b-model-gain-cutoff-map.\n  depends_on:\n  - fig7b-model-gain-cutoff-map\n- id: fig7c-nmda-current-and-cutoff\n  statement: In simulated granule cell clusters the NMDA current density is negatively correlated with\n    the cutoff frequency (more current at low cutoff) and increases after plasticity.\n  source: Figure 7c legend; Results, Model prediction and experimental validation of spatiotemporal\n    recoding of mossy fiber inputs, paragraph 3\n  quote: Note the negative correlation (more current at low frequency) and the NMDA current increase\n    after the induction of plasticity\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: Pixels grouped by cutoff range (10-20, 20-50, 50-100, 100-200 and 200-500 Hz) as in\n    fig7b-model-gain-cutoff-map; integrated NMDA current per group, mean +- SEM (Supplementary Data\n    1, sheet Fig. 7, whose values are negative, inward currents). Reproduced when the current\n    magnitude falls from the lowest to the highest cutoff group, before and after plasticity, and is\n    larger after plasticity in every group.\n  depends_on:\n  - fig7b-model-gain-cutoff-map\n- id: fig8b-overlapping-bundles-separate\n  statement: Two units with partly overlapping mossy fiber input (26 of 74 glomeruli shared), driven\n    at 15 and 30 Hz, give distinct outputs reflecting their input frequencies, a spatial pattern\n    separation.\n  source: Results, Simulation of filtering channels tuned by synaptic plasticity, paragraph 1; Figure\n    8b\n  quote: Indeed, the injection of different frequency patterns in two partially overlapping bundles\n    resulted in distinct outputs reflecting the frequencies of the two inputs\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: Two bundles of 50 glomeruli sharing 26 (74 in all), unit I at 15 Hz and unit II at 30 Hz.\n    Bundle positions and train durations are not stated. Reproduced when the granule cells of the\n    non-shared part of each unit fire at a dominant frequency nearest their own input and the\n    output frequency distributions of the two units differ (two-sample Kolmogorov-Smirnov p < 0.05,\n    a standard choice; the paper reports no test).\n- id: fig8c-units-become-differential-filters\n  statement: Three units driven with a mixed-frequency mossy fiber pattern transmit different\n    frequencies after plasticity, unit I best at about 50 and 80 Hz, unit II at about 10 Hz and unit\n    III at about 70 Hz.\n  source: Results, Simulation of filtering channels tuned by synaptic plasticity, paragraph 2; Figure\n    8c\n  quote: after plasticity, unit I becomes the best in transmitting at ~50 Hz and ~80 Hz, unit II best\n    transmits at ~10 Hz, and unit III best transmits at ~70 Hz\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: Input of 25% at 20 Hz, 25% at 30 Hz and 50% at 4 Hz with superimposed 100 Hz bursts\n    (Figure 8c legend), FFT of all output spikes of each unit before and after plasticity, ratio post\n    over pre on the 5 Hz grid of Supplementary Data 1, sheet Fig. 8. The positions of the three units\n    and the input durations are not stated, so the exact peaks depend on them. Reproduced when the\n    three units' ratio spectra differ in the frequency of their largest peaks, with peaks within\n    one 5 Hz bin of the reported ones for at least two units; partially reproduced when the spectra\n    differ but the peaks do not match.\n- id: fig8d-frequency-peaks-by-distance\n  statement: Within unit I, frequencies are filtered at specific distances from the centre, the 40 Hz\n    transmission peak at 10 um and the 80 Hz peak at 20 um, with transmission generally improved\n    after plasticity.\n  source: Figure 8d legend; Results, Simulation of filtering channels tuned by synaptic plasticity,\n    paragraph 3\n  quote: Transmission generally improves after plasticity with the 40 Hz peak located 10 μm from the\n    center of the response unit and the 80 Hz peak located 20 μm from the center of the response unit\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  expected:\n  - quantity: distance of the 40 Hz FFT ratio peak from the unit centre\n    value: 10\n    tolerance: 5\n    unit: um\n  - quantity: distance of the 80 Hz FFT ratio peak from the unit centre\n    value: 20\n    tolerance: 5\n    unit: um\n  criterion: FFT of unit I output spikes in concentric spherical crowns, the 5 um crowns of Figure 6d\n    being the reading taken (Figure 8d does not give the crown width), so the tolerance is one crown.\n    Reproduced when both peaks are in the reported crown or the next, and the post/pre ratio is\n    above 1 for most frequencies and crowns.\n  depends_on:\n  - fig8c-units-become-differential-filters\n- id: supp-s5-inhibition-mechanisms-ltp-ltd\n  statement: Switching off inhibition fully changes plasticity strongly, while removing individual\n    synaptic mechanisms of the granular layer network changes the LTP/LTD balance little.\n  source: Supplementary Figure s5a legend\n  quote: As explained in the main text, the full switch-off of inhibition had a dramatic effect on\n    plasticity. However, the LTP/LTD balance was not much changed by the synaptic mechanisms of the\n    granular layer network\n  data: elsewhere\n  where: GitHub dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python, commit 89feae7\n  criterion: The mechanisms switched off one at a time are not listed in the legend; readings are the\n    connections the Methods name as new in this model (ascending axon to Golgi cell, Golgi-Golgi\n    inhibition, Golgi gap junctions). Reproduced when each single removal changes the LTP/LTD count\n    ratio by less than a quarter of the change produced by switching off all inhibition. The quarter\n    is a standard choice; the paper gives no measure of \"not much\".\n  depends_on:\n  - fig6a-model-ltp-core-ltd-periphery\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/casali-2020.yaml paper/10.1038-s42003-020-01360-y.txt; grep -n " — \|rather" claims/casali-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n ": [^ ]" claims/casali-2020.yaml | grep -v "^[0-9]*:#" | grep -vE "^[0-9]+: *(- )?[a-z_]+: "
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -nE "[^a-z_]: " claims/casali-2020.yaml | grep -v "^[0-9]*:#"
```

```
358:  criterion: Radial profiles as in Figure 2d and Supplementary Data 1, sheet Fig. 2: the percentage
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/casali-2020.yaml",
 "old_string": "sheet Fig. 2: the percentage",
 "new_string": "sheet Fig. 2, the percentage"
}
```

```
The file claims/casali-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/casali-2020.yaml paper/10.1038-s42003-020-01360-y.txt; echo exit=$?; grep -n " — \|rather" claims/casali-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/casali-2020.yaml'))['claims']
print(len(d),sum('criterion' in c for c in d),sum('statistics' in c for c in d),sum('expected' in c for c in d),sum(c.get('data')=='elsewhere' for c in d),sum(c.get('kind')=='link' for c in d))"; git status --short
```

```
26 26 5 10 15 1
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
?? claims/casali-2020.yaml
?? scripts
```

**Agent**

I wrote `claims/casali-2020.yaml`. It has 26 claims, and the quote checker passes it: 26 quotes, 12 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (Europe PMC JATS, PMC7599228): main text, legends and Methods, plus the Supplementary Information (Supplementary Note 1, Table s1, Figs s1 to s5), the description of supplementary files, and Supplementary Data 1 (the xlsx source data). The text lacks the two display equations (the E–I balance and the sigmoid gain fit); I read them from the nature.com HTML version of record. I did not read the Supplementary Movies.

**Code read.** github.com/dbbs-lab/Cerebellum-granular-layer-model-NEURON-Python at commit 89feae7. It holds only the network model and its simulation driver. There is no analysis code for the calcium imaging (SLM-2PM) or voltage-sensitive dye imaging (VSDi).

**Claims.**
- **Totals:** 26 claims (1 is a `link` check that the dataset holds the paper's recordings). All 26 have a quote and a criterion; 5 have statistics and 10 have expected values.
- **Calcium imaging, data `dataset` (11 claims):** cell counts, signal-to-noise, peak timing, the gabazine effect, the E–I core/periphery pattern, sagittal against coronal (an absence claim), the CaR-P/CaR-D values and counts in control and in gabazine, the inversion of their ratio, and the radial profiles.
- **Data `elsewhere` (15 claims):** 14 on the simulations point at the model repository. The VSDi recordings are not deposited, so the VSDi half of claim `fig7-vsdi-matches-model` cannot be tested.
- **One detail the source data settles:** the reported CaR-P/CaR-D values (for example 99.8 ± 6.5%) are the mean over the post-HFS time points of each category's average change, ± SEM across time points. I checked this against Supplementary Data 1.

**Details the paper leaves open, with the readings named:**
- **E–I formula:** the printed (E_norm − I_norm)/E_norm, against E_norm − I_norm. The text says E–I ranges from 1 to −1, which only the second one fits.
- **Responding cell:** a response above 3 times the baseline SD, or a peak of at least 0.2.
- **Noise:** the SD of the baseline samples, with the SE over the 3 repetitions as a variant.
- **Peak time:** measured from the first pulse or from the last.
- **"Persistent" ±20% change:** the mean over all post-HFS points, the mean over the last 10 min, or every point beyond the threshold.
- **What the unpaired t-test for CaR-P/CaR-D compares:** cell amplitudes before against after HFS, or time points before against after.
- **Centre for the radial profiles:** the cell of maximum potentiation or of maximum control response.
- **Simulations:**
  - What differs between the 10 independent simulations: seeds or unit positions.
  - Pixel depth for the gain maps: the full 150 µm, or a 10 µm slab.
  - Core radius: the inner half of the unit radius, or 20 µm.
  - Whether the 10 to 100 Hz numbers are before or after plasticity: both are shown.
  - Fig. 8d shell width: 5 µm.
  - Which mechanisms Supp. Fig. s5 switches off: the new connections the Methods list.
- **Standard choices I made, where the paper gives no test** (stated as such in the file):
  - Distance-median comparisons for the core/periphery claims.
  - Spearman correlations for firing pattern against position.
  - A Kolmogorov-Smirnov test for pattern separation.
  - A one-quarter threshold for "not much changed" in Supp. Fig. s5.
  - Half-radius bins for the core in the Fig. 6b gain plot.

**Missing from the paper:**
- **Unpublished data:** the full calcium-imaging set and the VSDi data are available only on request. The EBRAINS dataset holds examples only, and its description also names Gandolfi et al. 2014, so some recordings may come from that study; the link claim checks this.
- **Unstated simulation details:** Fig. 7 (core radius, what n = 50 counts) and Fig. 8 (unit positions, input durations).
- **Inconsistent glomerulus count for the model unit:** 48, 42 or 50 in different places.

## End of run

33 turns, 6 minutes, $2.32 at API prices, result: success.
