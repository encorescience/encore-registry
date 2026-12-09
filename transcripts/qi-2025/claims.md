# qi-2025 · claims · run 48192292879

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; git log --oneline | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/; git log --oneline | head -3; git show --stat HEAD | head -20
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l paper/*.txt; head -30 paper/*.txt; cat papers/datasets/qi-2025.yaml 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc -c paper/*; grep -n "^## " paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58388-z.txt",
 "offset": 27,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58388-z.txt",
 "offset": 27,
 "limit": 64
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-025-58388-z.txt",
 "offset": 91,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 319,2744p paper/*.txt | grep -n "Supplementary Fig\|Supplementary Table" | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rl "002023" --include=*.yaml --include=*.json --include=*.tsv --include=*.csv . 2>/dev/null | grep -v "^./claims" | head;
```

```
./targets/description_papers.yaml
./targets/dandisets.json
./papers/match/002023.yaml
./papers/manifest.yaml
./papers/datasets/qi-2025.yaml
```

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if '002023' in json.dumps(x)[:300]: print(json.dumps(x,indent=1)[:3000])
"; cat papers/match/002023.yaml | head -40
```

```
# Whether each paper DANDI:002023 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: '002023'
date: '2026-12-08'
papers:
- doi: 10.1038/s41467-025-58388-z
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: checks
  reason: The archive says the paper describes the dataset, and the paper names no dataset.
```

**Agent calls Bash**

```bash
grep -n "002023" -A25 targets/dandisets.json | head -60
```

```
10058:   "dandiset": "002023",
10059-   "name": "Electrophysiology recording in free moving rat with AMPH/Saline Injection",
10060-   "published_version": "0.261007.1925",
10061-   "asset_count": 9,
10062-   "size_gb": 3.99,
10063-   "data_standards": [
10064-    "Neurodata Without Borders (NWB)"
10065-   ],
10066-   "species": [
10067-    "Rattus norvegicus - Norway rat"
10068-   ],
10069-   "approaches": [
10070-    "electrophysiological approach"
10071-   ],
10072-   "papers": [
10073-    {
10074-     "doi": "10.1038/s41467-025-58388-z",
10075-     "title": "Stabilized carbon coating on microelectrodes for scalable and interoperable neurotransmitter sensing",
10076-     "relation": "IsDescribedBy",
10077-     "resource_type": null,
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/002023/versions/0.261007.1925/info/ | python3 -c "import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m['name']);print(m.get('description'));print(m.get('assetsSummary'))" ; cd $TMPDIR && git clone -q https://github.com/qiangy0819/dual-modal-sensing.git && cd dual-modal-sensing && git log -1 --format='%H %ad' && find . -type f -not -path './.git/*' | head -100
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dual-modal-sensing && cat README.md && python3 -c "
import json;nb=json.load(open('Dual-modal sensing.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=== cell',i,c['cell_type']); print(''.join(c['source']))
" | head -700
```

```
# dual-modal-sensing
The code here was used for analyzing electrophysiology and dopamine sensing signals.
=== cell 0 code
import matplotlib.pyplot as plt
from scipy import signal
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import numpy as np
from collections import defaultdict
import seaborn as sns
from numpy.fft import fft, ifft, fftfreq
import scipy
from scipy import interpolate
import pandas as pd
from FWHM import FWHM
from scipy.signal import savgol_filter
from scipy.signal import welch
from scipy.integrate import simps
import pickle
[... 682 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 319,460p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 319,2744p paper/*.txt > $TMPDIR/supp.txt; awk '/^Supplementary Fig\. [0-9]+ \|/{p=14} p>0{print; p--}' $TMPDIR/supp.txt | sed -n 1,420p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
n=$(grep -n "^Supplementary Fig. 31 |" $TMPDIR/supp.txt | cut -d: -f1); sed -n "${n},\$p" $TMPDIR/supp.txt | grep -v "^ *[-0-9.]* *$" | head -400
```

```
Supplementary Fig. 31 | Characterization of dual-modal neural probe. a, An optical 
microscope image of the cross-section of the dual-modal neural probe. b, Impedance (at 1 kHz) 
histogram of the 15-channel Pt-Ir microelectrode array for electrophysiological recording. c, SEM 
images of the Pt-Ir microelectrodes. 
500 nm
5 μm
a
c
Impedance (kΩ)
Count
Dual-modal neural probe
b
Cross-section
25 μm
1 mil Kapton
Epoxy
3 mil Kapton
109 μm
=== page 34 ===
Supplementary Fig. 32 | Effect of AMPH administration on gamma band power. a, Exemplar 
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_inputs\|with_labels\|elsewhere" docs/protocol.md | head -30; grep -n "data_missing" docs/protocol.md | head
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
162:     are public and blocked as `data_missing` when not; the claims the
241:   blocked with `data_missing`, and its notes say where you looked.
286:     never `data_missing`. Data the paper names but that are not public
287:     anywhere stay `data: dataset`, blocked with `data_missing`.
296:   - `data_missing`: something the claim needs is not in the dataset and
565:  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 230,
 "limit": 75
}
```

```
230	   unless an earlier one matches the claims file's description better. Say
231	   why in the notebook's header. If versions differ in content the analysis
232	   uses, show the difference. When the version you pin is not the newest
233	   published one, look for each problem you find in the data in the newest
234	   version too, and record which versions have it (step 5, `findings`): a
235	   problem that a later version fixed matters for the paper, and no longer
236	   for someone who takes the dataset today.
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "where:" claims/*.yaml | head -5; grep -h -B3 -A6 "^  where:" claims/*.yaml | head -60; grep -h "^  data:" claims/*.yaml | sort | uniq -c
```

```
claims/adams-2017.yaml
claims/allen-2026.yaml
claims/andrews-2024.yaml
claims/azcorra-2023.yaml
claims/berg-2020.yaml
    not taking Levodopa, and with at least 500 keystrokes) was used to validate the accuracy of
    the ML predictions
  data: elsewhere
  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
  expected:
  - quantity: Group B participants
    value: 50
    tolerance: 5
  - quantity: Group B PD participants
    value: 12
--
    Bowtie2 v2.5.3)68. The output showed that the highest 78% of expressed transcripts had an N50
    of 2038 bp, and that the in-total N50 of the assembled transcripts is 476 bp
  data: elsewhere
  where: NCBI SRA BioProject PRJNA1204452; NCBI TSA GLBY01000000
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "def \|KEYS\|allowed\|fields" tools/claims_check.py | head -40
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

[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:12000])"
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
head -60 claims/qi-2026.yaml; grep -l "claude-opus" claims/*.yaml | head -3
```

```
# Claims for Qi, Parot, Wang, Pomeroy (SEP), Lavis & Cohen, "Large-scale all-optical
# electrophysiology links excitability and connectivity to circuit dynamics in vivo"
# (doi:10.64898/2026.10.05.756595) on dandiset 001960.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the bioRxiv preprint, version 1, full text flattened from the bioRxiv JATS XML
# (paper/10.64898-2026.10.05.756595.txt): main text, figure legends, Discussion and Methods,
# with the supplementary information PDF (media-5.pdf: Supplementary Movies 1 to 4 and
# Supplementary Figures 1 to 26) extracted into the same file. Pages 16, 39, 41 and 43 of the
# supplement PDF were rendered to read the significance marks of Supplementary Figures 10H,
# 24E, 25 and 26, which the extracted text garbles. The equations of the Methods (signal
# model, P(spk|V), the mixed model, balanced accuracy, the cross-STA definition) are lost in
# the flattened text; only their surrounding words survive. The movies were not seen.
#
# Code read: https://github.com/adamcohenlab/Qi2026WideAreaL1 at commit
# 181ad475520224c44d27903e7522d3e2aa76857d (2026-10-01). It holds figure_reproduction/, one
# MATLAB script and one NWB loader per figure (Figures 2 to 6), which rebuild the panels from
# the deposited NWB files, and tutorials/ 1 to 5 (movie to spikes, intrinsic properties, IPSP
# detection and fitting, spikelet detection, and the pre/post mixed model of Figures 3L and
[... 43 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/qi-2025.yaml",
 "content": "# Claims for Qi, Jang, Ryu, Bai, Shin, Gu, Iyer, Li, Ma, Liou, van der Meer, Qiang & Fang\n# (2025), \"Stabilized carbon coating on microelectrodes for scalable and interoperable\n# neurotransmitter sensing\", Nature Communications (doi:10.1038/s41467-025-58388-z), tested on\n# dandiset 002023.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC11977211, JATS\n# flattened; paper/10.1038-s41467-025-58388-z.txt): main text, figure legends, Methods, Data\n# and Code availability. The Supplementary Information PDF (41467_2025_58388_MOESM1_ESM.pdf:\n# Supplementary Table 1, Supplementary Figs. 1 to 43) is extracted into the same file and was\n# read. No PDF page was opened. Not read: the Source Data files, the Reporting Summary and the\n# peer review file, which are not under paper/.\n#\n# Code read: https://github.com/qiangy0819/dual-modal-sensing at commit\n# 07f6da1e9c717f67742b1b33670418e58f101562 (2025-02-20). It holds one notebook (\"Dual-modal\n# sensing.ipynb\") and the Intan loader importrhdutilities.py. The notebook loads an Intan .rhd\n# file and a DA trace from an Excel file (paths and column names blanked as 'PATH' and 'NAME'),\n# finds the TTL onsets on digital input 0, band-pass filters (2nd-order Butterworth with\n# scipy.signal.lfilter, 1 to 300 Hz for LFP and 60 to 100 Hz for high gamma) and subtracts the\n# across-channel median, removes the FSCV artifact, sorts spikes with MountainSort5, prints\n# curation measures, draws spectrograms, computes high-gamma power in 0.1 s bins and its\n# cross-correlation with DA. It does not compute the Wilcoxon tests, Fig. 5f, Supplementary\n# Fig. 32b or 37, and it holds nothing on the bench (materials, FSCV in vitro) experiments,\n# which were analysed in Origin and Excel (Methods, Statistical analysis). Where the Methods\n# are silent and the code settles a choice, the code is followed and cited as \"code, cell N\";\n# where they disagree, the Methods are followed and the code's choice is a variant.\n#\n# Dataset. DANDI 002023, \"Electrophysiology recording in free moving rat with AMPH/Saline\n# Injection\"; its description says it holds electrophysiology from 4 rats with AMPH or saline\n# injection, recorded with an Intan RHD recorder, used for this paper (9 NWB files,\n# ElectricalSeries). It is described as holding the electrophysiology of the dual-modal probe\n# only, not the FSCV (dopamine) recordings or any bench data. The paper's Data availability\n# says the electrophysiological data are also in Figshare (doi:10.6084/m9.figshare.28446950)\n# and that \"Source data are provided with this paper\" (Source Data 1 to 3, on the publisher's\n# site). Claims on bench and FSCV-only data are therefore `data: elsewhere`, pointing at the\n# Source Data; claims that need the DA traces together with the electrophysiology are\n# `data: with_inputs` (the DA concentration traces of each event, which the paper names only\n# as Source Data). Whether the Source Data hold the DA traces themselves, or only plotted\n# values, is the author's to find; the link between those traces and the dandiset's sessions\n# needs a link claim the author adds.\n#\n# Data the paper used, as it reports them.\n# - Bench. CCMs on 1 mil Kapton (and on Si for TEM and one 100-channel array): EIS of 4\n#   as-deposited and 4 annealed CCMs and CFEs over a 2-week soak in PBS at 37 C (Rct and Cdl\n#   from an R(CR) fit); GIXRD of 4 samples per group; EDS of 4 CCMs per group; CV of a\n#   100-channel array (99 of 100 channels; one open); FSCV (-0.4 to 1.1 V, 400 V/s, 10 Hz) DA\n#   calibration 50 to 1000 nM on 4 CCMs and CFEs; LOD from 6 CCMs; a second 100-channel array\n#   tested one channel at a time with 1 uM DA (98 of 100 working; two shorted); 5-HT, EP\n#   (50 to 1000 nM), ADE (0.5 to 10 uM, switching potential 1.5 V); Jackson waveform (0.2 to\n#   1.0 to -0.1 V, 1000 V/s) for 5-HT; flow cell with 100 injections of 100 uL 5 uM DA about\n#   every 30 s; 14-day soak (250 C) and 10-week soak (300 C).\n# - In vivo FSCV. Anesthetized Sprague Dawley rats (urethane), CCM in NAc core, MFB\n#   stimulation 60 Hz, 60 pulses, 300 uA, then 10 mg/kg AMPH; head-fixed female C57BL/6J mice\n#   given 0.3 mL 10% sucrose (number of animals not stated for either); freely behaving rats\n#   with spontaneous phasic DA transients (30 transients from 4 rats, n = 10, 8, 6, 6).\n# - Dual-modal probe, 4 freely moving rats (\"Rat 1\" to \"Rat 4\"). One CCM at the tip in NAc\n#   core (AP +1.2, ML +2.0, 7.1 mm deep) and 15 Pt-Ir sites along NAc, CPu and M1. FSCV\n#   conditioning 30 min, 30 min of spontaneous recording, then 0.9% saline i.p. and 10 min of\n#   recording, then AMPH 2.5 mg/kg i.p. and 65 min of recording; Rat 1 had no saline\n#   injection (Supplementary Fig. 34). Electrophysiology at 20 kHz on an Intan system; FSCV at\n#   10 Hz on a WaveNeuro, synchronised by a TTL pulse train from the WaveNeuro to an Intan\n#   digital input. Measured variables: the 15 electrophysiology channels, DA concentration\n#   from the CCM, the TTL train, injection times.\n#\n# Shared method for the electrophysiology claims, from the Methods unless said otherwise.\n# - FSCV artifact removal (Methods, Artifact removal) on 5 s snippets with a 2.5 s step, FFT,\n#   peaks at 10 Hz and its harmonics replaced by piecewise cubic Hermite interpolation over the\n#   full width of each peak at 75% of its maximum, inverse FFT. Variant (code, cells 20 and\n#   43) deletes a fixed band of +-1 Hz (11 bins of 0.2 Hz) around every multiple of 10 Hz,\n#   including 0 Hz, interpolates with PchipInterpolator, and keeps 1.5 s to 4 s of each 5 s\n#   snippet, so its output starts 1.5 s after the input; the code accordingly maps an FSCV\n#   time t to the electrophysiology time t + (first TTL onset) - 1.5 s (code, cells 36, 38, 42).\n# - LFP. Band-pass 1 to 300 Hz (Methods); the filter is a 2nd-order Butterworth applied with\n#   lfilter, followed by subtraction of the across-channel median (code, cell 14; Methods\n#   silent). Spectrograms with baseline power subtracted, the baseline being the mean from 10\n#   to 20 s before the injection (Methods, LFP analysis); the code's spectrogram uses\n#   nperseg 4000 (0.2 s) and noverlap 3500 (code, cell 39). Gamma power for Supplementary\n#   Fig. 32 uses 1 s of data and a 100 ms window for the PSD (Supplementary Fig. 32 legend);\n#   the code's PSD uses Welch with nperseg 4000 on 3 s segments (code, cell 47), a variant.\n# - High gamma (60 to 100 Hz). Band-pass as above (code, cell 43), artifact removal, power\n#   in each 0.1 s snippet (Methods, Correlation analysis) as the mean square of the filtered\n#   signal; snippets with power of 10000 or more set missing and linearly interpolated (code,\n#   cell 44; Methods silent, the noise peaks from head hits the Methods mention); then\n#   convolved with a boxcar \"from 2 to 40 based on the length of data\" (Methods), 30 bins in\n#   the code (code, cell 44). The code also smooths DA with a 30-sample boxcar (code, cell 42).\n# - Correlation. Normalised cross-correlation of DA and high-gamma power (mean removed,\n#   divided by the product of the norms) over lags of +-15 s at 0.1 s resolution, value taken\n#   at lag 0 (Methods). Variant (code, cell 45) takes the value at lag 2 bins (0.2 s). For\n#   Fig. 5f, the value of the channel with the highest coefficient (Fig. 5f legend); for\n#   Supplementary Fig. 37, the channel closest to the CCM.\n# - DA events (Methods, AMPH administration in behaving rats). A period of continuous DA\n#   fluctuation that begins with a DA background-subtracted voltammogram (oxidation peak near\n#   0.6 V, reduction near -0.25 V), lasts as long as that voltammogram persists, and whose\n#   peak current at 0.6 V exceeds 4 nA (about 50 nM). Events within 0 to 65 min after AMPH\n#   for Fig. 5f; 0 to 600 s after saline for Supplementary Fig. 41.\n# - Single units (Methods, Spike sorting). Band-pass 300 to 6000 Hz, common median reference\n#   and whitening, MountainSort4 and 5, threshold 5 to 5.5 SD, adjacency radius 100 um;\n#   the code runs MountainSort5 sorting_scheme2 with detect thresholds 5.5, detect radius\n#   50 and phase-1 radius 150 (code, cell 26). Curation keeps clusters that meet all of\n#   firing rate > 0.1 Hz, ISI (< 2 ms) violations < 1%, FWHM of the mean waveform 0.15 to\n#   0.75 ms, peak-to-valley 0.15 to 0.85 ms, L-ratio < 0.1, median SNR > 4. The code flags ISI\n#   violations above 1.5% (code, cell 31), a variant, and does not compute the L-ratio. The\n#   paper's curation was also manual.\n# - Brain regions. The paper assigns channels to M1, CPu and NAc by depth (Fig. 5b, inset;\n#   Supplementary Fig. 25 for the track). The code orders channels from shallow to deep as\n#   1, 4, 5, 6, 7, 2, 0, 14, 8, 13, 3, 12 (or 9), 9 (or 12), 10, 11 and calls the first six\n#   cortex and the other nine striatum (code, cells 36, 44, 45), for one probe mapping; it\n#   holds two rat pin maps (cells 10, 11) without naming the rats. The NAc and CPu boundary is\n#   not given; it is open, read from the dataset's electrode locations where they exist, and\n#   otherwise from the site depths against the Paxinos and Watson atlas the paper cites.\nschema_version: 2\npaper: doi:10.1038/s41467-025-58388-z\nclaims:\n- id: fig1b-annealing-stabilizes-rct\n  statement: As-deposited CCMs lose more than two orders of magnitude of charge transfer\n    resistance (Rct) during soaking in PBS, while 250 C annealed CCMs keep a stable Rct with\n    only a minor reduction, comparable to commercial carbon fiber electrodes (CFEs).\n  source: Results, Carbon coating and stabilization, paragraph 1; Figure 1b; Supplementary Figs. 4\n    and 5\n  quote: revealed a similar instability of charge transfer resistance ( R ct ) of the CCM/electrolyte\n    interface with more than two orders of magnitude drop (Fig. 1b ) ... the annealing, although\n    mild, significantly stabilized the R ct (Fig. 1b ), with only a minor reduction comparable to\n    commercial CFEs\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Rct per CCM from the R(CR) fit (Methods, EIS analysis), n = 4 CCMs per group, mean\n    over CCMs at each soak time. The window of the drop is open; readings (a) day 0 to day 1\n    (the impedance drop is \"within 1-day soaking\"), (b) day 0 to the last soak time (14 days).\n    \"Minor\" and \"comparable\" are not quantified; the reading used is that the annealed fold\n    drop is below 10 (less than one order of magnitude) and within the range of the CFE fold\n    drops. Reproduced when, under one reading of the window, the as-deposited mean Rct falls\n    more than 100-fold and the annealed one meets both conditions.\n- id: fig1b-annealed-cdl-stable\n  statement: The double-layer capacitance (Cdl) of annealed CCMs changes negligibly over the soak,\n    with small variation between samples.\n  source: Results, Carbon coating and stabilization, paragraph 1; Figure 1b\n  quote: The double-layer capacitance ( C dl ) of the annealed CCM-electrolyte interface also\n    exhibited negligible change with minimal sample-to-sample variation (Fig. 1b )\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Cdl from the R(CR) fit, 4 annealed CCMs. \"Negligible\" is not quantified; the reading\n    used is that the mean Cdl at every soak time is within 10% of its day 0 value (the\n    registry's default tolerance) and the SD across CCMs is below 10% of the mean.\n- id: fig1d-interlayer-spacing\n  statement: Mild annealing decreases the stacking distance of the carbon flakes from 4.0 to 3.7\n    angstrom and improves their ordering (smaller FWHM of the GIXRD peak).\n  source: Results, Carbon coating and stabilization, paragraph 2; Figure 1d; Supplementary Fig. 6\n  quote: Grazing incidence X-ray diffraction demonstrated that the stacking distance decreased from\n    4.0 to 3.7 Å after mild annealing, and the carbon micro-flakes exhibited better ordering\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: interlayer spacing, as deposited\n    value: 4.0\n    tolerance: 0.4\n    unit: angstrom\n  - quantity: interlayer spacing, 250 C annealed\n    value: 3.7\n    tolerance: 0.37\n    unit: angstrom\n  criterion: Spacing from the 2-theta peak position by Bragg's law with Cu K-alpha 0.15406 nm\n    (Methods, GIXRD), mean of 4 samples per group. Reproduced when both values are within\n    tolerance, the annealed spacing is the smaller, and the annealed mean FWHM is the smaller\n    (Supplementary Fig. 6d).\n- id: fig1e-oxygen-content\n  statement: Annealing reduces the oxygen atomic ratio of the carbon coating from 15.9% (as\n    deposited) to 8.7%.\n  source: Results, Carbon coating and stabilization, paragraph 2; Figure 1e; Supplementary Fig. 7\n  quote: the decrease in interlayer spacing was accompanied by a reduction in oxygen content in the\n    carbon coating from 15.9% to 8.7%\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: O/(C+O) atomic ratio, as deposited\n    value: 15.9\n    tolerance: 1.59\n    unit: percent\n  - quantity: O/(C+O) atomic ratio, 250 C annealed\n    value: 8.7\n    tolerance: 0.87\n    unit: percent\n  criterion: O/(C+O) from EDS over the 30 x 30 um center of each CCM, mean of 4 CCMs per group\n    (Methods, EDS). The paper gives two values for the annealed group, 8.7% in the Results and\n    8.9% in the Supplementary Fig. 7 legend; both lie within the tolerance of 8.7, so either\n    reading is judged by the same expected value.\n- id: suppfig9-raman-id-ig\n  statement: The Raman D to G band intensity ratio (ID/IG) of the carbon coating decreases after\n    annealing, suggesting restoration of sp2 carbon.\n  source: Results, Carbon coating and stabilization, paragraph 3; Supplementary Fig. 9\n  quote: we observed a decreased intensity ratio of disorder-induced (D) and graphite (G) bands from\n    the Raman spectra post-annealing (Supplementary Fig. 9 ), suggesting a restoration of sp 2\n    carbon\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: ID/IG of the as-deposited and the 250 C annealed spectra. The Supplementary Fig. 9\n    legend says instead that annealing increases ID/IG while restoring sp2 carbon, so the\n    direction is open; readings (a) decrease (Results), (b) increase (legend). Reproduced when\n    ID/IG decreases after annealing, the Results' reading; the legend's reading is reported.\n- id: fig2b-electrochemical-window\n  statement: All working CCMs of a 100-channel array show a wide electrochemical window from -0.6\n    to 1.5 V, while gold microelectrodes show a gold oxidation peak at 1.2 V; 99 of 100\n    channels gave a stable voltammogram, one being open circuit.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 1; Figure\n    2b; Methods, Cyclic voltammetry characterization of 100-channel CCM array\n  quote: all the CCMs in the 100-channel array offer a wide electrochemical window from −0.6 V to\n    1.5 V; in contrast, the gold microelectrodes exhibit a significant peak at 1.2 V, indicating\n    gold oxidation\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: channels with a stable voltammogram\n    value: 99\n    tolerance: 9.9\n    unit: channels of 100\n  - quantity: gold oxidation peak potential\n    value: 1.2\n    tolerance: 0.12\n    unit: V vs Ag/AgCl\n  criterion: CV at 100 mV/s from -0.6 to 1.5 V in PBS (Methods). Reproduced when the counts and\n    the gold peak are within tolerance and no CCM voltammogram shows an oxidation peak\n    near 1.2 V.\n- id: suppfig10-array-impedance\n  statement: The 100-channel CCM array has a 1 kHz impedance of 85.5 +- 10.7 kOhm (mean +- SD).\n  source: Supplementary Fig. 10b\n  quote: Impedance histogram of the 100-channel CCM array with an average value of 85.5 ± 10.7 kΩ\n    (mean ± SD) at 1 kHz\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: mean impedance at 1 kHz\n    value: 85.5\n    tolerance: 10.7\n    unit: kOhm\n- id: fig2d-dopamine-sensitivity\n  statement: CCMs respond linearly to DA from 50 nM to 1 uM with a sensitivity of 125.5 nA/uM,\n    against 15.5 nA/uM for commercial CFEs.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 2; Figure 2c,\n    d\n  quote: CCMs exhibited a linear response to DA across physiologically relevant concentrations from\n    50 nM to 1 μM (Fig. 2c ), with sensitivity significantly outperformed that of commercial CFEs\n    (125.5 vs. 15.5 nA/μM, Fig. 2d )\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: CCM sensitivity to DA\n    value: 125.5\n    tolerance: 12.55\n    unit: nA/uM\n  - quantity: CFE sensitivity to DA\n    value: 15.5\n    tolerance: 1.55\n    unit: nA/uM\n  criterion: Sensitivity is the slope of a linear fit of the oxidation peak current at 0.6 V on\n    concentration over 50 to 1000 nM (Fig. 2d legend; Methods), on the mean of 4 CCMs. Whether\n    the fit has an intercept is open; readings with and without. Linearity is not quantified;\n    the reading used is R-squared of at least 0.99. No test is reported for \"significantly\".\n- id: fig2e-dopamine-lod\n  statement: CCMs detect DA down to 5 nM (three times the SD of the baseline divided by the\n    sensitivity).\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 2; Figure 2e;\n    Methods, CCMs for multiple neurotransmitter sensing, paragraph 2\n  quote: demonstrating a low limit of detection (LOD) of 5 nM (three times the standard deviation\n    of baseline signal, Fig. 2e )\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: DA limit of detection\n    value: 5\n    tolerance: 0.5\n    unit: nM\n  criterion: LOD = 3 sigma / sensitivity, sigma the SD of the background current at 0.6 V and\n    sensitivity the calibration slope, from six CCMs (Methods). Whether the six are averaged\n    before or after the ratio is open; readings (a) mean of per-CCM LODs, (b) LOD from mean\n    sigma and mean slope.\n- id: fig2f-array-yield\n  statement: A 100-channel CCM array shows near-unity FSCV yield (98 of 100 channels sense DA) with\n    a narrow distribution of background current at 0.6 V.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 2; Figure 2f\n    to h legend; Supplementary Fig. 14; Methods, Performance of 100-channel CCM array\n  quote: We were able to demonstrate 100-channel CCM arrays with a near unity yield of FSCV\n    capability with a narrow background current distribution at the DA oxidation potential (0.6 V)\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: channels functioning for DA sensing\n    value: 98\n    tolerance: 9.8\n    unit: channels of 100\n  criterion: Count of channels that sense 1 uM DA, the two shorted channels (identical response and\n    background) excluded (Methods). \"Narrow\" is not quantified; the background current of the\n    working channels is reported with its coefficient of variation.\n- id: fig2g-array-pc-bc\n  statement: Across the 100-channel array, the ratio of DA peak current to background current at\n    0.6 V has a median of 5%, above that of typical commercial CFEs (2.4%).\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 2; Figure 2g\n  quote: Their sensitivity, characterized by peak current/background current, had a median value of\n    5% (Fig. 2g ), surpassing that of typical commercial CFEs (2.4%)\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: median PC/BC over working channels\n    value: 5\n    tolerance: 0.5\n    unit: percent\n  criterion: PC is the oxidation peak current of the background-subtracted voltammogram for 1 uM\n    DA, BC the background current at 0.6 V (Methods). Median over the 98 working channels. The\n    CFE value is not measured on the array and is not tested.\n- id: fig2h-array-vpp\n  statement: The peak-to-peak potential distance (Vp-p) for 1 uM DA varies little across the array\n    channels (deviation below 0.02 V).\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 2; Figure 2h\n  quote: The peak-peak distance (V p-p ) exhibited minimal deviation (<0.02 V), suggesting that\n    precise oxidation peak potential can be obtained\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: deviation of Vp-p across channels, upper bound\n    value: 0.02\n    tolerance: 0.002\n    unit: V\n  criterion: Vp-p is the potential difference between the oxidation and reduction peaks of 1 uM DA\n    (Methods). \"Deviation\" is open; readings (a) SD across working channels, (b) maximum absolute\n    difference from the median. Reproduced when, under one reading, it is below 0.022 V.\n- id: fig3-serotonin-epinephrine\n  statement: With the DA waveform, CCMs give distinct background-subtracted voltammograms for\n    serotonin (oxidation peaks 0.40 and 0.64 V) and epinephrine (0.62 V), with oxidation peak\n    currents linear in concentration.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 3; Figure 3a,\n    b and legend; Supplementary Fig. 15a\n  quote: distinct background-subtracted cyclic voltammograms were obtained for serotonin (5-HT) and\n    epinephrine (EP), allowing for their identification (Fig. 3a, b ). The relationships between\n    oxidation peak current and 5-HT/EP concentrations are also linear across the physiological\n    range\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: 5-HT first oxidation peak\n    value: 0.40\n    tolerance: 0.04\n    unit: V\n  - quantity: 5-HT second oxidation peak\n    value: 0.64\n    tolerance: 0.064\n    unit: V\n  - quantity: EP oxidation peak\n    value: 0.62\n    tolerance: 0.062\n    unit: V\n  criterion: Peaks from the background-subtracted voltammograms at 50 to 1000 nM (Methods).\n    Linearity read as R-squared of at least 0.99 for a linear fit of peak current on\n    concentration, as for fig2d-dopamine-sensitivity.\n- id: fig3cd-adenosine\n  statement: With a 1.5 V switching potential CCMs sense adenosine (oxidation peaks 1.10 and 1.37\n    V) with linear dependence on concentration, and detect adenosine and DA together.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 3; Figure 3c,\n    d and legend; Supplementary Figs. 15b and 16\n  quote: By extending the switching potential to 1.5 V, CCMs allow adenosine (ADE) sensing with good\n    linear dependence as well as simultaneous ADE and DA sensing\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: ADE primary oxidation peak\n    value: 1.10\n    tolerance: 0.11\n    unit: V\n  - quantity: ADE secondary oxidation peak\n    value: 1.37\n    tolerance: 0.137\n    unit: V\n  criterion: Linearity of primary and secondary peak currents over 0.5 to 10 uM read as R-squared\n    of at least 0.99. Simultaneous detection holds when the voltammogram of the 2 uM DA and 10\n    uM ADE mixture shows the DA peak near 0.6 V and both ADE peaks.\n- id: fig3e-jackson-serotonin\n  statement: With the Jackson waveform, 1 nM serotonin gives a clear oxidation peak, and the CCM\n    senses serotonin selectively over DA.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 3; Figure 3e;\n    Supplementary Fig. 17\n  quote: When using a Jackson waveform, the CCM exhibits an ultra-low 5-HT detection limit, with 1\n    nM producing a clear oxidation peak (Fig. 3e ), meanwhile, the CCM demonstrates highly\n    selective sensing of 5-HT over DA\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Jackson waveform 0.2 to 1.0 to -0.1 V at 1000 V/s and 10 Hz (Methods). \"Clear peak\"\n    read as an oxidation peak above 3 SD of the baseline (the paper's LOD rule). Selectivity read\n    from Fig. 3e, right, as a larger oxidation current for 100 nM 5-HT than for 500 nM DA.\n- id: suppfig18-jackson-background\n  statement: With the Jackson waveform at 1000 V/s, the background current of a 60 x 60 um CCM\n    stays within 2 uA.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 3;\n    Supplementary Fig. 18\n  quote: Even with a high scan rate of 1000 V/s applied to the CCM using the Jackson waveform, the\n    background current remains within 2 μA\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: maximum absolute background current\n    value: 2\n    tolerance: 0.2\n    unit: uA\n- id: suppfig11-baseline-stability\n  statement: Annealing at 250 C gives CCMs a stable FSCV baseline current at 0.6 V, unlike\n    non-annealed CCMs.\n  source: Results, CCM scalability and neurotransmitter sensing performance, paragraph 2;\n    Supplementary Fig. 11\n  quote: The mild annealing achieved stable baseline and made the CCM compatible with FSCV sensing\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Current at 0.6 V over 2 min after 3 h conditioning, CCMs 1 to 4 non-annealed and 5 to\n    8 annealed (Supplementary Fig. 11). Stability read by the Methods' own criterion for a\n    stable background, drift below 0.5 per mille over 100 scans. Reproduced when all four\n    annealed CCMs meet it and at least three of four non-annealed ones do not.\n- id: fig4b-flow-response-time\n  statement: In a flow cell, CCMs respond to DA with a half-peak response time (t50%) of 0.30 +-\n    0.07 s over nine consecutive injections.\n  source: Results, CCM reliability and in vivo validation, paragraph 1; Figure 4b; Supplementary\n    Fig. 20\n  quote: The extracted current-time trace at the oxidation potential of DA reveals a fast time\n    response, with a half-peak response time ( t 50% ) of 0.30 ± 0.07 s\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: mean t50% over nine injections\n    value: 0.30\n    tolerance: 0.07\n    unit: s\n  criterion: The paper does not define the start of t50%. Readings (a) from the start of the\n    current rise to half of the peak, (b) from half of the rise to the peak. Current at 0.6 V\n    sampled at 10 Hz.\n- id: fig4c-self-regeneration\n  statement: After 100 repetitions of DA sensing in the flow cell, the background-subtracted\n    voltammograms of a CCM remain nearly identical.\n  source: Results, CCM reliability and in vivo validation, paragraph 1; Figure 4c\n  quote: After 100 repetitions of DA sensing, the extracted waveforms remain nearly identical\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Voltammograms taken at the peak current time of each of the 100 events (Fig. 4c\n    legend). Peak height varies with manual injection speed (Methods), so the shape is judged.\n    The paper fixes no measure; readings (a) every peak-normalised voltammogram correlates with\n    the mean at r of at least 0.95, (b) the SD of the oxidation peak potential across events is\n    below 0.02 V (the deviation the paper calls minimal for Fig. 2h). Reproduced under either.\n- id: suppfig21-two-week-stability\n  statement: CCMs keep stable DA sensing over a 2-week soak at 37 C, more reliably than\n    glass-sealed CFEs.\n  source: Results, CCM reliability and in vivo validation, paragraph 1; Supplementary Figs. 21 and\n    22\n  quote: the CCMs exhibit 2-week stable DA sensing performance (Supplementary Fig. 21 ),\n    demonstrating superior reliability compared to commercial glass-sealed CFEs\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Baseline current at 0.6 V over the soak (Supplementary Fig. 22b, n = 4 CCMs) and the\n    1 uM DA response on days 0, 1, 3, 7 and 14. The paper notes the day 14 sensitivity was\n    restored by 15 min of cycling with the 1.3 V waveform. Stability is not quantified; reading\n    used, the CCM mean baseline current on day 14 within 10% of day 0 and a smaller relative\n    change than the CFE.\n- id: suppfig23-ten-week-stability\n  statement: CCMs annealed at 300 C keep stable DA sensing after 10 weeks of soaking in PBS at\n    37 C.\n  source: Results, CCM reliability and in vivo validation, paragraph 1; Supplementary Fig. 23\n  quote: When annealed at 300 °C, CCMs maintain stable performance for DA sensing even after 10\n    weeks of soaking at 37 °C in PBS\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: One representative CCM. Reading used, the 1 uM DA oxidation peak current at 10 weeks\n    within 10% of its first value.\n- id: fig4d-stimulation-evoked-da\n  statement: In anesthetized rats, a CCM in NAc detects DA release evoked by MFB stimulation, with\n    a voltammogram like that of DA in vitro and a concentration around 45 nM.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Figure 4d; Supplementary\n    Fig. 24\n  quote: Using the CCM, we detected immediate voltammetric responses correlated with electrical\n    stimulation of the MFB, with the background-subtracted cyclic voltammogram resembling that of\n    in vitro analyzed DA ... the electrical stimulation evoked and sugar reward elicited DA\n    concentrations are around 45 and 80 nM, respectively\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: peak evoked DA concentration\n    value: 45\n    tolerance: 4.5\n    unit: nM\n  criterion: Peak of the current at the DA oxidation potential after stimulation, converted with\n    the post-in vivo calibration factor (Methods; Supplementary Fig. 27). Resemblance read as\n    the oxidation peak near 0.6 V and the reduction peak near -0.25 V (the Methods' DA\n    signature). Which stimulation trial is the representative one is open; the mean over trials\n    and the representative trial are both reported.\n- id: suppfig26-amph-augments-evoked\n  statement: After AMPH (10 mg/kg i.p.), the DA release evoked by MFB stimulation increases\n    markedly.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Supplementary Fig. 26\n  quote: administration of amphetamine (AMPH), a psychostimulant known to augment evoked DA response\n    35 , resulted in a pronounced increase in release magnitude post-injection\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Peak evoked current at the DA oxidation potential before AMPH and 5 min after\n    (Methods; Supplementary Fig. 26). Reproduced when the post-AMPH peak exceeds the pre-AMPH\n    peak; the ratio is reported. No test is reported.\n- id: fig4e-sugar-reward-da\n  statement: In head-fixed mice, a CCM in NAc detects phasic DA release in response to sucrose\n    reward, at about 80 nM.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Figure 4e\n  quote: The CCM effectively detected phasic DA release in response to sugar feeding (Fig. 4e )\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: peak reward-elicited DA concentration\n    value: 80\n    tolerance: 8\n    unit: nM\n  criterion: Peak DA after the start of eating (video at 40 frames/s; Methods, Sugar reward),\n    converted with the calibration factor; voltammogram with the DA signature.\n- id: fig4f-spontaneous-range\n  statement: Spontaneous phasic DA transients recorded with CCMs in freely behaving rats range\n    from 50 to 200 nM.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Figure 4f; Supplementary\n    Fig. 28\n  quote: In freely behaving rats, the spontaneous phasic DA transients detected at CCM ranged from\n    50–200 nM\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Peak concentrations of the 30 spontaneous transients from four rats (n = 10, 8, 6, 6;\n    Fig. 4g legend). A reported range; reproduced when all peaks lie within 45 to 220 nM (the\n    range widened by 10% of each bound).\n- id: fig4g-in-vivo-response-time\n  statement: Phasic DA transients in vivo have a half-peak response time of 0.15 +- 0.06 s,\n    averaged over 30 transients from four rats.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Figure 4g\n  quote: Temporal analysis of the representative phasic DA transients revealed sub-second temporal\n    resolution of CCMs with a t 50% of 0.15 ± 0.06 s (averaged from 30 DA transients from four\n    rats, Fig. 4g )\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n    quantity: mean t50% over 30 transients\n    value: 0.15\n    tolerance: 0.06\n    unit: s\n  criterion: Same readings of t50% as fig4b-flow-response-time. The Fig. 4g legend gives mean +-\n    SEM per rat, the text mean +- (SD or SEM, unstated) over all 30; the mean is judged.\n- id: suppfig29-transient-duration\n  statement: Spontaneous phasic DA transients last about 200 ms (width at half height), 0.25 +-\n    0.08 s over 30 transients; AMPH-evoked phasic transients last 0.19 +- 0.08 s.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Supplementary Fig. 29\n  quote: The duration of the phasic DA transients, defined as the width at half-height of the\n    current peak, is ~200 ms\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  expected:\n  - quantity: mean duration of 30 spontaneous transients\n    value: 0.25\n    tolerance: 0.08\n    unit: s\n  - quantity: mean duration of 10 AMPH-evoked transients over 46 s\n    value: 0.19\n    tolerance: 0.08\n    unit: s\n- id: suppfig30-tonic-da-amph\n  statement: The CCM's stable baseline allows tonic DA increases after AMPH to be detected in the\n    NAc of behaving rats.\n  source: Results, CCM reliability and in vivo validation, paragraph 2; Supplementary Fig. 30\n  quote: Benefiting from the stable baseline current of CCM, tonic DA releases were also detected in\n    the NAc of behaving rats following AMPH administration\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Current at the DA oxidation potential after saline and after AMPH (1 mg/kg i.v., and\n    2.5 mg/kg i.p. at 10 min). Reproduced when the mean current over the post-AMPH window\n    exceeds that of the post-saline (or pre-injection) window of equal length; the window length\n    is open, read as the length shown in each panel.\n- id: fig5c-injection-da-events\n  statement: In the dual-modal recordings, a rapid DA transient appears 2 s after AMPH injection,\n    followed by a slower DA event 1 min after injection.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Figure 5c\n  quote: we identified rapid DA transients 2 s post-AMPH injection and the subsequent slower DA\n    event 1 min post-injection\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: DA events by the Methods' definition (DA voltammogram, above 4 nA at 0.6 V).\n    Reproduced when, in the Fig. 5c recording, an event starts within 1 s of 2 s after AMPH and\n    another near 1 min after it (within 10%, 54 to 66 s). Which rat Fig. 5c shows is not\n    stated; readings, each AMPH recording, and reproduced when one matches; all are reported.\n- id: suppfig34-saline-evoked-da\n  statement: Saline injection also evokes DA transients, so the transient 2 s after AMPH is read\n    as an injection-evoked response.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Supplementary Fig. 34\n  quote: The DA transient occurring 2 s post-AMPH injection is attributed to an injection-evoked\n    response, as supported by previous studies 43 and the presence of DA events induced by saline\n    injection\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Rats 2, 3 and 4 (Rat 1 had no saline injection). Reproduced when at least one DA\n    event by the Methods' definition occurs within a few seconds of the saline injection in each\n    of them; the window is open, read as the first 10 s after injection.\n- id: fig5c-gamma-nac-m1\n  statement: Broad gamma-band (40 to 100 Hz) power rises in NAc and M1 at both the 2 s and the 1\n    min post-AMPH DA events.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Figure 5c; Supplementary Fig. 32a\n  quote: Coinciding with both DA events, an increase in broad gamma-band power (40–100 Hz) was\n    observed in the NAc and M1\n  data: dataset\n  criterion: LFP processed as in the header (1 to 300 Hz, artifact removal). Gamma power from the\n    PSD of 1 s of data with a 100 ms window (Supplementary Fig. 32 legend), summed over 40 to\n    100 Hz, at 2 s and at 1 min after the AMPH injection, against \"Before\". \"Before\" is open;\n    readings (a) the 10 to 20 s before injection (Methods, LFP baseline), (b) the 1 s just\n    before injection. The DA event times are taken as 2 s and 60 s after injection, as the text\n    gives them. Region assignment as in the header. The paper shows a representative rat;\n    readings (a) at least 3 of 4 rats, (b) at least one rat. Reproduced when, under (a) of the\n    rat reading and either baseline reading, power at both times exceeds Before in the NAc\n    channels and the M1 channels (channel median within each region); partially reproduced when\n    only the one-rat reading holds. Variant, the code's Welch PSD (nperseg 4000) on 3 s.\n- id: fig5c-gamma-cpu-60hz\n  statement: In CPu, a gamma band of different composition (45 to 85 Hz, peaking at 60 Hz)\n    appears with the 1 min post-AMPH DA event.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Figure 5c; Supplementary Fig. 32a\n  quote: a gamma band with a different frequency composition (45–85 Hz peaked at 60 Hz),\n    specifically occurred in the CPu associated with the 1-min post-AMPH DA event\n  data: dataset\n  expected:\n    quantity: frequency of the CPu gamma peak at 1 min post-AMPH\n    value: 60\n    tolerance: 6\n    unit: Hz\n  criterion: Baseline-subtracted PSD of the CPu channels at 1 min after AMPH (method and readings\n    as fig5c-gamma-nac-m1). The band is the range of frequencies within 30 to 100 Hz where the\n    baseline-subtracted power exceeds half of its maximum (the paper does not say how the band\n    edges were read; this half-maximum reading is the one used, and the edges must fall within\n    40.5 to 93.5 Hz, the range widened by 10% of each bound). Reproduced when the peak is within\n    tolerance, the band edges are within that range, and no such band is present in CPu at 2 s.\n- id: suppfig32b-gamma-by-region\n  statement: High-gamma (60 to 100 Hz) power after AMPH is stronger in NAc and M1 than in CPu.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Supplementary Fig. 32b\n  quote: Spatial analysis revealed stronger high gamma-band power (60–100 Hz) in the NAc and M1\n    compared to the CPu\n  data: dataset\n  criterion: 60 to 100 Hz power per channel from 1 s of data and a 100 ms PSD window\n    (Supplementary Fig. 32 legend) at 2 s and 1 min after AMPH. Reproduced when, at the post-AMPH\n    times, the median channel power in NAc and in M1 each exceed that in CPu, in at least 3 of\n    the 4 rats (partially, in at least one). No test is reported.\n- id: suppfig32b-amph-vs-saline-gamma\n  statement: The gamma-band power increase is more prominent and lasts longer after AMPH than after\n    saline injection.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Supplementary Figs. 32b and 33\n  quote: the gamma band exhibited a more prominent and prolonged power increase post-AMPH than\n    saline injection\n  data: dataset\n  criterion: Rats 2, 3 and 4 (Rat 1 had no saline). 60 to 100 Hz power, baseline the 10 to 20 s\n    before each injection (Methods). \"More prominent\" read as a larger increase over baseline at\n    2 s and 1 min (Supplementary Fig. 32b) after AMPH than after saline; \"prolonged\" read as a\n    longer time, after injection, before the 1 s power returns within the baseline mean plus 2\n    SD (of 1 s windows in the baseline); the return rule is the reader's reading, the paper\n    giving none, and the 185 s of Supplementary Fig. 33 bound the window after saline. Reproduced\n    when both hold in at least 2 of the 3 rats.\n- id: suppfig35-single-unit-yield\n  statement: Single-unit spikes were identified on 12 of the 15 electrophysiology channels across\n    the 6 mm depth of the probe.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 2; Supplementary Fig. 35 (Rat 4); Figure 5d\n  quote: We also demonstrated the high yield and reliability of the dual-modal neural probe in\n    recording single-unit spikes, which were identified in 12 out of 15 channels across the 6 mm\n    deep brain\n  data: dataset\n  expected:\n    quantity: channels with at least one curated single unit\n    value: 12\n    tolerance: 1.2\n    unit: channels of 15\n  criterion: Sorting and the curation thresholds as in the header (Methods, Spike sorting), with\n    each unit assigned to the channel of its most negative mean waveform (code, cell 27). The\n    manual part of the curation cannot be repeated, and the L-ratio needs features the Methods do\n    not give; readings (a) all automatic criteria with L-ratio on the whitened-PCA features of\n    the unit's channel, (b) without the L-ratio. Supplementary Fig. 35 is Rat 4; the count is\n    judged on Rat 4, and the counts of the other rats are reported.\n- id: fig5e-correlation-depth\n  statement: DA concentration changes after AMPH correlate highly and positively with high-gamma\n    power changes in the ventral striatum near the CCM and in cortex.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 3; Figure 5e (a Rat 3 event); Supplementary Fig. 36 (Rats 1, 2, 4)\n  quote: We observed that tonic DA releases were highly and positively correlated to high gamma\n    power change in the ventral striatum close to CCM and cortex\n  data: with_inputs\n  depends_on:\n  - fig5f-da-gamma-correlation\n  criterion: Correlation per channel at lag 0 as in the header, over the representative events of\n    Fig. 5e and Supplementary Fig. 36. \"Highly\" read as at least 0.3, the threshold the paper\n    uses (Fig. 5f legend). Reproduced when, in at least 3 of the 4 rats, the deepest striatal\n    channels (the three nearest the CCM) and at least one cortical channel have coefficients of\n    at least 0.3. Which event per rat is shown is open; readings, the event of the figure as\n    identified by its time after injection, else every event of fig5f-da-gamma-correlation.\n- id: fig5f-da-gamma-correlation\n  statement: Across tonic DA events in the 65 min after AMPH in 4 rats, DA concentration changes\n    correlate positively with high-gamma power changes, with a mean coefficient of 0.58 +- 0.21,\n    and each rat's coefficients exceed 0.3.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 3; Figure 5f and legend\n  quote: Analysis of multiple tonic DA events lasting seconds to minutes from 4 rats post-AMPH\n    injection further confirmed a robust positive correlation between the changes of DA\n    concentrations and high gamma power, with an average correlation coefficient of 0.58 ± 0.21\n  statistics:\n  - about: Rat 1, coefficients against 0.3\n    test: one-sample Wilcoxon signed-rank test\n    p: 0.0039\n    n: 9 DA events\n  - about: Rat 2, coefficients against 0.3\n    test: one-sample Wilcoxon signed-rank test\n    p: 0.0020\n    n: 9 DA events\n  - about: Rat 3, coefficients against 0.3\n    test: one-sample Wilcoxon signed-rank test\n    p: 0.021\n    n: 11 DA events\n  - about: Rat 4, coefficients against 0.3\n    test: one-sample Wilcoxon signed-rank test\n    p: 0.00098\n    n: 11 DA events\n  data: with_inputs\n  expected:\n  - quantity: mean correlation coefficient over all events\n    value: 0.58\n    tolerance: 0.21\n  - quantity: DA events, Rat 1\n    value: 9\n    tolerance: 0.9\n  - quantity: DA events, Rat 2\n    value: 9\n    tolerance: 0.9\n  - quantity: DA events, Rat 3\n    value: 11\n    tolerance: 1.1\n  - quantity: DA events, Rat 4\n    value: 11\n    tolerance: 1.1\n  criterion: Events by the Methods' definition within 0 to 65 min after AMPH; high-gamma power,\n    smoothing and correlation at lag 0 as in the header; per event, the coefficient of the\n    channel with the highest coefficient (Fig. 5f legend). Tolerance on the mean is the paper's\n    stated spread (SD). Open details and their readings. (1) Smoothing window, \"from 2 to 40\n    based on the length of data\" (Methods); readings 30 bins (code), 2 and 40. (2) Whether DA is\n    smoothed; readings with the code's 30-sample boxcar and without. (3) The side of the\n    Wilcoxon test; the printed p-values fit an exact two-sided test for Rats 1 and 4 (2/2^9,\n    2/2^11 with all events above 0.3) and a one-sided one for Rat 2 (1/2^9); readings two-sided\n    and one-sided (greater). (4) The rat order of the n and p lists, read as Rats 1 to 4. The\n    rat labels must be linked to the dandiset's subjects (author's link claim). Reproduced when,\n    under one combination of readings, the mean is within tolerance and the Wilcoxon test\n    against 0.3 gives p < 0.05 in every rat. Variant, the code's lag of 2 bins.\n- id: suppfig37-band-comparison\n  statement: DA correlates more strongly with high-gamma power than with any other LFP band; on\n    the channel nearest the CCM the mean coefficients over 40 events are delta 0.23, theta 0.25,\n    alpha 0.30, beta 0.34, gamma 0.41 and high gamma 0.50.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 3; Supplementary Fig. 37\n  quote: which is considerably higher than the correlation to any other LFP bands\n  data: with_inputs\n  depends_on:\n  - fig5f-da-gamma-correlation\n  expected:\n  - quantity: mean coefficient, delta (1 to 4 Hz)\n    value: 0.23\n    tolerance: 0.30\n  - quantity: mean coefficient, theta (4 to 8 Hz)\n    value: 0.25\n    tolerance: 0.33\n  - quantity: mean coefficient, alpha (8 to 14 Hz)\n    value: 0.30\n    tolerance: 0.29\n  - quantity: mean coefficient, beta (14 to 30 Hz)\n    value: 0.34\n    tolerance: 0.26\n  - quantity: mean coefficient, gamma (30 to 60 Hz)\n    value: 0.41\n    tolerance: 0.24\n  - quantity: mean coefficient, high gamma (60 to 100 Hz)\n    value: 0.50\n    tolerance: 0.24\n  criterion: The events of fig5f-da-gamma-correlation (n = 40), each band's power computed as for\n    high gamma with the band's own band-pass, on the electrophysiology channel closest to the CCM\n    (Supplementary Fig. 37 legend). Tolerances are the stated SDs. \"Considerably higher\" is not\n    tested by the paper; reproduced when the expected values hold and the high-gamma mean exceeds\n    every other band's mean.\n- id: suppfig38-lag-variation\n  statement: The peak of the DA and high-gamma cross-correlation lies within +-500 ms of zero lag.\n  source: Methods, Correlation analysis; Supplementary Fig. 38\n  quote: We observed that the peak value of correlation coefficients could vary within a lag of ±500\n    ms\n  data: with_inputs\n  depends_on:\n  - fig5f-da-gamma-correlation\n  criterion: Lag of the maximum of the normalised cross-correlation (+-15 s, 0.1 s steps) for each\n    event of fig5f-da-gamma-correlation on its best channel. Reproduced when at least 90% of the\n    events have the peak within +-0.5 s (the share is the reader's reading; the paper gives none).\n- id: fig5d-spikes-no-consistent-correlation\n  statement: Unlike gamma power, unit firing rates show no consistent positive or negative\n    correlation with DA transients across units and animals.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 3; Figure 5d; Supplementary Figs. 35 and 39\n  quote: Unlike gamma-band power, the spiking frequencies didn't show consistent positive or\n    negative correlations with DA transients across different units and animals\n  data: with_inputs\n  depends_on:\n  - suppfig35-single-unit-yield\n  - fig5f-da-gamma-correlation\n  criterion: A claim of absence for which the paper reports no test. Firing rate of each curated\n    unit in 0.1 s bins (the resolution the Methods use to match FSCV), smoothed and correlated\n    with DA at lag 0 as for high gamma, over the events of fig5f-da-gamma-correlation. Readings\n    (a) both signs occur among units within each rat; (b) the paper's correlation test (one-sample\n    Wilcoxon signed-rank) does not find the per-unit mean coefficients different from 0 at\n    p < 0.05. Reproduced when both hold; the median coefficient and its sign split are reported.\n- id: suppfig40-amph-more-da-events\n  statement: After AMPH, DA events are more frequent and of higher concentration than in the saline\n    period.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 3; Supplementary Figs. 40 and 41; Figure 5f\n  quote: We also observed more frequent DA events of higher concentrations post-AMPH injection\n    (Supplementary Fig. 40 ) than the saline group\n  data: elsewhere\n  where: Source Data of the article (Nature Communications, doi:10.1038/s41467-025-58388-z)\n  criterion: Events by the Methods' definition; rate is events per minute in the 0 to 600 s after\n    saline (Supplementary Fig. 41) and in the 0 to 65 min after AMPH (Fig. 5f), peak\n    concentration per event. Event counts in the paper (1, 3, 1 after saline in Rats 2 to 4;\n    9, 9, 11, 11 after AMPH) are the expected counts. Reproduced when, in Rats 2 to 4, the\n    AMPH rate and the median peak concentration both exceed the saline ones in at least 2 of 3\n    rats. No test is reported.\n- id: suppfig41-saline-correlation\n  statement: DA events without AMPH effect (injection-evoked DA, and events in the saline period)\n    also show a possible positive correlation with high-gamma power.\n  source: Results, Monolithic neural probe integrating CCM and electrical recording sites,\n    paragraph 3; Supplementary Figs. 41 and 42\n  quote: Notably, the injection-evoked DA (Supplementary Fig. 42 ), and DA events detected in the\n    saline group, without any AMPH effect, also indicate a potential positive correlation between\n    DA and high gamma power\n  data: with_inputs\n  depends_on:\n  - fig5f-da-gamma-correlation\n  expected:\n  - quantity: saline-period DA events, Rat 2\n    value: 1\n    tolerance: 0\n  - quantity: saline-period DA events, Rat 3\n    value: 3\n    tolerance: 0\n  - quantity: saline-period DA events, Rat 4\n    value: 1\n    tolerance: 0\n  criterion: Events in 0 to 600 s after saline (n = 1, 3, 1, Supplementary Fig. 41), and the\n    injection-evoked event after AMPH in Rats 2 to 4 (Supplementary Fig. 42), method as\n    fig5f-da-gamma-correlation (best channel, lag 0). Count tolerances are 0 because 10% of 1 to\n    3 events is below one event. The paper calls the correlation \"potential\" and reports no\n    test; reproduced when the best-channel coefficient is positive for every saline-period event\n    and the median over saline-period events is at least 0.3.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/qi-2025.yaml paper/10.1038-s41467-025-58388-z.txt; echo EXIT $?
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims; grep -n "—\|rather" qi-2025.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('qi-2025.yaml'))
def walk(x):
    if isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
    elif isinstance(x,str): yield x
print([s[:80] for s in walk(d) if ': ' in s])
E
grep -n "^[^#]*[^ ]: .*: " qi-2025.yaml | head
```

```
[]
```

**Agent**

I wrote `claims/qi-2025.yaml`. The quote checker passes: 42 claims, 42 quotes, 4 statistical values, 0 problems. Nothing is committed.

**Text read:** the published version (Nature Communications, open access via Europe PMC, PMC11977211). That covers the main text, figure legends and Methods, plus the Supplementary Information (Supplementary Table 1 and Supplementary Figs. 1–43), which was extracted into the same text file. I opened no PDF page. The Source Data, Reporting Summary and peer review file were not in `paper/`.

**Code read:** github.com/qiangy0819/dual-modal-sensing at commit 07f6da1. It is one notebook covering filtering, FSCV artifact removal, MountainSort5 spike sorting, high-gamma power and cross-correlation. It does not compute the Wilcoxon tests, Fig. 5f, or Supplementary Figs. 32b and 37, and it covers none of the bench experiments.

**Claims:**
- **Quotes:** all 42 claims have one; none needed an `inferred` note.
- **Statistics:** 1 claim (fig5f) has statistics: one-sample Wilcoxon signed-rank tests against 0.3, one per rat, p = 0.0039, 0.0020, 0.021 and 0.00098. The Shapiro-Wilk p was left out because it only chose the test.
- **Criteria:** 33 claims have a criterion.
- **Data source:**
  - 27 claims are `elsewhere`, pointing at the paper's Source Data: the bench and materials work, and the FSCV-only results in rats and mice. The dandiset holds only the Intan electrophysiology from 4 rats.
  - 6 claims are `dataset`: gamma power in NAc and M1, the CPu 60 Hz band, gamma by region, AMPH against saline, and single-unit yield.
  - 9 claims are `with_inputs`: they need the DA traces together with the electrophysiology (the DA and high-gamma correlation, the band comparison, the lag, spikes against DA, and the saline-period correlation).

**Details the paper leaves open, and the readings named:**
- **DA and high-gamma correlation (Fig. 5f):**
  - Smoothing window: the Methods say "2 to 40" bins; readings are 30 (the code), 2 and 40.
  - Whether DA is smoothed: with the code's 30-sample window, or without.
  - Side of the Wilcoxon test: the printed p-values fit a two-sided exact test for Rats 1 and 4 but a one-sided one for Rat 2, so both are named.
  - Rat order of the n and p lists: read as Rats 1 to 4.
  - Lag: the Methods take the value at 0 s; the code uses 0.2 s, kept as a variant.
- **Artifact removal:** the Methods interpolate each peak over its width at 75% of maximum; the code removes a fixed ±1 Hz band around every multiple of 10 Hz and keeps only 1.5–4 s of each 5 s snippet. The Methods are followed and the code is a variant.
- **Gamma claims:** "Before" is read either as 10–20 s before injection or as the 1 s just before. Which rat Fig. 5c shows is not stated, so each claim is judged on at least 3 of 4 rats, with one rat giving a partial result. The NAc and CPu channel boundary is taken from the dataset's electrode locations, or else from depth against the atlas.
- **Spike sorting:** the Methods give an ISI violation limit of 1% and the code 1.5%. The sorter settings in the Methods and the code differ. The L-ratio is never computed, so readings with and without it are named.
- **Bench claims:**
  - The "within 1 day" against "over 14 days" window for the drop in charge-transfer resistance.
  - What "deviation" means for Fig. 2h: SD, or largest gap from the median.
  - How the LOD is averaged over the six electrodes.
  - Where t50% starts.
- **Vague words:** "minor", "negligible", "nearly identical", "stable" and "linear" have no thresholds in the paper. The criteria set them and say so.

**Missing or contradictory in the paper:**
- The paper says the data are in the Source Data, which I could not check; I could not tell whether the Source Data hold the DA concentration traces or only the plotted values. The 9 `with_inputs` claims depend on this, and the author will also need a link claim tying the paper's rat labels to the dandiset's subjects.
- The paper gives two values for oxygen content after annealing: 8.7% in the text and 8.9% in the supplement. Both fall within tolerance.
- The direction of the Raman ID/IG change after annealing is a decrease in the text and an increase in the Supplementary Fig. 9 legend. The criterion follows the text and reports the other.
- The number of animals is not stated for the stimulation experiment in anesthetized rats or the sugar-reward experiment in mice.

## End of run

28 turns, 6 minutes, $2.32 at API prices, result: success.
