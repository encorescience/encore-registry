# dimitriadis-2018 · claims · run 51085090962

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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
ls -la paper claims; wc paper/*.txt; ls; ls tools; grep -rl "hdr-1" --include=* . | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls tools papers; grep -rl "hdr-1\|dimitriadis" . --exclude-dir=.git | head; cat papers/datasets/dimitriadis-2018.yaml; python tools/claims_check.py --help | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-275818.txt",
 "limit": 850
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-275818.txt",
 "offset": 850
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/hdr-1.data-description.txt papers/match/crcns-hdr-1.yaml; cat schemas/claims.schema.json; which pdftotext pdftoppm; python -c "import fitz" ; python -c "import pypdf"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,60p papers/match/crcns-hdr-1.yaml; python - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));d.pop('$defs');print(json.dumps(d)[:7000])
E
mkdir -p $TMPDIR/api; cd $TMPDIR/api; curl -s "https://api.github.com/repos/georgedimitriadis/themeaningofbrain/commits?per_page=1" | head -5; curl -s "https://api.github.com/repos/georgedimitriadis/themeaningofbrain/git/trees/master?recursive=1" -o tree.json; ls -la tree.json; grep -o '"path": "[^"]*2018_Neuroseeker[^"]*"' tree.json; grep -c path tree.json
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-275818.pdf",
 "pages": "5,9,13,15,17"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-275818.supp.pdf",
 "pages": "8-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/api; mkdir -p ../code; B=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7
grep -o '"path": "[^"]*_2018_2019_Neuroseeker_Paper[^"]*"' tree.json
P=ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN
for f in Noise1344chs Noisecolormap256chs Plot1344chs Plot256chs; do curl -s $B/$P/$f.py -o ../code/$f.py; done; wc ../code/*; cat ../code/Noisecolormap256chs.py ../code/Plot256chs.py
python -m pip download --no-deps pymupdf -d ../code 2>&1 | tail -2
```

**Agent calls Bash**

```bash
cat $TMPDIR/code/Noise1344chs.py
```

```
<persisted-output>
Output too large (43.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec3eac5c-bb7f-4036-9828-192ac8df452c/tool-results/btd5fe97j.txt

Preview (first 2KB):
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_Paper"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_Paper/create_chronic_figure.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Noise1344chs.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Noisecolormap256chs.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Plot1344chs.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Plot256chs.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/__init__.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded/Speed"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded/Speed/speed_correlations.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded/Timelocked"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded/Timelocked/firing_rates.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded/Timelocked/firing_rates_time_locked.py"
"path": "ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded/Timelocked/muae_time_locked.py"
[... 5 more lines not kept]
```

```
<persisted-output>
Output too large (45.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec3eac5c-bb7f-4036-9828-192ac8df452c/tool-results/bhjlofvfl.txt

Preview (first 2KB):
import os
import matplotlib.pyplot as plt
import numpy as np
import scipy.signal as signal
import scipy.stats as stats
import IO.ephys as ephys


#Calculation of the noise for 2 regions(G1 and G2), 212 electrodes------------------------------------------------------

#File names
#bin files are filtered with a band-pass of 500-3,500 Hz and
#when using the external reference the median signal within each group across the recording
#electrodes from the respective group was subtracted

#Internal reference data
[... 42 more lines not kept]
```

**Agent**

The full text, Methods and supplement are present. The dataset is the ultra-dense probe survey (Figure 7). I'm now reading the analysis code for that part.

**Agent calls Bash**

```bash
cd $TMPDIR/code; ls -la; wc *; sed 's/ \+$//' Noisecolormap256chs.py | cut -c1-220 | head -c 28000
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cut -c1-220 Plot256chs.py | head -c 28000
```

```
total 67536
drwxr-xr-x 2 runner runner     4096 Dec 22 14:51 .
drwx------ 8 runner runner     4096 Dec 22 14:51 ..
-rw-r--r-- 1 runner runner    46316 Dec 22 14:51 Noise1344chs.py
-rw-r--r-- 1 runner runner    19516 Dec 22 14:51 Noisecolormap256chs.py
-rw-r--r-- 1 runner runner    13766 Dec 22 14:51 Plot1344chs.py
-rw-r--r-- 1 runner runner     8465 Dec 22 14:51 Plot256chs.py
-rw-r--r-- 1 runner runner 69048430 Dec 22 14:51 pymupdf-2.3-cp311-abi3-manylinux_2_28_x86_64.whl
     771     2071    46316 Noise1344chs.py
     510     1435    19516 Noisecolormap256chs.py
     214      672    13766 Plot1344chs.py
     240      478     8465 Plot256chs.py
  254906  1492257 69048430 pymupdf-2.3-cp311-abi3-manylinux_2_28_x86_64.whl
  256641  1496913 69136493 total
import itertools
import os
import warnings
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
[... 505 more lines not kept]
```

```
import IO.ephys as ephys
import matplotlib.pyplot as plt
import numpy as np
import scipy.signal as signal

#File names-------------------------------------------------------------------------------------------------------------
#256ch probe recording 2017-02-08 thalmus
raw_data_file_ivm = r"Z:\labs2\kampff\j\Joana Neto\Neuroseeker256ch\Type1_Probe6\Jesse\2017-02-08\Datakilosort\nfilt512\amplifier2017-02-08T21_38_55\amplifier2017-02-08T21_38_55_int16.bin"
#256ch probe recording 2017-02-16 cerebelum
raw_data_file_ivm = r"Z:\labs2\kampff\j\Joana Neto\Neuroseeker256ch\Type1_Probe6\2017-02-16\Datakilosort\amplifier2017-02-16T15_37_59\amplifier2017-02-16T15_37_59_int16.bin"
#256ch probe recording 2017-02-22 striatum and
raw_data_file_ivm = r"Z:\labs2\kampff\j\Joana Neto\Neuroseeker256ch\Type1_Probe6\2017-02-22\Datakilosort\amplifier2017-02-23T17_29_48\amplifier2017-02-23T17_29_48_int16.bin"
#insertion perpedincular to cortex
raw_data_file_ivm = r"Z:\labs2\kampff\j\Joana Neto\Neuroseeker256ch\Type1_Probe6\2017-02-22\Datakilosort\amplifier2017-02-23T19_36_39\amplifier2017-02-23T19_36_39_int16.bin"


#Open data--------------------------------------------------------------------------------------------------------------
num_ivm_channels = 256
amp_dtype = np.int16
sampling_freq = 20000
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '45,330p' Noise1344chs.py | cut -c1-200 | head -c 20000; tail -5 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ec3eac5c-bb7f-4036-9828-192ac8df452c/tool-results/btd5fe97j.txt
```

```
binary_data_filename = r"Z:\n\Neuroseeker Probe Recordings\Neuroseeker_2017_08_08\Data\18_26_30.bin"
time=r'18_26_30.bin'
#12regions ON
time =r'18_40_36.bin'
binary_data_filename = r'Z:\n\Neuroseeker Probe Recordings\Neuroseeker_2017_08_08\Data'
binary_data_filename= os.path.join(binary_data_filename, time)


#Open Data
number_of_channels_in_binary_file = 1440
sampling_frequency = 20000
raw_data = np.memmap(binary_data_filename, dtype=np.int16, mode='r')
number_of_timepoints_in_raw = int(raw_data.shape[0] / number_of_channels_in_binary_file)
raw_data = np.reshape(raw_data, (number_of_channels_in_binary_file, number_of_timepoints_in_raw), order='F')


#Electrode numbers, 212 AP traces
OFFchannels= np.arange(241,1441)
lfpchannels= np.array([10,30,50,70,90,110,130,150,170,190,210,230,250,270,290,310,330,350,370,390,410,430,450,470,490,510,530,550,570,590,610,630,650,670,690,710,730,750,770,790,810,830,850,870,890,91
refchannels= np.array([57,58,59,60,61,62,63,64,177,178,179,180,181,182,183,184,297,298,299,300,301,302,303,304,417,418,419,420,421,422,423,424,537,538,539,540,541,542,543,544,657,658,659,660,661,662,6
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/api; grep -o '"path": "[^"]*_2018_2019_Neuroseeker_Paper[^"]*"' tree.json | cut -d'"' -f4 | sed 's/.*Neuroseeker_Paper_Expanded/X/' | grep '\.' | head -80
```

```
ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_Paper/create_chronic_figure.py
ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Noise1344chs.py
ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Noisecolormap256chs.py
ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Plot1344chs.py
ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Plot256chs.py
ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/__init__.py
X/Speed/speed_correlations.py
X/Timelocked/firing_rates.py
X/Timelocked/firing_rates_time_locked.py
X/Timelocked/muae_time_locked.py
X/_33p1/NeuropixelSim/Long/spikesort_and_timelock_analysis.py
X/_33p1/NeuropixelSim/Long/tsne_spike_vectors.py
X/_33p1/NeuropixelSim/Sparce/__init__.py
X/_33p1/NeuropixelSim/Sparce/mutual_info_speed.py
X/_33p1/NeuropixelSim/Sparce/spikesort_and_timelock_analysis.py
X/_33p1/NeuropixelSim/Sparce/tsne_spike_vectors.py
X/_33p1/NeuropixelSim/__init__.py
X/_33p1/__init__.py
X/_33p1/constants_33p1.py
X/_47p1/NeuropixelSim/Long/tsne_spike_vectors.py
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -m venv v && v/bin/pip install -q --no-deps code/pymupdf*.whl; mkdir -p img; v/bin/python - <<'E'
import fitz
R='paper/10.1101-275818'
for f,ps in((R+'.pdf',[5,9,13,15,16,17]),(R+'.supp.pdf',[6,7,8,9,11])):
    d=fitz.open(f)
    for p in ps: d[p-1].get_pixmap(dpi=130).save(f"img/{'s' if 'supp' in f else 'm'}{p}.png")
E
ls img; echo $TMPDIR
cd api; B=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7/ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper
g(){ curl -s "$B/$1" -o "../code/$(echo $1|tr / _)"; }
for f in _2018_Neuroseeker_Paper/create_chronic_figure.py _2019_Neuroseeker_Paper_Expanded/compare_tsnes_for_nn_and_sparse.py _2019_Neuroseeker_Paper_Expanded/constants_common.py _2019_Neuroseeker_Paper_Expanded/Timelocked/firing_rates_time_locked.py _256ch_Probe/Co2/All_Channels/spikesorting.py _256ch_Probe/Co2/All_Channels/constants.py _256ch_Probe/Co2/compare_full_and_decimated.py _256ch_Probe/Co2/Decimated_to_Smaller_Densities/data_generation.py _2019_Neuroseeker_Paper_Expanded/_47p2/NeuropixelSim/Sparce/spikesort_and_timelock_analysis.py; do g $f; done; wc -l ../code/*.py
grep -o '"path": "[^"]*_256ch_Probe[^"]*"' tree.json | cut -d'"' -f4 | sed 's/.*_256ch_Probe/Y/'|grep '\.'| tail -35; grep -o '"path": "[^"]*"' tree.json | grep -i 'cluster_based\|permut\|waveform\|ultra\|256'|grep -v _256ch_Probe|head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/s8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m5.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m13.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat _256ch_Probe_Co2_All_Channels_*.py _256ch_Probe_Co2_compare*.py | cut -c1-200 | head -c 26000
```

```
from os.path import join
import numpy as np

probe_layout_folder = r'E:\Code\Mine\themeaningofbrain\Layouts\Probes'
prb_file = join(probe_layout_folder, 'probe_imec_256channels_file.txt')

data_filename = r'amplifier2017-02-08T15_34_04.bin'
base_save_folder = r'D:\_256channels'
cell_folder = r'Co2'
decimation_type_folder = r'Full_Channels'

bad_channels =               [232, 162, 8,  28, 32, 30,  131, 148, 151, 137, 171, 149, 34, 19, 94, 7]#,
                              #35,  37,  26,  9,  10, 22, 40, 39,
                              #45, 48, 11,  49,  43,
                              #46, 3,  14, 18, 125, 164, 90,  119, 129, 132, 179, 152, 180, 177, 52]
neighbours_to_bad_channels = [236, 212, 12, 24, 63, 221, 191, 143, 183, 166, 170, 144, 62, 23, 38, 4]#,
                              #225, 223, 125, 17, 14, 44, 95, 21,
                              #20, 44, 111, 106, 77,
                              #47, 13, 13, 50, 120, 167, 123, 65,  128, 165, 153, 147, 146, 176, 110]

[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat _2019_Neuroseeker_Paper_Expanded_compare*.py _2019_Neuroseeker_Paper_Expanded_constants_common.py; cut -c1-180 _2019*firing_rates_time_locked.py | head -c 14000
```

```
from os.path import join
import numpy as np
import pandas as pd
from ExperimentSpecificCode._2018_Chronic_Neuroseeker_TouchingLight._2019_06_25_AK_47p2 import constants as const
from ExperimentSpecificCode._2018_Chronic_Neuroseeker_TouchingLight.Common_functions \
    import events_sync_funcs as sync_funcs
import BrainDataAnalysis.neuroseeker_specific_functions as ns_funcs
import matplotlib.pyplot as plt
from matplotlib import cm

import pandas as pd
from spikesorting_tsne import tsne, io_with_cpp as tsne_io
from scipy.spatial.distance import cdist


import matplotlib
matplotlib.rc('xtick', labelsize=20)
matplotlib.rc('ytick', labelsize=20)

# -------------------------------------------------
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; curl -s https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7/ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_256ch_Probe/comparring_all_cells.py | cut -c1-200 | head -c 16000; curl -s https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7/ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_256ch_Probe/__init__.py | head -30; cat _2018_Neuroseeker_Paper_create_chronic_figure.py | head -c 6000; cut -c1-160 _256ch_Probe_Co2_Decimated*.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/api; R=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7
curl -s $R/Layouts/Probes/probe_imec_256channels_file.txt | head -c 1500; echo; curl -s $R/Layouts/Probes/probe_imec_256channels_file.txt | grep -n '31\b\|shank' | head
curl -s $R/ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_256ch_Probe/Co2/Decimated_to_Smaller_Densities/constants.py | cut -c1-200|head -60
echo ----; for c in CR1 St2 Co4 Co3; do curl -s $R/ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_256ch_Probe/$c/All_Channels/constants.py | grep -A4 'data_filename\|bad_channels ='; done
curl -s https://api.github.com/repos/georgedimitriadis/spikesorting_tsne_guis/commits?per_page=1 | grep -m1 sha
curl -s "https://api.github.com/repos/georgedimitriadis/spikesorting_tsne_guis/git/trees/master?recursive=1" | grep -o '"path": "[^"]*heatmap[^"]*"'
curl -s $R/BrainDataAnalysis/Statistics/cluster_based_permutation_tests.py | head -c 9000
grep -o '"path": "[^"]*"' tree.json | grep -i 'positions_on_probe\|firing_rates_sync\|cluster_perm\|monte'
for u in cmos-scanning ultra-dense-survey validating-electrodes; do curl -sIL -m 20 http://www.kampff-lab.org/$u/ | grep -i 'HTTP\|location'; done
grep -n "archive\|id:" papers/datasets/neto-2016.yaml; grep -rlh "kampff-lab\|lab website\|laborator.*website" claims | head; grep -rhA1 "where:" claims | grep http | head -8
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for u in http://www.kampff-lab.org http://www.kampff-lab.org/cmos-scanning https://www.kampff-lab.org/cmos-scanning/ http://web.archive.org/web/2019/http://www.kampff-lab.org/cmos-scanning/; do echo "== $u"; curl -sIL -m 25 $u | grep -i '^HTTP\|^location'; done
sed -n 1,60p claims/neto-2016.yaml; grep -n "2015_08_28\|2015-08-28\|kampff" claims/neto-2016.yaml claims/marques-smith-2018.yaml claims/wright-2019.yaml | head -20
curl -s https://raw.githubusercontent.com/georgedimitriadis/spikesorting_tsne_guis/8146ae83b27f376730e045971e92cec573c2689d/spikesorting_tsne_guis/spike_heatmap.py | head -c 11000
R=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7
curl -s $R/BrainDataAnalysis/Spike_Sorting/positions_on_probe.py | grep -n "threshold\|def " | head -20
```

**Agent calls Bash**

```bash
cd $TMPDIR/api; R=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7
curl -s $R/BrainDataAnalysis/Spike_Sorting/positions_on_probe.py | sed -n 1,110p
grep -o '"path": "[^"]*"' tree.json | cut -d'"' -f4 > paths; for f in $(grep '_2018_2019_Neuroseeker\|2018_Chronic' paths | grep 'timelock\|time_lock\|firing_rates_sync'); do echo "== $f"; curl -s $R/$f | grep -n "monte_carlo\|min_area\|num_perm\|rolling_window\|alpha" | head; done
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/m15.png"
}
```

Result: the fetched text is not kept.

```
import numpy as np
import os
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from spikesorting_tsne.spikesorting_tsne import constants as ct
import pandas as pd


def _get_relevant_channels_with_threshold(threshold, template):
    amplitude = np.nanmax(template) - np.nanmin(template)
    points_over_threshold = np.argwhere(template > (np.nanmax(template) - threshold * amplitude))
    channels_over_threshold = np.unique(points_over_threshold[:, 1])
    return channels_over_threshold


def _get_relevant_channels_over_median_peaks(threshold, template):
    median = np.median(np.nanmin(template, axis=0))
    std = np.std(np.nanmin(template, axis=0))
    points_under_median = np.argwhere(template < (median - threshold*std))
    channels_over_threshold = np.unique(points_under_median[:, 1])
[... 174 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/api; for p in cmos-scanning ultra-dense-survey validating-electrodes; do echo "== $p"; curl -sL -m 60 "http://web.archive.org/web/2020/http://www.kampff-lab.org/$p" -o $p.html; python3 - $p.html <<'E'
import re,sys,html
t=open(sys.argv[1],errors='ignore').read()
ls=[l for l in re.findall(r'href="([^"]+)"',t) if re.search('drive|zenodo|crcns|s3|dropbox|figshare|github|doi',l)]
print('\n'.join(sorted(set(ls))[:25]))
t=re.sub(r'<(script|style).*?</\1>','',t,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>',' ',t));t=re.sub(r'\s+',' ',t);print(t[:1800])
E
done
grep -n "spe-2\|128" ~/work/encore-registry/encore-registry/claims/neto-2016.yaml | grep -i "2015_08\|where\|list" | head; grep -rn "2015_08_28\|2015-08-28" ~/work/encore-registry/encore-registry/claims/neto-2016.yaml ~/work/encore-registry/encore-registry/claims/neto-2018.yaml | head -4
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/dimitriadis-2018.yaml <<'E'
# Claims for Dimitriadis, Neto, Aarts, ... & Kampff (2018), "Why not record from every electrode
# with a CMOS scanning probe?", bioRxiv, doi:10.1101/275818, tested on CRCNS data set hdr-1
# (doi:10.6080/K02V2D9Z).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read. The bioRxiv preprint, the version posted March 24, 2020 (28 pages with Tables 1 and
# 2), main text, Methods and legends, and its Supplementary Information (Figures 1 to 5, Tables 1
# to 3). The PDF pages of Box 1, Figures 2, 4, 5 (legend), 6 and 7 and of Supplementary Figures 4
# and 5 were opened to read the panels. Supplementary Movie 1 was not supplied; no claim uses it.
#
# Data the paper used, in four sets.
# (S1) Ultra-dense survey (Figure 7, Supplementary Table 2), the set hdr-1 is described as
# holding. Passive 256-channel probe, 255 electrodes of 5 x 5 um at 6 um pitch in 17 rows of 15,
# plus one large reference. Lister Hooded rats, 400 to 700 g, both sexes, urethane. Four
# penetrations, 18 recordings of 30 minutes. Labels, depth of tip (mm), AP and ML (mm):
#   AP -3.15, ML 1.94: Co1 0.6, Co2 0.7, Co3 0.8, H1 2.5, H2 3.3, H3 3.5, T1 4.6, T2 6.4
#   AP -10.60, ML 0.65: CR1 1.5, CR2 1.7, CR3 2.1
#   AP +1.91, ML 1.79: Co4 1.4, St1 3.8, St2 5.5, St3 5.6
#   AP +2.02, ML 4.11: CoP1 2.8, CoP2 3.2, CoP3 3.6
# Co is cortex parallel to the layers, CoP cortex perpendicular to them, H hippocampus, T thalamus,
# CR cerebellum, St striatum. Broadband voltage, 0.1 to 7,500 Hz, 20 kHz, 16 bit, raw binary.
# File names (amplifier2017-02-08T14_34_33.bin and so on) are in Supplementary Table 2.
# (S2) Acute NeuroSeeker recordings (Figure 1, Supplementary Table 1), 13 files, one site (AP -3.4,
# ML 1.3 mm), 2 to 12 active groups, internal or external reference. The paper says they are online
# at http://www.kampff-lab.org/cmos-scanning/ . That page returned 404 on 2026-12-22; its Internet
# Archive copy of 2020-02-01 links a Google Drive folder (id 1wsrT5e6lV4uCLWPWtazVD20dvoavmb05),
# which was not opened. Claims on them are data elsewhere. The paper names no archive or DOI.
# (S3) Chronic NeuroSeeker recordings with video in three rats (Figures 2, 4, 5, 6, Tables 1 and 2,
# Supplementary Figures 2 to 4). The paper names no deposit for them.
# (S4) Bench measurements in saline (noise of the three probes, impedance of the 256-channel probe).
# The paper names no deposit for them. The description of hdr-1 mentions neither S3 nor S4.
# The passive 128-channel in vivo recording is from Neto et al. 2016 (see noise-in-vivo-similar).
#
# Code read. The paper itself links only Bonsai. The data set's description links the authors'
# repository, github.com/georgedimitriadis/themeaningofbrain, read at commit f138cf5
# (f138cf500a3ca6c8d76613c942787d9f073d67a7). The folder it names has moved to
# ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper, called NSP below:
#   NSP/_2018_Neuroseeker_paper_JN: Noise1344chs.py (noise of the CMOS and 128-channel probes),
#   Noisecolormap256chs.py (saline noise and impedance), Plot256chs.py and Plot1344chs.py (traces).
#   NSP/_2019_Neuroseeker_Paper_Expanded: spike sorting, decimation, event-locked rates, t-SNE,
#   and compare_tsnes_for_nn_and_sparse.py (Supplementary Figure 4).
#   NSP/_256ch_Probe: Kilosort and template averages for Co2, Co3, Co4, CoP1, CR1, H3, St2 and T1.
# Also read, BrainDataAnalysis/Statistics/cluster_based_permutation_tests.py,
# BrainDataAnalysis/Spike_Sorting/positions_on_probe.py, Layouts/Probes/probe_imec_256channels_file.txt,
# and spike_heatmap.py of github.com/georgedimitriadis/spikesorting_tsne_guis at commit 8146ae8.
# The script that drew Figure 7B was not found. Kilosort's settings were not found either, and the
# sorted units were curated by hand in a GUI.
#
# Conventions shared by the criteria.
# (M1) Noise is the Methods' sigma = median(|signal|/0.6745) of each filtered trace over 5 seconds,
# averaged over electrodes. The Methods call the spread a standard deviation; the code computes the
# standard error over electrodes (scipy stats.sem) for every noise value. Such a spread does not
# bound a repeat on another 5 seconds, so expected noise values carry the default 10%.
# (M2) The 256-channel filter is a third-order Butterworth band-pass of 250 to 9,500 Hz, forward and
# backward (Methods). Plot256chs.py uses 500 Hz as its lower edge for display. Samples are scaled by
# 0.195 uV per bit (code).
# (M3) The non-functional electrodes of the 256-channel probe are given in the code
# (NSP/_256ch_Probe/*/All_Channels/constants.py) as amplifier channels 7, 8, 19, 28, 30, 32, 34, 94,
# 131, 137, 148, 149, 151, 162, 171 and 232, 16 in all as in the text. Channel 31 is the reference.
#
# Not made into claims. The GPU visualization (Figure 3, Supplementary Movie 1) is a display method,
# and the tissue temperature and power remarks report no measurement of the paper's own.
schema_version: 2
paper: doi:10.1101/275818
claims:
- id: fig7a-survey-18-recordings
  statement: >-
    The ultra-dense survey consists of 18 separate recordings from four penetrations, covering five
    brain regions (cortex, hippocampus, thalamus, cerebellum, striatum), with the cortex recorded in
    two orientations, parallel and perpendicular to its layers.
  source: Figure 7A and its legend; Supplementary Table 2
  quote: >-
    We conducted four separate penetrations covering five anatomically distinct brain regions and two
    different orientations (i.e., parallel and perpendicular) with respect to the laminar architecture
    of the cortex, leading to 18 separate recordings.
  expected:
  - quantity: separate recordings
    value: 18
    tolerance: 0
  - quantity: penetrations (distinct AP and ML coordinates)
    value: 4
    tolerance: 0
  - quantity: brain regions
    value: 5
    tolerance: 0
  criterion: >-
    Counts, so the tolerance is zero. The recordings are the files of Supplementary Table 2, by name
    and label. A penetration is a distinct pair of AP and ML coordinates in that table. Regions and
    orientations are read from the labels with the key in Figure 7A (Co cortex parallel to the layers,
    CoP cortex perpendicular, CR cerebellum, H hippocampus, T thalamus, St striatum). Reproduced when
    all 18 recordings are present as distinct recordings and the three counts and both orientations
    hold. Partially reproduced when some recordings are missing or duplicated but all five regions and
    both orientations are present. The region labels rest on stereotaxic coordinates and cannot be
    checked from voltages; the notes say so. The number of channels (256), the rate (20 kHz, Methods)
    and the length (30 minutes, Supplementary Table 2 legend) of each file are reported beside the
    paper's values and do not decide the outcome.
- id: fig7a-13-fold-density
  statement: >-
    The ultra-dense probe has 255 electrodes (15 x 17) in the area (100 x 102 um) that holds 20
    electrodes of the NeuroSeeker CMOS probe, a 13-fold increase in electrode density.
  source: Figure 7A and its legend; Results, Do we need all these electrodes?, paragraph 2
  quote: >-
    The 256-channel ultra-dense probe packs 255 (15 x 17) electrodes in the same area (100 x 102 μm) as
    20 electrodes from the NeuroSeeker CMOS scanning probe representing a 13-fold increase in electrode
    density.
  expected:
  - quantity: electrodes in the array, reference excluded
    value: 255
    tolerance: 0
  - quantity: ratio of electrode counts in the same area
    value: 13
    tolerance: 1.3
  criterion: >-
    From the data set's electrode map, count the electrodes without the large reference and check that
    they form 17 rows of 15. The ratio divides that count by the 20 NeuroSeeker electrodes the legend
    gives (255/20 is 12.75). The count has no tolerance; the ratio has the default 10%. Reproduced when
    both hold. The array's extent is computed from the 5 um size and 1 um separation in the text and
    reported.
- id: fig7b-adjacent-electrodes
  statement: >-
    The ultra-dense probe detects the activity of a single neuron on several adjacent electrodes,
    giving an electrical image of the neuron, as shown for two cortical neurons, one cerebellar and one
    striatal.
  source: Results, Do we need all these electrodes?, paragraph 3; Figure 7B
  quote: >-
    The data shown in Figure 7B illustrate the ability of this ultra-high-density array of electrodes to
    detect the activity from the same neuron on several adjacent electrodes thus generating a sort of
    electrical image of the neuron.
  criterion: >-
    Units are single units sorted from Co, CR and St recordings (the legend says the cortical neurons
    are from Co recordings; the other two panels are titled Cerebellum and Striatum). The text says
    which sorter was used for the chronic recordings, Kilosort followed by t-SNE; the code sorts the
    256-channel files with Kilosort on the data set's raw files, with the non-functional electrodes
    marked (M3), and curates by hand. For each unit, take the mean waveform across spikes on each
    functional electrode (legend), filtered as in M2. The trough of an electrode is the minimum of its
    mean waveform after subtracting the mean of the first 10 samples (code, compare_full_and_decimated.py).
    The paper does not say when an electrode counts as detecting the neuron. The readings are (a) the
    trough is deeper than that electrode's background noise sigma (M1, the paper's only measure of
    noise); (b) the rule of the code for a unit's relevant channels, a trough below the median of all
    electrodes' troughs by more than 0.1 times their standard deviation (positions_on_probe.py, the code
    behind the Methods' position of a unit, whose threshold the Methods leave unstated). The footprint is
    the group of such electrodes joined to the largest-amplitude electrode through neighbours in the
    grid. The paper gives no number for several; it is read as three or more, the ordinary sense of the
    word. Reproduced when at least two units from Co recordings, one from CR and one from St have a
    footprint of three or more electrodes; partially reproduced when that holds for some of the three
    regions. Open in the paper, and to be recorded as deviations, are Kilosort's version and settings,
    the manual curation, which recordings and which units were drawn, and the number of spikes averaged.
    The fraction of all single units that meet the rule is reported per recording, with the same measure
    on averages at random times as its null.
- id: fig7b-example-peaks
  statement: >-
    The four example neurons have mean waveforms with amplitudes on their largest channel of 115 uV and
    115 uV (cortex), 155 uV (cerebellum) and 70 uV (striatum).
  source: Figure 7B, values printed on the panels, and the end of the legend
  quote: >-
    The amplitude of the mean waveform on the largest channel, corresponding to the max color value, is
    given as the 'peak'.
  expected:
  - quantity: peak, Cortex 1
    value: 115
    tolerance: 11.5
    unit: uV
  - quantity: peak, Cortex 2
    value: 115
    tolerance: 11.5
    unit: uV
  - quantity: peak, Cerebellum
    value: 155
    tolerance: 15.5
    unit: uV
  - quantity: peak, Striatum
    value: 70
    tolerance: 7
    unit: uV
  depends_on:
  - fig7b-adjacent-electrodes
  criterion: >-
    The four values are printed only on the panels. The units are those of fig7b-adjacent-electrodes.
    Because many units may share an amplitude, a match also needs the place of the peak. Read from the
    panels, on the grid of 15 columns and 17 rows counted from the panel's top left, the peak electrode
    is near column 13, row 3 (Cortex 1, with a second maximum near column 8, row 13), column 12, row 7
    (Cortex 2), column 3, row 12 (Cerebellum) and column 7, row 12 (Striatum), each good to about two
    electrodes. The legend does not say which way up the panels are, so the four mirror images of the
    grid are allowed, the same one for all panels. Amplitude is open, with two readings, (a) the peak to
    peak of the mean waveform (peaktopeak in spike_heatmap.py, a window of 40 samples in the code, and
    the PPA of the Methods) and (b) the depth of the trough from baseline. Which spikes were averaged
    and the filter used for the figure are open too; M2 is the main choice and the unfiltered mean a
    variant. Reproduced when, under one reading, each panel has a unit from its region with the
    amplitude within 10% and the peak within two electrodes of the place given; partially reproduced
    when that holds for one to three panels. A failure to find a unit can come from the sorting, and
    the notes say so.
- id: suppfig5-impedance
  statement: >-
    The electrodes of the ultra-dense probe have an impedance of 790 +/- 100 kOhm at 1 kHz, and 16 of
    the 255 are non-functional, with an impedance above 2 MOhm.
  source: >-
    Results, Do we need all these electrodes?, paragraph 2; Supplementary Figure 5, left
  quote: >-
    the probe electrodes have a low impedance value at 1 kHz of 790 ± 100 kΩ. Note that 16 of the 255
    electrodes are non-functional because their impedance value at 1kHz is higher than 2 MΩ.
  expected:
  - quantity: impedance magnitude at 1 kHz, functional electrodes
    value: 790
    tolerance: 100
    unit: kOhm
  - quantity: electrodes above 2 MOhm
    value: 16
    tolerance: 0
  criterion: >-
    Needs the per-electrode impedance measured in saline with the RHD2000 chip at 1 kHz (Methods,
    Impedance measurements). The mean is over the 239 electrodes at or below 2 MOhm; the text does not
    say outright that the 16 others are left out of it, and the mean over all 255 is the second reading.
    The tolerance of the mean is the paper's own spread. The count is exact. The electrodes above 2 MOhm
    are compared with the list in M3.
- id: ultradense-noise-saline
  statement: >-
    The noise of the functional electrodes of the ultra-dense probe in saline is 5.09 +/- 0.03 uV.
  source: >-
    Results, Do we need all these electrodes?, paragraph 2; Supplementary Figure 5, right
  quote: >-
    The noise magnitude computed in saline for the functional electrodes is 5.09 ± 0.03 μV.
  expected:
    quantity: mean noise in saline over functional electrodes
    value: 5.09
    tolerance: 0.509
    unit: uV
  criterion: >-
    Needs the recording in saline (amplifier2017-02-07T18_12_22 in Noisecolormap256chs.py). Noise as in
    M1 with the filter of M2, over the 239 functional electrodes (M3). The Methods use 5 seconds and do
    not say which; the code computes the noise over the first 3,000,000 samples (2.5 minutes) and
    averages over all 256 channels, and its result is shown as a variant. The outcome is judged on the
    Methods' 5 seconds, taken at the start and at nine tenths of those 2.5 minutes (the stretch the code
    plots); reproduced when both are within tolerance. Recordings in the brain are no substitute.
- id: noise-active-groups
  statement: >-
    With the external reference, the noise of the 212 AP electrodes of groups G1 and G2 is 10.2 uV with
    2 groups powered and 12.0 uV with all 12 powered.
  source: Results, Acute recordings, paragraph 2
  quote: >-
    The noise level for the 212 electrodes using the external reference (a screw in the animal’s skull),
    with 2 groups and 12 groups powered, is 10.2 ± 0.1 μV and 12.0 ± 0.1 μV, respectively.
  data: elsewhere
  where: >-
    Kampff Lab, CMOS scanning probe datasets, http://www.kampff-lab.org/cmos-scanning/ (404 on
    2026-12-22; Internet Archive copy of 2020-02-01 links Google Drive folder
    1wsrT5e6lV4uCLWPWtazVD20dvoavmb05)
  expected:
  - quantity: mean noise, 2 groups powered
    value: 10.2
    tolerance: 1.02
    unit: uV
  - quantity: mean noise, 12 groups powered
    value: 12.0
    tolerance: 1.2
    unit: uV
  criterion: >-
    Files 18_18_41.bin (2 groups, external) and 18_40_36.bin (12 groups, external) of Supplementary
    Table 1. Signals band-passed 500 to 3,500 Hz with the median across each group's recording
    electrodes subtracted, as the Methods do for the external reference; the paper does not say whether
    the files online already have this processing, which is checked first. Noise as in M1 over the 212 AP
    electrodes listed in Noise1344chs.py, over the 5 seconds that start at seven tenths of the file (code).
    Reproduced when both values are within tolerance and the 12-group value is the higher.
- id: noise-reference-type
  statement: >-
    In the brain the noise over 1012 AP electrodes is similar with the external (11.7 uV) and the
    internal reference (12.5 uV).
  source: Results, Acute recordings, paragraph 3
  quote: >-
    The measured noise using the external (skull screw) and internal reference is 11.7 ± 0.1 μV and
    12.5 ± 0.1 μV, respectively. The noise magnitude computed across these datasets revealed no
    significant variability.
  data: elsewhere
  where: >-
    Kampff Lab, CMOS scanning probe datasets, http://www.kampff-lab.org/cmos-scanning/ (404 on
    2026-12-22; Internet Archive copy of 2020-02-01 links Google Drive folder
    1wsrT5e6lV4uCLWPWtazVD20dvoavmb05)
  expected:
  - quantity: mean noise, external reference
    value: 11.7
    tolerance: 1.17
    unit: uV
  - quantity: mean noise, internal reference
    value: 12.5
    tolerance: 1.25
    unit: uV
  criterion: >-
    Files 18_26_30.bin (external) and 17_58_26.bin (internal), 10 groups on (code; Supplementary Table 1).
    Band-pass 500 to 3,500 Hz, group median subtracted for the external reference only (Methods). Noise
    as in M1 over the 1012 AP electrodes in the brain listed in Noise1344chs.py, over the 5 seconds from
    seven tenths of the file (code). The paper says no significant variability but names no test, and
    the code has none, so the outcome rests on the two values alone; the difference between them is
    reported, and no test is supplied in the paper's name.
- id: noise-saline-cmos-vs-passive
  statement: >-
    In saline the CMOS probe is noisier than a passive 128-channel probe with the same electrodes
    (9.4 against 2.69 uV).
  source: Results, Acute recordings, paragraph 3
  quote: >-
    The measured noise in saline while powering the same 1012 channels was 9.4 ± 0.1 μV. ... The noise
    value calculated with the 128-channel probe in saline, on data sets filtered with a high pass of 500
    Hz, was 2.69 ± 0.02 μV
  expected:
  - quantity: mean noise in saline, CMOS probe
    value: 9.4
    tolerance: 0.94
    unit: uV
  - quantity: mean noise in saline, passive 128-channel probe
    value: 2.69
    tolerance: 0.269
    unit: uV
  criterion: >-
    Needs two saline recordings, for which the paper names no deposit (Supplementary Table 1 lists acute
    recordings in the brain only). In the code they are probe1110_20_21_07 (CMOS, 12 groups, external
    reference) and noise128ch_saaline2017-11-20T10_34_45. CMOS noise as in noise-reference-type. The
    128-channel noise uses a third-order Butterworth band-pass from 500 Hz to 95% of the Nyquist
    frequency, forward and backward, on the first 100,000 samples at 30 kHz, all 128 channels (code).
    Reproduced when both values are within tolerance.
- id: noise-in-vivo-similar
  statement: >-
    In the brain the noise of the CMOS probe is close to that of the passive 128-channel probe (11.7
    against 10.4 uV), although they differ widely in saline.
  source: Results, Acute recordings, paragraph 3
  quote: >-
    Despite the difference in saline (9.4 vs 2.7 μV) the noise difference in vivo was small (11.7 vs 10.4
    μV) between the CMOS-based probe and the passive 128-channel probe, highlighting the dominance of
    “biological” noise for in vivo extracellular recordings.
  data: elsewhere
  where: >-
    CMOS probe, Kampff Lab, http://www.kampff-lab.org/cmos-scanning/ (404 on 2026-12-22; Internet Archive
    copy of 2020-02-01 links Google Drive folder 1wsrT5e6lV4uCLWPWtazVD20dvoavmb05). Passive probe,
    http://www.kampff-lab.org/validating-electrodes/ (404 on 2026-12-22), the data of Neto et al. 2016,
    whose CRCNS deposit is spe-2, doi:10.6080/K0CC0XW0
  expected:
  - quantity: mean noise in vivo, CMOS probe, external reference
    value: 11.7
    tolerance: 1.17
    unit: uV
  - quantity: mean noise in vivo, passive 128-channel probe
    value: 10.4
    tolerance: 1.04
    unit: uV
  criterion: >-
    CMOS noise as in noise-reference-type, external reference. Passive probe, the recording
    amplifier2015-08-28T20_15_45 (text prints amplifier2015-08-28T20_15_45 with a garbled hyphen),
    filtered and measured as in noise-saline-cmos-vs-passive. The paper gives no test for small. It sets
    the difference in the brain (1.3 uV) against that in saline (6.7 uV), so the claim is reproduced when
    both values are within tolerance and their difference is below the 6.7 uV the paper reports in
    saline. The bands differ, 500 to 3,500 Hz for the CMOS probe and from 500 Hz upward for the passive
    one; the passive probe at 500 to 3,500 Hz is shown as a variant.
- id: fig1-spikes-three-regions
  statement: >-
    One CMOS probe records spiking of multiple neurons simultaneously in cortex, hippocampus and
    thalamus of an anesthetized rat.
  source: Figure 1A and 1C; Results, Acute recordings, paragraph 1; Supplementary Figure 1
  quote: >-
    The presence of fast voltage deflections in several traces reveals that the spiking activity of
    multiple neurons has been detected.
  data: elsewhere
  where: >-
    Kampff Lab, CMOS scanning probe datasets, http://www.kampff-lab.org/cmos-scanning/ (404 on
    2026-12-22; Internet Archive copy of 2020-02-01 links Google Drive folder
    1wsrT5e6lV4uCLWPWtazVD20dvoavmb05)
  criterion: >-
    File 18_26_30.bin, 10 groups on, 1060 AP electrodes, processed as in noise-active-groups. The paper
    shows this by eye and gives no detection rule or count. Regions are the groups' labels in Figure 1B.
    Reproduced when the filtered traces of the groups in each of the three regions, plotted as in Figure
    1C, show spikes of more than one waveform shape on several electrodes; the number of electrodes with
    events beyond multiples of sigma (M1) is reported for a range of multiples, since the paper sets none.
- id: probe-recovery-four-of-five
  statement: Four of five chronically implanted probes were removed intact after the experiment.
  source: Results, Chronic recordings, paragraph 1
  quote: >-
    We have managed to successfully remove four out of five chronically implanted probes (two dummy and
    two fully functional).
  expected:
    quantity: probes removed intact, of five
    value: 4
    tolerance: 0
  criterion: >-
    A surgical count with no recording behind it. It can be checked only against a log of implantations
    and removals.
- id: table1-units-per-session
  statement: >-
    Across six sessions in three freely moving rats, all recorded with the same probe, spike sorting
    gave between 831 and 1389 units per session, more than 1000 in four of them.
  source: Table 1; Results, Chronic recordings, paragraph 3; Figure 2C
  quote: >-
    The number of detected templates (most of them single units) ranged between 1389 and 831. ... The data
    show that the probe proved to be a robust recording device, able to detect over 1000 units
    simultaneously
  expected:
  - quantity: total units, Animal 1 day 3
    value: 1113
    tolerance: 111.3
  - quantity: total units, Animal 1 day 7
    value: 831
    tolerance: 83.1
  - quantity: total units, Animal 1 day 10
    value: 848
    tolerance: 84.8
  - quantity: total units, Animal 2 day 3
    value: 1172
    tolerance: 117.2
  - quantity: total units, Animal 2 day 10
    value: 1147
    tolerance: 114.7
  - quantity: total units, Animal 3 day 7
    value: 1389
    tolerance: 138.9
  criterion: >-
    Kilosort, then curation with t-SNE into single and multi units (Results, Chronic recordings,
    paragraph 3), on AP signals band-passed 500 to 3,500 Hz (Methods). Units are single plus multi units.
    Reproduced when all six totals are within tolerance. Single units are 846, 750, 528, 643, 711 and 513
    in the same order; they are the majority in every session but Animal 3's, which bears on the words
    most of them single units. Kilosort's settings and the rule separating single from multi units are
    not in the paper; the curation was by hand. In Figure 2C the bar for Animal 1 day 10 stands slightly
    below the table's total; the table is followed.
- id: chronic-stability-10-days
  statement: >-
    The number of units does not deteriorate over 10 days of implantation more than with other silicon
    probes (Animal 1, 1113 units on day 3 and 848 on day 10; Animal 2, 1172 and 1147).
  source: Results, Chronic recordings, paragraph 3; Figure 2B and 2C; Table 1; Discussion, paragraph 2
  quote: >-
    able to detect over 1000 units simultaneously while not showing a worse deterioration of its capacity
    compared to any other silicon probe over extended periods of recording.
  depends_on:
  - table1-units-per-session
  expected:
  - quantity: total units on day 10 over day 3, Animal 1
    value: 0.76
    tolerance: 0.076
  - quantity: total units on day 10 over day 3, Animal 2
    value: 0.98
    tolerance: 0.098
  criterion: >-
    The ratios are computed here from Table 1 (848/1113 and 1147/1172). The paper gives no test, no
    comparison data and no citation for the other silicon probes, so that part of the claim cannot be
    judged; the outcome rests on the two ratios.
- id: probe-reuse-same-quality
  statement: >-
    A probe removed from one animal and implanted in another gives recordings of the same quality as a
    new probe, judged by the number of units recovered.
  source: Results, Chronic recordings, paragraph 2; Figure 2C
  quote: >-
    demonstrate the robustness of the recordings over time and our ability to remove the probe from one
    animal, implant it in another, and still get recordings of the same quality as a new probe, evidenced
    by the number of single units we could recover.
  depends_on:
  - table1-units-per-session
  criterion: >-
    Animals 1, 2 and 3 were implanted in that order with the same probe. The paper gives no test. Its
    evidence is the number of single units, compared on the same day after surgery, Animal 1 against
    Animal 2 on day 3 (846 and 643) and day 10 (528 and 711), and Animal 1 against Animal 3 on day 7 (750
    and 513). The text says single units, while the summary in the same paragraph counts all templates
    (1113 and 1172, 848 and 1147, 831 and 1389). The two readings are single units and total units.
    Reproduced when, under one reading, the counts of the later animals are not consistently lower than
    the first animal's on the same days. In the third animal the bottom two groups of the probe were off.
- id: spike-rate-per-session
  statement: >-
    Each freely moving session gives between 3.3 and 8 million spikes per hour of recording.
  source: Results, Chronic recordings, paragraph 2; Table 1
  quote: >-
    Each session generated between 3.3M and 8M spikes per hour of recording.
  depends_on:
  - table1-units-per-session
  expected:
  - quantity: lowest spikes per hour over the six sessions
    value: 3.3
    tolerance: 0.33
    unit: million per hour
  - quantity: highest spikes per hour over the six sessions
    value: 8
    tolerance: 0.8
    unit: million per hour
  criterion: >-
    Sorted spikes divided by recording time, per session. Reproduced when every session lies within the
    range widened by 10% of each bound (2.97 to 8.8 million). Table 1 gives 8,521,378 for Animal 3, above
    the text's 8M but inside the widened range.
- id: spike-spread-40-electrodes
  statement: >-
    Spikes on the CMOS probe appear on groups of 10 to 50 adjacent electrodes, most of them on at least
    40.
  source: Results, Chronic recordings, paragraph 2
  quote: >-
    Spikes were represented on groups of adjacent electrodes that ranged in size between 10 and 50 with
    most of the spikes showing on at least 40 electrodes
  depends_on:
  - table1-units-per-session
  criterion: >-
    The rule for counting an electrode as showing a spike is not in the paper, which points to Raducanu
    et al. 2017 for detail. The readings are the Methods' rule for a unit's position (electrodes whose
    peak to peak amplitude at the template's centre is over a threshold, value not given) with the code's
    threshold (positions_on_probe.py, trough below the median over electrodes by more than 0.1 standard
    deviations), and the noise of M1 as the threshold. Reproduced when, under one reading, more than half
    of the spikes are on 40 or more adjacent electrodes and the group sizes lie between 9 and 55.
- id: fig4-poke-clusters
  statement: >-
    Average firing rates around exploratory nose pokes differ from those around random times, in clusters
    over neurons and time that are significant in each of three rats.
  source: Results, Global view of salient events, paragraph 1; Figure 4, third column
  quote: >-
    A non-parametric statistical test (Maris and Oostenveld, 2007) between the poke and random firing
    rates reveals clusters over space and time that show a significant Monte-Carlo p-value (Figure 4, 3rd
    column).
  statistics:
  - about: poke against random events, clusters over neurons and time
    test: cluster-based non-parametric permutation test (Maris and Oostenveld, 2007)
    p: 0.05
    p_relation: "<"
    corrected: cluster-based permutation
    n: 83, 96 and 100 pokes in Animals 1, 2 and 3, each with as many random times
  depends_on:
  - table1-units-per-session
  criterion: >-
    Spikes counted in 8.3 ms bins, averaged with a window of 30 bins (250 ms), 32 windows on each side of
    each event (8 s), neurons ordered by depth (Methods; Figure 4 legend). A cluster test on trials,
    pokes against as many random times, sample-level t-test at alpha 0.05, minimum cluster size 5 points,
    Monte-Carlo alpha 0.05 (Methods). Reproduced when at least one cluster has p below 0.05 in each
    animal; partially reproduced for one or two animals. The Methods and legend say the t-test is
    one-sided, while the text describes rates that increase and decrease; the direction is not stated.
    The readings are one-sided for increases, one-sided for decreases, and both. The code
    (cluster_based_permutation_tests.py) uses a two-sided Welch t-test and sums p-values as the cluster
    statistic, and the scripts use 1000 or 5000 permutations and, for Animals 2 and 3, a sample alpha of
    0.02; its version is a variant.
- id: fig4-poke-time-and-regions
  statement: >-
    The significant clusters around pokes span most of the recorded regions and fall mainly between 1 s
    before and 6 s after the poke.
  source: Results, Global view of salient events, paragraph 1; Figure 4, third column
  quote: >-
    These span most of the targeted regions and seem to mainly focus in time from 1 second before the poke
    to up until 6 seconds after.
  depends_on:
  - fig4-poke-clusters
  criterion: >-
    From the significant clusters of fig4-poke-clusters. The regions are those drawn in Figure 4 (cortex,
    CA1, CA3, LPMR or LDVL, Po, VPM, ZI), assigned by a unit's depth. Reproduced when, in each animal,
    more than half of the regions hold a significant point and more than half of the significant points
    lie between -1 and 6 s; partially reproduced when one of the two holds or not in every animal. More
    than half is the plain sense of most and mainly; the paper gives no number. The window is 7 of 16 s,
    so 44% of points would fall in it by chance, which is reported beside the result.
- id: fig4-order-across-animals
  statement: >-
    Around pokes, neurons in different areas raise or lower their firing in an order of succession that
    seems to hold across the three animals.
  source: Results, Global view of salient events, paragraph 1; Figure 4, first column
  quote: >-
    with neurons located in different functional areas increasing and/or decreasing their firing rates
    with an order of succession that seems to hold over animals (given our sample size of three).
  depends_on:
  - fig4-poke-clusters
  criterion: >-
    The paper judges the order by eye on the depth-sorted, range-normalised average rates of Figure 4 and
    gives no measure of a region's time of change, no comparison between animals and no test; the code
    has none. The readings of a region's time are the time of the largest change of its mean normalised
    rate, and the time of its first significant cluster (fig4-poke-clusters). The order of the regions
    shared by the animals is compared under both. Reproduced when the order is the same in all three
    animals under both readings, partially reproduced when it is under one or in two animals.
- id: fig5-density-16-fold-loss
  statement: >-
    Lowering the electrode density by a factor of 16 reduces the number of all units by a factor of more
    than 6 and of single units by more than 10.
  source: Results, Density of local information correlates with electrode density; Figure 5; Table 2
  quote: >-
    Figure 5 shows that a reduction of density by a factor of 16 resulted in the reduction of all units
    detected by a factor of more than 6 and of the single units by a factor of more than 10.
  depends_on:
  - table1-units-per-session
  criterion: >-
    Day 10 of Animals 1 and 2 and day 7 of Animal 3, sorted again after keeping one electrode in 16
    (Sparse 4 shanks) (Results). The paper does not say how the factors combine the animals. The readings
    are (a) the sum over the three animals, which in Table 2 gives 3384/495 (6.8) for all units and
    1752/93 (18.8) for single units; (b) the mean of the three animals' factors (7.1 and 20.2); (c) each
    animal, which in Table 2 gives 5.7, 5.6 and 9.9 for all units, so that the paper's own table does not
    support more than 6 in Animals 1 and 2. Reproduced when, under one reading, the factor exceeds 6 for
    all units and 10 for single units. Which electrodes were kept is drawn in Figure 6B and set in the
    code (NSP/_2019_Neuroseeker_Paper_Expanded, NeuropixelSim/Sparce).
- id: table2-density-losses
  statement: >-
    At both reduced densities fewer units are found than with the full probe. Sparse long keeps 0.71,
    0.64 and 0.62 of all units and 0.47, 0.52 and 0.47 of single units in Animals 1, 2 and 3; Sparse 4
    shanks keeps 0.18, 0.18 and 0.10 and 0.06, 0.06 and 0.04.
  source: Table 2; Figure 5; Results, Density of local information correlates with electrode density
  quote: >-
    The reduced electrode density significantly diminished the quality of the local information gained
    defined by the number of total units recorded and by the number of single units extracted.
  depends_on:
  - table1-units-per-session
  expected:
  - quantity: Sparse long, share of total units, Animal 1
    value: 0.71
    tolerance: 0.071
  - quantity: Sparse long, share of total units, Animal 2
    value: 0.64
    tolerance: 0.064
  - quantity: Sparse long, share of total units, Animal 3
    value: 0.62
    tolerance: 0.062
  - quantity: Sparse long, share of single units, Animal 1
    value: 0.47
    tolerance: 0.047
  - quantity: Sparse long, share of single units, Animal 2
    value: 0.52
    tolerance: 0.052
  - quantity: Sparse long, share of single units, Animal 3
    value: 0.47
    tolerance: 0.047
  - quantity: Sparse 4 shanks, share of total units, Animal 1
    value: 0.18
    tolerance: 0.018
  - quantity: Sparse 4 shanks, share of total units, Animal 2
    value: 0.18
    tolerance: 0.018
  - quantity: Sparse 4 shanks, share of total units, Animal 3
    value: 0.10
    tolerance: 0.01
  - quantity: Sparse 4 shanks, share of single units, Animal 1
    value: 0.06
    tolerance: 0.006
  - quantity: Sparse 4 shanks, share of single units, Animal 2
    value: 0.06
    tolerance: 0.006
  - quantity: Sparse 4 shanks, share of single units, Animal 3
    value: 0.04
    tolerance: 0.004
  criterion: >-
    Sessions and sorting as in fig5-density-16-fold-loss. Reproduced when all twelve shares are within
    tolerance; partially reproduced when every share is below 1 and falls further at the lower density,
    but some lie outside it. The paper says significantly but names no test. The paper disagrees with
    itself on Sparse long, a reduction by 4 in the Results and by 8 in the legend of Figure 5; the two
    are the readings, and the electrodes kept in the code (NeuropixelSim/Long) decide between them. Multi
    units do not always fall (Animal 1, 320 to 354 at Sparse long).
- id: fig6b-self-similar-regions
  statement: >-
    In a t-SNE embedding of the firing rates of all neurons, a large share of the 100 ms vectors gathers
    in self-similar regions with the full probe, and this structure is lost at 16 times lower density, in
    all three animals.
  source: >-
    Figure 6B; Results, Detailed spiking activity over many regions correlates with patterns of complex
    behaviour, paragraph 3; Supplementary Figures 2B and 3B
  quote: >-
    In the case of the NeuroSeeker probe, a large percentage of the firing rate vectors aggregated in self
    similar regions. In contrast, the Sparse 4 shanks embedding, shows that a drop in single neuron
    spiking information makes it impossible to differentiate between unique brain states in an
    unsupervised learning fashion.
  depends_on:
  - fig5-density-16-fold-loss
  criterion: >-
    Average rates per 100 ms (12 frames), PCA, top 40 components, t-SNE with perplexity 100, theta 0.3,
    eta 200, exaggeration 12 and 6000 iterations (Methods; the code's folder names say 10,000 for Animal
    2). The paper judges the embeddings by eye and gives no measure of the share of vectors in self-similar
    regions. The one clustering rule it states for a t-SNE embedding is DBSCAN with epsilon 0.025 and 40
    minimum samples, given for the video; applied here it gives the share of points in clusters.
    Reproduced when that share is higher for the full probe than for Sparse 4 shanks in all three animals,
    partially reproduced for one or two. That the rule is carried over from the video is an assumption to
    record, and the embeddings are shown so that the outcome can be judged as the paper did.
- id: fig6c-six-of-72-clusters
  statement: >-
    In Animal 2, 6 of 72 behavioural clusters map onto localised patterns in the embedding of firing rates
    from the full probe, while 66 have no obvious counterpart; at 16 times lower density the 6 are
    dispersed.
  source: >-
    Figure 6C; Results, Detailed spiking activity over many regions correlates with patterns of complex
    behaviour, paragraph 5
  quote: >-
    For Animal 2 out of the 72 behavioural clusters defined, 66 had no obvious correspondence to sub
    regions in the brain activity embedding (example of that is the blue cluster in Figure 6C). On the
    other hand, 6 of them showed a very localised pattern on the NeuroSeeker brain activity embedding
  depends_on:
  - fig6b-self-similar-regions
  expected:
  - quantity: behavioural clusters, Animal 2
    value: 72
    tolerance: 7.2
  - quantity: behavioural clusters with a localised pattern, full probe
    value: 6
    tolerance: 0.6
  criterion: >-
    Behavioural clusters from the video, cropped to 250 x 250 pixels, 12 frames averaged, 80 x 80 pixels,
    greyscale, top 100 principal components, the same t-SNE settings, then DBSCAN with epsilon 0.025 and 40
    minimum samples (Methods). The paper gives no rule for localised, which was judged by eye. The readings
    are the ratio of suppfig4-cluster-spread below 0.5, and below 0.54, the two cut-offs in
    compare_tsnes_for_nn_and_sparse.py. Reproduced when both counts are within tolerance under one reading
    and the localised clusters are above that cut-off at Sparse 4 shanks.
- id: suppfig4-cluster-spread
  statement: >-
    Points of the firing-rate embedding that belong to one behavioural cluster lie closer together with
    the full probe than at 16 times lower density, in each of the three animals.
  source: >-
    Supplementary Figure 4; Results, Detailed spiking activity over many regions correlates with patterns
    of complex behaviour, paragraph 7
  quote: >-
    the groups of points of the firing rate t-SNE corresponding to the behavioural clusters show a smaller
    average spread in the NeuroSeeker recordings vs. the Sparse 4 shanks ones.
  depends_on:
  - fig6b-self-similar-regions
  criterion: >-
    For each behavioural cluster, the mean Euclidean distance between its points in the firing-rate
    embedding divided by the mean distance between 20,000 randomly selected points of that embedding
    (Methods; the code averages all pairs, self-pairs included, and leaves out DBSCAN's noise points).
    The Methods summarise the ratios by their mean with 95% intervals from 10,000 resamplings; the figure
    and the code draw a box plot with the median and notches from 10,000 bootstraps. The readings are the
    mean and the median. Reproduced when the full probe has the lower value in all three animals under
    both, partially reproduced when it does in one or two animals or under one reading. The paper gives
    no test between densities. The medians read from the figure are about 0.69 and 0.75 (Animal 1), 0.82
    and 0.89 (Animal 2) and 0.52 and 0.73 (Animal 3), full probe first; they are given for comparison and
    do not decide the outcome.
- id: pca-variance-explained
  statement: >-
    The top 40 principal components of the firing rates explain less variance with the full probe (13%)
    than at 16 times lower density (33%) in Animal 2, with similar values in the other two animals.
  source: Methods, Analysis, t-SNE embeddings of the firing rates
  quote: >-
    kept the top 40 principal components (in Animal 2 for example this described 13% of the NeuroSeeker’s
    data variance and 33% of the Sparse 4 shank’s one with similar percentages for the other two animals).
  depends_on:
  - fig5-density-16-fold-loss
  expected:
  - quantity: variance explained by 40 components, full probe, Animal 2
    value: 13
    tolerance: 1.3
    unit: percent
  - quantity: variance explained by 40 components, Sparse 4 shanks, Animal 2
    value: 33
    tolerance: 3.3
    unit: percent
  criterion: >-
    PCA of the average rates per 100 ms of all neurons (Methods). The Methods call the matrix number of
    electrodes by number of windows, while the Results speak of the firing rates of all neurons; neurons
    are the main reading and electrodes the other. The Methods do not say whether rates were scaled
    before the PCA, so centred only and scaled to unit variance are both run. Reproduced when both values
    are within tolerance under one combination; the other animals are reported.
E
python tools/claims_check.py claims/dimitriadis-2018.yaml paper/10.1101-275818.txt; grep -n "—\|\brather\b" claims/dimitriadis-2018.yaml; python - <<'E'
import yaml;d=yaml.safe_load(open('claims/dimitriadis-2018.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')]);from collections import Counter;print(Counter(c.get('data','dataset') for c in d))
E
cd $TMPDIR/api; R=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7/ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded
for a in 47p2/NeuropixelSim/Long 47p2/NeuropixelSim/Sparce; do curl -s $R/_$a/spikesort_and_timelock_analysis.py | sed -n 1,75p | cut -c1-170; echo =====; curl -s $R/_$a/tsne_spike_vectors.py | grep -n -i 'pca\|scale\|iter\|perplex' ; done
cd ~/work/encore-registry/encore-registry; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The quote checker passes. Two criteria cite code details I haven't confirmed yet: the PCA matrix and which electrodes were kept when decimating. I'm checking those before finishing.

**Agent calls Bash**

```bash
cd $TMPDIR/api; R=https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7
S=ExperimentSpecificCode/_2018_2019_Neuroseeker_Paper/_2019_Neuroseeker_Paper_Expanded
curl -s $R/$S/_47p2/NeuropixelSim/Long/tsne_spike_vectors.py | sed -n 45,100p
curl -s $R/$S/_47p2/constants_47p2.py | cut -c1-200 | head -60
grep -i 'sparce\|decimat\|neuropixelsim\|simulat' paths
for f in $(grep -i 'decimat\|simulat\|sparce.*prb\|sparse' paths | grep -v _256ch | grep '\.' | head -8); do echo "== $f"; curl -s $R/$f | cut -c1-170 | head -50; done
curl -s $R/$S/_47p2/NeuropixelSim/Sparce/spikesort_and_timelock_analysis.py | grep -n 'prb\|channel'
curl -s $R/$S/_47p2/NeuropixelSim/Long/spikesort_and_timelock_analysis.py | grep -n 'prb\|channel'
```

```
tsne_folder_base = join(results_folder, 'Tsnes', 'SpikingVectors')

events_folder = join(data_folder, "events")
event_dataframes = ns_funcs.load_events_dataframes(events_folder, sync_funcs.event_types)


spike_rates_per_video_frame_filename = join(kilosort_folder, 'firing_rate_with_video_frame_window.npy')
spike_rates_per_video_frame = np.load(spike_rates_per_video_frame_filename)


dlc_folder = join(analysis_folder, 'Deeplabcut')
dlc_project_folder = join(dlc_folder, 'projects', 'V1--2019-06-30')
video_file = join(dlc_folder, 'BonsaiCroping', 'Full_video.avi')
body_positions = np.load(join(dlc_project_folder, 'post_processing', 'body_positions.npy'))
speeds = np.load(join(dlc_project_folder, 'post_processing', 'speeds.npy'))

template_info = pd.read_pickle(join(kilosort_folder, 'template_info.df'))

time_to_bin = 0.1
frames_to_bin = time_to_bin * 120
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import sys
p=sys.argv[1];s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""Which electrodes were kept is drawn in Figure 6B and set in the
    code (NSP/_2019_Neuroseeker_Paper_Expanded, NeuropixelSim/Sparce).""","""Which electrodes were kept is open. The text
    describes four shanks of 10 mm, Figure 6B only sketches the pattern, and the code read (NSP,
    NeuropixelSim/Sparce) does not list the channels. The readings are the pattern sketched in Figure 6B
    and a regular choice of one electrode in 16 along the shank.""")
r("""the two
    are the readings, and the electrodes kept in the code (NeuropixelSim/Long) decide between them. Multi""","""both
    are run as readings, since the code read (NeuropixelSim/Long) does not list the electrodes kept. Multi""")
r("""    2). The paper judges""","""    2, and mark for each neuron and window only whether it fired, where the Methods use average rates; that
    is a variant). The paper judges""")
r("""neurons
    are the main reading and electrodes the other. The Methods do not say whether rates were scaled
    before the PCA, so centred only and scaled to unit variance are both run. Reproduced when both values
    are within tolerance under one combination; the other animals are reported.""","""the
    code settles it as neurons by windows, centred and not scaled (tsne_spike_vectors.py). The code first
    turns each neuron's rate in a window into 1 or 0 for fired or not, where the Methods use average
    rates; the Methods give the main result and the code's version is a variant. Reproduced when both
    values are within tolerance; the other animals are reported.""")
r("""amplifier2015-08-28T20_15_45 (text prints amplifier2015-08-28T20_15_45 with a garbled hyphen),
    filtered""","""amplifier2015-08-28T20_15_45 (named in the text and in Noise1344chs.py), filtered""")
r("""the scripts use 1000 or 5000 permutations and, for Animals 2 and 3, a sample alpha of
    0.02; its version is a variant.""","""the scripts for non-trial pokes use 5000 permutations and minimum size 4 for Animal
    1, and 1000 permutations and a sample alpha of 0.02 for Animals 2 and 3; its version is a variant. The
    number of permutations is not in the Methods; 1000 is used, and it cannot decide a clear result.""")
open(p,'w').write(s)
E
python $TMPDIR/fix.py claims/dimitriadis-2018.yaml && python tools/claims_check.py claims/dimitriadis-2018.yaml paper/10.1101-275818.txt; grep -n "—\|–\|\brather\b" claims/dimitriadis-2018.yaml; git status --short claims; awk 'length>112' claims/dimitriadis-2018.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/dimitriadis-2018.yaml` with 26 claims, and `tools/claims_check.py` reports 0 problems. Only 4 of the claims look testable on hdr-1. I did not open any of the dataset's data or files.

**Text read**
- I read the bioRxiv preprint version posted March 24, 2020: main text, Methods, legends, Tables 1 and 2, and the supplement (Figures 1 to 5, Tables 1 to 3).
- I opened PDF pages only to read figure panels.
- The paper itself links only Bonsai. I read the authors' `themeaningofbrain` repository at commit f138cf5, which the dataset's description links, plus one helper file from `spikesorting_tsne_guis`.

**Counts**

| | Claims |
|---|---|
| With quotes | 26 |
| With statistics (`fig4-poke-clusters`) | 1 |
| With expected values | 16 |
| With criteria | 26 |

**Where the data are**
- **hdr-1 (4 claims):** the description matches only the ultra-dense survey: the 18 recordings, the 13-fold density, and the two Figure 7B claims.
- **Elsewhere (4 claims):** these use the acute NeuroSeeker recordings. The lab page the paper cites now returns 404; an archived copy links a Google Drive folder, which I did not open.
- **No deposit named (18 claims):** these cover the chronic recordings, video, probe removal, saline noise and impedance.

**Open details and the readings named**
- **Figure 7B, adjacent electrodes:** the paper gives no rule for when an electrode detects a neuron. Readings are the noise level, or the code's 0.1 SD rule. "Several" is read as three or more.
- **Figure 7B, peaks:** readings are peak to peak, or trough depth. Panel orientation is open, so mirror images are allowed. Kilosort settings, manual curation and the chosen units are not given.
- **Impedance:** the mean is over functional electrodes, or all 255.
- **Saline noise, ultra-dense probe:** which 5 seconds is not stated, so two stretches are named.
- **Spike spread:** readings are the code's threshold, or the noise level.
- **Probe reuse:** readings are single units, or total units.
- **Poke clusters:** the direction of the one-sided test is not stated, so increases, decreases and both are named.
- **Order across animals:** readings are the time of largest change, or of the first significant cluster.
- **16-fold density loss:** factors are summed, averaged, or taken per animal. The electrodes kept are also open.
- **Sparse long density:** the paper gives a reduction of 4 in the text and 8 in the Figure 5 legend, so both are run.
- **Self-similar regions:** no measure is given. The video's DBSCAN rule is carried over, as an assumption to record.
- **Localised clusters:** readings are the code's cut-offs of 0.5 and 0.54.
- **Cluster spread:** readings are the mean, or the median.

**Problems in the paper**
- Table 2 gives a loss of all units of 5.7 and 5.6 in Animals 1 and 2, below the "more than 6" in the text.
- Table 1 has 8.5 million spikes per hour for Animal 3, above the stated 8 million.
- The Methods call the noise spread a standard deviation, but the code computes a standard error.
- The code binarises firing before the PCA and t-SNE, while the Methods describe average rates.

**Missing:** Supplementary Movie 1 was not supplied, and no claim needs it. I did not find the script that drew Figure 7B, or the list of electrodes kept in the reduced-density versions.

## End of run

35 turns, 5 minutes, $2.81 at API prices, result: success.
