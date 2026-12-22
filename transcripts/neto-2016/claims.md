# neto-2016 · claims · run 48172573161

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
cat paper/spe-2.data-description.txt; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00103.2016.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/henze-2000.yaml | head -150; ls papers/datasets/ | grep -i neto; cat papers/datasets/neto-2016.yaml 2>/dev/null
```

```
# Claims for Henze, Borhegyi, Csicsvari, Mamiya, Harris & Buzsaki (2000), J Neurophysiol 84:390-400,
# "Intracellular Features Predicted by Extracellular Recordings in the Hippocampus In Vivo",
# doi:10.1152/jn.2000.84.1.390, on CRCNS data set hc-1 (doi:10.6080/K02Z13FP).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-13.
#
# Text read: the version of record, as supplied under paper/ (PyMuPDF text of the journal PDF):
# Introduction, Methods, Results, Discussion and the legends of Figures 1 to 8. The paper has no
# supplement and links no analysis code, so no code was read. The PDF could not be rendered here
# (no renderer installed), so values printed only inside figures were not read. The extracted
# text prints the signs =, <, >, plus/minus and "approximately" as a replacement character; they
# were read from the PDF's content streams, where they are glyphs of the Universal-GreekwithMathPi
# font ("5" is =, "6" is plus/minus, "," is <, "." is >, ";" is approx.) and of
# MathematicalPi-One ("#" is less or equal, "$" is greater or equal). So: start 0.01 +/- 0.02 (SD)
# ms and end 0.02 +/- 0.14 ms earlier; durations 1.28 +/- 0.18 and 1.27 +/- 0.19 ms; "R = 0.66,
# P < 0.03"; negative peak 0.20 +/- 0.08 ms before the intracellular peak; Fig. 4D "R = 0.40;
# P < 0.0001"; Fig. 4D bursts at approx. 200 Hz with "< 5-ms inter-spike intervals"; Fig. 4A to C
# first interspike interval approx. 10 ms; Fig. 5 "n = 202" pyramidal cells and "n = 43"
# interneurons, "P < 0.001" and "P < 0.003" in the legend, "P < 0.003" in the Results; largest
# spikes recorded "< 50 um" from the soma; small spikes "< 60 uV" at "> 50 um"; nothing at
[... 139 more lines not kept]
```

**Agent**

The full text and Table 1 are present. Now I'll try fetching the linked analysis code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q --filter=blob:none --sparse https://github.com/georgedimitriadis/themeaningofbrain.git 2>&1 | tail -3; cd themeaningofbrain && git sparse-checkout set ExperimentSpecificCode/_2015_Paired_Recordings_JN 2>&1|tail -2; git log -1 --format='%H %cd'; find ExperimentSpecificCode -type f | head -50
```

```
f138cf500a3ca6c8d76613c942787d9f073d67a7 Fri Feb 17 08:23:09 2023 +0000
ExperimentSpecificCode/__init__.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/__init__.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/__init__.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/testrandom.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/pairedheatmapps.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/paired_32ch.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/pairedcrosscorrelation.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/paired_128ch.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/pairedmovies.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/paireddistances.py
ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto/pairedaverages.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/themeaningofbrain/ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto && wc -l *.py && git log --format='%h %cd %s' -- . | head
```

```
0 __init__.py
   338 paired_128ch.py
   389 paired_32ch.py
   242 pairedaverages.py
   308 pairedcrosscorrelation.py
   321 paireddistances.py
   559 pairedheatmapps.py
   573 pairedmovies.py
  1312 testrandom.py
  4042 total
8eadc4f Tue Apr 2 11:54:32 2019 +0100 clean import in pairedaverages.py
4d142b3 Wed Sep 19 17:42:12 2018 +0100 Merge branch 'master' of https://github.com/georgedimitriadis/themeaningofbrain
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/themeaningofbrain/ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto && cat paireddistances.py pairedaverages.py
```

```
# -*- coding: utf-8 -*-
"""
Created on Tue Mar 03 16:13:49 2015

@author: kampff
"""


import numpy as np
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.pyplot as plt
import itertools
import scipy
#from sklearn.decomposition import FastICA
from mpl_toolkits.mplot3d import Axes3D


# Distance from 128channels

[... 542 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/themeaningofbrain/ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto && cat paired_32ch.py; grep -n "def \|threshold\|butter\|filter\|p2p\|ptp\|window\|1000\|-1\b" pairedcrosscorrelation.py paired_128ch.py | head -100
```

```
__author__ = 'George Dimitriadis'

import os
import numpy as np
import BrainDataAnalysis.timelocked_analysis_functions as tf
import IO.ephys as ephys
import scipy.signal as signal


base_folder = r'E:\Data_32ch'

#dates = {99: '2015-09-09', 98: '2015-09-04', 97: '2015-09-03', 96: '2015-08-28', 94: '2015-08-26', 93: '2015-08-21'}

dates = {89: '2014-03-20', 90: '2014-03-26', 91: '2014-10-17', 92: '2014-11-13', 93: '2014-11-25'}

#dates = {89: '2014-02-19', 90: '2013-12-20', 91: '2014-02-14', 92: '2014-10-10', 93: '2015-04-24'}


all_cell_capture_times = {93: {'1': '21_27_13', '1_1': '22_09_28', '2': '22_44_57', '3': '23_00_08', '4': '22_31_54'},
                          92: {'1': '19_01_55', '2': '18_29_27', '3': '18_48_11', '4': '22_23_43', '5': '15_35_31', '7': '18_05_50'},
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/themeaningofbrain && git sparse-checkout add BrainDataAnalysis 2>&1|tail -1; grep -n "def find_peaks" -A40 BrainDataAnalysis/timelocked_analysis_functions.py; cd ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto; grep -n "p2p\|ptp\|argmax\|np.max\|np.min\|60\b\|-30\|+30\|stdv\|error" pairedheatmapps.py | head -60; sed -n 1,60p paired_128ch.py
```

```
315:def find_peaks(data_raw_spikes, threshold, inter_spike_time_distance=30, amp_gain=100,
316-                                  sampling_freq=30000, amp_y_digitization=65536, amp_y_range=10):
317-
318-    scaling_factor = amp_y_range / (amp_y_digitization * amp_gain)
319-    data_in_v = (data_raw_spikes - np.mean(data_raw_spikes)) * scaling_factor
320-
321-    derivative = np.diff(np.sign(np.diff(data_in_v)))
322-    if threshold > 0:
323-        derivative = derivative < 0
324-    else:
325-        derivative = derivative > 0
326-
327-    peaks = derivative.nonzero()[0] + 1  # local max
328-    if threshold > 0:
329-        peaks = peaks[data_in_v[peaks] > threshold]
330-    else:
331-        peaks = peaks[data_in_v[peaks] < threshold]
332-
333-    if inter_spike_time_distance > 0:
334-        gpeaks = split_list_pairwise(peaks, lambda x, p: x - p > inter_spike_time_distance)
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/themeaningofbrain/ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto; sed -n 20,82p pairedheatmapps.py; sed -n 60,160p paired_128ch.py; sed -n 100,185p pairedcrosscorrelation.py
```

```
#voltage_step_size = 1
#scale_uV = 1


def peaktopeak(all_cells_ivm_filtered_data, windowSize=60):

    for i in np.arange(0, len(good_cells)):
        extra_average_V = np.average(all_cells_ivm_filtered_data[good_cells[i]][:,:,:],axis=2)
        NumSamples=extra_average_V.shape[1]
        extra_average_microVolts = extra_average_V * scale_uV * voltage_step_size
        NumSites=np.size(extra_average_microVolts,axis = 0)
        lowerBound=int(NumSamples/2.0-windowSize/2.0)
        upperBound=int(NumSamples/2.0+windowSize/2.0)

        #shift=(upperBound-lowerBound)
        #if shift%2 != 0:
        #    shift += 1
        #shift /= 2

        argminima = np.zeros(NumSites)
[... 231 more lines not kept]
```

**Agent**

The paper text, its Table 1 and the linked code (themeaningofbrain, commit f138cf5) are all present, so I can write claims. Next I'll check the schema the checker enforces.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "kind\|data:\|ALLOWED\|allowed\|fields" tools/claims_check.py | head -40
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

[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));
c=s['properties']['claims']['items'] if 'items' in s['properties']['claims'] else s
print(json.dumps(s,indent=1)[:5000])"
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
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));
print(json.dumps(s['properties']['claims']['items']['properties'].get('where'),indent=0)); print(json.dumps(s['\$defs'],indent=0)[:3000]); print([k for k in s['properties']])"
```

```
{
"description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
"type": "string",
"minLength": 1
}
{
"expected": {
"type": "object",
"additionalProperties": false,
"required": [
"quantity",
"value"
],
"properties": {
"quantity": {
"type": "string"
},
"value": {
"type": "number"
},
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
head -40 claims/wang-2025.yaml; grep -l "^dataset:" claims/*.yaml | wc -l; ls claims/*.yaml | wc -l
```

```
# Claims for Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
# analysis reveals movement encoding structured across and within brain areas", Nature Neuroscience,
# doi:10.1038/s41593-025-02114-x, on dandiset 000363 (Mesoscale Activity Map Dataset), which the
# paper reuses.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-20,
# protocol as stated in docs/protocol.md (pilot-18).
#
# Text read. The version of record (published 18 November 2025, open access), full text from the
# publisher's page: main text, figure legends, Methods, Extended Data Figs. 1 to 10 legends. The
# Supplementary Information PDF (41593_2025_2114_MOESM1_ESM.pdf; Supplementary Discussion on the
# session-independent autoencoder, Supplementary Table 1 on thalamic nuclei, Supplementary Figs. 1
# and 2) was read from its extracted text in the same file. The Reporting Summary and the three
# Supplementary Videos were not read; no claim rests on them. Figures were not opened; every
# number used below is printed in the text or a legend.
#
# Code read. github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624 (7d276243db16db5af6da68a48de7720ef77007c2),
# the repository the paper links (Zenodo doi:10.5281/zenodo.16740762). It holds the package
# VideoAnalysisUtils (ridge prediction and explained variance, functions_for_r2.py; single-neuron
# choice and movement AUCs, functions_for_auc.py; area selection, nearest-neighbour and spatial
# uniformity tests, functions.py; figure classes and their statistics, plotting_utils.py, where
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sIL --max-time 20 http://www.kampff-lab.org/validating-electrodes/ | head -5; cd $TMPDIR/themeaningofbrain && git log -1 --format='%H %cd' -- ExperimentSpecificCode/_2015_Paired_Recordings_JN BrainDataAnalysis/timelocked_analysis_functions.py
```

Result: the fetched text is not kept.

**Agent**

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/neto-2016.yaml",
 "content": "# Claims for Neto, Lopes, Frazao, Nogueira, Lacerda, Baiao, Aarts, Andrei, Musa, Fortunato,\n# Barquinha & Kampff (2016), \"Validating silicon polytrodes with paired juxtacellular recordings:\n# method and dataset\", J Neurophysiol 116:892-903, doi:10.1152/jn.00103.2016, on CRCNS data set\n# spe-2 (doi:10.6080/K0CC0XW0).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read. The version of record, open access in PubMed Central (PMC5002440), full text from\n# Europe PMC's JATS XML: Introduction, Materials and Methods, Results, Discussion and the legends\n# of Figures 1 to 6. Supplemental Table 1 (Table_1.xlsx, one row per paired-recording with\n# distance, distance error, P2P amplitude, AP from bregma, depth, ADC channel and gain, juxta\n# threshold, juxta spike count and the extracellular and pipette coordinates) was read from the\n# PMC open-data file. The four supplemental movies (alignment, test pulse, two JTA movies) were\n# not read; claim test-pulse-nearest rests on Movie S2 and quotes the Results. No PDF was\n# supplied, so the figures were not opened; every number used below is printed in the text, a\n# legend or Table 1. Fig. 5C's electrode identities (needed for claim fig5c-propagation-velocity)\n# are only in the figure and could not be read.\n#\n# Code read. The paper links \"analysis code\" at www.kampff-lab.org/validating-electrodes, which\n# now returns 404. The data set's description links the authors' code in\n# github.com/georgedimitriadis/themeaningofbrain, folder\n# ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto, read at commit f138cf5\n# (f138cf500a3ca6c8d76613c942787d9f073d67a7; the folder last changed in 8eadc4f), together with\n# find_peaks in BrainDataAnalysis/timelocked_analysis_functions.py. It holds scripts, not a\n# pipeline: paired_32ch.py and paired_128ch.py (juxtacellular spike detection, cutting and\n# filtering extracellular snippets around each juxtacellular spike), pairedheatmapps.py (JTA\n# peak-to-peak per channel and the footprint maps), paireddistances.py (the pipette to electrode\n# distances from manipulator coordinates), pairedcrosscorrelation.py (PETHs of SpikeDetekt events\n# against juxtacellular spikes), pairedaverages.py and pairedmovies.py (plots), testrandom.py\n# (scratch). The SpikeDetekt runs themselves (klusta parameter and probe files) are not in it.\n#\n# Data the paper used. Long-Evans rats (400 to 700 g, both sexes), ketamine and medetomidine\n# anaesthesia, cortex (motor, sensory or parietal; craniotomies 2.5 mm lateral, +4 to -4 mm AP);\n# spontaneous activity. A juxtacellular (loose-patch) glass pipette and a silicon polytrode,\n# either a 32-channel NeuroNexus A1x32-Poly3-5mm-25s-177 (first experiments, 2013 to 2014) or a\n# 128-channel NeuroSeeker probe (2015). Extracellular signals 0.1 to 7,500 Hz and juxtacellular\n# signals 300 to 8,000 Hz, both sampled at 30 kHz, 16 bit, Open Ephys board (juxta on an ADC\n# input). Eleven animals; 23 neurons within 200 um of the probe in 35 recording configurations\n# (several configurations of the same neuron after moving a probe), plus 3 pairs beyond 200 um.\n# Pairs are named by date and pair number (2014_11_25_Pair3.0; the digit after the point is the\n# configuration of one neuron). Per pair the measured variables are the extracellular voltage on\n# every channel, the juxtacellular voltage, and the manipulator coordinates of probe and pipette.\n# The data set's description says it holds, per pair, the two binary recordings, a ReadMe with\n# gains, ADC channel, coordinates and distance, a probe map, a summary page, and a spreadsheet\n# (DataSummary.xlsx) matching the paper's Table 1. It describes 22 neurons; the paper says 23.\n# The calibration measurements of the manipulators (claims calib-*) and the test pulse movie are\n# not among the files it lists.\n#\n# Method shared by the claims on recordings, from the Methods, legends and code.\n# (M1) Juxtacellular spikes. Results: \"peaks of well-isolated threshold crossings\", thresholds per\n# pair in Table 1. Code (find_peaks): ADC trace minus its mean, scaled by 10 V / (65536 x gain);\n# local maxima above the threshold (local minima below it when the threshold is negative); peaks\n# closer than 30 samples (1 ms) merged, the largest kept. Gain is Table 1's ADC gain; the\n# 128-channel script sets amp_gain = 50 where Table 1 gives 100 for the 2015 pairs, so Table 1\n# is used and the code's value is a variant.\n# (M2) Extracellular filter. Methods: third-order Butterworth band-pass 100 to 14,250 Hz,\n# forward-backward; 100 to 5,000 Hz for some recordings with high-frequency noise. Code: 14,250\n# Hz in paired_32ch.py, 5,000 Hz in paired_128ch.py, applied with filtfilt to each snippet with\n# 128 samples of padding on each side. The paper does not list which recordings used 5,000 Hz;\n# the code reads as 5,000 Hz for the 128-channel pairs and 14,250 Hz for the 32-channel pairs,\n# and each 128-channel pair is also run at 14,250 Hz as a variant.\n# (M3) JTA. Mean over all juxtacellular spikes of the filtered extracellular snippet, 128 samples\n# (4.3 ms) centred on the juxtacellular peak (code; Results say 4 ms). Voltage scaled by 0.195\n# uV per bit (code; the data set's ReadMe gives the step size per pair and is used).\n# (M4) P2P amplitude. Per channel, maximum minus minimum of the JTA within +/-1 ms of the\n# juxtacellular peak (Fig. 3 legend; code window 60 samples); a pair's P2P is the maximum over\n# channels (Fig. 3 legend, Table 1).\n# (M5) Distance. Euclidean distance from pipette tip to the closest electrode (Results, Setup\n# Design, paragraph 2; Table 1), uncertainty +/-10.5 um (Fig. 3 legend).\n#\n# Discrepancies in the paper. The Results count 35 configurations from 23 neurons and also 3\n# pairs beyond 200 um; Table 1 has 35 rows in all, 32 within 200 um and 3 beyond (claim\n# sample-counts names both readings). The Discussion says Fig. 6 holds twenty pairs. Table 1\n# lists 2015_09_09_Pair6.0 at 150.2 um with a P2P of 23.5 uV, against the Results' statement that\n# no neuron at 150 um or more showed a spike (claim beyond-150-no-spike). Table 1 gives a depth of\n# 4853.2 um for 2015_09_03_Pair6.0, against 1043.2 um for 6.1 of the same neuron and the\n# Discussion's 800 to 1,800 um (claim fig6-depth-range). The Fig. 4 legend gives the wide band as\n# \"0.1-7,500 kHz\" (Hz in the Methods). The data set's description gives the juxta band as 300 to\n# 7,500 Hz (8,000 Hz in the Methods).\nschema_version: 2\npaper: doi:10.1152/jn.00103.2016\nclaims:\n- id: calib-zeroing-repeatability\n  statement: Visually zeroing a probe tip to the centre of the alignment microscope image is\n    repeatable to 0.5 +/- 0.5 um in XY and 2.6 +/- 1.7 um in Z (n = 11).\n  source: Materials and Methods, Alignment microscope, paragraph 1\n  quote: The optical alignment procedure had 0.5 ± 0.5 μm repeatability in XY and 2.6 ± 1.7 μm in Z\n  expected:\n  - quantity: zeroing repeatability in XY, mean\n    value: 0.5\n    tolerance: 0.5\n    unit: um\n  - quantity: zeroing repeatability in Z, mean\n    value: 2.6\n    tolerance: 1.7\n    unit: um\n  criterion: Tolerances are the stated spread (SD), as the protocol asks. The measurement is\n    eleven repeated zeroings of the pipette, with the manipulator coordinates recorded (Methods);\n    the repeatability is the deviation of each zeroing from the mean position, per axis group\n    (XY as the planar distance, Z as the absolute deviation), reported as mean +/- SD. The\n    Methods do not say whether the deviation is from the mean or from the first zeroing; both\n    are readings, and the claim holds under either. The data set's description does not list\n    these measurements; whether they are there is the author's to find.\n- id: calib-misalignment\n  statement: After mechanical alignment the two manipulators disagree by 75.6 +/- 36.2 um over a\n    5 mm cube (n = 15 positions); an affine software correction reduces this to 10.5 +/- 5.2 um.\n  source: Materials and Methods, Estimating misalignment and Software correction\n  quote: Following mechanical alignment, the average distance error recorded in this volume was 75.6\n    ± 36.2 μm ( n = 15) ... The distance error estimated after the software alignment was reduced\n    to 10.5 ± 5.2 μm ( n = 15)\n  expected:\n  - quantity: distance error after mechanical alignment, mean\n    value: 75.6\n    tolerance: 36.2\n    unit: um\n  - quantity: distance error after software correction, mean\n    value: 10.5\n    tolerance: 5.2\n    unit: um\n  criterion: Tolerances are the stated SDs. The error at each of the 15 positions is the\n    Euclidean norm of the X, Y, Z re-positioning needed to centre the probe (Methods). The\n    software correction is the affine map from IVM to PS coordinates fitted to the same 15\n    pairs (Methods, X PATCH = A X IVM); the Methods do not say whether the corrected error was\n    measured on the fitting positions or on new ones, or how A was fitted. Readings are (a)\n    least-squares affine fit, error on the fitting positions; (b) the same fit, leave-one-out\n    error. The calibration measurements are not among the files the data set's description\n    lists.\n- id: calib-3mm-target-error\n  statement: Moving both probes from the calibration point to 3 mm below it, the distance between\n    them is 10.5 um after the software calibration and 31.6 um before it.\n  source: Results, Setup Design, paragraph 4\n  quote: the distance error observed was 10.5 μm after the software calibration (and 31.6 μm before\n    software calibration)\n  expected:\n  - quantity: distance error at (0, 0, -3 mm) after software calibration\n    value: 10.5\n    tolerance: 1.05\n    unit: um\n  - quantity: distance error at (0, 0, -3 mm) before software calibration\n    value: 31.6\n    tolerance: 3.16\n    unit: um\n- id: test-pulse-nearest\n  statement: With the pipette within 30 um of the probe, the juxtacellular amplifier's 25 mV test\n    pulse is detected on the extracellular array, largest on the electrode the setup targeted,\n    the nearest one.\n  source: Results, Setup Design, paragraph 4 (Supplemental Movie S2)\n  quote: advancing the pipette very close to the extracellular probe surface (<30 μm) allowed direct\n    detection of the 25-mV test pulse ... The peak of this test pulse was largest on the targeted,\n    and thus nearest, electrode site\n  criterion: Shown in a movie; the paper gives no measure. In a recording that contains the test\n    pulses (25 mV steps at 20 Hz, Methods), the pulse-triggered average on each channel; the\n    claim holds when the channel with the largest pulse amplitude is the closest electrode by\n    the recorded coordinates (M5). The paired recordings were made after a stable juxtacellular\n    contact was reached (Methods), so they may not contain test pulses; the data set's\n    description lists no test pulse recording.\n- id: sample-counts\n  statement: Twenty-three neurons were recorded within 200 um of the closest extracellular\n    electrode, in 11 animals, giving 35 recording configurations; 3 further pairs beyond 200 um\n    are in the dataset. Every pipette insertion gave at least one pair; up to 4 insertions per\n    animal and up to 6 neurons per track.\n  source: Results, Paired Juxtacellular-Extracellular Recording, paragraph 1; Results, Distance\n    Dependence of Extracellular Signal Amplitude, paragraph 1; Supplemental Table 1\n  quote: Twenty-three neurons were recorded with a distance <200 μm between the juxtacellular\n    pipette tip and the closest extracellular electrode ... for each insertion of the pipette at\n    least one paired-recording was obtained. Eleven animals were used to record all the pairs in\n    this study ... it was possible to insert the juxtacellular pipette several times at different\n    locations (max 4) and to record many neurons (max 6) along a single track\n  expected:\n  - quantity: neurons within 200 um\n    value: 23\n    tolerance: 2.3\n  - quantity: recording configurations\n    value: 35\n    tolerance: 3.5\n  - quantity: pairs beyond 200 um\n    value: 3\n    tolerance: 0\n  - quantity: animals\n    value: 11\n    tolerance: 1.1\n  criterion: Counted from the data set's paired-recordings. A neuron is a date and pair number;\n    the digit after the point numbers its configurations (the data set's description, Results).\n    Distances are those of the recordings (M5). The 35 configurations can be read as (a) 35\n    within 200 um plus the 3 beyond, or (b) 35 in all, as Table 1 lists them (32 within 200 um\n    and 3 beyond); the claim holds under either. Animals are counted by recording date where no\n    animal identifier is given (Table 1 has 14 dates, 12 with a pair within 200 um), and the\n    count is reported both ways; the tolerance of 3 beyond 200 um is exact. Insertions and\n    tracks are not identified in Table 1; the per-insertion and per-track statements are\n    reported as not testable unless the data set identifies them.\n- id: fig2-example-pair\n  statement: In the example pair 2014_10_17_Pair1.0, the neuron 51 um from the probe fires about 1\n    Hz with a juxtacellular spike of about 4 mV peak-to-peak and positive-before-negative shape\n    (442 spikes); its JTA is largest on channel 18, while the closest electrode is channel 9.\n  source: Figure 2B, 2C and 2H; Results, Paired Juxtacellular-Extracellular Recording, paragraph 2\n  quote: Figure 2 B illustrates the large juxtacellular (peak-to-peak ∼4 mV) signal recorded from a\n    neuron encountered at a distance of 51.0 ± 10.5 μm between the micropipette tip and the closest\n    extracellular electrode. The positive-before-negative biphasic waveform shape\n  expected:\n  - quantity: distance to closest electrode\n    value: 51.0\n    tolerance: 10.5\n    unit: um\n  - quantity: juxtacellular spike peak-to-peak\n    value: 4\n    tolerance: 0.4\n    unit: mV\n  - quantity: juxtacellular spikes\n    value: 442\n    tolerance: 44.2\n  - quantity: firing rate\n    value: 1\n    tolerance: 0.1\n    unit: Hz\n  criterion: Spikes by M1 with Table 1's threshold for the pair (1 mV, gain 100). Firing rate is\n    the spike count over the recording's duration. Juxtacellular peak-to-peak can be read as (a)\n    that of the average waveform within +/-1 ms of the peak (Fig. 2C) or (b) the median over\n    spikes of each spike's peak-to-peak (Fig. 2B shows single spikes); no filter beyond the\n    acquisition band is stated for it. Shape holds when the average waveform's positive peak\n    precedes its negative trough. JTA by M2 (14,250 Hz) and M3; the largest channel by M4 is\n    to be 18 and the closest by M5 is to be 9, in the channel numbers of the probe map (Fig. 2D,\n    the data set's MapElectrodes). Reproduced when all values are within tolerance and both\n    channels match; partially reproduced when the channels match and some values do not.\n- id: negative-first-juxta-pairs\n  statement: In two pairs (2015_09_04_Pair5.0 and 2015_09_03_Pair9.0) the pipette recorded a\n    negative-before-positive extracellular-like spike of lower peak-to-peak amplitude, likely from\n    incomplete contact with the membrane; the others are positive-before-negative.\n  source: Results, Paired Juxtacellular-Extracellular Recording, paragraph 2\n  quote: for two paired-recordings in the dataset, the pipette recording exhibited the waveform of\n    well isolated extracellular spike (negative-before-positive), likely due to incomplete contact\n    between the membrane and pipette presenting lower peak-to-peak amplitudes\n  criterion: Juxtacellular spikes by M1 with Table 1's thresholds (negative for these two pairs,\n    -1 and -0.2 mV); the average waveform within +/-1 ms of the detected peak. Reproduced when\n    for both named pairs the trough precedes the positive peak and for every other pair the\n    positive peak precedes the trough, and when both named pairs have a lower average\n    peak-to-peak than the median of the other pairs (the paper does not say lower than what;\n    the median of the others is a choice made here). Partially reproduced when the shapes hold\n    and the amplitude comparison does not.\n- id: table1-p2p-amplitudes\n  statement: The maximum JTA peak-to-peak amplitude over channels of each paired-recording is the\n    value Table 1 lists for it (from 2.3 to 420.9 uV).\n  source: Supplemental Table 1, column P2P amplitude; Figure 3\n  inferred: Values only in Supplemental Table 1 (and plotted in Fig. 3); no sentence lists them.\n  criterion: For each of the 35 rows of Table 1, P2P by M1 to M4 within 10% of the listed value\n    or within 1 uV, whichever is larger (the paper reads values below 5 uV as possible\n    cross-talk, Fig. 3 legend). Reproduced when at least 32 of the 35 match, partially\n    reproduced when at least 18 do, not reproduced otherwise (thresholds set here, the paper\n    gives none). Filter readings per M2; a pair counts as matching under either filter\n    reading.\n- id: table1-distances\n  statement: Each pair's distance in Table 1 is the Euclidean distance between the pipette tip and\n    the closest electrode, computed from the recorded probe and pipette coordinates.\n  source: Results, Setup Design, paragraph 2; Supplemental Table 1, columns Distance and X, Y,\n    ZExtra and X, Y, ZJuxta\n  quote: the distance reported in the subsequent data is always the Euclidean distance between the\n    tip of the pipette and the closest extracellular electrode\n  criterion: As in paireddistances.py (eval_dist). Site positions from the probe map; the probe's\n    in-plane axis tilted 48.2 degrees (Methods, IVM angle; the code rotates the shank axis into\n    X and Z by cos and sin of 48.2 degrees); Z of both coordinate sets negated; site position\n    minus the reference site's offset, minus the probe coordinates, plus the pipette\n    coordinates; the minimum norm over sites. The reference site that the extracellular\n    coordinates refer to is not in the paper; the code uses the probe tip (offset -310, 37.5\n    um) for the 128-channel probe and site 17 of a site file not in the repository for the\n    32-channel probe; the data set's ReadMe states the location per pair and is used where it\n    does. Reproduced when at least 32 of 35 rows are within 10.5 um (the paper's position\n    uncertainty, Fig. 3 legend) of Table 1, partially reproduced when at least 18 are.\n- id: table1-juxta-spike-counts\n  statement: With the thresholds Table 1 lists, the juxtacellular spike counts per pair are those\n    Table 1 gives (16 to 8117).\n  source: Supplemental Table 1, columns Juxta threshold and Juxta spikes; Results, Detection of the\n    Juxtacellular Spikes on the Extracellular Probe, paragraph 1\n  inferred: Counts only in Supplemental Table 1; the Results say only that spike times are peaks of\n    threshold crossings with per-pair thresholds in the table.\n  criterion: Spikes by M1, with Table 1's threshold, ADC channel and gain for each pair. A row\n    matches when its count is within 10% of Table 1. Reproduced when at least 32 of 35 match,\n    partially when at least 18 do. The code's amp_gain of 50 for the 128-channel pairs is run as\n    a variant.\n- id: fig3-distance-major-factor\n  statement: Across all paired-recordings, the distance between neuron and electrodes is the major\n    factor determining the peak-to-peak extracellular amplitude, which falls with distance.\n  source: Figure 3; Results, Distance Dependence of Extracellular Signal Amplitude, paragraph 1\n  quote: Across all of our paired-recordings, the distance between a neuron and the extracellular\n    electrodes was the major factor determining the peak-to-peak extracellular signal amplitude\n  depends_on:\n  - table1-p2p-amplitudes\n  criterion: The paper reports no test. P2P by M4 against distance by M5 over the configurations,\n    under two readings of the set (all 35 rows of Table 1, or the 32 within 200 um). Readings\n    of \"major factor\" are (a) a negative Spearman rank correlation between distance and P2P\n    with p < 0.05; (b) (a), and distance correlates more strongly with P2P (absolute Spearman\n    rho) than the other per-pair variables Table 1 records (depth, AP from bregma). Reproduced\n    when (a) holds under both sets; (b) is reported. Configurations of one neuron are not\n    independent; a variant with one value per neuron (its closest configuration) is shown.\n- id: large-spikes-within-50um\n  statement: Large peak-to-peak amplitudes are seen only for neurons less than 50 um from the\n    nearest electrode; the farthest large spike is at 48 um.\n  source: Results, Distance Dependence of Extracellular Signal Amplitude, paragraph 2; Discussion,\n    Are We Missing Neurons with Extracellular Recording?, paragraph 2\n  quote: Large peak-to-peak amplitudes were only observed for neurons <50 μm from the nearest\n    electrode\n  expected:\n  - quantity: farthest distance with a large P2P\n    value: 48\n    tolerance: 4.8\n    unit: um\n  depends_on:\n  - table1-p2p-amplitudes\n  criterion: The paper does not define large. Readings are (a) P2P above 50 uV, the level the same\n    Discussion paragraph uses for an extracellularly recorded neuron (\">50 μV\"); (b) P2P above\n    38 uV, the top of the range the Results give for 50 to 150 um. P2P by M4, distance by M5.\n    Reproduced when, under one reading, every configuration with a large P2P is under 50 um\n    and the farthest of them is within tolerance of 48 um.\n- id: amplitude-range-50-150um\n  statement: For neurons 50 to 150 um from the probe, the extracellular peak-to-peak amplitude\n    ranges from 38 down to 5 uV.\n  source: Results, Distance Dependence of Extracellular Signal Amplitude, paragraph 2; Figure 3\n  quote: For neurons encountered within 50 to 150 μm of the probe surface, the magnitude of the\n    neuron's extracellular signal ranged from 38 to 5 μV\n  expected:\n  - quantity: largest P2P at 50 to 150 um\n    value: 38\n    tolerance: 3.8\n    unit: uV\n  - quantity: smallest P2P at 50 to 150 um\n    value: 5\n    tolerance: 0.5\n    unit: uV\n  depends_on:\n  - table1-p2p-amplitudes\n  criterion: Configurations with distance (M5) from 50 up to, not including, 150 um; P2P by M4.\n    Reproduced when both extremes are within tolerance, so that every value lies in 4.5 to 41.8\n    uV.\n- id: beyond-150-no-spike\n  statement: No neuron at 150 um or more from the probe showed a canonical spike waveform, even\n    after averaging; at most a small artifact under 5 uV at 0 ms, similar on all channels,\n    likely cross-talk between the recording electronics.\n  source: Results, Distance Dependence of Extracellular Signal Amplitude, paragraph 2; Figure 3\n    legend\n  quote: All neurons encountered with a distance ≥150 μm did not show a canonical spike waveform,\n    even after averaging, and we occasionally detected a small artifact (<5 μV at 0 ms) that was\n    similar for all channels\n  depends_on:\n  - table1-p2p-amplitudes\n  criterion: Configurations at 150 um or more (M5); JTA by M3. The paper gives no measure of a\n    canonical waveform. Readings are (a) the pair's P2P (M4) is under 5 uV, the cross-talk band\n    of Fig. 3; (b) the signal is common to all channels, that is the P2P of the JTA on the\n    largest channel after subtracting the mean JTA over channels is under 5 uV. Reproduced when\n    every such configuration meets one reading; partially reproduced when all but those within\n    the 10.5 um position uncertainty of 150 um do (Table 1 lists 2015_09_09_Pair6.0 at 150.2 um\n    with 23.5 uV, and 2014_11_13_Pair3.0 and 2014_02_14_Pair1.0 above 5 uV).\n- id: fig4d-easy-detection\n  statement: For 2014_11_25_Pair3.0, the SpikeDetekt events on channel 18 in the 0 ms bin of the\n    PETH around juxtacellular spikes number 386 against 348 juxtacellular spikes, so all the\n    juxtacellular spikes appear to be detected, along with coincident background events.\n  source: Figure 4D; Results, Detection of the Juxtacellular Spikes on the Extracellular Probe,\n    paragraph 2\n  quote: The count value in the PETH 0-ms bin for the recorded pair in Fig. 4 D ( 2014_11_25_Pair3.0,\n    channel 18 ) suggests that all of the juxtacellular spikes were found but that this bin also\n    includes detections of coincident spiking events occurring in the background neural activity\n    (386 detected, 348 actual)\n  expected:\n  - quantity: events in the 0 ms bin, channel 18\n    value: 386\n    tolerance: 38.6\n  - quantity: juxtacellular spikes\n    value: 348\n    tolerance: 34.8\n  criterion: Extracellular events by SpikeDetekt (Rossant et al. 2016) with the Results'\n    parameters, third-order Butterworth band-pass 500 to 14,250 Hz forward-backward, strong and\n    weak thresholds 4.5 and 2 SD. An event counts on a channel when its mask there is above 0\n    (pairedcrosscorrelation.py, times_spikes_ch). PETH of event times minus juxtacellular spike\n    times (M1); the 0 ms bin is +/-0.5 ms (Fig. 4 legend; the code's 101 bins over +/-50 ms are\n    0.99 ms wide). Channel numbers of the probe map. Open, and could change the counts: the\n    SpikeDetekt version and its remaining parameters (probe adjacency graph, extraction window,\n    chunking, how SD is estimated), none of which the paper or the repository gives. Readings\n    are the klusta defaults with an adjacency graph of (a) the nearest neighbouring sites of the\n    probe map within one pitch, including diagonals, or (b) its Delaunay triangulation.\n    Reproduced when, under one reading, channel 18 has the largest 0 ms count and both values\n    are within tolerance with the 0 ms count at least the spike count; partially reproduced when\n    the channel and the ordering hold and the counts do not.\n- id: fig4e-hard-detection\n  statement: For 2014_03_26_Pair2.0, only 23% of the juxtacellular spikes are detected on channel 9\n    (35 of 150).\n  source: Figure 4E; Results, Detection of the Juxtacellular Spikes on the Extracellular Probe,\n    paragraph 2\n  quote: the PETH 0-ms bin for the pair in Fig. 4 E ( 2014_03_26_Pair2.0, channel 9 ) indicates that\n    only 23% of the total number of juxtacellular spikes were detected (35 detected, 150 actual)\n  expected:\n  - quantity: events in the 0 ms bin, channel 9\n    value: 35\n    tolerance: 3.5\n  - quantity: juxtacellular spikes\n    value: 150\n    tolerance: 15\n  - quantity: fraction detected\n    value: 0.23\n    tolerance: 0.023\n  depends_on:\n  - fig4d-easy-detection\n  criterion: Method and readings as in fig4d-easy-detection. Reproduced when, under one reading,\n    channel 9 has the largest 0 ms count and the three values are within tolerance; partially\n    reproduced when the fraction detected is below one half and the values are not all within\n    tolerance.\n- id: fig5c-propagation-velocity\n  statement: In 2014_11_25_Pair1.1 the delay between negative JTA peaks on separated sites gives a\n    propagation velocity of about 0.55 m/s, in line with back-propagation in cortical pyramidal\n    cells.\n  source: Figure 5B and 5C; Results, Spatiotemporal Structure of Extracellular Signatures,\n    paragraph 1\n  quote: The propagation velocity, estimated from the distance of the recording sites and the delay\n    between the negative peaks (blue and red traces in Fig. 5 C ) was ∼0.55 m/s\n  expected:\n    quantity: propagation velocity\n    value: 0.55\n    tolerance: 0.055\n    unit: m/s\n  criterion: JTA by M2 (14,250 Hz) and M3; velocity is the distance between two sites on the probe\n    map over the delay between their JTA negative peaks. The two sites are the blue and red\n    traces of Fig. 5C, which the text does not name and the figure could not be read here. The\n    blue trace is the first negative peak (Results). Readings are (a) the site with the\n    earliest negative peak and the site with the latest negative peak, among sites whose P2P\n    (M4) is above 5 uV; (b) the site with the largest negative peak and the site farthest from\n    it along the shank with a P2P above 5 uV. Reproduced when one reading gives a velocity\n    within tolerance.\n- id: fig5e-localized-signature\n  statement: In the 128-channel pair 2015_09_04_Pair5.0 the extracellular signature is confined to\n    a small group of electrodes and varies greatly between neighbouring sites.\n  source: Figure 5D to 5F; Results, Spatiotemporal Structure of Extracellular Signatures,\n    paragraph 1\n  quote: Another example of complex structure in the extracellular signature is seen in Fig. 5 E ,\n    in this case the primary signal is localized to a small region of electrodes and varies greatly\n    between neighboring sites\n  criterion: JTA by M2 and M3 with the pair's negative threshold (M1). The paper gives no measure.\n    Readings are (a) at most 10% of the 128 channels have a P2P (M4) above half the largest;\n    (b) among sites adjacent on the probe map (one pitch, 22.5 um), some pair within that group\n    differs in P2P by a factor of 2 or more. Reproduced when both readings hold; partially\n    reproduced when one does. The thresholds are set here.\n- id: fig6-depth-range\n  statement: The dataset holds pairs recorded with both 32- and 128-channel probes at a range of\n    distances and at depths of 800 to 1,800 um from the pial surface.\n  source: Discussion, Dataset for Cross-Validating Polytrodes and Spike Detection/Sorting\n    Algorithms, paragraph 1; Figure 6\n  quote: It includes twenty juxta-extracellular pairs recorded with both 32- and 128-channel\n    polytrodes, at a range of interprobe distances and depths in cortex (800 to 1,800 μm from the\n    pial surface)\n  expected:\n  - quantity: shallowest depth\n    value: 800\n    tolerance: 80\n    unit: um\n  - quantity: deepest depth\n    value: 1800\n    tolerance: 180\n    unit: um\n  criterion: Depth is the pipette's Z at the recording minus its Z at insertion (the data set's\n    description), as the data set gives it per pair. Reproduced when every depth lies within 720\n    to 1,980 um and both probe types are present; the set can be read as (a) all 35 rows, (b)\n    the 32 within 200 um. Partially reproduced when all but one do (Table 1's 4853.2 um for\n    2015_09_03_Pair6.0 is out of range and is likely a typing error; 6.1 of the same neuron is\n    at 1043.2 um).\n- id: sensitive-neurons-per-site\n  statement: With a 50 um sensitivity radius and cortical densities of 40,000 to 60,000 neurons\n    per mm3, each electrode site would be sensitive to about 10 to 15 neurons.\n  source: Discussion, Are We Missing Neurons with Extracellular Recording?, paragraph 3\n  quote: Based on cellular density estimates for cortex (40,000 to 60,000 neurons/mm 3 ; DeFelipe et\n    al. 2003 ), and the half-spherical volume in front of a polytrode electrode, then we would\n    expect each site to be sensitive to ∼10–15 neurons\n  data: elsewhere\n  where: DeFelipe et al. 2003 (published density estimates; no archive), a calculation with no\n    recorded data\n  expected:\n  - quantity: neurons per site, low\n    value: 10\n    tolerance: 1\n  - quantity: neurons per site, high\n    value: 15\n    tolerance: 1.5\n  criterion: Half-sphere volume of radius 50 um (Discussion) times each density. Reproduced when\n    both products are within tolerance.\n"
}
```

```
File created successfully at: claims/neto-2016.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/neto-2016.yaml paper/10.1152-jn.00103.2016.txt; grep -n "—\|rather" claims/neto-2016.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/neto-2016.yaml'))
def walk(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,p+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,p+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(p, x[:80])
walk(d); print(len(d['claims']))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/neto-2016.yaml",
 "old_string": "0.99 ms wide). Channel numbers of the probe map. Open, and could change the counts: the\n    SpikeDetekt version",
 "new_string": "0.99 ms wide). Channel numbers of the probe map. Open, and could change the counts, are the\n    SpikeDetekt version"
}
```

```
The file claims/neto-2016.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -n "[^ ]: [a-z0-9A-Z(]" claims/neto-2016.yaml | grep -v "^\S*#" | grep -v "^[0-9]*: *\(- \)\?[a-z_]*: " | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/neto-2016.yaml paper/10.1152-jn.00103.2016.txt; echo EXIT $?; grep -n "—\|rather" claims/neto-2016.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/neto-2016.yaml'))
def walk(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,p+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,p+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(p, x[:80])
walk(d); c=d['claims']; print(len(c), sum('quote' in x for x in c), sum('criterion' in x for x in c), sum('statistics' in x for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/neto-2016.yaml`. The quote checker passes it with no problems: 20 claims, 18 quotes, 0 statistical values. It is not committed.

**Text read:** the version of record (PMC5002440, open access, from Europe PMC). That covers the main text, Methods and the legends of Figures 1 to 6, plus Supplemental Table 1 from PMC's open-data files.
- There was no PDF, so the figures were never opened.
- The four supplemental movies were not read.

**Code read:** the paper's own link for analysis code (kampff-lab.org/validating-electrodes) now returns 404. Instead I read the authors' code that the dataset's description links to: `github.com/georgedimitriadis/themeaningofbrain`, folder `ExperimentSpecificCode/_2015_Paired_Recordings_JN/Joana_Neto`, at commit f138cf5, plus its `find_peaks` function. Where the Methods are silent, the criteria follow this code: juxtacellular spike detection, the 128-sample JTA window, the 60-sample (±1 ms) peak-to-peak window, the filter applied per snippet, the distance computation, and counting PETH events by mask.

**Counts:**
- **Claims:** 20 in all. 18 have quotes; the other 2 (per-pair P2P amplitudes and juxtacellular spike counts) are marked `inferred` because those numbers appear only in Table 1.
- **Statistics:** none. The paper reports no statistical tests.
- **Criteria:** 19 claims have one; the other (`calib-3mm-target-error`) is settled by its expected values alone.
- **Data:** one claim (10 to 15 neurons per electrode site) is `data: elsewhere`, since it is a calculation from published cell densities. The dataset's description does not list the manipulator calibration measurements (three claims) or the test-pulse recording.

**Details the paper leaves open, and the readings named:**
- **Filter band per pair:** the paper says some recordings used 100 to 5,000 Hz but not which. Following the code, 5,000 Hz for the 128-channel pairs and 14,250 Hz for the 32-channel pairs; 14,250 Hz is run on the 128-channel pairs as a variant.
- **Juxtacellular gain:** the code uses 50 for the 128-channel pairs, Table 1 says 100. Table 1 is used; the code's value is a variant.
- **35 configurations:** (a) 35 within 200 µm plus 3 beyond, or (b) 35 in all, as Table 1 has it. Animals are counted by recording date.
- **Juxtacellular peak-to-peak in the Fig. 2 example:** from the average waveform, or the median of single spikes.
- **"Lower" amplitude of the two negative-first pairs:** compared with the median of the other pairs (a threshold set in the claims file).
- **"Major factor" (Fig. 3):** a negative Spearman correlation, or that plus distance beating depth and AP position. Run on 35 or on 32 configurations.
- **"Large" spike:** above 50 µV (the Discussion's own level), or above 38 µV.
- **No "canonical waveform" at 150 µm or more:** P2P under 5 µV, or a signal common to all channels.
- **SpikeDetekt:** the version and its other parameters are not given anywhere. Readings are the klusta defaults with an adjacency graph of nearest neighbours or a Delaunay triangulation.
- **Fig. 5C velocity:** the two electrodes are identified only in the figure. Readings are the earliest and latest negative peaks, or the largest site and the farthest site along the shank.
- **Fig. 5E "localized":** two measures, with thresholds set in the claims file.
- **Reference site for the distance calculation:** not in the paper. The code uses the probe tip for the 128-channel probe and site 17 (from a file not in the repository) for the 32-channel probe.
- **Calibration:** whether the deviation is measured from the mean or the first zeroing, and how the affine correction was fitted and checked.
- **Depth range:** all 35 rows, or the 32 within 200 µm.

**Discrepancies in the paper (recorded in the file):**
- Table 1 lists `2015_09_09_Pair6.0` at 150.2 µm with 23.5 µV, which contradicts the statement that nothing at 150 µm or more showed a spike.
- Table 1 gives a depth of 4853.2 µm for `2015_09_03_Pair6.0`, outside the paper's 800 to 1,800 µm.
- The Discussion says Fig. 6 holds twenty pairs; the dataset's description says 22 neurons; the Results say 23.

**Missing from the paper:** the Fig. 5C electrode identities (no PDF was supplied), the SpikeDetekt parameter and probe files, and Movie S2 for the test-pulse claim.

## End of run

24 turns, 4 minutes, $1.89 at API prices, result: success.
