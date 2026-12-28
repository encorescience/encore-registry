# yasar-2024 · claims · run 52066321049

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 43,125p docs/protocol.md
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 125,198p docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 158,197p docs/protocol.md; ls claims | wc -l; ls claims/yasar* ; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rln "11236154" --include=*.yaml --include=*.md --include=*.json . | head
```

```
grep: ./.mcp.json: Permission denied
./targets/zenodo.json
./papers/manifest.yaml
./papers/match/zenodo-11236154.yaml
./papers/datasets/yasar-2024.yaml
./transcripts/match/zenodo-11236154/paper-match-report.md
./transcripts/match/zenodo-11236154/paper-match.md
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-49226-9.txt",
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/yasar-2024.yaml papers/match/zenodo-11236154.yaml; grep -n '' paper/*.txt | cut -c1-90 | sed -n 1,600p | grep -nE '^[0-9]+:.{0,85}$' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text and Methods are here. Next I'll read the rest of the Methods and the supplement PDFs, then fetch the linked code.

**Agent calls Bash**

```bash
sed -n 157,330p paper/*.txt; which pdftotext; python -c "import fitz" ; python -c "import pypdf"; pip list 2>/dev/null | grep -i pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE "github|zenodo" paper/*.txt | cut -c1-900; mkdir -p $TMPDIR/s; for i in 1 3; do pdftotext -layout paper/*MOESM${i}_ESM.pdf $TMPDIR/s/$i.txt && wc $TMPDIR/s/$i.txt; done; cat $TMPDIR/s/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-49226-9.txt",
 "offset": 159,
 "limit": 44
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-49226-9.supp-41467_2024_49226_MOESM1_ESM.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-49226-9.supp-41467_2024_49226_MOESM3_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone --depth 1 https://github.com/Neurotechnology-at-ETH-Zurich/UFTE_paper code 2>&1 | tail -3; cd code && git rev-parse HEAD && git log -1 --format=%cd && git ls-files | head -150
```

```
Cloning into 'code'...
a00d2728aa348ca4abd769fbec01cd26a8628a3e
Thu Jun 6 20:00:29 2024 +0200
figure_2/impedance_spectroscopy_figure.py
figure_3/figure_3.py
figure_4/Figure4C.py
figure_4/Figure4G.py
figure_4/figure4DE_and_related_supplementaries.py
figure_5/Concataneted_Analysis_NatCom.m
figure_5/Figure5DF.py
supplementary_figures/supplementary_figure9.py
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-49226-9.supp-41467_2024_49226_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; wc -l */*; cat figure_5/*.m figure_5/*.py
```

```
<persisted-output>
Output too large (47.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8bc87aa4-b84f-49b4-bee4-ad3de3a12022/tool-results/by02257v2.txt

Preview (first 2KB):
    50 figure_2/impedance_spectroscopy_figure.py
   283 figure_3/figure_3.py
   178 figure_4/Figure4C.py
   143 figure_4/Figure4G.py
   879 figure_4/figure4DE_and_related_supplementaries.py
   688 figure_5/Concataneted_Analysis_NatCom.m
   276 figure_5/Figure5DF.py
   147 supplementary_figures/supplementary_figure9.py
  2644 total
%% Load information about the raw data for rat37

filename = 'combined.dat'; % Concatenated Raw Data filename
ratID='rTBY37';
num_files = 1;
FileInfo = dir(filename);
nChansInRawFile = 256;
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat figure_4/Figure4C.py figure_4/Figure4G.py figure_2/*.py
```

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Oct 24 09:04:04 2022

@author: baran
"""
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from scipy import stats

impedances = pd.read_csv('rat1_impedances.csv')
phases = pd.read_csv('rat1_impedance_phases.csv')
impedances = impedances.to_numpy()
phases = phases.to_numpy()
impedances = impedances[1:,:]
phases = phases[1:,:]
days = impedances[:,0]
days_35 = days
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat figure_4/figure4DE*.py
```

```
<persisted-output>
Output too large (48.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8bc87aa4-b84f-49b4-bee4-ad3de3a12022/tool-results/boqkj4q8v.txt

Preview (first 2KB):
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar 15 09:42:12 2024

@author: baran
"""

#Importing packages
import numpy as np
import mat73
import pandas as pd
from tqdm import tqdm
from sklearn.decomposition import PCA
from scipy import stats
from scipy import signal
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat supplementary_figures/*.py; head -c 2500 figure_3/figure_3.py
```

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Feb 26 14:13:38 2024

@author: baran
"""

import numpy as np
from matplotlib import pyplot as plt
from pandas import read_csv

siteMap = [27,28,12,29,11,20,7,21,10,1,15,8,26,18,31,23,9,2,14,6,25,17,30,22,0,19,13,24,4,16,3,5,43,32,56,45,60,35,52,40,41,33,46,38,57,49,62,54,42,34,47,39,58,50,63,55,59,44,61,36,53,37,51,48]

#%%
LL2_impedances = np.transpose(np.array(read_csv('mouseLL2_impedances_magnitudes.csv'))[:,1:])
LL2_phases = np.transpose(np.array(read_csv('mouseLL2_impedances_phases.csv'))[:,1:])

days_LL2 = [21,24,28,29,30,38,44,50,134,142,147,253,254,255,260,261,268,274,280,282,283,286,288,293,295,297,301,302,304,307]
LL2_nonbroken_impedances = {}
[... 189 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figure_5/Concataneted_Analysis_NatCom.m",
 "offset": 28,
 "limit": 660
}
```

```
28	% Spike - Results of spike sorting from concatenated data
29	% spikeClusters - Cluster assignment for each spike
30	% SpikeSites - Site with the peak spike amplitude (central site)
31	% spikeTimes - Timing of spikes in ADC sample units
32	% waveform - Spike waveforms for each spike
33	
34	%% Constants
35	
36	bin = 25; % to construct binned z-scored firing rate matrix
37	sample_rate = 20000; %Hz
38	real_time_scale = [3 7 9 14 17 21 24 28 31 35 37 42 44 49 52 56 59 63 66 70 76 80 84 87 90]; % Days for the sessions
39	
40	%Several time scales are necessary for binning the concatenated data while
41	%keeping track of the beginning and the end of the session. The first
42	%session is shorter that is the resion of extraction from the total sample
43	% The total length of the 1+24 (1st session is shorter then the others) sessions is calculated as sample = (24 sessions * 1200 sec * 20000 sample rate). 
44	% This value needs to be extracted from the total size of the concatenated sessions to determine the length 
45	% of the first session, which was only 984.9152 sec instead of the 1200 sec.
46	
47	time_bins=linspace(0,(num_samples./sample_rate),ceil((num_samples./sample_rate)/(bin/1000)));
[... 640 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figure_5/Figure5DF.py"
}
```

```
1	#!/usr/bin/env python3
2	# -*- coding: utf-8 -*-
3	"""
4	Created on Fri Mar 15 11:44:13 2024
5	
6	@author: baran
7	"""
8	
9	import mat73
10	import scipy
11	import numpy as np 
12	from matplotlib import pyplot as plt
13	from bisect import bisect_left
14	import matplotlib
15	
16	def return_unit_lifetimes(spikeTimes, spikesByCluster, num_units, days, time_boundaries, to_delete): 
17	    """
18	    This function calculates the tracking durations of each cluster based on the spike sorting results. 
19	
20	    Parameters
[... 257 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figure_4/figure4DE_and_related_supplementaries.py",
 "offset": 45,
 "limit": 430
}
```

```
45	        (NxM) array showing in which of the M sessions each of the N units were detected .
46	
47	    """    
48	    unit_lifetime_matrix = np.zeros((num_units,len(days)),dtype=int)
49	    unit_lifetimes = np.zeros(num_units, dtype=int)
50	    
51	    #Iterating over each unit and counting their spikes in each of the sessions 
52	    for unit in range(num_units):
53	        unit_spike_idx = spikesByCluster[unit][0].astype(int) - 1 #converting to Python by subtracting minus 1
54	        unit_spike_times = spikeTimes[unit_spike_idx] / (sr)
55	        unit_spike_sessions = np.zeros(len(unit_spike_times))
56	        
57	        #Classifying the unit spikes into sessions 
58	        for i, spike_time in enumerate(unit_spike_times):
59	            unit_spike_sessions[i] = bisect_left(time_boundaries[1:],spike_time)
60	        unit_spike_sessions = unit_spike_sessions.astype('int')
61	        counts = np.bincount(unit_spike_sessions)
62	        counts[counts<10] = 0 #A unit is considered to be appearing in a session only if it has more than 10 spikes
63	        
64	        #Constructing the unit_lifetime_matrix
[... 410 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/figure_4/figure4DE_and_related_supplementaries.py",
 "offset": 475,
 "limit": 405
}
```

```
475	        corrs_neigh_nonunit = corrs[unit*len(days_35):((unit+1)*len(days_35)), neigh_nonunit_idx]        
476	        corrs_neigh_nonunit_triu = corrs[unit*len(days_35):((unit+1)*len(days_35)), neigh_nonunit_idx_triu]
477	        
478	        smds_neigh_nonunit = smds[unit*len(days_35):((unit+1)*len(days_35)), neigh_nonunit_idx]        
479	        smds_neigh_nonunit_triu = smds[unit*len(days_35):((unit+1)*len(days_35)), neigh_nonunit_idx_triu]
480	        
481	        neigh_nonunit_nonzero = np.nonzero(corrs_neigh_nonunit)
482	        neigh_nonunit_triu_nonzero = np.nonzero(corrs_neigh_nonunit_triu)
483	        
484	        corrs_neigh_nonunit = corrs_neigh_nonunit[neigh_nonunit_nonzero]
485	        corrs_neigh_nonunit_triu = corrs_neigh_nonunit_triu[neigh_nonunit_triu_nonzero]
486	        corrs_neigh_nonunit_all = np.concatenate((corrs_neigh_nonunit_all, corrs_neigh_nonunit_triu))
487	        
488	        smds_neigh_nonunit = smds_neigh_nonunit[neigh_nonunit_nonzero]
489	        smds_neigh_nonunit_triu = smds_neigh_nonunit_triu[neigh_nonunit_triu_nonzero]
490	        smds_neigh_nonunit_all = np.concatenate((smds_neigh_nonunit_all, smds_neigh_nonunit_triu))
491	        
492	        #Correlations and SMDs of clusters belonging to different neurons than the neuron of interest
493	        #triu refers to the units whose ids are larger than the unit of interest, so that in the grand population we don't repeat the same stats twice
494	        corrs_nonunit = corrs[unit*len(days_35):((unit+1)*len(days_35)),np.r_[0:unit*len(days_35),(unit+1)*len(days_35):num_shank_single_units*len(days_35)]]
[... 385 more lines not kept]
```

**Agent**

The paper, supplement and code are all read. A quick look at the archive description and one recent paper-level claims file for conventions, then I'll write.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,dict):
        if '11236154' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o)[:3500]); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
git log --format='%h %s' -3; grep -L '^dataset:' claims/*.yaml | head -5; f=$(grep -L '^dataset:' claims/*.yaml | head -1); head -60 $f
```

```
{"id": "11236154", "name": "Months-long tracking of neuronal ensembles spanning multiple brain areas with Ultra-Flexible Tentacle Electrodes", "url": "https://zenodo.org/records/11236154", "doi": "10.5281/zenodo.11236154", "published_version": "11236154", "concept_id": "11236153", "concept_doi": "10.5281/zenodo.11236153", "version_ids": ["11236154"], "version": null, "resource_type": "dataset", "access_right": "open", "published": "2024-05-22", "license": "cc-by-4.0", "description": "This dataset contains some of the raw and preprocessed data presented in the manuscript \"Months-long tracking of neuronal ensembles spanning multiple brain areas with Ultra-Flexible Tentacle Electrodes\" submitted to Nature Communications. Detailed information on each individual file is as follows:&nbsp;\n\n256ch_device2_impedance_spectroscopy.csv: Impedance magnitudes presented in Fig. 2b.\nrat1_impedances.csv: Impedance magnitudes belonging to Rat #1 (presented in Fig. 4c).\nrat2_impedances.csv: Impedance magnitudes belonging to Rat #2 (presented in Fig. 4c).\nMAX_TBY37_s1_n1_1776_1_12_hires_neuron.tif: Max. intensity projection image of Nissl staining shown in Fig. 4g.&nbsp;\nMAX_TBY37_s1_n1_1776_1_12_hires_IBA.tif: Max. intensity projection image of IBA staining shown in Fig. 4g.&nbsp;\nMAX_TBY37_s1_n1_1776_1_12_hires_GFAP.tif: Max. intensity projection image of GFAP staining shown in Fig. 4g.&nbsp;\nAVG_TBY37_s1_n1_1776_1_12_neuron_4x4bins.tif: z-stack-averaged and binned image of Nissl staining used in histology analysis shown in Fig. 4g.\nAVG_TBY37_s1_n1_1776_1_12_IBA_4x4bins.tif: z-stack-averaged and binned image of IBA staining used in histology analysis shown in Fig. 4g.\nAVG_TBY37_s1_n1_1776_1_12_GFAP_4x4bins.tif: z-stack-averaged and binned image of GFAP staining used in histology analysis shown in Fig. 4g.\nneuron_fluo_ds.npy:&nbsp;The downsampled sample points used in the histology analysis for Nissl staining (Fig. 4g).&nbsp;\ngfap_fluo_ds.npy: The downsampled sample poin
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/yasar-2024.yaml <<'EOF'
# Claims for Yasar, Gombkoto et al. (2024), Nature Communications, doi:10.1038/s41467-024-49226-9.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20, Reader, steps 1 to 4).
#
# Text read: the version of record as served by Europe PMC (PMC11156863, open access JATS, flattened
# to paper/10.1038-s41467-024-49226-9.txt), main text, legends and Methods in full. Supplementary
# Material (MOESM1, Supplementary Figs. 1 to 9 and Supplementary Table 1) and the description of the
# supplementary videos (MOESM3) were read as PDFs; their words are not in the .txt, so a claim that
# rests on the supplement alone has `inferred` in place of a quote. The Source Data and
# Supplementary Data files the legends cite were not under paper/ and were not read; the numbers
# the claims need are printed in the text except where a value is said to be read off a figure.
#
# Code read: https://github.com/Neurotechnology-at-ETH-Zurich/UFTE_paper at commit
# a00d2728aa348ca4abd769fbec01cd26a8628a3e (also Zenodo 10.5281/zenodo.11246326). It holds
#   figure_2/impedance_spectroscopy_figure.py (Fig. 2b, Supp. Fig. 7a),
#   figure_3/figure_3.py (raw trace plots), figure_4/Figure4C.py (Fig. 4c, Supp. Fig. 7b),
#   figure_4/figure4DE_and_related_supplementaries.py (Fig. 4d and 4e, Supp. Figs. 4 and 5),
#   figure_4/Figure4G.py (histology), figure_5/Concataneted_Analysis_NatCom.m (Fig. 5a, b, c, e),
#   figure_5/Figure5DF.py (Fig. 5d and 5f), supplementary_figures/supplementary_figure9.py (mouse).
# No script computes the rank-sum or Kolmogorov-Smirnov tests; those come from the Methods.
#
# Dataset: only the archive's title and description were consulted. The registry record that holds
# the description also showed one file's size; it was not used. No data file was opened.
#
# Data the paper used.
# - Rats. Four female Long Evans rats, 13 bundles of 64 contacts in all. The long-term results are
#   from two rats, recorded twice a week for 3.5 months while moving freely in a 50 x 50 cm cage, at
#   20 kHz on up to 256 contacts. Rat #1 is rTBY35 in the code (sessions on days 11 13 14 18 20 25 27
#   33 35 41 43 47 49 54 57 61 64 68 71 75 77 82 84 89 92 95 after implantation). Rat #2 is rTBY37
#   (days 3 7 9 14 17 21 24 28 31 35 37 42 44 49 52 56 59 63 66 70 76 80 84 87 90). Twenty minutes of
#   each session were joined and sorted with JRCLUST; the first excerpt of Rat #2 is 984.9152 s long.
#   In Rat #2 contacts 1-64 are iHPC, 65-128 dHPC, 129-192 RSC, 193-202 IL, 203-220 PrL, 221-256 Cg1.
# - Mice. Two male Thy1-GCaMP6 mice, tetrode variant in CA1, head-fixed, 30 kHz, for 10 months. The
#   code for Supp. Fig. 9 uses one of them, mouse LL2.
# - Bench. Impedance spectroscopy of one 256-contact array in Ringer's solution (2 Hz to 5 kHz);
#   insertion trials into agar (Supp. Table 1).
# - Histology. Nissl (Neurotrace), IBA-1 and GFAP at 11 bundles in 3 rats; quantified in one mPFC
#   slice only (Statistics and reproducibility, paragraph 2).
#
# Places where the paper disagrees with itself or its code. The Methods come first; the code's choice
# is a variant.
# - D1. Results say 1000 random pixels per ring (Methods, Immunohistological processing, paragraph 3);
#   Figure4G.py draws 40000. The script also reads each ring with row and column swapped
#   (imarray[nz[1], nz[0]]), so the pixels it samples are not those of the ring.
# - D2. Results say the correlation of same-unit pairs is "significantly lower" than that of
#   different-unit pairs; the medians printed beside it (0.98 against 0.33 and -0.0002) and Supp. Fig.
#   5a show it is higher. The claims follow the numbers.
# - D3. The Methods' equation 2 for the standardized mean difference divides by twice the square root
#   of the summed variances; the code divides by the square root of their mean, which makes every
#   value 2.83 times larger.
# - D4. For the units per week of Rat #2 the code slices the lifetime matrix of Rat #1
#   (unit_lifetime_matrix_35 in place of _37), and it counts all clusters, single and multi.
# - D5. The SNR's noise is the RMS after a 300 to 5000 Hz filter by the Methods, 500 to 5000 Hz over
#   one minute from minute 10 of each excerpt in the code.
# - D6. The Results describe the Fig. 5f groups by one threshold each (lifetime 18.9 days, activation
#   2.9); the legend's group sizes (5, 9, 6 and 8 of 79 ensembles) and the code need both thresholds.
#
# Details the paper leaves open, used in the criteria.
# - O1. No significance level is stated for the electrophysiology tests. Every reported p is below
#   0.005, so 0.05, the usual level, is used and cannot be told apart from a stricter one here.
# - O2. "Stable" (impedance, SNR, yield) has no test or threshold. The change the paper prints or draws
#   and itself calls stable is used as the bound.
# - O3. Months are not defined in days. The code's Fig. 4e bins are 7 days wide.
# - O4. "Primarily" and "predominantly" (ensemble composition) have no stated share.
# - O5. The samples and rings of the Kolmogorov-Smirnov tests of Fig. 4g are not stated.
schema_version: 2
paper: doi:10.1038/s41467-024-49226-9
claims:
- id: fig1a-footprint
  statement: >-
    Per recording contact, a flexible 32-channel planar shank takes 2.5 times, and an open mesh
    electrode 22 times, the cross-sectional area in tissue that a UFTE takes at implantation.
  source: Introduction, paragraph 5; Figure 1a
  quote: >-
    would occupy 2.5 times and 22 times larger cross-sectional area per recording contact in the brain
    tissue than UFTEs during the electrode implantation (accounting for the space filled with
    biodegradable glues and shuttles), respectively
  data: with_inputs
  expected:
  - quantity: planar shank area per contact over UFTE area per contact
    value: 2.5
    tolerance: 0.25
  - quantity: mesh electrode area per contact over UFTE area per contact
    value: 22
    tolerance: 2.2
  criterion: >-
    Settled by the two ratios, from the device dimensions in the paper and in its refs 15 (planar shank,
    100 um wide at the base) and 16 (mesh). The paper does not print the glue and shuttle areas it
    included, so the full calculation is open. The Discussion gives about 32.5 times for the mesh,
    which it sizes as 600 um wide with 72% filled area; that figure is reported as a variant.
- id: fig2b-impedance-in-vitro
  statement: >-
    With the PEDOT:PSS coating, the contacts of a 256-channel UFTE have an impedance magnitude of
    54 +/- 16 kOhm (mean and s.d., 243 contacts) at 1 kHz in Ringer's solution.
  source: Results, Fabrication and assembly of the Ultra-Flexible Tentacle Electrodes, paragraph 1; Figure 2b
  quote: >-
    coated with PEDOT:PSS, which reduced the electrode-electrolyte impedance magnitude to 54 ± 16 kΩ
    (mean ± s.d., n = 243 recording contacts) at 1 kHz
  expected:
  - quantity: mean impedance magnitude at 1 kHz
    value: 54
    tolerance: 5.4
    unit: kOhm
  - quantity: s.d. of impedance magnitude at 1 kHz
    value: 16
    tolerance: 1.6
    unit: kOhm
  - quantity: contacts kept
    value: 243
    tolerance: 0
  criterion: >-
    Selection from the Figure 2b legend and impedance_spectroscopy_figure.py. Contacts above 5 MOhm at
    1 kHz are dropped as broken, then those whose 1 kHz impedance has a z-score above 3 among the
    contacts left are dropped as uncoated, in one pass. Mean and s.d. are taken over the rest. The
    tolerance on the mean is 10% because the stated s.d. is the spread over contacts, not the
    uncertainty of the mean; the count is exact because it follows from the stated rule. The paper has
    no uncoated control in this measurement, so "reduced" is not tested.
- id: fig2b-broken-channels
  statement: About 1.6% of the contacts were broken in the in vitro impedance measurement (4 of 256).
  source: >-
    Results, Fabrication and assembly of the Ultra-Flexible Tentacle Electrodes, paragraph 1; Figure 2b
    legend
  quote: The percentage of broken channels in the in vitro impedance measurements was ~1.6%
  expected:
    quantity: contacts above 5 MOhm at 1 kHz, share of 256
    value: 1.6
    tolerance: 0.16
    unit: percent
  criterion: >-
    Broken means an impedance above 5 MOhm at 1 kHz (Figure 2b legend). The legend also counts 9
    uncoated contacts by the z-score rule; that count is reported beside it.
- id: silent-contacts
  statement: >-
    Between 3 and 6% of the recording contacts were left out of spike sorting because they recorded no
    local field potential or spiking activity.
  source: Results, Fabrication and assembly of the Ultra-Flexible Tentacle Electrodes, paragraph 1
  quote: >-
    The percentage of recording contacts that we excluded from our spike sorting analysis due to not
    recording any local field potential or spiking activity was 3–6%
  criterion: >-
    Per rat, excluded contacts over implanted contacts. The sets are listed in
    figure4DE_and_related_supplementaries.py (ignoreSites), where Rat 1 has 192 implanted contacts
    analysed (its third bundle, contacts 129 to 192, is left out throughout) and Rat 2 has 256.
    Reproduced when both rats' percentages lie in the reported range widened by 10% of each bound, 2.7
    to 6.6%. The paper gives no rule for calling a contact silent, so a test must find the excluded
    contacts in the data; the code's list alone shows only that the paper agrees with its code.
- id: fig3a-high-snr-units
  statement: >-
    Single units with very high signal-to-noise ratios were recorded, with 89.2 and 68.6 in dorsal
    hippocampus, 63.2 in intermediate hippocampus and 63.1 in medial prefrontal cortex.
  source: Results, High-density UFTE recordings from multiple brain areas in freely moving rats, paragraph 3
  quote: >-
    such as single units with 89.2 SNR (835.2 ± 13.6 μV amplitude, n = 17 spikes) and 68.6 SNR (623.6 ±
    2.6 μV amplitude, n = 833 spikes) in dHPC, 63.2 SNR (412.3 ± 3.0 μV amplitude, n = 316 spikes) in
    iHPC, and 63.1 SNR (535.5 ± 0.3 μV amplitude, n = 12282 spikes) in mPFC
  expected:
  - quantity: highest single-unit SNR, dHPC
    value: 89.2
    tolerance: 8.92
  - quantity: second dHPC single-unit SNR
    value: 68.6
    tolerance: 6.86
  - quantity: iHPC single-unit SNR
    value: 63.2
    tolerance: 6.32
  - quantity: mPFC single-unit SNR
    value: 63.1
    tolerance: 6.31
  criterion: >-
    SNR as in Methods, Analysis of the electrophysiology data, paragraph 2, the absolute amplitude of
    the unit's mean waveform at its largest contact over the RMS of the bandpass-filtered signal (300 to
    5000 Hz) there. The code's noise band and one-minute window (D5) are a variant. The units are
    from single sessions the paper does not name.
- id: fig3a-cell-attached
  statement: >-
    One RSC contact recorded a single unit with a large positive waveform (441.4 +/- 1.3 uV) and
    background activity of reversed polarity, which the paper reads as a possible cell-attached recording.
  source: >-
    Results, High-density UFTE recordings from multiple brain areas in freely moving rats, paragraph 3;
    Figure 3a
  quote: >-
    we detected a single unit with a large-amplitude positive waveform (441.4 ± 1.3 μV amplitude, mean ±
    s.e.m., n = 755 spikes) from a recording contact in the RSC
  expected:
    quantity: mean spike amplitude
    value: 441.4
    tolerance: 44.1
    unit: uV
  criterion: >-
    The amplitude is within 10%, the waveform's main peak is positive, and around down- to up-state
    transitions the low-frequency signal on this contact has the opposite sign to that on neighbouring
    RSC contacts. The tolerance is 10% because the stated s.e.m. covers spikes within one sorting, not a
    new one. The paper gives no measure for the polarity, which it shows as raw traces (Figure 3a).
- id: fig3a-laminar-order
  statement: >-
    The hippocampal bundles record laminar profiles of the LFP during sharp-wave ripples like those of
    stiff probes, so the order of the contacts is kept after insertion.
  source: >-
    Results, High-density UFTE recordings from multiple brain areas in freely moving rats, paragraph 4;
    Figure 3a
  quote: >-
    Laminar profiles of the LFPs recorded by the hippocampal UFTE bundles during SWRs were similar to the
    spatial LFP patterns recorded previously by stiff probes
  criterion: >-
    Judged by the profile the Methods describe (Sharp-wave ripple detection and alignment, paragraph 1).
    With contacts in their dorsoventral order and the LFP averaged over ripples aligned on peak ripple
    power, a negative sharp wave appears in stratum radiatum, the ripple is largest at the pyramidal
    layer, and the deflection is positive in stratum oriens, as one ordered sequence. The paper gives no
    similarity measure and compares by eye with its ref 18, so the outcome rests on this reading.
- id: fig3a-rsc-tuning
  statement: >-
    Retrosplenial bundles recorded units with intrinsic theta rhythm and units tuned to head direction.
  source: >-
    Results, High-density UFTE recordings from multiple brain areas in freely moving rats, paragraph 2;
    Figure 3a
  quote: >-
    We detected units with either intrinsic theta rhythm ... or tuning to the head direction angle ...
    from the electrode bundles in RSC
  criterion: >-
    Reproduced when at least one RSC single unit has an autocorrelogram that oscillates at theta and at
    least one has a firing-rate polar plot with a single preferred head direction, as Figure 3a shows
    (its example prefers about 135 degrees). The paper names no test or threshold for either property.
- id: fig4c-impedance-rat1
  statement: >-
    In Rat #1 the median impedance magnitude at 1 kHz was 257.5, 262.0 and 313.0 kOhm on days 27, 61 and
    95 after implantation.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 2; Figure 4c
  quote: >-
    the median of the impedance magnitudes measured at 1 kHz on post-implantation days 27, 61 and 95 were
    257.5 kΩ (Interquartile Range (IQR) = 296.5 kΩ, n = 184), 262.0 kΩ (IQR = 453.0 kΩ, n = 181), and
    313.0 kΩ (IQR = 437.0 kΩ, n = 185), respectively
  expected:
  - quantity: median impedance, day 27
    value: 257.5
    tolerance: 25.75
    unit: kOhm
  - quantity: median impedance, day 61
    value: 262.0
    tolerance: 26.2
    unit: kOhm
  - quantity: median impedance, day 95
    value: 313.0
    tolerance: 31.3
    unit: kOhm
  - quantity: interquartile range, day 27
    value: 296.5
    tolerance: 29.65
    unit: kOhm
  - quantity: interquartile range, day 61
    value: 453.0
    tolerance: 45.3
    unit: kOhm
  - quantity: interquartile range, day 95
    value: 437.0
    tolerance: 43.7
    unit: kOhm
  criterion: >-
    Functional contacts as in Figure4C.py. The third bundle (columns 129 to 192) is removed; in the
    first, pre-implantation measurement contacts above 5 MOhm are dropped and then outliers with an
    absolute z-score above 3; on each later day contacts above 5 MOhm that day are dropped as well. The
    code drops only the first outlier it finds; dropping all of them is a variant, and the printed counts
    (184, 181, 185) show which was used. Quartiles by linear interpolation (numpy default). The
    tolerance is 10% because the IQR is the spread over contacts, not the uncertainty of the median.
- id: fig4c-impedance-rat2
  statement: >-
    In Rat #2 the median impedance magnitude at 1 kHz was 329, 450.5 and 540.5 kOhm on days 24, 59 and 90
    after implantation.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 2; Figure 4c
  quote: >-
    the median of the impedance magnitudes measured at 1 kHz on post-implantation days 24, 59, and 90 were
    329 kΩ (IQR = 498.5 kΩ, n = 236), 450.5 kΩ (IQR = 988.3 kΩ, n = 234), and 540.5 kΩ (IQR = 1224 kΩ, n =
    230), respectively
  expected:
  - quantity: median impedance, day 24
    value: 329
    tolerance: 32.9
    unit: kOhm
  - quantity: median impedance, day 59
    value: 450.5
    tolerance: 45.05
    unit: kOhm
  - quantity: median impedance, day 90
    value: 540.5
    tolerance: 54.05
    unit: kOhm
  - quantity: interquartile range, day 24
    value: 498.5
    tolerance: 49.85
    unit: kOhm
  - quantity: interquartile range, day 59
    value: 988.3
    tolerance: 98.83
    unit: kOhm
  - quantity: interquartile range, day 90
    value: 1224
    tolerance: 122.4
    unit: kOhm
  criterion: >-
    As for fig4c-impedance-rat1 (Figure4C.py), with all four bundles kept. The printed counts are 236, 234
    and 230.
- id: fig4c-impedance-course
  statement: >-
    In vivo impedances started above the in vitro values, rose slightly in the first month and were
    stable afterwards, up to 3.5 months.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 2; Figure 4c
  quote: >-
    The impedance values of the recording contacts remained stable across 3.5 months ... the impedance
    values started higher than the in vitro values, slightly increased during the first month after
    implantation and stabilized afterwards
  depends_on:
  - fig4c-impedance-rat1
  - fig4c-impedance-rat2
  criterion: >-
    Per rat, on session medians with the same contacts. (1) The first in vivo median is above the in vitro
    value, read as (a) the same array's pre-implantation median, the first row in Figure4C.py, or (b) the
    54 kOhm of Figure 2b. (2) The last median within 30 days of implantation is above the first in vivo
    median. (3) Stable afterwards. The paper gives no test or threshold (O2), so the bound is the change it
    prints and calls stable, a day 95 over day 27 ratio of 1.22 in Rat 1 and a day 90 over day 24 ratio of
    1.64 in Rat 2; every later median over the last one of the first month stays at or below that rat's
    ratio widened by 10% (1.34 and 1.81). Reproduced when all three hold in both rats, partially when they
    hold in one. The outcome rests on the bound in (3), which is an assumption.
- id: suppfig7b-impedance-phase
  statement: >-
    The median impedance phase at 1 kHz stayed between about -9 and -17 degrees in both rats over 3.5
    months.
  source: Supplementary Figure 7b; cited in Results, Long-term stability and biocompatibility, paragraph 2
  inferred: >-
    Values read off Supplementary Figure 7b; the text only points to the figure and states no number.
  criterion: >-
    Session medians of the phase over the functional contacts chosen by impedance magnitude, as in
    Figure4C.py and the legend. Reproduced when every session's median in both rats lies between -7 and
    -19 degrees, the range read off the figure widened by 2 degrees, the precision of the reading.
- id: suppfig4a-snr-single-vs-multi
  statement: >-
    Single units have a higher SNR than multi-units (median 12.1 against 6.1).
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 3; Supplementary
    Figure 4a
  quote: >-
    SNR: 14.6 ± 0.5 vs. 6.8 ± 0.1 for single- vs. multi-units, mean ± s.e.m.; median = 12.1, IQR = 9.4 for
    single- vs. median = 6.1, IQR = 2.9 multi-units
  statistics:
  - test: Wilcoxon's Rank-Sum test, two-sided
    p: 1.26e-64
    n: 445 single units and 345 multi-units
  expected:
  - quantity: median SNR, single units
    value: 12.1
    tolerance: 1.21
  - quantity: median SNR, multi-units
    value: 6.1
    tolerance: 0.61
  - quantity: mean SNR, single units
    value: 14.6
    tolerance: 1.46
  - quantity: mean SNR, multi-units
    value: 6.8
    tolerance: 0.68
  criterion: >-
    One value per cluster of the two rats, its mean SNR over the sessions where it appears
    (figure4DE_and_related_supplementaries.py), SNR as in Methods, Analysis of the electrophysiology data,
    paragraph 2; the code's noise band is a variant (D5). Single units are those so labelled in curation
    with at most 2% of intervals under 2 ms. Reproduced when the medians are within 10% and the two-sided
    rank-sum test has p < 0.001, the level marked in the figure, with single units higher.
- id: suppfig4b-isi-single-vs-multi
  statement: >-
    Single units have fewer interspike-interval violations than multi-units (median 0.2% against 1.4%).
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 3; Supplementary
    Figure 4b
  quote: >-
    Percentage of ISI violations: median = 0.2, IQR = 0.5 for single- vs. median = 1.4, IQR = 1.6
    multi-units
  statistics:
  - test: Wilcoxon's Rank-Sum test, two-sided
    p: 6.55e-67
    n: 445 single units and 345 multi-units
  expected:
  - quantity: median ISI violations, single units
    value: 0.2
    tolerance: 0.05
    unit: percent
  - quantity: median ISI violations, multi-units
    value: 1.4
    tolerance: 0.14
    unit: percent
  criterion: >-
    Percentage of a cluster's interspike intervals under 2 ms (Methods, Analysis of the electrophysiology
    data, paragraph 2). The tolerance on 0.2 is 0.05 because it is printed to one decimal. Reproduced when
    the medians agree and the two-sided rank-sum test has p < 0.001 with single units lower. Single units
    are limited to 2% by definition, so part of the difference is built in; the notebook says so.
- id: suppfig4c-distance-single-vs-multi
  statement: >-
    Single units lie further from their nearest neighbouring cluster than multi-units (median Mahalanobis
    distance 3.02 against 2.03).
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 3; Supplementary
    Figure 4c
  quote: >-
    Distance from the nearest neighbor: median = 3.02, IQR = 1.75 for single- vs. median = 2.03, IQR =
    0.76 for multi-units
  statistics:
  - test: Wilcoxon's Rank-Sum test, two-sided
    p: 2.46e-49
    n: 445 single units and 345 multi-units
  expected:
  - quantity: median distance, single units
    value: 3.02
    tolerance: 0.302
  - quantity: median distance, multi-units
    value: 2.03
    tolerance: 0.203
  criterion: >-
    Smallest Mahalanobis distance from a cluster's centre to those of clusters within 3 contacts, on three
    principal components per contact (Methods, Analysis of the electrophysiology data, paragraph 2). The
    script that computed it (unit_quality_analysis.py) is not in the repository, so the covariance used is
    open; the readings are (a) that of the cluster of interest and (b) that of the neighbour. Reproduced
    when the medians agree and the two-sided rank-sum test has p < 0.001 with single units higher.
- id: suppfig5a-waveform-correlation
  statement: >-
    Mean waveforms of the same unit in different sessions correlate far more strongly (median 0.98) than
    those of neighbouring different units (0.33) or of all different units (-0.0002).
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 5; Supplementary
    Figure 5a
  quote: >-
    The Pearson’s correlation coefficient between the mean spike waveforms of groups of “same-unit pairs,”
    “different-unit pairs,” and “neighboring different-unit pairs” were 0.98 (0.04), −0.0002 (0.02), 0.33
    (0.49) respectively
  statistics:
  - about: same-unit pairs against each of the two other groups
    test: Wilcoxon Rank-Sum Test, two-sided
    p: 1.0e-100
    p_relation: "<"
    n: 5225 same-unit, 3501090 different-unit and 741754 neighbouring different-unit pairs
  expected:
  - quantity: median correlation, same-unit pairs
    value: 0.98
    tolerance: 0.02
  - quantity: median correlation, neighbouring different-unit pairs
    value: 0.33
    tolerance: 0.033
  - quantity: median correlation, different-unit pairs
    value: -0.0002
    tolerance: 0.01
  criterion: >-
    Per single unit and session, the mean waveform over the bundle's 64 contacts and 41 samples; Pearson
    correlation between pairs (Methods, equation 1). Same-unit pairs are pairs of time blocks of a unit;
    the text does not say which, and the readings are (a) consecutive sessions in which the unit is present,
    as the code takes them, and (b) all pairs of its sessions. The printed 5225 pairs decide between them.
    Neighbouring means within 3 contacts. Reproduced when the medians agree and both two-sided rank-sum
    tests have p < 0.0001 (figure legend) with same-unit pairs higher; the text's word "lower" is an error
    for this measure (D2). Tolerances other than 10% are 0.02 for 0.98, as a correlation is bounded by 1,
    and 0.01 for -0.0002, half its printed IQR, as 10% of a value near zero has no meaning.
- id: suppfig5b-smd
  statement: >-
    Spike clusters of the same unit in different sessions are closer in principal-component space
    (median standardized mean difference 1.27) than those of neighbouring different units (8.21) or of all
    different units (11.25).
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 5; Supplementary
    Figure 5b
  quote: >-
    The SMD between the spike clusters of “same-unit pairs,” “different-unit pairs,” and “neighboring
    different-unit pairs” were 1.27 (1.15), 11.25 (4.62), 8.21 (4.05), respectively
  statistics:
  - about: same-unit pairs against each of the two other groups
    test: Wilcoxon Rank-Sum Test, two-sided
    p: 1.0e-100
    p_relation: "<"
    n: 5225 same-unit, 3501090 different-unit and 741754 neighbouring different-unit pairs
  expected:
  - quantity: median SMD, same-unit pairs
    value: 1.27
    tolerance: 0.127
  - quantity: median SMD, neighbouring different-unit pairs
    value: 8.21
    tolerance: 0.821
  - quantity: median SMD, different-unit pairs
    value: 11.25
    tolerance: 1.125
  criterion: >-
    Pairs as in suppfig5a-waveform-correlation. SMD by the Methods' equation 2 on the means and variances
    of 3 principal components for each of 64 contacts. The code's formula, 2.83 times larger, is a variant
    (D3), and the notebook says which one gives the printed values. Reproduced when, under either formula,
    the medians agree and both two-sided rank-sum tests have p < 0.0001 with same-unit pairs lower.
- id: per-unit-stability
  statement: >-
    For every longitudinally tracked unit, the unit's own waveforms across sessions were more alike than
    they were to those of neighbouring units, in correlation and in standardized mean difference.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 5
  quote: >-
    these metrics were significantly lower for the “same-unit pairs” between the different time blocks of
    each unit than the “neighboring different-unit pairs” in every unit we tracked longitudinally (except
    the cases where there was only one “same-unit pair”)
  depends_on:
  - suppfig5a-waveform-correlation
  - suppfig5b-smd
  criterion: >-
    Per single unit with at least two same-unit pairs, both measures for its own pairs against its
    neighbouring different-unit pairs. The paper does not name the test at this place; the code uses a
    Student's t-test from the mean, s.d. and count of each group (ttest_ind_from_stats), and that is the
    main test. The Wilcoxon rank-sum test, named for the pooled comparison in the sentence before, is a
    second reading. No level is stated, so 0.05 is used (O1). Reproduced when, under one reading, every
    such unit has p < 0.05 for both measures with correlation higher and SMD lower. Units with no
    neighbouring unit cannot be tested; they are counted and left out.
- id: fig4d-snr-over-weeks
  statement: >-
    The mean SNR of single units held between 11.1 and 13.5 over three months, with 11.1 in the first
    week, 13.5 at one month, 12.7 at two months and 11.2 at three months.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 6; Figure 4d
  quote: >-
    The SNR of all single units was 11.1 ± 0.6 ( n = 95 SU) during the first week, 13.5 ± 0.4 ( n = 377 SU)
    after one month, 12.7 ± 0.3 ( n = 486 SU) after two months, and 11.2 ± 0.3 ( n = 410 SU) after three
    months after the electrode implantation
  expected:
  - quantity: mean SNR, week 1
    value: 11.1
    tolerance: 1.2
  - quantity: mean SNR, week 4
    value: 13.5
    tolerance: 0.8
  - quantity: mean SNR, week 8
    value: 12.7
    tolerance: 0.6
  - quantity: mean SNR, week 12
    value: 11.2
    tolerance: 0.6
  criterion: >-
    Weeks 1, 4, 8 and 12 (Figure 4d legend), a week being the whole part of day over 7, so week 1 is days 7
    to 13 (figure4DE_and_related_supplementaries.py). The code pools both rats and takes one value per
    single unit and session, so a unit counts once for each session of the week; one value per unit and
    week is a variant, and the printed n show which was used. SNR as in suppfig4a-snr-single-vs-multi. The
    tolerance is twice the stated s.e.m., about a 95% interval.
- id: fig4d-yield-cortex
  statement: >-
    Cortical bundles yielded 1.41 units per contact in the first week, 1.62 at one month, 1.76 at two
    months and 1.50 at three months.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 6; Figure 4d
  quote: >-
    The unit yield per recording contact in the cortical bundles was 1.41 during the first week (251
    units), 1.62 at one month (289 units), 1.76 at two months (313 units), and 1.50 at three months (267
    units; per 178 recording contacts in all cases)
  expected:
  - quantity: cortical units per contact, week 1
    value: 1.41
    tolerance: 0.141
  - quantity: cortical units per contact, week 4
    value: 1.62
    tolerance: 0.162
  - quantity: cortical units per contact, week 8
    value: 1.76
    tolerance: 0.176
  - quantity: cortical units per contact, week 12
    value: 1.50
    tolerance: 0.15
  criterion: >-
    Units present in any session of the week, both rats, over 178 functional cortical contacts (61 and
    117). A unit is present in a session with at least 10 spikes. Weeks as in fig4d-snr-over-weeks. The
    text does not say whether "unit" includes multi-units. The readings are (a) all clusters, as the code
    counts them, and (b) single units only. The code takes Rat 2's counts from Rat 1's matrix (D4); that
    computation is a variant, shown if it alone gives the printed counts, and does not make the claim
    reproduced.
- id: fig4d-yield-hippocampus
  statement: >-
    Hippocampal bundles yielded 0.93 units per contact in the first week, 0.97 at one month, 0.85 at two
    months and 0.80 at three months.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 6; Figure 4d
  quote: >-
    The unit yield per recording contact in the hippocampal bundles was 0.93 during the first week (232
    units), 0.97 at one month (241 units), 0.85 at two months (211 units), and 0.80 at three months (200
    units; per 249 recording contacts in all cases)
  expected:
  - quantity: hippocampal units per contact, week 1
    value: 0.93
    tolerance: 0.093
  - quantity: hippocampal units per contact, week 4
    value: 0.97
    tolerance: 0.097
  - quantity: hippocampal units per contact, week 8
    value: 0.85
    tolerance: 0.085
  - quantity: hippocampal units per contact, week 12
    value: 0.80
    tolerance: 0.08
  criterion: >-
    As for fig4d-yield-cortex, with the first two bundles of each rat and 249 functional contacts (125 and
    124), and the same two readings and variant.
- id: fig4e-tracking-durations
  statement: >-
    Of 445 single units in two rats, 19.1% could be tracked for three months, 39.8% for more than two
    months, 66.5% for more than one month and 90.3% for more than one week.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 6; Figure 4e
  quote: >-
    19.1% of all the recorded single units were trackable for three months ... Furthermore, 39.8%, 66.5%,
    and 90.3% of all single units were trackable for more than 2 months, 1 month, and 1 week, respectively
  expected:
  - quantity: single units tracked three months
    value: 19.1
    tolerance: 1.91
    unit: percent
  - quantity: single units tracked more than two months
    value: 39.8
    tolerance: 3.98
    unit: percent
  - quantity: single units tracked more than one month
    value: 66.5
    tolerance: 6.65
    unit: percent
  - quantity: single units tracked more than one week
    value: 90.3
    tolerance: 9.03
    unit: percent
  criterion: >-
    Tracking duration is last day minus first day plus 1 over the sessions in which the unit has at least 10
    spikes, leaving out the sessions the code lists as violating the interval rule (return_unit_lifetimes,
    to_delete). Months are not defined in days (O3). The readings are (a) the code's 7-day bins, so at least
    84, 56, 28 and 7 days, and (b) calendar lengths, at least 60, 30 and 7 days for the last three. By the
    session days the longest possible duration is 85 days in Rat 1 and 88 in Rat 2, so three months can only
    mean 84 days or so and (b) keeps 84 for it.
- id: snr-vs-state-of-the-art
  statement: >-
    Mean single-unit SNRs of UFTEs are 1.5 to 3 times those of state-of-the-art flexible electrode arrays.
  source: Introduction, paragraph 3
  quote: >-
    exceptionally high mean signal-to-noise ratios (SNRs) of single-unit spikes, 1.5–3 times larger than
    state-of-the-art flexible electrode arrays
  data: with_inputs
  depends_on:
  - fig4d-snr-over-weeks
  criterion: >-
    Mean single-unit SNR here over the mean SNR reported in the paper's refs 15 and 16, the arrays it cites
    for the comparison. Reproduced when both ratios lie in the reported range widened by 10% of each bound,
    1.35 to 3.3. The paper prints neither reference value nor says which of its own means it used; the
    readings are (a) 14.6, over all units, and (b) the weekly means of Figure 4d, 11.1 to 13.5. The SNR
    definitions of the two references may differ, which the notes report.
- id: fig4f-mouse-units-tracked
  statement: >-
    In the hippocampus of mice, single units could be tracked for many months, two examples for 277 and 257
    days.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 7; Figure 4f
  quote: >-
    two of the single units (Fig. 4f ) were trackable for 277 (Unit #1) and 257 (Unit #2) days
  expected:
  - quantity: tracking duration, Unit 1
    value: 277
    tolerance: 1
    unit: days
  - quantity: tracking duration, Unit 2
    value: 257
    tolerance: 1
    unit: days
  criterion: >-
    Per unit, last minus first post-implantation day on which it was found (supplementary_figure9.py).
    Reproduced when one unit has each duration. The tolerance is 1 day because these are differences of
    session dates, and the rat code adds 1 day where the mouse code does not.
- id: suppfig9d-mouse-tracking-durations
  statement: >-
    About 25% of mouse single units were tracked for a month or more, 15.5% for three, 10% for five, 5.5%
    for seven and 1.5% for nine months or more.
  source: Supplementary Figure 9d
  inferred: >-
    Percentages read off the bars of Supplementary Figure 9d; the text states only that some units were
    tracked across months.
  expected:
  - quantity: units tracked at least 1 month
    value: 25.4
    tolerance: 2.54
    unit: percent
  - quantity: units tracked at least 3 months
    value: 15.5
    tolerance: 1.55
    unit: percent
  - quantity: units tracked at least 5 months
    value: 9.9
    tolerance: 0.99
    unit: percent
  - quantity: units tracked at least 7 months
    value: 5.6
    tolerance: 1
    unit: percent
  - quantity: units tracked at least 9 months
    value: 1.4
    tolerance: 1
    unit: percent
  criterion: >-
    Durations as in fig4f-mouse-units-tracked, over all units in the list. The legend does not say whether
    the bars are cumulative. The readings are (a) cumulative from the longest, in 30-day months, so at least
    30, 90, 150, 210 and 270 days, as the code sums its 30-day bins, and (b) separate two-month bins (30 to
    90, 90 to 150, and so on). The figure has five bars and the code draws nine, so the published panel was
    not made by this script as it stands. The tolerance is 10%, and at least 1 point, the precision of the
    reading.
- id: suppfig9a-mouse-impedance
  statement: >-
    Electrode impedances at 1 kHz in the mouse were stable over 10 months; the figure shows medians near 1
    MOhm in the first weeks and near 300 kOhm from the fourth month on.
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 7; Supplementary
    Figure 9a
  quote: The mean single-unit SNRs and electrode impedances at 1 kHz were also stable
  criterion: >-
    Per day, the median over contacts at or below 5 MOhm that day, leaving out the first measurement, as
    supplementary_figure9.py plots it. The contacts kept on days 29, 50, 147, 268 and 301 should number 61,
    63, 62, 63 and 63 (legend). "Stable" has no test (O2) and the figure shows an early fall, so the readings
    are (a) stable from day 134 on, with every median between 225 and 405 kOhm, the 250 to 370 kOhm read off
    the figure widened by 10%, and (b) no rise over the 10 months, with no median after day 50 above the
    first plotted one. Reproduced when the counts match and one reading holds; both are shown.
- id: suppfig9c-mouse-snr
  statement: The mean single-unit SNR in the mouse was stable over 10 months, between about 5 and 14.
  source: >-
    Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 7; Supplementary
    Figure 9c
  quote: The mean single-unit SNRs and electrode impedances at 1 kHz were also stable
  criterion: >-
    Per session, the mean over single units with a non-zero SNR (supplementary_figure9.py). "Stable" has no
    test (O2); the bound is the range the figure shows, session means of 5.2 to 13.8, widened by 10% of each
    bound to 4.7 to 15.2. Reproduced when every session mean lies in it and the mean of the sessions in the
    last month is no lower than the lowest of the first month. The slope of session mean on day is reported.
    The script lists 30 impedance days but 24 sorted sessions and pairs them by position; days are taken
    from the session labels where the data give them, with the script's pairing as a variant.
- id: fig4g-neuron-density
  statement: >-
    In the quantified mPFC slice, 3.5 months after implantation, the density of neurons (Nissl
    fluorescence) next to the electrode tract was 10.9% higher than 500 um away.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 8; Figure 4g
  quote: >-
    In one sample slice, there was a 10.9% ± 1.5% increase in the density of neurons in the direct vicinity
    of the electrode tract compared to further away (500 μm distance)
  expected:
    quantity: Nissl fluorescence next to the tract over that at 500 um, minus 1
    value: 10.9
    tolerance: 3.0
    unit: percent
  criterion: >-
    From Methods, Immunohistological processing, paragraph 3. On the average projection binned 4 x 4, rings
    in 25 um steps from the bundle; 1000 random pixels per ring; mean and s.e.m. per ring, over the mean of
    the ring at 500 um. Figure4G.py sets the rest, a tract line from (14189/4, 2922/4) to (16215/4, 7625/4),
    1.3 um per pixel, distance measured perpendicular to the line, the last ring 475 to 500 um, and zero
    pixels left out. "Direct vicinity" is read as (a) the first ring, 0 to 25 um, or (b) the mean of the rings
    within the bundle's stated spread, about 100 um. The seed is arbitrary; any is standard, and the mean over
    all pixels of each ring is shown. The code's 40000 samples and swapped indices are variants (D1). The
    tolerance is twice the stated s.e.m.
- id: fig4g-no-glial-reaction
  statement: >-
    Microglia (IBA-1) and activated astrocytes (GFAP) were not significantly raised next to the tract, with
    fluorescence 5.1% and 0.8% above that at 500 um.
  source: Results, Long-term stability and biocompatibility of UFTE recordings, paragraph 8; Figure 4g
  quote: >-
    There was an insignificant 5.1% ± 1.4% and 0.8% ± 0.4% increase in the vicinity of the implant site in
    the biomarkers of microglia and activated astrocytes compared to 500 μm away, respectively
  statistics:
  - about: microglia, near the tract against 500 um away
    test: Kolmogorov-Smirnov Test
    p: 0.33
  - about: activated astrocytes, near the tract against 500 um away
    test: Kolmogorov-Smirnov Test
    p: 0.99
  expected:
  - quantity: IBA-1 fluorescence next to the tract over that at 500 um, minus 1
    value: 5.1
    tolerance: 2.8
    unit: percent
  - quantity: GFAP fluorescence next to the tract over that at 500 um, minus 1
    value: 0.8
    tolerance: 0.8
    unit: percent
  depends_on:
  - fig4g-neuron-density
  criterion: >-
    A claim of absence, judged on the paper's test, a two-sample Kolmogorov-Smirnov test of pixel
    intensities (Statistics and reproducibility, paragraph 1), at 0.05 as no level is stated. Rings, line and
    sampling as in fig4g-neuron-density. The compared samples are not stated and no script holds the test
    (O5); the test as written is taken to be the 1000 pixels of the first ring against the 1000 of the ring at
    500 um. Reproduced when neither marker differs at p < 0.05, not reproduced when either does. With pixels as
    samples the result depends on their number, so p with the code's 40000 pixels, and with the two rings'
    normalised values in place of raw ones, are shown as variants. The increases are reported either way;
    tolerances are twice the stated s.e.m.
- id: fig5a-ensemble-counts
  statement: >-
    34 neuronal ensembles were detected in Rat #1 and 45 in Rat #2 from co-firing in 25 ms bins over 3.5
    months.
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 1
  quote: >-
    We detected 34 (Rat #1) and 45 (Rat #2) ensembles
  expected:
  - quantity: ensembles, Rat 1
    value: 34
    tolerance: 3.4
  - quantity: ensembles, Rat 2
    value: 45
    tolerance: 4.5
  criterion: >-
    Methods, Identification of neuron ensembles, paragraph 1. Spikes of each single unit counted in 25 ms
    bins over the joined sessions and z-scored; the number of ensembles is the number of eigenvalues of the
    correlation matrix above the Marcenko-Pastur bound, (1 + sqrt(neurons / bins)) squared for a variance of
    1. The code calls assembly_patterns of the tortlab Cell-Assembly-Detection toolbox with that threshold.
    The count does not depend on the later fastICA step. Reading the count from a stored matrix of weights
    shows only that the deposit agrees with the paper, and is not a reproduction.
- id: fig5a-ensemble-composition
  statement: >-
    Eleven ensembles consisted primarily of hippocampal neurons and three mainly of prelimbic neurons; the
    rest were mixed across regions.
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 1;
    Figure 5a
  quote: >-
    Eleven of these ensembles primarily consisted of neurons from hippocampal regions, while three were
    predominantly composed of neurons from PrL, and the remaining ensembles exhibited mixed neuron
    compositions
  depends_on:
  - fig5a-ensemble-counts
  expected:
  - quantity: primarily hippocampal ensembles
    value: 11
    tolerance: 1.1
  - quantity: predominantly PrL ensembles
    value: 3
    tolerance: 0.3
  criterion: >-
    Members of an ensemble are the neurons in the higher class when Otsu's method splits the absolute weights
    in two (Methods, Identification of neuron ensembles, paragraph 2). An ensemble's hippocampal share is its
    dHPC and iHPC members over all members (Figure5DF.py). The share meant by "primarily" and
    "predominantly" is not stated (O4). The readings are (a) all members, as Figure 5f speaks of purely HPC and
    purely PrL ensembles, and (b) more than half. Counted over all 79 ensembles. Reproduced when both counts
    agree under one reading.
- id: fig5b-member-firing
  statement: >-
    When Ensemble #12 of Rat #2 is active, its member neurons fire above non-members of the same region, in PrL
    (z 0.25 against 0.01), IL (0.10 against 0.04) and intermediate hippocampus (0.14 against 0.01).
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 1;
    Figure 5b
  quote: >-
    significant changes in the firing rates of ensemble members compared to non-members within regions such as
    PrL (z-scored firing rate of non-member: 0.01 ± 0.02; member: 0.25 ± 0.03, mean ± s.d.
  statistics:
  - about: PrL members against non-members
    test: Student's t test, two-sided
    p: 9.56e-08
    n: 20028 ensemble activation events
  - about: IL members against non-members
    test: Student's t test, two-sided
    p: 9.33e-08
    n: 20028 ensemble activation events
  - about: intermediate hippocampus members against non-members
    test: Student's t test, two-sided
    p: 9.09e-10
    n: 20028 ensemble activation events
  expected:
  - quantity: PrL members, z-scored rate
    value: 0.25
    tolerance: 0.03
  - quantity: PrL non-members, z-scored rate
    value: 0.01
    tolerance: 0.02
  - quantity: IL members, z-scored rate
    value: 0.10
    tolerance: 0.03
  - quantity: IL non-members, z-scored rate
    value: 0.04
    tolerance: 0.03
  - quantity: iHPC members, z-scored rate
    value: 0.14
    tolerance: 0.03
  - quantity: iHPC non-members, z-scored rate
    value: 0.01
    tolerance: 0.02
  depends_on:
  - fig5a-ensemble-composition
  criterion: >-
    Events are the 25 ms bins in which the ensemble's activation strength (Methods, equation 3) exceeds 2 s.d.
    (Figure 5b legend), taken in the code as twice the s.d. of the whole trace; 20028 are expected. The
    Methods do not describe the rest, which follows Concataneted_Analysis_NatCom.m. Per neuron with more than
    100 spikes, spikes from -0.5 to 0.5 s around each event in 15 ms bins, smoothed with a Gaussian kernel of
    5 ms s.d.; the mean over events, less the mean of bins 4 to 16, over the s.d. across events; then the mean
    of bins 32 to 38 (about -35 to 70 ms). The code's t-test compares the 7 bin means of members with those of
    non-members, so its n is 7 bins and not the 20028 events the legend gives. Reproduced when members exceed
    non-members in all three regions at p < 0.05 and the means are within the stated s.d.; partially when the
    test holds and the means do not. A t-test with neurons as samples is shown as a variant.
- id: fig5c-silent-then-reactivated
  statement: >-
    Some ensembles showed no activation above threshold for several days, although all their neurons were
    detectable, and then became active again.
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 2;
    Figure 5c
  quote: >-
    even when all the neurons in an ensemble were detectable, the ensemble did not show significant activation
    above the threshold for several days before the ensemble activity reemerged
  depends_on:
  - fig5a-ensemble-composition
  criterion: >-
    Activation strength averaged in 60 s bins and smoothed over 4 points; an ensemble is active in a session if
    any bin exceeds 2 s.d. of that smoothed trace (Concataneted_Analysis_NatCom.m and Figure5DF.py; Methods,
    Identification of neuron ensembles, paragraph 3). A neuron is detectable in a session with at least 10
    spikes. The gap counted lies between two active sessions and holds only sessions with every member
    detectable and no activation. "Several days" is not defined; with two sessions a week the readings are (a)
    at least one such session and (b) at least two in a row. Reproduced when at least two ensembles show it
    under (b), partially when only under (a). The number of ensembles with silent gaps of 14 days or more
    is reported, as the abstract speaks of weeks for inter-areal ensembles.
- id: fig5d-ensemble-vs-neuron-lifetime
  statement: >-
    Ensembles lived for a median of 4 days, much shorter than the 24 days over which their neurons could be
    tracked.
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 2;
    Figure 5d
  quote: >-
    The median of the ensemble lifetimes and the neuron lifetimes were 4 and 24 days, respectively ... the
    ensemble lifetimes were significantly lower than the duration where more than two-thirds of the neurons in
    the ensemble were detectable
  statistics:
  - test: Wilcoxon rank-sum test, two-sided
    p: 1.41e-10
    n: 79 ensembles
  expected:
  - quantity: median ensemble lifetime
    value: 4
    tolerance: 0.4
    unit: days
  - quantity: median neuron lifetime
    value: 24
    tolerance: 2.4
    unit: days
  depends_on:
  - fig5a-ensemble-composition
  criterion: >-
    From Figure5DF.py. Ensemble lifetime is the last minus the first day of the sessions with activation above
    2 s.d. (as in fig5c-silent-then-reactivated), and 0 when active in fewer than two sessions. Neuron lifetime
    is, per ensemble, the last minus the first day of the sessions in which more than 0.66 of its members are
    detectable. All 79 ensembles of both rats. Reproduced when both medians agree and the two-sided rank-sum
    test of the 79 against the 79 values has p < 0.05 with ensembles shorter; partially when the test holds and
    a median does not agree.
- id: fig5e-swr-activation
  statement: Some ensembles were significantly activated during sharp-wave ripples.
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 3;
    Figure 5e
  quote: Some of the ensembles showed significant activations during SWRs
  depends_on:
  - fig5a-ensemble-composition
  criterion: >-
    Per ensemble, activation strength around the centre of each ripple, the time of peak ripple-band power
    (Methods, Sharp-wave ripple detection, paragraph 2), averaged over ripples; the value at the ripple is the
    mean within 25 ms of the centre (Concataneted_Analysis_NatCom.m). No test is named for "significant". The
    readings are (a) that value above 2 s.d. of the ensemble's whole trace, the threshold for an active
    ensemble (Methods, Identification of neuron ensembles, paragraph 3), and (b) above the mean plus s.d. over
    ensembles, the line in Figure 5f. Reproduced when at least two ensembles pass under (a). Some must pass
    under (b) in nearly any distribution, so (b) is reported and does not decide.
- id: fig5f-activation-short-vs-long
  statement: >-
    Short-lived ensembles are far more strongly activated during sharp-wave ripples than long-lived ones
    (median activation strength 26.5 against 0.8).
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 3;
    Figure 5f, left inset
  quote: >-
    The median activation strength for ensembles with shorter lifetimes (<18.9 days, mean + s.d.) was 26.5, while
    for longer-lived ensembles (>18.9 days, mean + s.d.), it was 0.8
  statistics:
  - test: Wilcoxon's rank-sum test, two-sided
    p: 0.0027
    n: 5 short-lived and 9 long-lived ensembles
  expected:
  - quantity: median activation strength, short-lived group
    value: 26.5
    tolerance: 2.65
  - quantity: median activation strength, long-lived group
    value: 0.8
    tolerance: 0.08
  - quantity: lifetime threshold, mean + s.d.
    value: 18.9
    tolerance: 1.89
    unit: days
  depends_on:
  - fig5d-ensemble-vs-neuron-lifetime
  - fig5e-swr-activation
  criterion: >-
    From Figure5DF.py. Lifetimes as in fig5d-ensemble-vs-neuron-lifetime. Activation is the mean over ripples of
    the value within 25 ms of the centre, using, per rat, only ripples in which some ensemble exceeds the mean
    plus 2 s.d. of all values; the paper does not mention this selection, so all ripples is a variant.
    Thresholds are the mean plus the population s.d. over the 79 ensembles. The groups are read as (a) the
    legend's and the code's, long-lived above the lifetime threshold (n = 9) against short-lived below it and
    above the activation threshold (n = 5), and (b) the text's words, all ensembles above against all below 18.9
    days (D6). Reproduced when, under one reading, the medians and threshold agree and the two-sided rank-sum
    test has p < 0.05. The printed p is the normal approximation's value for two fully separated groups of 5
    and 9; the exact test is a variant. Under (a) the short-lived group is chosen for high activation, so its
    difference is partly built in; the notes say so.
- id: fig5f-lifetime-high-vs-low
  statement: >-
    Ensembles strongly activated during sharp-wave ripples live for less time than weakly activated long-lived
    ones (median 5.5 against 33.5 days).
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 3;
    Figure 5f, right inset
  quote: >-
    The median lifetime for the group with high and low activation strengths during SWR were 5.5 and 33.5 days,
    respectively
  statistics:
  - test: Wilcoxon's rank-sum test, two-sided
    p: 0.0045
    n: 6 ensembles with high and 8 with low activation strength
  expected:
  - quantity: median lifetime, high activation
    value: 5.5
    tolerance: 0.55
    unit: days
  - quantity: median lifetime, low activation
    value: 33.5
    tolerance: 3.35
    unit: days
  - quantity: activation threshold, mean + s.d.
    value: 2.9
    tolerance: 0.29
  depends_on:
  - fig5f-activation-short-vs-long
  criterion: >-
    Measures, thresholds, ripple selection and test as in fig5f-activation-short-vs-long. The groups are read as
    (a) the legend's and the code's, all ensembles above the activation threshold (n = 6) against those below it
    and above the lifetime threshold (n = 8), and (b) the text's words, all ensembles above against all below 2.9
    (D6). Reproduced when, under one reading, the medians and threshold agree and the two-sided rank-sum test
    has p < 0.05 with high activation shorter. Under (a) the low group is chosen for long lifetime, so its
    difference is partly built in; the notes say so.
- id: fig5f-composition
  statement: >-
    Ensembles strongly activated during ripples were mostly short-lived (83.3%) and purely hippocampal, while the
    nine long-lived ensembles were mostly mixed (5 mixed, 3 purely hippocampal, 1 purely PrL).
  source: >-
    Results, Hippocampal ensembles with low SWR-tuning remained detectable longer across months, paragraph 3;
    Figure 5f
  quote: >-
    83.3% of the ensembles with higher activation strength during SWRs did not exhibit long lifetimes and
    consisted entirely of hippocampal ensembles. In contrast, neuronal ensembles that demonstrated significantly
    longer lifetimes (5 mixed assemblies, 3 purely HPC, and 1 purely PrL) were less tuned to SWRs
  depends_on:
  - fig5a-ensemble-composition
  - fig5f-activation-short-vs-long
  - fig5f-lifetime-high-vs-low
  expected:
  - quantity: high-activation ensembles that are not long-lived
    value: 83.3
    tolerance: 8.33
    unit: percent
  - quantity: long-lived ensembles, mixed
    value: 5
    tolerance: 0.5
  - quantity: long-lived ensembles, purely hippocampal
    value: 3
    tolerance: 0.3
  - quantity: long-lived ensembles, purely PrL
    value: 1
    tolerance: 0.1
  criterion: >-
    Groups by the thresholds of the two claims above; members and regions as in fig5a-ensemble-composition, pure
    meaning that all members are from hippocampus (dHPC or iHPC) or from PrL. By the legend's counts 83.3% is 5
    of 6. Reproduced when the share and the three counts agree and the 5 short-lived, high-activation ensembles
    are all purely hippocampal. The wording also allows that all 6 high-activation ensembles are purely
    hippocampal; that is reported. The paper counts 9 long-lived ensembles here and 8 in the right inset, since one
    long-lived ensemble is also strongly activated.
- id: supptable1-insertion-success
  statement: >-
    In agar, UFTE bundles tethered mechanically to a 25 um shuttle reached the 5 mm target in every trial (6 of 6
    at each of two speeds), while chemically tethered bundles succeeded in 7 to 11 of 12.
  source: Supplementary Table 1; cited in Discussion, paragraph 5
  inferred: >-
    Numbers from Supplementary Table 1; no sentence of the paper states them.
  expected:
  - quantity: UFTE success rate, 100 um/s and 20 um/s together
    value: 100
    tolerance: 0
    unit: percent
  - quantity: success rate, gelatin, 50 um shuttle, 100 um/s
    value: 58.3
    tolerance: 5.83
    unit: percent
  - quantity: success rate, silk fibroin, 50 um shuttle, 100 um/s
    value: 58.3
    tolerance: 5.83
    unit: percent
  - quantity: success rate, gelatin and silk fibroin, 25 um shuttle, 100 um/s
    value: 91.7
    tolerance: 9.17
    unit: percent
  - quantity: success rate, gelatin and silk fibroin, 25 um shuttle, 20 um/s
    value: 83.3
    tolerance: 8.33
    unit: percent
  criterion: >-
    Success counts per tethering method over trials, 6 or 12 per row, as the table lists them. The table does not
    define success; it gives 2 to 3 mm as the depth reached with gelatin alone and 5 mm for the other rows. No
    test is reported.
EOF
python tools/claims_check.py claims/yasar-2024.yaml paper/10.1038-s41467-024-49226-9.txt
grep -nEi "—|\brather\b|genuinely|actually" claims/yasar-2024.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/yasar-2024.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')])
ids={c['id'] for c in d};print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^# - D1\. Results say 1000 random pixels per ring (Methods, /# - D1. The Methods say 1000 random pixels per ring (/' claims/yasar-2024.yaml
sed -n 48,56p claims/yasar-2024.yaml
python tools/claims_check.py claims/yasar-2024.yaml paper/10.1038-s41467-024-49226-9.txt; rm -rf $TMPDIR/code $TMPDIR/s
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/yasar-2024.yaml` with 39 claims. The checker reports 0 problems, and nothing was committed.

## Text read
- **Paper:** the version of record from Europe PMC (PMC11156863), with main text, legends and Methods.
- **Supplement:** Supplementary Figs. 1 to 9, Supplementary Table 1 and the video descriptions, read as PDFs.
- **Code:** https://github.com/Neurotechnology-at-ETH-Zurich/UFTE_paper at commit `a00d2728`. It has no script for the rank-sum or Kolmogorov-Smirnov (KS) tests, so those come from the Methods.
- **Dataset:** I used only the title and description. The registry record holding the description also showed one file's size, which I did not use and noted in the file header.

## Counts

| Item | Claims |
|---|---|
| Total | 39 |
| With a quote | 36 |
| `inferred`, from the supplement only | 3 |
| With statistics (13 values) | 10 |
| With expected values | 28 |
| With a criterion | 39 |

## Details left open, and the readings named
- **"Stable" (impedance, mouse SNR):** the paper gives no test. The bound is the change it prints or draws itself; mouse impedance has two readings.
- **In vitro reference for impedance:** the same array before implantation, or the 54 kOhm of Fig. 2b.
- **Tracking durations:** the code's 7-day bins (84, 56, 28 and 7 days), or calendar months.
- **Mouse tracking bars:** cumulative, or separate two-month bins.
- **Unit yield:** all clusters, as the code counts them, or single units only.
- **Same-unit pairs:** consecutive sessions, or all pairs.
- **Per-unit stability test:** the code's t-test, or the rank-sum test.
- **Nearest-neighbour distance:** covariance of the cluster itself, or of its neighbour.
- **SNR against the state of the art:** the overall mean of 14.6, or the weekly means.
- **"Primarily" hippocampal or PrL ensembles:** all members, or more than half.
- **"Several days" silent:** at least one session, or at least two in a row.
- **"Significant" ripple activation:** above 2 s.d. of the ensemble's own trace decides; the Fig. 5f line is only reported.
- **Fig. 5f groups:** both thresholds, as in the legend and code, or one threshold, as in the text.
- **Histology:** "direct vicinity" is the first ring, or the rings within about 100 um. The KS samples are not stated, so I took 1,000 pixels per ring, with variants shown.
- **Significance level:** none is stated, so 0.05 is used, except where a figure marks its own level.

## Conflicts recorded in the file
- **Correlation direction:** the text calls same-unit correlations "significantly lower", but its own numbers show they are higher. The claims follow the numbers.
- **Rat #2 yields:** the code computes them from Rat #1's matrix.
- **Histology code:** it swaps row and column indices and samples 40,000 pixels where the Methods say 1,000.
- **Waveform distance (SMD):** the Methods and code formulas differ by a factor of 2.83.
- **SNR noise band:** it is 300 to 5000 Hz in the Methods and 500 to 5000 Hz in the code.
- **Fig. 5b test:** the code's t-test compares 7 time bins, not the 20,028 events given in the legend.

## Missing
- The Source Data and Supplementary Data files were not under `paper/`. No claim needed them, but the values for Supplementary Figs. 7b, 9a, 9c and 9d are read off the figures.
- `unit_quality_analysis.py`, which computed the nearest-neighbour distances, is not in the repository.
- The paper does not print the SNRs of refs 15 and 16, or the glue and shuttle areas behind the footprint ratios.

## End of run

29 turns, 5 minutes, $2.61 at API prices, result: success.
