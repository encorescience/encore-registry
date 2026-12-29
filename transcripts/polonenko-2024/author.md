# polonenko-2024 · author · run 52590761781

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . entries entries/fouke-2025 paper claims attempts tools docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/polonenko-2024.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (88.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/588ae14f-272f-4a61-a060-4f5ef2d95e5e/tool-results/bdudnehg0.txt

Preview (first 2KB):
Tue Dec 29 19:15:58 UTC 2026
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

```
<persisted-output>
Output too large (46.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/588ae14f-272f-4a61-a060-4f5ef2d95e5e/tool-results/bei0ij7wa.txt

Preview (first 2KB):
# Claims for Polonenko & Maddox (2024), JASA Express Letters 4(11), 114401.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11558516, open access JATS,
# flattened to paper/10.1121-10.0034329.txt), with main text, Methods and the legends of Figures 1
# to 4. No PDF was supplied, so no figure was seen; no value below is read off a figure.
#
# Missing. The supplement was not supplied and was not read. By the paper it holds the ABRs of each
# participant with the picked wave V peaks marked (one figure per f0), and the tables of the linear
# mixed-effects models of wave V amplitude and latency. Claims are written all the same, because the
# Results print the models' estimates, standard errors and p-values for every effect claimed except
# one: the slopes of amplitude and latency on f0, of which the Results print only the sign and
# p < 0.001 (claims fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, which therefore
# have no expected value). The Methods give the models and the paper's code runs them.
#
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/polonenko-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Polonenko & Maddox (2024), JASA Express Letters 4(11), 114401.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the version of record as served by PubMed Central (PMC11558516, open access JATS,
6	# flattened to paper/10.1121-10.0034329.txt), with main text, Methods and the legends of Figures 1
7	# to 4. No PDF was supplied, so no figure was seen; no value below is read off a figure.
8	#
9	# Missing. The supplement was not supplied and was not read. By the paper it holds the ABRs of each
10	# participant with the picked wave V peaks marked (one figure per f0), and the tables of the linear
11	# mixed-effects models of wave V amplitude and latency. Claims are written all the same, because the
12	# Results print the models' estimates, standard errors and p-values for every effect claimed except
13	# one: the slopes of amplitude and latency on f0, of which the Results print only the sign and
14	# p < 0.001 (claims fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, which therefore
15	# have no expected value). The Methods give the models and the paper's code runs them.
16	#
17	# Code read: github.com/polonenkolab/peaky_pitchshift at commit
18	# 052235eaf000754ef1899ab59ad8398b0d439568. It holds the stimulus, experiment, model and analysis
19	# scripts; no data, no picked peaks and no printed model output. Used below, by file name:
20	# analysis_eeg.py (preprocessing, ABR derivation), compile_peaks.py (automatic and hand-picked
[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
ls . entries entries/fouke-2025 paper claims attempts tools docs docs/archives; nproc; free -g; df -h .; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/588ae14f-272f-4a61-a060-4f5ef2d95e5e/tool-results/bj67uu1o7.txt

Preview (first 2KB):
.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls -la paper entries/fouke-2025 tools papers | head -80; ls papers/datasets/polonenko* papers/author-notes/ questions/polon* 2>&1; cat papers/datasets/polonenko*; nproc; free -g; df -h .; cat docs/archives/openneuro.md
```

```
Tue Dec 29 19:16:06 UTC 2026
entries/fouke-2025:
total 152
drwxr-xr-x   2 runner runner  4096 Dec 29 18:56 .
drwxr-xr-x 721 runner runner 28672 Dec 29 18:56 ..
-rw-r--r--   1 runner runner  2144 Dec 29 18:56 README.md
-rw-r--r--   1 runner runner   907 Dec 29 18:56 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 29 18:56 omr.py
-rw-r--r--   1 runner runner 79403 Dec 29 18:56 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 29 18:56 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 29 18:56 requirements.lock.txt

paper:
total 40
drwxr-xr-x  2 runner runner  4096 Dec 29 19:15 .
drwxr-xr-x 20 runner runner  4096 Dec 29 19:16 ..
-rw-r--r--  1 runner runner 29996 Dec 29 19:15 10.1121-10.0034329.txt

papers:
total 844
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000 | head -400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -150; wc docs/design.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (48.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/588ae14f-272f-4a61-a060-4f5ef2d95e5e/tool-results/blc9e6hr0.txt

Preview (first 2KB):
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p docs/design.md | cut -c1-600 | head -150; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -c 9000 attempts/fouke-2025-01.yaml
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,sys
q='{ snapshot(datasetId: "ds005340", tag: "1.0.4") { description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post('https://openneuro.org/crn/graphql',json={'query':q}).json()
json.dump(r,open(sys.argv[1],'w'))
s=r['data']['snapshot'];print(s['description'])
for f in s['files']:
    if not f['directory']: print(f['size'],f['filename'],f['id'][:12],f['urls'][0][:60])
q='{ dataset(id: "ds005340") { snapshots { tag created } } }'
print(requests.post('https://openneuro.org/crn/graphql',json={'query':q}).json())
E
python3 $TMPDIR/ls.py $TMPDIR/files.json > $TMPDIR/ls.txt; wc -l $TMPDIR/ls.txt; head -60 $TMPDIR/ls.txt; tail -40 $TMPDIR/ls.txt; which uv R Rscript gcc; python3 -V
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,sys
ModuleNotFoundError: No module named 'requests'
0 /tmp/claude-1001/ls.txt
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/usr/bin/gcc
Python 3.13.18
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv venv -q env --python 3.12 && uv pip install -q --python env/bin/python numpy scipy pandas requests fsspec aiohttp h5py matplotlib statsmodels nbformat soundfile 2>&1 | tail -5
env/bin/python ls.py files.json > ls.txt; wc -l ls.txt; head -70 ls.txt; tail -30 ls.txt; head -5 ~/work/encore-registry/encore-registry/protocol.lock; ls ~/work/encore-registry/encore-registry/entries/fouke-2025; sed -n 1,60p ~/work/encore-registry/encore-registry/tools/entry.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in README.md analysis_eeg.py analysis_plotting.py compile_peaks.py statistics_lmer.Rmd stimulus_isi.py create_model.py amp_models.py ic_cn2018.py; do echo "== $f"; curl -sfL https://raw.githubusercontent.com/polonenkolab/peaky_pitchshift/052235eaf000754ef1899ab59ad8398b0d439568/$f -o code_$f; wc code_$f; done; curl -s https://api.github.com/repos/polonenkolab/peaky_pitchshift/git/trees/052235eaf000754ef1899ab59ad8398b0d439568?recursive=1 | grep path
```

```
926 ls.txt
{'Name': 'Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech', 'ReferencesAndLinks': ['Melissa J. Polonenko, Ross K. Maddox; Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech. JASA Express Lett. 1 November 2024; 4 (11): 114401. https://doi.org/10.1121/10.0034329'], 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds005340.v1.0.4'}
324 CHANGES f2cad9148482 https://s3.amazonaws.com/openneuro.org/ds005340/CHANGES?vers
4900 README 5c01c5e5ec42 https://s3.amazonaws.com/openneuro.org/ds005340/README?versi
799 dataset_description.json edd899604cb1 https://s3.amazonaws.com/openneuro.org/ds005340/dataset_desc
427 .gitattributes a8599a8e5fdb https://s3.amazonaws.com/openneuro.org/ds005340/.gitattribut
1570 participants.json 37ce4f955a19 https://s3.amazonaws.com/openneuro.org/ds005340/participants
1217 participants.tsv 0b76c5b8c5c7 https://s3.amazonaws.com/openneuro.org/ds005340/participants
614 task-peakypitch_eeg.json 9d95440f7617 https://s3.amazonaws.com/openneuro.org/ds005340/task-peakypi
1160 task-peakypitch_events.json 07cfd7d68729 https://s3.amazonaws.com/openneuro.org/ds005340/task-peakypi
87 sub-15/sub-15_scans.tsv 7c920f0ed595 https://s3.amazonaws.com/openneuro.org/ds005340/sub-15/sub-1
222 sub-15/eeg/sub-15_task-peakypitch_channels.tsv afe330436795 https://s3.amazonaws.com/openneuro.org/ds005340/sub-15/eeg/s
661220000 sub-15/eeg/sub-15_task-peakypitch_eeg.eeg SHA256E-s661 https://s3.amazonaws.com/openneuro.org/ds005340/sub-15/eeg/s
651 sub-15/eeg/sub-15_task-peakypitch_eeg.json a9c7741212f7 https://s3.amazonaws.com/openneuro.org/ds005340/sub-15/eeg/s
1184 sub-15/eeg/sub-15_task-peakypitch_eeg.vhdr SHA256E-s118 https://s3.amazonaws.com/openneuro.org/ds005340/sub-15/eeg/s
367139 sub-15/eeg/sub-15_task-peakypitch_eeg.vmrk SHA256E-s367 https://s3.amazonaws.com/openneuro.org/ds005340/sub-15/eeg/s
65703 sub-15/eeg/sub-1
[... 152 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The dataset has raw EEG for 15 participants (about 10 GB) plus the stimuli. I'm reading the metadata and the paper's code next.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code; B=https://raw.githubusercontent.com/polonenkolab/peaky_pitchshift/052235eaf000754ef1899ab59ad8398b0d439568
for f in code_analysis/{analysis_eeg.py,analysis_plotting.py,compile_peaks.py,eeg_bids.py,rename_stimuli.py,statistics_lmer.Rmd,peak_picker_code_pitch2.py} code_stimuli/{stimulus_isi.py,pip_trains_rme.py,make_clicks.py} code_model/{create_model.py,amp_models.py,ic_cn2018.py,create_regressors.py,PBS_script_model.pbs}; do curl -sfL $B/$f -o code/$(basename $f); done; wc code/*
awk '{print $1,$2}' ls.txt | grep -v '^[0-9]* sub-' | sed 's/_[0-9]*_/_N_/; s/_[0-9]*\.\(wav\|hdf5\)/_N.\1/' | sort | uniq -c | sort -rn | head -60
env/bin/python - <<'E'
import json,requests
fs={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
for n in ['CHANGES','README','dataset_description.json','participants.json','participants.tsv','task-peakypitch_eeg.json','task-peakypitch_events.json','sub-01/eeg/sub-01_task-peakypitch_channels.tsv','sub-01/eeg/sub-01_task-peakypitch_eeg.json','sub-01/eeg/sub-01_task-peakypitch_eeg.vhdr','sub-01/sub-01_scans.tsv']:
    print('=====',n);print(requests.get(fs[n]['urls'][0]).text)
for n,k in [('sub-01/eeg/sub-01_task-peakypitch_events.tsv',900),('sub-01/eeg/sub-01_task-peakypitch_eeg.vmrk',1200)]:
    print('=====',n);print(requests.get(fs[n]['urls'][0]).text[:k])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat code_README.md; cat code/analysis_eeg.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat code/compile_peaks.py; cat code/statistics_lmer.Rmd
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat code/create_model.py; cat code/ic_cn2018.py; cat code/amp_models.py | head -150; cat code/create_regressors.py code/PBS_script_model.pbs code/stimulus_isi.py
```

```
13     34    297 code/PBS_script_model.pbs
   186    776   6467 code/amp_models.py
   468   1755  17274 code/analysis_eeg.py
   601   2296  22269 code/analysis_plotting.py
   442   1580  16776 code/compile_peaks.py
   273   1026   9572 code/create_model.py
   108    358   3681 code/create_regressors.py
   352   1659  13334 code/eeg_bids.py
    69    142   1852 code/ic_cn2018.py
    56    141   1322 code/make_clicks.py
   296   1044   9840 code/peak_picker_code_pitch2.py
   135    502   4867 code/pip_trains_rme.py
    53    160   1624 code/rename_stimuli.py
   151    676   5524 code/statistics_lmer.Rmd
   120    350   3477 code/stimulus_isi.py
  3323  12499 118176 total
     30 23079368 stimuli/clicks_high/clicks_high_N_regress.hdf5
     30 23074248 stimuli/clicks_mid/clicks_mid_N_regress.hdf5
     30 23069768 stimuli/clicks_low/clicks_low_N_regress.hdf5
      3 11539200 stimuli/male_mid/male_mid_N_regress.hdf5
[... 479 more lines not kept]
```

```
# peaky_pitchshift code
This repository is the code for the article "Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech" by Polonenko & Maddox (2024).

Jasa-EL: Melissa J. Polonenko, Ross K. Maddox; Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech. JASA Express Lett. 1 November 2024; 4 (11): 114401. https://doi.org/10.1121/10.0034329

BioRxiv: 2024.07.12.603125; doi: https://doi.org/10.1101/2024.07.12.603125

The EEG-BIDS format data for the paper are available on OpenNeuro: [https://openneuro.org/datasets/ds005340/versions/1.0.4]

### Abbreviations
- f0: fundamental frequency
- ABR: auditory brainstem response

### Pre-requisite libraries
- `mne`
- `expyfun`
- `parselmouth`
- `cochlea`

## Code descriptions
[... 508 more lines not kept]
```

```
# -*- coding: utf-8 -*-
"""
Created on Fri Jun  7 17:07:42 2024

@author: mpolonen
"""

import numpy as np
import pathlib
import scipy.signal as sig
from expyfun.io import read_hdf5, write_hdf5
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.ion()

src = pathlib.Path(__file__).parents[0].resolve().as_posix()

# %% parameters
[... 574 more lines not kept]
```

```
# -*- coding: utf-8 -*-
"""
Created on Tue Jun 11 12:07:31 2024

@author: mpolonen
"""

from sklearn.model_selection import ParameterGrid
import numpy as np
import pathlib
from expyfun.io import read_hdf5, write_hdf5
import amp_models
import mne
from scipy.fftpack import fft, ifft
import scipy.signal as sig
import matplotlib.pyplot as plt
from joblib import Parallel, delayed
plt.ion()

src = pathlib.Path(__file__).parents[0].resolve().as_posix()
[... 714 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 145,190p code/amp_models.py; cat code/analysis_plotting.py
```

```
# Downsample to match input fs
    anf_rates = resample(anf_rates_up, fs_out, fs_up, npad='auto',
                         n_jobs=n_jobs)

    # sum and filter to get AN and IC response, only use hsf to save time
    w3, w1 = nuclei.cochlearNuclei(anf_rates.T, anf_rates.T, anf_rates.T,
                                   n_cf, 0, 0, fs_out)  # was 1
    # filter to get IC response
    w5 = nuclei.inferiorColliculus(w3, fs_out)

    # shift, scale, and sum responses
    w1_shift = int(fs_out*0.001)
    w3_shift = int(fs_out*0.00225)
    w5_shift = int(fs_out*0.0035)
    w1 = np.roll(np.sum(w1, axis=1)*nuclei.M1, w1_shift)
    w3 = np.roll(np.sum(w3, axis=1)*nuclei.M3, w3_shift)
    w5 = np.roll(np.sum(w5, axis=1)*nuclei.M5, w5_shift)

    # clean up the roll
    w1[:w1_shift] = w1[w1_shift+1]
[... 624 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat code/peak_picker_code_pitch2.py; cat code/rename_stimuli.py; cat code/pip_trains_rme.py; grep -n -i "tub\|sample\|trig\|onset" code/eeg_bids.py; grep -n "stim_file\|low\b" ls.txt | head -3; awk '{print $2}' ls.txt | grep -v stimuli/ | grep -v 'sub-[0-9]*/' ; awk '{print $2}' ls.txt | grep -E 'deriv|peak|\.csv'|grep -v peakypitch|head; awk '{print $2}' ls.txt|grep sub-|sed 's/sub-[0-9]*/S/g'|sort|uniq -c
```

```
# -*- coding: utf-8 -*-
"""
Created on Fri May 24 14:42:38 2024

@author: mpolonen

NOTE: can be used to pick waves I, III, V for both regressors (pulses, anm)
Gives peak and trough amplitudes and latencies, as well as the overall
peak-trough amplitude
Best for plotting chosen peaks on waveforms!
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from expyfun.io import write_hdf5, read_hdf5
import scipy.signal as sig
import datetime
import json
import pathlib
[... 503 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > insp.py <<'E'
import json,fsspec,h5py,numpy as np
fs={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
import time
def show(n,o): 
    print('  ',n,o, dict(o.attrs) if len(o.attrs) else '')
    if isinstance(o,h5py.Dataset): print('      off',o.id.get_offset(),o.chunks,o.compression, o[()] if o.size<4 else o[...,:3] if o.ndim==1 else '')
for n in ['stimuli/male_low/male_low_000_regress.hdf5','stimuli/clicks_low/clicks_low_000_regress.hdf5','stimuli/female_high/female_high_119_regress.hdf5']:
    print(n); t=time.time()
    with h5py.File(fsspec.open(fs[n]['urls'][0],block_size=2**20).open(),'r') as h: h.visititems(show)
    print(time.time()-t)
E
env/bin/python insp.py; date -u
```

```
stimuli/male_low/male_low_000_regress.hdf5
   expyfun <HDF5 group "/expyfun" (5 members)> {'TITLE': 'dict'}
   expyfun/key_anm <HDF5 dataset "key_anm": shape (2, 480000), type "<f8"> {'TITLE': 'ndarray'}
      off 3854256 None None 
   expyfun/key_f0_info <HDF5 group "/expyfun/key_f0_info" (4 members)> {'TITLE': 'list'}
   expyfun/key_f0_info/idx_0 <HDF5 dataset "idx_0": shape (1,), type "<f8"> {'TITLE': 'float'}
      off 11534260 None None [61.41]
   expyfun/key_f0_info/idx_1 <HDF5 dataset "idx_1": shape (1,), type "<f8"> {'TITLE': 'float'}
      off 11534268 None None [294.81]
   expyfun/key_f0_info/idx_2 <HDF5 dataset "idx_2": shape (1,), type "<f8"> {'TITLE': 'float'}
      off 11534276 None None [137.6]
   expyfun/key_f0_info/idx_3 <HDF5 dataset "idx_3": shape (1,), type "<f8"> {'TITLE': 'float'}
      off 11534284 None None [39.12]
   expyfun/key_fs <HDF5 dataset "key_fs": shape (1,), type "<i4"> {'TITLE': 'int'}
      off 11534256 None None [48000]
   expyfun/key_pinds <HDF5 dataset "key_pinds": shape (758,), type "<i8"> {'TITLE': 'ndarray'}
      off 8192 None None [15742 16084 16426]
   expyfun/key_x <HDF5 dataset "key_x": shape (480000,), type "<f8"> {'TITLE': 'ndarray'}
      off 14256 None None [-1.87138828e-18  2.53727304e-08  5.07454306e-08]
1.4553401470184326
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/polonenko-2024; cat > entries/polonenko-2024/peaky.py <<'E'
"""Load OPENNEURO:ds005340 (snapshot 1.0.4) and derive ABRs to clicks and peaky speech.

The dataset holds raw EEG (BrainVision, 10 kHz, two channels) of 15 participants and, for each of
the 810 ten-second stimuli, an HDF5 file with the audio, the click or glottal pulse times and the
output of an auditory nerve model. Everything is streamed from the pinned snapshot into memory.

Where each parameter comes from:

- "claims A", "B", "C": the methods common to the claims, at the top of
  claims/polonenko-2024.yaml, which cite the paper's Methods and its code.
- "code": github.com/polonenkolab/peaky_pitchshift at commit
  052235eaf000754ef1899ab59ad8398b0d439568, by file name.
- choices of this attempt are marked "standard choice" or "assumption".
"""

from __future__ import annotations

import io
import json
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import requests
from scipy import signal, stats
from scipy.fft import irfft, next_fast_len, rfft

DATASET = "ds005340"
VERSION = "1.0.4"
API = "https://openneuro.org/crn/graphql"

STIMULI = ["clicks", "male", "female"]
F0S = ["low", "mid", "high"]
RATES = np.array([123, 150, 183])       # Hz; Methods, Stimuli
N_TRIALS = {"clicks": 30, "male": 120, "female": 120}   # Methods, Data collection

FS = 10_000            # EEG sampling rate, Hz (Methods, Data collection)
FS_STIM = 48_000       # audio sampling rate, Hz (Methods, Stimuli)
DUR = 10               # s per trial (Methods, Stimuli)
STAMP = 9.98           # s from start to end trigger (claims A; code, analysis_eeg.py)
PAD = FS               # 1 s before and after each trial (Methods, Preprocessing)
N_EPOCH = DUR * FS + 2 * PAD
BAND = (150.0, 2000.0)                  # Hz (Methods, Preprocessing)
BAND_CODE = (1.0, 2000.0)               # Hz, the raw filter of the code (claims A)
NOTCHES = (60, 180, 300, 420)           # Hz (claims A; the highest is from the code)
NOTCH_WIDTH = 5.0                       # Hz (Methods, Preprocessing)
TUBE_SAMPLES = 8       # 0.8 ms, already added to events.tsv (claims A; README of the dataset)

KEEP = (-200.0, 40.0)  # ms of each ABR kept in memory (standard choice; all windows lie inside)
T_MS = np.round(np.arange(int(KEEP[0] * 10), int(KEEP[1] * 10)) / 10.0, 1)


# ---------------------------------------------------------------- files

def _get(url, headers=None, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            if r.status_code in (200, 206):
                return r.content
            err = f"HTTP {r.status_code}"
        except requests.RequestException as e:
            err = repr(e)
        time.sleep(2 ** k)
    raise RuntimeError(f"{url}: {err}")


def list_files():
    """Every file of the pinned snapshot, by name: size, id (checksum) and pinned address."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             "{ filename size directory id urls } } }" % (DATASET, VERSION))
    for k in range(6):
        try:
            r = requests.post(API, json={"query": query}, timeout=120)
            files = r.json()["data"]["snapshot"]["files"]
            return {f["filename"]: f for f in files if not f["directory"]}
        except (requests.RequestException, ValueError, TypeError, KeyError):
            time.sleep(2 ** k)
    raise RuntimeError("OpenNeuro did not list the snapshot")


def read_text(files, name):
    return _get(files[name]["urls"][0]).decode("utf-8-sig")


def read_table(files, name):
    return pd.read_csv(io.StringIO(read_text(files, name)), sep="\t")


def read_json(files, name):
    return json.loads(read_text(files, name))


def sub_file(sub, suffix):
    return f"sub-{sub:02d}/eeg/sub-{sub:02d}_task-peakypitch_{suffix}"


# ---------------------------------------------------------------- stimuli

def read_stimulus(args):
    """One stimulus file: pulse times (one array per ear for clicks), the model output for the
    audio as stored, resampled to 10 kHz, and a few numbers for the data check."""
    url, stim = args
    with h5py.File(io.BytesIO(_get(url)), "r") as h:
        g = h["expyfun"]
        fs = int(g["key_fs"][0])
        x = np.atleast_2d(g["key_x"][()])
        anm = np.atleast_2d(g["key_anm"][0])        # row 0: audio as stored (create_regressors.py)
        if stim == "clicks":
            pinds = [g["key_pinds"][k][()] for k in ("idx_0", "idx_1")]
            info = [float(g["key_rate"][0])]
        else:
            pinds = [g["key_pinds"][()]]
            info = [float(g["key_f0_info"][f"idx_{i}"][0]) for i in range(4)]
    n = x.shape[-1]
    return dict(fs=fs, n=n, pinds=pinds, info=info, rms=np.sqrt((x ** 2).mean(-1)),
                rates=_model_rates(anm, fs))


def load_stimuli(files, workers=6):
    """All 810 stimuli, as {(stimulus, f0): [trial, ...]}."""
    keys = [(s, f, t) for s in STIMULI for f in F0S for t in range(N_TRIALS[s])]
    jobs = [(files[f"stimuli/{s}_{f}/{s}_{f}_{t:03d}_regress.hdf5"]["urls"][0], s)
            for s, f, t in keys]
    out = {(s, f): [] for s in STIMULI for f in F0S}
    with ProcessPoolExecutor(workers) as pool:
        for (s, f, _), d in zip(keys, pool.map(read_stimulus, jobs, chunksize=3)):
            out[s, f].append(d)
    return out


# ---------------------------------------------------------------- EEG

def read_events(files, sub):
    """The trial table and the raw markers of one participant (0-based samples)."""
    ev = read_table(files, sub_file(sub, "events.tsv"))
    rows = []
    for line in read_text(files, sub_file(sub, "eeg.vmrk")).splitlines():
        if line.startswith("Mk") and "=Stimulus" in line:
            _, desc, pos = line.split("=", 1)[1].split(",")[:3]
            rows.append((int(desc[1:]), int(pos) - 1))
    return ev, np.array(rows)


def clock_ratio(markers):
    """Nominal over recorded trial length, from the start and end triggers (code,
    analysis_eeg.py). Also the number of trials with both triggers."""
    starts = markers[markers[:, 0] == 1, 1]
    ends = markers[markers[:, 0] == 2, 1]
    nominal = np.median(np.diff(starts))
    d = (ends[:, None] - starts[None]).ravel()
    d = d[(d > 0) & (d < nominal)]
    return (STAMP * FS / d).mean(), len(d)


def decode_triggers(markers):
    """Stimulus, f0 and token of each trial from the trigger bits (code, analysis_eeg.py): after
    each start, 2 bits for the stimulus, 2 for the f0 and 7 for the token, 8 for one, 4 for zero."""
    out = []
    for i in np.flatnonzero(markers[:, 0] == 1):
        b = (markers[i + 1:i + 12, 0] == 8).astype(int)
        val = lambda bits: int("".join(map(str, bits)), 2)
        out.append((val(b[:2]), val(b[2:4]), val(b[4:])))
    return np.array(out)


def read_eeg(files, sub, threads=12, block=16 * 2 ** 20):
    """The whole recording of one participant in microvolts, float32, (channels, samples)."""
    f = files[sub_file(sub, "eeg.eeg")]
    size, url = int(f["size"]), f["urls"][0]
    buf = np.empty(size // 4, "<f4")
    view = memoryview(buf).cast("B")

    def part(a):
        b = min(a + block, size)
        view[a:b] = _get(url, {"Range": f"bytes={a}-{b - 1}"})

    with ThreadPoolExecutor(threads) as pool:
        list(pool.map(part, range(0, size, block)))
    return buf.reshape(-1, 2)


def bandpass(x, band):
    b, a = signal.butter(1, band, btype="bandpass", fs=FS)     # first order, causal (Methods)
    return signal.lfilter(b, a, x)


def filter_raw(x, band):
    y = bandpass(np.asarray(x, float) - float(x[0]), band)
    for f in NOTCHES:
        b, a = signal.iirnotch(f, f / NOTCH_WIDTH, fs=FS)
        y = signal.lfilter(b, a, y)
    return y


def pulse_train(pinds, ratio):
    """12 s train of unit impulses, 1 s of zeros at each end, pulse times corrected for drift."""
    x = np.zeros(N_EPOCH)
    x[((pinds / FS_STIM / ratio + 1) * FS).astype(int)] = 1.0
    return x


_NFFT = next_fast_len(N_EPOCH, real=True)
_IDX = np.arange(int(KEEP[0] * 10), int(KEEP[1] * 10))


def derive(xf, yf, var, n_pulses, stim):
    """ABR in the units of the EEG (claims A), over the full circle of the transform.

    xf: (trial, ear, freq), yf: (trial, channel, freq), var: (trial, channel). The channels are
    averaged. Speech: deconvolution; clicks: cross correlation over the mean pulse count per trial,
    averaged over ears."""
    w = 1.0 / var
    w = w / w.sum(0)
    num = np.einsum("tef,tcf,tc->ecf", np.conj(xf), yf, w).mean(1)          # (ear, freq)
    if stim == "clicks":
        return irfft(num, _NFFT).mean(0) / n_pulses
    return irfft(num[0] / (np.abs(xf[:, 0]) ** 2).mean(0), _NFFT)


def _window(w, post=None):
    """Cut the kept window out of a full-circle ABR; `post` filters the last and first second
    first, as the code does."""
    if post is not None:
        w = bandpass(np.concatenate([w[-PAD:], w[:PAD]]), post)
        return w[PAD + _IDX]
    return w[_IDX]


def subject_abrs(args):
    """All ABRs of one participant, in microvolts.

    Returns arrays over (stimulus, f0, ...): `all` (Methods: raw EEG filtered at 150 to 2000 Hz),
    `half` (even and odd trials in order of presentation), `null` (each trial paired with another
    trial's pulses, the code's shuffle), and `code_all`, `code_half` (the code's order of filters).
    """
    files, sub, pinds = args
    t0 = time.time()
    ev, mk = read_events(files, sub)
    ratio, n_pairs = clock_ratio(mk)
    raw = read_eeg(files, sub)
    t_read = time.time() - t0
    n = len(T_MS)
    out = {k: np.zeros((3, 3, n)) for k in ("all", "null", "code_all")}
    out |= {k: np.zeros((3, 3, 2, n)) for k in ("half", "code_half")}
    out["trial_sd"] = {}
    out["raw_range"] = [float(raw.min()), float(raw.max())]
    out["n_samples"] = len(raw)
    for kind, band, post in (("", BAND, None), ("code_", BAND_CODE, BAND)):
        y = np.stack([filter_raw(raw[:, c], band).astype("f4") for c in range(2)])
        for si, s in enumerate(STIMULI):
            for fi, f in enumerate(F0S):
                e = ev[ev.trial_type == f"{s}_{f}"].sort_values("sample")
                ep = np.stack([y[:, k - PAD:k - PAD + N_EPOCH] for k in e["sample"]]).astype(float)
                var = ep.var(-1)
                yf = rfft(ep, _NFFT)
                yf[..., 0] = 0
                x = np.stack([[pulse_train(p, ratio) for p in pinds[s, f][tok]]
                              for tok in e["token"]])
                npul = x.sum(-1).mean(0).mean()
                xf = rfft(x, _NFFT)
                out[kind + "all"][si, fi] = _window(derive(xf, yf, var, npul, s), post)
                for r in range(2):
                    h = slice(r, None, 2)
                    npul_h = x[h].sum(-1).mean(0).mean()
                    out[kind + "half"][si, fi, r] = _window(
                        derive(xf[h], yf[h], var[h], npul_h, s), post)
                if not kind:
                    out["trial_sd"][s, f] = np.sqrt(var)
                    out["null"][si, fi] = _window(derive(np.roll(xf, 2, 0), yf, var, npul, s), post)
        del y
    out |= dict(sub=sub, ratio=ratio, n_pairs=n_pairs, seconds=(t_read, time.time() - t0))
    return out


def all_subjects(files, stim, workers=2, subs=range(1, 16)):
    pinds = {k: [d["pinds"] for d in v] for k, v in stim.items()}
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(subject_abrs, [(files, s, pinds) for s in subs]))


# ---------------------------------------------------------------- wave V

def between(lo, hi):
    return np.flatnonzero((T_MS >= lo) & (T_MS <= hi))


def pick_b2(w, lo=6.5, hi=10.0):
    """Claims B2 (code, compile_peaks.py): maximum and minimum in the window."""
    i = between(lo, hi)
    return w[..., i].max(-1) - w[..., i].min(-1), T_MS[i[w[..., i].argmax(-1)]]


def pick_b3(w, lo=6.5, hi=10.0, end=12.0):
    """Claims B3: maximum in the window and the lowest point after it up to `end`."""
    i, j = between(lo, hi), between(lo, end)
    k = w[..., i].argmax(-1)
    after = np.arange(len(j)) >= k[..., None]
    return w[..., i].max(-1) - np.where(after, w[..., j], np.inf).min(-1), T_MS[i[k]]


def pick_window(w, lo=2.0, hi=12.0):
    """Maximum minus minimum strictly inside 2 to 12 ms (code, analysis_plotting.py)."""
    i = np.flatnonzero((T_MS > lo) & (T_MS < hi))
    return w[..., i].max(-1) - w[..., i].min(-1)


# ---------------------------------------------------------------- mixed models

TERMS = ["(Intercept)", "female", "clicks", "rate", "female:rate", "clicks:rate"]


def design():
    """Fixed effects of claims C for the 9 cells (stimulus, rate) in the order of STIMULI, F0S:
    treatment coding with male speech as the reference, and rate in Hz minus 150."""
    rows = []
    for s in STIMULI:
        for r in RATES - 150.0:
            f, c = float(s == "female"), float(s == "clicks")
            rows.append([1, f, c, r, f * r, c * r])
    return np.array(rows)


# Contrasts on the coefficients: each is tested with lmerTest's t (Satterthwaite).
CONTRASTS = {
    "male - female": [0, -1, 0, 0, 0, 0],
    "clicks - male": [0, 0, 1, 0, 0, 0],
    "clicks - mean speech": [0, -0.5, 1, 0, 0, 0],
    "slope male": [0, 0, 0, 1, 0, 0],
    "slope female": [0, 0, 0, 1, 1, 0],
    "slope clicks": [0, 0, 0, 1, 0, 1],
    "slope female - male": [0, 0, 0, 0, 1, 0],
    "slope clicks - male": [0, 0, 0, 0, 0, 1],
    "mean slope (ANOVA)": [0, 0, 0, 1, 1 / 3, 1 / 3],
}


def lmm(y):
    """The random intercept model of claims C, value ~ stimulus * rate + (1 | participant), by REML,
    for y of shape (participants, 3 stimuli, 3 rates).

    With one value per participant and cell the design is balanced: every effect is a contrast
    within participants, so REML gives the ordinary least squares coefficients, their standard
    errors use the residual variance after removing the participants' means, and Satterthwaite's
    degrees of freedom are those of that residual, 135 - 15 - 5 = 115. If the variance between
    participants is estimated as zero, the model is singular and the pooled residual is used."""
    n = len(y)
    X = design()
    Y = y.reshape(n, 9)
    beta = np.linalg.lstsq(X, Y.mean(0), rcond=None)[0]
    res = Y - X @ beta
    between_ss = 9 * (res.mean(1) ** 2).sum()
    within_ss = (res ** 2).sum() - between_ss
    df = 9 * n - n - 5
    s2 = within_ss / df
    s2_sub = (between_ss / (n - 1) - s2) / 9
    if s2_sub <= 0:
        df = 9 * n - 6
        s2 = (res ** 2).sum() / df
    cov = np.linalg.inv(X.T @ X) * s2 / n
    rows = {}
    for name, c in CONTRASTS.items():
        c = np.array(c, float)
        est, se = c @ beta, np.sqrt(c @ cov @ c)
        rows[name] = dict(estimate=est, se=se, t=est / se, df=df, p=2 * stats.t.sf(abs(est / se), df))
    tab = pd.DataFrame(rows).T
    tab.attrs = dict(sd_participant=np.sqrt(max(s2_sub, 0)), sd_residual=np.sqrt(s2), beta=beta)
    return tab


# ---------------------------------------------------------------- modeled ABRs

# Constants of the brainstem stage: ic_cn2018.py (Verhulst et al., 2018), copied in the paper's
# repository; shifts and the number of characteristic frequencies from amp_models.py.
M1, M3, M5 = 4.2767e-14, 5.1435e-14, 13.3093e-14
N_CF = 43
SHIFTS_MS = (1.0, 2.25, 3.5)
ANM_SHIFT_MS = 1.0          # amp_models.anm rolls its output by 1 ms


def _model_rates(anm, fs):
    """Undo the scale and the 1 ms shift of the stored model output, and resample it to 10 kHz.

    amp_models.anm stores M1 times the firing rate summed over characteristic frequencies. The
    stages after the auditory nerve are linear and the same for every frequency, so they can be
    applied to this sum. The resampling is by Fourier transform, as mne.filter.resample does."""
    k = int(fs * ANM_SHIFT_MS / 1000)
    r = np.roll(anm / M1, -k, axis=-1)
    r[..., -k:] = r[..., [-k - 1]]              # the last ms was overwritten by the roll
    return signal.resample(r, DUR * FS, axis=-1).astype("f4")


def _low(tau):
    m = 2 * tau * FS
    a = (m - 1) / (m + 1)
    return np.array([1, 2, 1]) / (m + 1) ** 2, np.array([1, -2 * a, a ** 2])


def _stage(x, gain, inhibition, delay_ms):
    d = int(round(delay_ms * 1e-3 * FS))
    late = np.zeros_like(x)
    late[..., d:] = x[..., :-d]
    ex, inh = _low(0.5e-3), _low(2e-3)
    return gain * (signal.lfilter(*ex, x) - inhibition * signal.lfilter(*inh, late))


def _shift(x, k):
    y = np.roll(x, k, axis=-1)
    if k > 0:
        y[..., :k] = y[..., [k + 1]]
    return y


def model_waves(rates):
    """Waves I, III and V of the simulated EEG, in volts, from the summed nerve rates
    (amp_models.model_abr with ic_cn2018.py). Shape (..., 3, samples)."""
    an = N_CF * np.asarray(rates, float)
    cn = _stage(an, 1.5, 0.6, 1.0)
    ic = _stage(cn, 1.0, 1.5, 2.0)
    return np.stack([_shift(w * m, int(FS * s / 1000)) for w, m, s in
                     zip((an, cn, ic), (M1, M3, M5), SHIFTS_MS)], -2)


def model_abr(waves, pinds, stim, gains=(1, 1, 1), shifts=(0, 0, 0)):
    """Unfiltered modeled ABR (3, or summed) in microvolts, without trial weights
    (create_model.derive_modeled_abrs): waves (trial, ear, wave, samples)."""
    n = waves.shape[-1]
    x = np.zeros(waves.shape[:2] + (n,))
    for t, ears in enumerate(pinds):
        for e, p in enumerate(ears):
            x[t, e, (p * FS / FS_STIM).astype(int)] = 1.0
    y = sum(_shift(waves[:, :, i] * g, int(FS * s * 1e-3 + 1e-9))
            for i, (g, s) in enumerate(zip(gains, shifts)))
    nfft = next_fast_len(n, real=True)
    xf, yf = rfft(x, nfft), rfft(y, nfft)
    num = (np.conj(xf) * yf).mean(0)
    if stim == "clicks":
        w = irfft(num, nfft).mean(0) / x.sum(-1).mean()
    else:
        w = irfft(num[0] / (np.abs(xf[:, 0]) ** 2).mean(0), nfft)
    w = np.concatenate([w[-PAD:], w[:PAD]]) * 1e6
    return bandpass(w, BAND)[PAD + _IDX]
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,pickle,resource,numpy as np
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
if __name__=='__main__':
    t=time.time(); F=P.list_files(); print(len(F))
    S=P.load_stimuli(F); print('stim',time.time()-t)
    pickle.dump(S,open(sys.argv[1]+'/stim.pkl','wb')); 
    pin={k:[d['pinds'] for d in v] for k,v in S.items()}
    del S
    t=time.time(); o=P.subject_abrs((F,1,pin)); print('sub1',time.time()-t,o['seconds'],o['ratio'],o['n_pairs'],o['raw_range'])
    print('rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    pickle.dump(o,open(sys.argv[1]+'/s1.pkl','wb'))
    for k in ('all','code_all'):
        a,l=P.pick_b3(o[k]); print(k,(a*1000).round(0).tolist(),l.tolist())
    print('null sd',o['null'][...,P.between(-50,20)].std(-1).round(4), o['all'][...,P.between(-50,-5)].std(-1).round(4))
E
date -u; $TMPDIR/env/bin/python $TMPDIR/t1.py $TMPDIR; date -u
```

```
Tue Dec 29 19:18:44 UTC 2026
924
stim 129.0976984500885
sub1 23.427229642868042 (5.287236452102661, 23.421950340270996) 0.9999745547187862 810 [-355.53759765625, 646.3271484375]
rss 3.50924
all [[155.0, 135.0, 122.0], [113.0, 108.0, 91.0], [129.0, 102.0, 87.0]] [[7.0, 7.0, 7.1], [7.3, 7.4, 7.6], [7.5, 7.5, 7.8]]
code_all [[148.0, 130.0, 123.0], [120.0, 93.0, 93.0], [129.0, 95.0, 85.0]] [[7.0, 7.1, 7.1], [7.4, 7.4, 7.7], [7.4, 7.5, 7.9]]
null sd [[0.0088 0.0066 0.0062]
 [0.0039 0.0072 0.006 ]
 [0.0079 0.0058 0.0044]] [[0.0099 0.0089 0.0058]
 [0.0032 0.0041 0.0037]
 [0.0093 0.0043 0.0049]]
Tue Dec 29 19:21:19 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/polonenko-2024/peaky.py'; s=open(p).read()
old=s[s.index("def filter_raw(x, band):"):s.index("def pulse_train(")]
new='''def filter_raw(x, band, chunk=2 ** 20):
    """Bandpass, then notches, over the whole recording in chunks that carry the filter state."""
    stages = [signal.butter(1, band, btype="bandpass", fs=FS)]
    stages += [signal.iirnotch(f, f / NOTCH_WIDTH, fs=FS) for f in NOTCHES]
    state = [np.zeros(max(len(b), len(a)) - 1) for b, a in stages]
    out = np.empty(len(x), "f4")
    for k in range(0, len(x), chunk):
        y = x[k:k + chunk].astype(float) - float(x[0])      # starts at zero, as in the code
        for i, (b, a) in enumerate(stages):
            y, state[i] = signal.lfilter(b, a, y, zi=state[i])
        out[k:k + chunk] = y
    return out


'''
s=s.replace(old,new)
s=s.replace('np.stack([filter_raw(raw[:, c], band).astype("f4") for c in range(2)])','np.stack([filter_raw(raw[:, c], band) for c in range(2)])')
s=s.replace("def load_stimuli(files, workers=6)","def load_stimuli(files, workers=12)").replace("def all_subjects(files, stim, workers=2,","def all_subjects(files, stim, workers=3,")
open(p,'w').write(s)
E
cat > $TMPDIR/t2.py <<'E'
import sys,time,pickle,resource,numpy as np
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
if __name__=='__main__':
    D=sys.argv[1]; S=pickle.load(open(D+'/stim.pkl','rb')); F=P.list_files()
    t=time.time(); R=P.all_subjects(F,S); print(time.time()-t)
    print('child rss GB',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(R,open(D+'/subs.pkl','wb'))
    o=pickle.load(open(D+'/s1.pkl','rb')); print('chunk vs whole',abs(o['all']-R[0]['all']).max())
E
$TMPDIR/env/bin/python $TMPDIR/t2.py $TMPDIR & 
(curl -s "https://datadryad.org/api/v2/search?q=Polonenko+Maddox" | python3 -c "
import json,sys
for d in json.load(sys.stdin)['_embedded']['stash:datasets']: print(d['identifier'],d['title'],d.get('publicationDate'),d.get('storageSize'),d.get('versionNumber'),d['_links'].get('stash:version'))"
curl -s -X POST https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ search(q: \"Polonenko\", first: 20) { edges { node { id latestSnapshot { tag description { Name } } } } } }"}' | head -c 2000; echo
ls docs/archives; sed -n 1,60p docs/archives/dryad.md) 2>&1 | cut -c1-900
wait; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; for q in "exposing distinct subcortical components continuous naturalistic speech" "Maddox Lee auditory brainstem responses to continuous natural speech"; do curl -sG "https://www.ebi.ac.uk/europepmc/webservices/rest/search" --data-urlencode "query=$q" --data-urlencode format=json --data-urlencode pageSize=4 | python3 -c "
import json,sys
for d in json.load(sys.stdin)['resultList']['result']: print(d.get('pmcid'),d.get('doi'),d.get('title'),d.get('pubYear'))"; done
for id in PMC7946424 PMC5806591; do curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/$id/fullTextXML" -o $id.xml; wc -c $id.xml; python3 - $id.xml <<'E'
import re,sys
s=re.sub(r'<[^>]+>',' ',open(sys.argv[1]).read()); s=re.sub(r'\s+',' ',s); print(s[:200])
for m in re.finditer(r'dryad|openneuro|zenodo|osf\.io|figshare|github|click[^.]{0,200}(µV|μV|nV)|(µV|μV|nV)[^.]{0,200}click',s,re.I): print('--',s[max(0,m.start()-200):m.end()+250])
E
done
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; ls /tmp/dryad 2>&1 | head -3; python3 - <<'E'
import json,urllib.request,re
u='https://datadryad.org/api/v2/versions/106756/files?per_page=100'
d=json.load(urllib.request.urlopen(u))
print(d['total'])
for f in d['_embedded']['stash:files']: print(f['path'],f['size'],f.get('digestType'),(f.get('digest')or'')[:12],f['_links']['self'])
E
(curl -s -o /dev/null -w '%{http_code}\n' "https://datadryad.org/api/v2/files/1/download")
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1523/ENEURO.0441-17.2018&format=json" | head -c 900; echo
curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7946424/fullTextXML" -o e.xml; head -c 200 e.xml; curl -sL https://elifesciences.org/articles/62329.xml -o e2.xml; wc -c e.xml e2.xml
curl -sL "https://raw.githubusercontent.com/elifesciences/elife-article-xml/master/articles/elife-62329-v2.xml" -o e3.xml; wc -c e3.xml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/a1.py <<'E'
import sys,pickle,numpy as np
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
from scipy import stats
D=sys.argv[1]; R=pickle.load(open(D+'/subs.pkl','rb')); np.set_printoptions(precision=3,suppress=True,linewidth=150)
for r in R: print(r['sub'],r['ratio'],r['n_pairs'],r['raw_range'],r['n_samples'],r['seconds'],[len(v) for v in r['trial_sd'].values()])
for pre in ('','code_'):
    A=np.array([r[pre+'all'] for r in R]); H=np.array([r[pre+'half'] for r in R])
    print('=====',pre or 'methods')
    nat=lambda a:a[:,1,0]/a[:,2,2]
    q=nat(P.pick_window(A)); print('ratio window',q.mean(),q.std()/15**.5,np.sort(q))
    for nm,pk in (('B2',P.pick_b2),('B3',P.pick_b3)):
        a,l=pk(A); q=nat(a); print(nm,'ratio',q.mean(),q.std()/15**.5)
        print(' amp nV\n',a.mean(0)*1e3,'\n lat\n',l.mean(0)); 
        gl=pk(A.mean(0))[1]; print(' grand lat\n',gl)
        print(' m/f ratio matched',(a[:,1]/a[:,2]).mean(0))
        print(P.lmm(a*1e3).round(5)); print(P.lmm(l).round(6))
        print(' edge lat', (l<=6.5).sum(),(l>=10).sum())
    i=P.between(2,12)
    c=lambda x,y:np.array([[stats.pearsonr(x[s,f,i],y[s,f,i])[0] for f in range(3)] for s in range(15)])
    mfa=c(A[:,1],A[:,2]); mfh=c(H[:,1].mean(2),H[:,2].mean(2)); eo=c(H[:,1:,:,0].mean(1),H[:,1:,:,1].mean(1))
    print('mf all',np.median(mfa,0),'mf code',np.median(mfh,0),'eo',np.median(eo,0))
    for m in (mfa,mfh):
        w=[stats.wilcoxon(eo[:,f],m[:,f]) for f in range(3)]; print([x.statistic for x in w],stats.false_discovery_control([x.pvalue for x in w]), 'mf<eo n',(m<eo).sum(0))
E
$TMPDIR/env/bin/python $TMPDIR/a1.py $TMPDIR
```

```
1 0.9999745547187862 810 [-355.53759765625, 646.3271484375] 82303000 (5.886889696121216, 26.59271216392517) [30, 30, 30, 120, 120, 120, 120, 120, 120]
2 0.9999745547187862 810 [-8154.5029296875, 8152.39794921875] 87130000 (6.001782655715942, 28.693246603012085) [30, 30, 30, 120, 120, 120, 120, 120, 120]
3 0.9999747155261876 810 [-1431.9306640625, 947.39794921875] 83629500 (5.948789596557617, 27.501172304153442) [30, 30, 30, 120, 120, 120, 120, 120, 120]
4 0.9999748392241887 810 [-407.93505859375, 581.64111328125] 84074500 (5.343379497528076, 25.584887981414795) [30, 30, 30, 120, 120, 120, 120, 120, 120]
5 0.999974777375436 810 [-8151.3466796875, 8152.0712890625] 87762500 (5.4478394985198975, 27.16243290901184) [30, 30, 30, 120, 120, 120, 120, 120, 120]
6 0.9999743815415845 810 [-485.37841796875, 860.9130859375] 83738000 (5.506149053573608, 27.144484758377075) [30, 30, 30, 120, 120, 120, 120, 120, 120]
7 0.9999747773751883 810 [-396.56689453125, 674.92333984375] 82735500 (5.126920938491821, 24.534364461898804) [30, 30, 30, 120, 120, 120, 120, 120, 120]
8 0.9999748763335891 810 [-516.28466796875, 466.42822265625] 90135000 (5.423752546310425, 28.186400890350342) [30, 30, 30, 120, 120, 120, 120, 120, 120]
9 0.9999747526355879 810 [-439.73095703125, 398.74462890625] 83148500 (5.235697269439697, 26.5294930934906) [30, 30, 30, 120, 120, 120, 120, 120, 120]
10 0.9999749381825896 810 [-711.3037109375, 696.09521484375] 84057500 (54.24245238304138, 72.92402935028076) [30, 30, 30, 120, 120, 120, 120, 120, 120]
11 0.9999748392241887 810 [-351.146484375, 386.78515625] 84519000 (5.038497447967529, 24.194722890853882) [30, 30, 30, 120, 120, 120, 120, 120, 120]
12 0.9999748763335892 810 [-751.23046875, 300.98583984375] 84309500 (5.09128475189209, 24.181182384490967) [30, 30, 30, 120, 120, 120, 120, 120, 120]
13 0.999974653677187 810 [-947.79248046875, 8151.5908203125] 85011500 (5.231737375259399, 24.35160255432129) [30, 30, 30, 120, 120, 120, 120, 120, 120]
14 0.9999749010731892 810
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5806592/fullTextXML" -o m.xml; for f in e.xml m.xml; do echo "######## $f"; python3 - $f <<'E'
import re,sys
s=re.sub(r'<[^>]+>',' ',open(sys.argv[1]).read()); s=re.sub(r'\s+',' ',s); s=s[:s.rfind('References') if 'References' in s else None]
seen=-1
for m in re.finditer(r'dryad|click[^.]{0,250}(µV|μV|nV|amplitude|larger|smaller)|(amplitude|µV|μV|nV)[^.]{0,250}click|times larger|ratio',s,re.I):
    if m.start()<seen: continue
    seen=m.end()+250; print('--',s[max(0,m.start()-150):seen])
E
done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/m1.py <<'E'
import sys,pickle,time,itertools,numpy as np
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
D=sys.argv[1]; S=pickle.load(open(D+'/stim.pkl','rb')); R=pickle.load(open(D+'/subs.pkl','rb')); np.set_printoptions(precision=3,suppress=True,linewidth=160)
ga={'methods':np.mean([r['all'][0,0] for r in R],0),'code':np.mean([r['code_all'][0,0] for r in R],0)}
t=time.time(); W={};
for (s,f),v in S.items():
    W[s,f]=P.model_waves(np.stack([d['rates'] for d in v]).reshape(len(v),-1,100000)).astype('f4')
print('waves',time.time()-t)
rng=[np.arange(1.2,1.6,.1),np.arange(1.8,2.3,.1),np.arange(4.9,5.4,.1),np.arange(0,.4,.1),np.arange(.4,.7,.1),np.arange(.3,.6,.1)]
print([r.round(2).tolist() for r in rng])
pin=[d['pinds'] for d in S['clicks','low']]
t=time.time(); B={}
one=lambda i,sh: P.model_abr(W['clicks','low'],pin,'clicks',[float(j==i) for j in range(3)],[sh if j==i else 0 for j in range(3)])
for i in range(3):
    for sh in rng[3+i]: B[i,round(sh,2)]=one(i,sh)
print('basis',time.time()-t)
i0=P.between(0,8.5)
for k,g in ga.items():
    best=min(((np.abs(m1*B[0,round(a,2)]+m3*B[1,round(b,2)]+m5*B[2,round(c,2)]-g)[i0].sum(),m1,m3,m5,a,b,c) for m1,m3,m5,a,b,c in itertools.product(*rng)))
    print(k,np.round(best,3), 'sum|g|',np.abs(g[i0]).sum())
    M=np.array([[P.model_abr(W[s,f],[d['pinds'] for d in S[s,f]],s,best[1:4],best[4:]) for f in P.F0S] for s in P.STIMULI])
    for nm,pk in (('b',P.pick_b2),('c',P.pick_b3)):
        a,l=pk(M,6,12); print(nm,'\n',(a*1e3),'\n',l)
    j=P.between(2,12); print([np.corrcoef(M[1,f][j],M[2,f][j])[0,1] for f in range(3)])
    pickle.dump(M,open(D+f'/model_{k}.pkl','wb'))
E
$TMPDIR/env/bin/python $TMPDIR/m1.py $TMPDIR
```

**Agent calls Bash**

```bash
ls schemas; python3 - <<'E'
import json,yaml
for f in ['schemas/attempt.schema.json','schemas/entry.schema.json']:
    try: print(f, json.dumps(json.load(open(f)))[:9000])
    except Exception as e: print(e)
E
grep -n "def check\|error(\|fail(\|append(f\?\"" tools/entry.py | head -120; python3 -c "import yaml,jsonschema,nbformat"
```

```
waves 3.3899543285369873
[[1.2, 1.3, 1.4, 1.5, 1.6], [1.8, 1.9, 2.0, 2.1, 2.2], [4.9, 5.0, 5.1, 5.2, 5.3], [0.0, 0.1, 0.2, 0.3], [0.4, 0.5, 0.6], [0.3, 0.4, 0.5]]
basis 0.7797451019287109
methods [0.724 1.4   2.2   4.9   0.    0.6   0.3  ] sum|g| 1.8087766889409456
b 
 [[167.528 149.568 130.969]
 [101.024  91.95   69.682]
 [110.689  88.195  57.608]] 
 [[7.  7.  6.9]
 [7.3 7.3 7.5]
 [7.3 7.4 7.7]]
c 
 [[167.528 149.568 130.969]
 [101.024  91.95   69.682]
 [110.689  88.195  57.608]] 
 [[7.  7.  6.9]
 [7.3 7.3 7.5]
 [7.3 7.4 7.7]]
[np.float64(0.9931224231066144), np.float64(0.9938733256223707), np.float64(0.9798940435136263)]
code [0.681 1.5   2.2   4.9   0.1   0.6   0.3  ] sum|g| 1.754460158830387
[... 15 more lines not kept]
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/attempt.schema.json {"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reu
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c1.py <<'E'
import sys,pickle,json,numpy as np
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
D=sys.argv[1]; S=pickle.load(open(D+'/stim.pkl','rb')); R=pickle.load(open(D+'/subs.pkl','rb')); np.set_printoptions(precision=3,suppress=True,linewidth=160)
from scipy import stats
for (s,f),v in S.items():
    rate=P.RATES[P.F0S.index(f)]; I=np.concatenate([np.diff(p)/48. for d in v for p in d['pinds']]); n0=len(I)
    if s!='clicks': I=I[I<80]
    h,e=np.histogram(I,100); m=(e[h.argmax()]+e[h.argmax()+1])/2; inv=1000/rate
    print(s,f,len(v),'pulses/trial',np.mean([len(p) for d in v for p in d['pinds']]),'n',n0,len(I),'mode %.2f inv %.2f within10 %.3f mean %.2f median %.2f sd %.2f min %.2f max %.1f'%(m,inv,(abs(I-inv)<=.1*inv).mean(),I.mean(),np.median(I),I.std(),I.min(),I.max()),'info',np.mean([d['info'] for d in v],0),'rms',np.mean([d['rms'] for d in v]).round(5),{d['fs'] for d in v},{d['n'] for d in v}, 'maxpind',max(p.max() for d in v for p in d['pinds']))
print('ears same', [np.mean([np.isin(d['pinds'][0],d['pinds'][1]).mean() for d in S['clicks',f]]) for f in P.F0S])
print('story: male low/mid/high pulses per trial corr',np.corrcoef([[len(d['pinds'][0]) for d in S[s,f]] for s in('male','female') for f in P.F0S]))
for pre in ('all','code_all'):
    G=np.mean([r[pre] for r in R],0); i=P.between(0,6.5); i2=P.between(0,12)
    for si,s in enumerate(P.STIMULI):
        for fi,f in enumerate(P.F0S):
            w=G[si,fi,i]*1e3; t=P.T_MS[i]
            mx=[k for k in range(1,len(w)-1) if w[k]>w[k-1] and w[k]>=w[k+1]]; mn=[k for k in range(1,len(w)-1) if w[k]<w[k-1] and w[k]<=w[k+1]]
            pt=[(t[k],round(w[k]-w[min([m for m in mn if m>k])],1)) for k in mx if any(m>k for m in mn)]
            print(pre,s,f,[t[k] for k in mx],pt)
F=P.list_files()
import requests
q='{ snapshot(datasetId: "ds005340", tag: "1.0.2") { files(recursive: true) { filename size directory id } } }'
o={f['filename']:f for f in requests.post(P.API,json={'query':q}).json()['data']['snapshot']['files'] if not f['directory']}
print('version diff',len(o),len(F),[k for k in set(o)|set(F) if (o.get(k)or{}).get('id')!=(F.get(k)or{}).get('id')])
ids=[f['id'] for k,f in F.items() if k.endswith(('.hdf5','.eeg'))]; print('unique',len(ids),len(set(ids)))
for s in (1,2,9):
    ev,mk=P.read_events(F,s); st=mk[mk[:,0]==1,1]; d=P.decode_triggers(mk); si=ev.trial_type.str.split('_',expand=True)
    print(s,len(ev),set(ev['sample'].values-st), (d[:,0]==si[0].map(P.STIMULI.index)).all(),(d[:,1]==si[1].map(P.F0S.index)).all(),(d[:,2]==ev.token).all(), ev.value.unique(), abs(ev.onset*1e4-ev['sample']).max(), ev.groupby('trial_type').token.nunique().to_dict(), set((mk[mk[:,0]==2,1]-st)))
E
$TMPDIR/env/bin/python $TMPDIR/c1.py $TMPDIR
cd $TMPDIR; python3 - <<'E'
import re
for f in ('e.xml','m.xml'):
    s=re.sub(r'<[^>]+>',' ',open(f).read()); s=re.sub(r'\s+',' ',s)
    print('#####',f, len(re.findall('click-evoked|click ABR|clicks',s)))
    for m in list(re.finditer(r'[Ww]ave V[^.]{0,120}(μV|µV|larger|amplitude)|[Dd]ata availab|exp(eriment)? 2 [^.]{0,60}(11|n =)|1\.\d+ ?± ?0\.\d+',s))[:25]: print('--',s[max(0,m.start()-120):m.end()+160])
E
```

**Agent calls Bash**

```bash
sed -n 470,520p tools/entry.py; python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json')); print(json.dumps(d['properties']['findings'])[:5000]); print(json.dumps(d['properties']['inputs'])[:900]); print([k for k in d['properties']])
E
python3 - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:6]: print('###',c.cell_type,c.metadata,'\n',c.source[:1800])
for c in nb.cells[-3:]: print('###',c.cell_type,c.metadata,'\n',c.source[:2500])
E
```

```
clicks low 30 pulses/trial 1220.0 n 73140 73140 mode 0.42 inv 8.13 within10 0.070 mean 8.19 median 5.71 sd 8.03 min 0.02 max 79.1 info [123.] rms 0.00159 {48000} {480000} maxpind 479991
clicks mid 30 pulses/trial 1500.0 n 89940 89940 mode 0.36 inv 6.67 within10 0.074 mean 6.66 median 4.62 sd 6.61 min 0.02 max 68.1 info [150.] rms 0.00177 {48000} {480000} maxpind 479994
clicks high 30 pulses/trial 1820.0 n 109140 109140 mode 0.38 inv 5.46 within10 0.073 mean 5.49 median 3.81 sd 5.48 min 0.02 max 72.0 info [183.] rms 0.00195 {48000} {480000} maxpind 479991
male low 120 pulses/trial 722.9916666666667 n 86639 84664 mode 7.61 inv 8.13 within10 0.317 mean 8.23 median 7.77 sd 4.93 min 0.02 max 80.0 info [ 66.86  302.904 123.691  32.384] rms 0.00998 {48000} {480000} maxpind 479195
male mid 120 pulses/trial 862.3333333333334 n 103360 101410 mode 6.01 inv 6.67 within10 0.323 mean 6.96 median 6.44 sd 4.46 min 0.02 max 79.9 info [ 80.866 303.142 150.3    36.386] rms 0.00999 {48000} {480000} maxpind 479328
male high 120 pulses/trial 1055.5416666666667 n 126545 124576 mode 5.22 inv 5.46 within10 0.314 mean 5.65 median 5.25 sd 3.98 min 0.02 max 79.9 info [ 97.15  357.447 183.508  44.186] rms 0.01 {48000} {480000} maxpind 479392
female low 120 pulses/trial 647.5 n 77580 75345 mode 8.42 inv 8.13 within10 0.298 mean 8.58 median 8.25 sd 5.08 min 0.02 max 80.0 info [ 67.64  234.88  122.432  28.302] rms 0.00998 {48000} {480000} maxpind 479119
female mid 120 pulses/trial 804.8333333333334 n 96460 94300 mode 6.82 inv 6.67 within10 0.298 mean 7.06 median 6.75 sd 4.82 min 0.02 max 80.0 info [ 72.27  280.276 149.295  34.571] rms 0.00998 {48000} {480000} maxpind 479174
female high 120 pulses/trial 1016.675 n 121881 119774 mode 6.01 inv 5.46 within10 0.293 mean 5.68 median 5.48 sd 4.39 min 0.02 max 79.8 info [ 79.877 339.815 181.983  42.712] rms 0.00999 {48000} {480000} maxpind 479360
ears same [np.float64(0.0022950819672131148), np.float64(0.0032888888888888894), np.float64(0.0035897435897435
[... 44 more lines not kept]
```

```
if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
    return report


def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')


# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
# from one run to the next (docs/protocol.md, Author, step 3).
UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")


def _derivation_checks(report: Report, where, code: str) -> None:
    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p1.py <<'E'
import sys,pickle,numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
D=sys.argv[1]; S=pickle.load(open(D+'/stim.pkl','rb')); R=pickle.load(open(D+'/subs.pkl','rb')); M=pickle.load(open(D+'/model_methods.pkl','rb'))
fig,ax=plt.subplots(3,3,figsize=(15,11)); c=['k','tab:blue','tab:orange']
for f in range(3):
    for s in range(3):
        for r,(k,A) in enumerate((('all',np.mean([x['all'] for x in R],0)),('null',np.mean([x['null'] for x in R],0)),('model',M))):
            ax[r,f].plot(P.T_MS,A[s,f]*1e3,c=c[s],label=P.STIMULI[s]); ax[r,f].set_xlim(-10,15); ax[r,f].set_xticks(range(-10,16)); ax[r,f].set_ylim(-110,110); ax[r,f].set_title(k+P.F0S[f]); ax[r,f].grid(alpha=.3)
ax[0,0].legend(); plt.tight_layout(); plt.savefig(D+'/p.png',dpi=70)
for (s,f),v in S.items():
    if s=='clicks': continue
    I=np.concatenate([np.diff(d['pinds'][0])/48. for d in v]); I=I[I<80]; h,e=np.histogram(I,100); m=(e[h.argmax()]+e[h.argmax()+1])/2; inv=1000/P.RATES[P.F0S.index(f)]
    print(s,f,'%.5f %.5f dev %.4f'%(m,inv,m/inv-1), np.sort(h)[-3:], e[1]-e[0], 'inv from half-rate', (abs(I-inv)<=.2*inv).mean(),(abs(I-inv)<=.5*inv).mean())
E
$TMPDIR/env/bin/python $TMPDIR/p1.py $TMPDIR
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p.png"
}
```

```
male low 7.61490 8.13008 dev -0.0634 [12056 14216 15199] 0.799375 inv from half-rate 0.5919635264102806 0.9178871775488991
male mid 6.00990 6.66667 dev -0.0985 [16948 18267 22850] 0.7985416666666667 inv from half-rate 0.6049206192683168 0.9399566117739868
male high 5.21542 5.46448 dev -0.0456 [21595 28252 31830] 0.7991666666666667 inv from half-rate 0.5957889160030825 0.9301390315951709
female low 8.41646 8.13008 dev 0.0352 [10404 11175 11522] 0.7995833333333334 inv from half-rate 0.5718229477735749 0.9594266374676488
female mid 6.81552 6.66667 dev 0.0223 [15203 16758 17493] 0.799375 inv from half-rate 0.5734040296924708 0.9557264050901378
female high 6.00521 5.46448 dev 0.0990 [20367 25540 25935] 0.7979166666666667 inv from half-rate 0.5657822231870022 0.9388431546078447
```

Result: no output.

**Agent**

Waves I, III and V are clear in the click responses, and the null (mismatched pulse trains) is flat. Two last checks before writing: where the amplifier saturations fall, and the unusual tail trials.

**Agent calls Bash**

```bash
cat > $TMPDIR/s1.py <<'E'
import sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
def f(a):
    F,s=a; ev,mk=P.read_events(F,s); x=P.read_eeg(F,s); bad=np.flatnonzero((np.abs(x)>8000).any(1)); st=ev['sample'].values
    k=np.searchsorted(st,bad,side='right')-1; ins=(k>=0)&(bad<st[k]+100000)
    big=np.flatnonzero((np.abs(x-np.median(x,0))>500).any(1)); k2=np.searchsorted(st,big,side='right')-1; i2=(k2>=0)&(big<st[k2]+100000)
    d=P.decode_triggers(mk); si=ev.trial_type.str.split('_',expand=True)
    ok=(d[:,0]==si[0].map(P.STIMULI.index)).all() and (d[:,1]==si[1].map(P.F0S.index)).all() and (d[:,2]==ev.token).all()
    return s,len(bad),ins.sum(),sorted(set(k[ins]))[:9],ev.trial_type.iloc[sorted(set(k[ins]))].tolist()[:9],'first/last bad s',(bad.min()/1e4,bad.max()/1e4) if len(bad) else None,'trials>500uV',len(set(k2[i2])),'first trial s',st[0]/1e4,'last end',st[-1]/1e4+10,'rec',len(x)/1e4,'trig ok',ok,set(ev['sample'].values-mk[mk[:,0]==1,1]), 'nan',int(np.isnan(x).sum())
if __name__=='__main__':
    F=P.list_files()
    with ProcessPoolExecutor(3) as p:
        for r in p.map(f,[(F,s) for s in range(1,16)]): print(r)
E
$TMPDIR/env/bin/python $TMPDIR/s1.py; date -u
(cd $TMPDIR && timeout 100 uv pip install -q --python env/bin/python cochlea 2>&1 | tail -4)
```

```
(1, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 7, 'first trial s', np.float64(47.3299), 'last end', np.float64(8212.8641), 'rec', 8230.3, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(2, 135319, np.int64(13255), [np.int64(167)], ['male_high'], 'first/last bad s', (np.float64(1951.9536), np.float64(5273.6864)), 'trials>500uV', 1, 'first trial s', np.float64(210.3099), 'last end', np.float64(8699.2656), 'rec', 8713.0, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(3, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 5, 'first trial s', np.float64(189.8876), 'last end', np.float64(8355.2291), 'rec', 8362.95, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(4, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 4, 'first trial s', np.float64(100.1255), 'last end', np.float64(8394.2815), 'rec', 8407.45, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(5, 2946658, np.int64(0), [], [], 'first/last bad s', (np.float64(3377.9626), np.float64(3938.7509)), 'trials>500uV', 3, 'first trial s', np.float64(9.5993), 'last end', np.float64(8770.0072), 'rec', 8776.25, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(6, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 8, 'first trial s', np.float64(149.3056), 'last end', np.float64(8361.9463), 'rec', 8373.8, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(7, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 1, 'first trial s', np.float64(92.7865), 'last end', np.float64(8261.9698), 'rec', 8273.55, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(8, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 0, 'first trial s', np.float64(278.6275), 'last end', np.float64(8995.9601), 'rec', 9013.5, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(9, 0, np.int64(0), [], [], 'first/last bad s', None, 'trials>500uV', 0, 'first trial s', np.float64(119.7602), 'last end', np.float64(8303.0426), 'rec', 8314.85, 'trig ok', np.True_, {np.int64(8)}, 'nan', 0)
(10,
[... 10 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/66dcb2c6ed3bf78198cc0b65202553c3/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/66dcb2c6ed3bf78198cc0b65202553c3/dataviz/references; grep -n "#" palette.md | sed -n 1,45p; ls -la ~/work/encore-registry/encore-registry/executed 2>&1 | head -3; grep -n "PYTHON_VERSION =" ~/work/encore-registry/encore-registry/tools/entry.py; cd - >/dev/null; sed -n 1,30p summaries/README* 2>/dev/null; grep -rn "summaries\|summary file" docs/protocol.md | head
```

```
1:# Reference palette
8:## How to use these values
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
47:## Categorical palette
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat, sys
from nbformat.v4 import new_notebook, new_markdown_cell as M_, new_code_cell as C_
cells=[]
def md(s): cells.append(M_(s.strip()))
def code(s,*tags):
    c=C_(s.strip()); 
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
import yaml
claims={c['id']:c for c in yaml.safe_load(open('claims/polonenko-2024.yaml'))['claims']}
def claim(i,extra=''):
    c=claims[i]; md(f"## {i}\n\n> {c['statement']}\n\nSource: {c['source']}.\n\n{extra}")
BL={'fig1b-ratio-as-in-previous-work':'blocked: dataset missing','click-speech-gap-smaller-than-before':'blocked: data missing'}
rows='\n'.join(f"| {i} | {c.get('data','dataset')} | {BL.get(i,'tested')} |" for i,c in claims.items())
md(f"""
# Reproducing Polonenko & Maddox (2024) from OpenNeuro ds005340

**Paper.** Polonenko MJ, Maddox RK (2024). Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech. *JASA Express Letters* 4(11), 114401. [doi:10.1121/10.0034329](https://doi.org/10.1121/10.0034329). The claims file was written from the version of record in PubMed Central (PMC11558516), without the supplement, and from the paper's code (github.com/polonenkolab/peaky_pitchshift, commit 052235e).

**Dataset.** [OPENNEURO:ds005340](https://openneuro.org/datasets/ds005340/versions/1.0.4), snapshot 1.0.4, doi:10.18112/openneuro.ds005340.v1.0.4. The paper cites snapshot 1.0.2; the README of its code cites 1.0.4, which is also the newest. The two hold the same data: only `README`, `CHANGES` and `dataset_description.json` differ, as the version check below shows. 1.0.4 is pinned because it carries the fuller README.

**What it holds.** Raw EEG of 15 participants (two channels, 10 kHz, 810 trials of 10 s each) and one HDF5 file per stimulus with the audio, the click or glottal pulse times, and the output of an auditory nerve model. It holds no ABRs, no picked peaks and no modeled ABRs.

**Two orders of filtering.** The Methods filter the raw EEG at 150 to 2000 Hz and then derive the ABRs. The paper's code filters the raw EEG at 1 to 2000 Hz, derives the ABRs, and filters those at 150 to 2000 Hz. Only the trial weights differ. As the claims file says, the Methods are the main result ("Methods" below) and decide the outcomes; the code is a variant ("code") and is shown beside them throughout.

**Wave V.** The authors picked wave V by eye and the picks are not public (reading B1 of the claims file). Readings B2 (maximum and minimum from 6.5 to 10 ms, the paper's automatic picker) and B3 (maximum from 6.5 to 10 ms and the lowest point after it up to 12 ms) are both run. B3 is nearest to the Methods' wording and gives the measured values.

**Outside inputs.** The constants of the brainstem stage of the ABR model (Verhulst et al. 2018, `ic_cn2018.py` in the paper's repository) and its grid search. No random numbers are drawn in this notebook.

| Claim | Data | Status |
|---|---|---|
{rows}
""")
code("""
import itertools
import json
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
import statsmodels.formula.api as smf
from scipy import stats

import peaky as P

pd.set_option("display.width", 180)
pd.set_option("display.max_columns", 30)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666",
                     "xtick.color": "#666666", "ytick.color": "#666666", "text.color": "#191919"})
COLOR = {"male": "#257de0", "female": "#f47230", "clicks": "#00b894"}

t0 = time.time()
files = P.list_files()
stim = P.load_stimuli(files)
t1 = time.time()
subs = P.all_subjects(files, stim)
print(f"{len(files)} files in snapshot {P.VERSION}; 810 stimuli in {t1 - t0:.0f} s, {len(subs)} recordings in {time.time() - t1:.0f} s")

# ABRs in microvolts: (participant, stimulus, f0, time), stimulus and f0 in the order of P.STIMULI and P.F0S
abr = {"Methods": np.array([s["all"] for s in subs]), "code": np.array([s["code_all"] for s in subs])}
half = {"Methods": np.array([s["half"] for s in subs]), "code": np.array([s["code_half"] for s in subs])}
null = np.array([s["null"] for s in subs])
PICK = {"B3": P.pick_b3, "B2": P.pick_b2}
CLICKS, MALE, FEMALE = 0, 1, 2
""")
md("## Data check")
code("""
people = P.read_table(files, "participants.tsv")
print(f"Participants: {len(people)}, age {people.age.mean():.1f} +/- {people.age.std():.1f} (paper 24.1 +/- 6.1), "
      f"{people.age.min()} to {people.age.max()} years, {people.gender.value_counts().to_dict()} (paper 5 male, 10 female)")
print("Highest hearing threshold (dB HL):", people.filter(regex="^[lr]_").max().max(), "; missing:", int(people.filter(regex="^[lr]_").isna().sum().sum()))

rows = []
for s in subs:
    ev, mk = P.read_events(files, s["sub"])
    dec, name = P.decode_triggers(mk), ev.trial_type.str.split("_", expand=True)
    agree = ((dec[:, 0] == name[0].map(P.STIMULI.index)) & (dec[:, 1] == name[1].map(P.F0S.index)) & (dec[:, 2] == ev.token)).sum()
    rows.append({"sub": s["sub"], "minutes": s["n_samples"] / P.FS / 60, "trials": len(ev),
                 "per condition": "/".join(map(str, sorted(ev.trial_type.value_counts().unique()))),
                 "tokens unique": not ev.duplicated(["trial_type", "token"]).any(),
                 "triggers = table": int(agree), "sample - marker": sorted({int(v) for v in ev["sample"].values - mk[mk[:, 0] == 1, 1]}),
                 "end triggers": s["n_pairs"], "clock ratio": s["ratio"],
                 "raw min uV": s["raw_range"][0], "raw max uV": s["raw_range"][1],
                 "median trial SD uV": np.median(np.concatenate([v.ravel() for v in s["trial_sd"].values()])),
                 "max trial SD uV": max(v.max() for v in s["trial_sd"].values())})
print("\\nRecordings:")
print(pd.DataFrame(rows).round(6).to_string(index=False, float_format=lambda v: f"{v:.6g}"))

print("\\nStimuli:")
rows = []
for (s, f), v in stim.items():
    rows.append({"condition": f"{s}_{f}", "trials": len(v), "audio Hz": {d["fs"] for d in v}, "seconds": {d["n"] / d["fs"] for d in v},
                 "audio rms": np.mean([d["rms"] for d in v]), "pulses per trial": np.mean([len(p) for d in v for p in d["pinds"]]),
                 "stored mean f0 or rate (Hz)": np.mean([d["info"][0 if s == "clicks" else 2] for d in v])})
print(pd.DataFrame(rows).round(4).to_string(index=False))
data_ids = [f["id"] for n, f in files.items() if n.endswith((".eeg", ".hdf5"))]
print(f"\\nRecordings and stimuli deposited twice (same checksum): {len(data_ids) - len(set(data_ids))} of {len(data_ids)}")
""", "sanity")
code("""
# Clock check: wave V amplitude with each trial's own pulse times, and with another trial's (the code's shuffle).
i = P.between(2, 12)
true_sd, null_sd = abr["Methods"][..., i].std(-1), null[..., i].std(-1)
print("SD of the ABR from 2 to 12 ms (nV), mean over participants; rows clicks, male, female; columns 123, 150, 183 Hz")
print("own pulse times:\\n", (true_sd.mean(0) * 1e3).round(1), "\\nanother trial's:\\n", (null_sd.mean(0) * 1e3).round(1))
print("Lowest ratio of the two over conditions, per participant:", (true_sd / null_sd).min((1, 2)).round(1).tolist())
print("Conditions (of 135) where the ABR is not above its null:", int((true_sd <= null_sd).sum()))
c = np.corrcoef(abr["Methods"][..., P.between(0, 15)].reshape(15, -1))
print("Highest correlation between two participants' nine ABRs (identical recordings would give 1):", c[np.triu_indices(15, 1)].max().round(3))
""", "sanity")
code("""
# Is the snapshot the paper cites the same data?
q = '{ snapshot(datasetId: "ds005340", tag: "1.0.2") { files(recursive: true) { filename id directory } } }'
old = {f["filename"]: f["id"] for f in requests.post(P.API, json={"query": q}, timeout=120).json()["data"]["snapshot"]["files"] if not f["directory"]}
print("Files that differ between 1.0.2 and 1.0.4:", sorted(k for k in set(old) | set(files) if old.get(k) != files.get(k, {}).get("id")))
print("\\nChecksums of the recordings read:")
for s in range(1, 16):
    print(" ", P.sub_file(s, "eeg.eeg"), files[P.sub_file(s, "eeg.eeg")]["id"])
listing = "".join(f"{n} {f['id']}\\n" for n, f in sorted(files.items()) if n.startswith("stimuli/"))
import hashlib
print("stimuli: SHA-256 of the sorted list of names and ids of the", listing.count("\\n"), "files:", hashlib.sha256(listing.encode()).hexdigest())
""","sanity")
md("""
What the checks show:

- 15 participants with the paper's ages and sexes, 810 trials each (30 per click rate, 120 per speech condition), every stimulus file played once to each participant.
- The trial table agrees with the trigger codes in the raw markers for every trial, and all start and end triggers are present. The amplifier and sound card clocks differ by about 25 parts per million, which is corrected.
- EEG, triggers and pulse times share a clock: the ABR stands above its null, made with another trial's pulses, in the numbers above. The values are in microvolts, as the header says.
- The stored mean f0 matches the condition (within 2 Hz of 123, 150 and 183 Hz).
- No recording or stimulus is deposited twice.
""")
md("## Problems found in the data\n\nEach cell loads only what it needs and can be run by itself.")
code("""
import peaky as P
files = P.list_files()
ev, markers = P.read_events(files, 1)
shift = ev["sample"].values - markers[markers[:, 0] == 1, 1]
print("events.tsv sample minus start trigger:", set(shift.tolist()), "samples at 10 kHz, so 0.8 ms")
print("Paper, Data collection: 'The 0.9 ms earphone tubing delay was corrected during preprocessing.'")
print("README gives an amount in ms:", any("ms" in l.split() and "tubing" in l for l in P.read_text(files, "README").splitlines()))
""", "finding-tubing-delay")
code("""
import numpy as np
import peaky as P
files = P.list_files()
for name in ("low", "mid", "high"):
    d = P.read_stimulus((files[f"stimuli/clicks_{name}/clicks_{name}_000_regress.hdf5"]["urls"][0], "clicks"))
    left, right = d["pinds"]
    print(f"clicks_{name}: stored rate {d['info'][0]:.0f} per s; {len(left)} left and {len(right)} right clicks in 10 s "
          f"({len(left) / 10:.0f} per s); {np.isin(left, right).sum()} at the same sample in both ears")
print("Paper: 'Stimuli were played diotically'")
""", "finding-click-trains")
code("""
import numpy as np
import peaky as P
files = P.list_files()
ev, _ = P.read_events(files, 2)
x = P.read_eeg(files, 2)
bad = np.flatnonzero((np.abs(x) > 8000).any(1))
trial = np.searchsorted(ev["sample"].values, bad, side="right") - 1
inside = (trial >= 0) & (bad < ev["sample"].values[trial] + 10 * P.FS)
print(f"sub-02: {len(bad) / P.FS:.1f} s beyond 8000 uV (range {x.min():.0f} to {x.max():.0f}); {inside.sum() / P.FS:.2f} s of it in trials",
      sorted(set(trial[inside].tolist())), ev.trial_type.iloc[sorted(set(trial[inside].tolist()))].tolist())
print("channels.tsv status:", P.read_table(files, P.sub_file(2, "channels.tsv")).status.tolist(), "; columns of events.tsv:", ev.columns.tolist())
""", "finding-saturation")
code("""
import peaky as P
files = P.list_files()
e = P.read_json(files, P.sub_file(1, "eeg.json"))
print("EEGReference:", e["EEGReference"], "; channels:", P.read_table(files, P.sub_file(1, "channels.tsv")).name.tolist())
print("Paper: 'Two bipolar channels were recorded with Fz referenced to each earlobe and the ground placed at Fpz.'")
print("\\nevents.json, token:", " ".join(P.read_json(files, "task-peakypitch_events.json")["token"]["Description"].split()))
print("Files with that name:", [n for n in files if "male001_highf0" in n], "; actual:", P.read_events(files, 1)[0].query("trial_type == 'male_high' and token == 1").stim_file.iloc[0])
print("\\nREADME names task-peaky_pitch_eeg.json:", "task-peaky_pitch_eeg.json" in P.read_text(files, "README"), "; in the snapshot:", "task-peaky_pitch_eeg.json" in files)
""", "finding-descriptions")
code("""
import io
import h5py
import peaky as P
files = P.list_files()
with h5py.File(io.BytesIO(P._get(files["stimuli/male_low/male_low_000_regress.hdf5"]["urls"][0])), "r") as h:
    a = h["expyfun/key_anm"]
    print("anm:", a.shape, "range", a[0].min(), "to", a[0].max(), "; attributes:", dict(a.attrs))
print("README:", [l.strip() for l in P.read_text(files, "README").splitlines() if "anm" in l or "used during analyses" in l])
print(f"Read with amp_models.py (divide by {P.M1}): summed firing rate up to {a_max / P.M1:.0f} per s" if (a_max := P.model_rate_max(files)) else "")
""", "finding-anm-undocumented")

md("""
## ABRs

The grand average ABRs of Figures 1(b) and 3(a). Shading is the standard error over 15 participants.
""")
code("""
fig, ax = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)
G = abr["Methods"] * 1e3
for fi, r in enumerate(P.RATES):
    for si, s in enumerate(P.STIMULI):
        m, e = G[:, si, fi].mean(0), G[:, si, fi].std(0) / 15 ** 0.5
        ax[fi].fill_between(P.T_MS, m - e, m + e, color=COLOR[s], alpha=0.2, lw=0)
        ax[fi].plot(P.T_MS, m, color=COLOR[s], lw=2, label={"clicks": "Clicks", "male": "Male speech", "female": "Female speech"}[s])
    ax[fi].set(title=f"{r} Hz", xlim=(-2, 13), xlabel="Latency (ms)", ylim=(-110, 110))
    ax[fi].axhline(0, color="#cccccc", lw=0.8, zorder=0)
ax[0].set_ylabel("Potential (nV)")
ax[0].legend(frameon=False, loc="upper left")
fig.tight_layout()
plt.show()
w = G.mean(0)[..., P.between(-2, 13)]
print(f"Plotted means range from {w.min():.0f} to {w.max():.0f} nV; none lies outside the axes.")
""")
code("""
# Wave V of every participant under both orders of filtering and both readings of the pick.
amp, lat, fit_amp, fit_lat = {}, {}, {}, {}
for k in abr:
    for b, pick in PICK.items():
        a, l = pick(abr[k])
        amp[k, b], lat[k, b] = a * 1e3, l                      # nV, ms
        fit_amp[k, b], fit_lat[k, b] = P.lmm(a * 1e3), P.lmm(l)
        at_edge = int(((l <= 6.5) | (l >= 10)).sum())
        print(f"\\n{k}, {b}: mean +/- SE of 15 participants; peaks at the edge of the window: {at_edge} of 135")
        print(pd.DataFrame({f"{r} Hz {q}": [f"{v[:, s, j].mean():.{n}f} +/- {v[:, s, j].std() / 15 ** 0.5:.{n}f}" for s in range(3)]
                            for q, v, n in (("nV", a * 1e3, 1), ("ms", l, 2)) for j, r in enumerate(P.RATES)}, index=P.STIMULI).to_string())

def show(term, fits, digits=2):
    \"\"\"One contrast of the mixed model under every variant.\"\"\"
    print(pd.DataFrame({f"{k}, {b}": f.loc[term] for (k, b), f in fits.items()}).T.assign(
        p=lambda d: d.p.map("{:.2g}".format)).round({"estimate": digits, "se": digits, "t": 2}).to_string())
""")
code("""
# The mixed model is computed in closed form (peaky.lmm), as the design is balanced. Check it against statsmodels' REML fit.
def long(v):
    s, k, r = np.meshgrid(range(15), P.STIMULI, P.RATES - 150, indexing="ij")
    return pd.DataFrame({"y": v.ravel(), "sub": s.ravel(), "stim": k.ravel(), "rate": r.ravel()})
for name, v, f in (("amplitude", amp["Methods", "B3"], fit_amp["Methods", "B3"]), ("latency", lat["Methods", "B3"], fit_lat["Methods", "B3"])):
    m = smf.mixedlm("y ~ C(stim, Treatment('male')) * rate", long(v), groups="sub").fit(reml=True)
    order = ["Intercept", "C(stim, Treatment('male'))[T.female]", "C(stim, Treatment('male'))[T.clicks]", "rate",
             "C(stim, Treatment('male'))[T.female]:rate", "C(stim, Treatment('male'))[T.clicks]:rate"]
    print(name, "largest coefficient difference:", np.abs(m.fe_params[order].values - f.attrs["beta"]).max().round(8),
          "; SE of female:", m.bse_fe[order[1]].round(5), "against", round(f.loc["male - female", "se"], 5),
          "; SD between participants", round(f.attrs["sd_participant"], 4), ", residual", round(f.attrs["sd_residual"], 4))
print("Degrees of freedom:", {k: set(f.df) for k, f in fit_amp.items()}, {k: set(f.df) for k, f in fit_lat.items()})
""")
claim('fig1b-natural-ratio')
code("""
def natural(v):
    return v[:, MALE, 0] / v[:, FEMALE, 2]
for k in abr:
    for name, v in (("(a) max - min, 2 to 12 ms", P.pick_window(abr[k])), ("(b) B3", amp[k, "B3"]), ("(b) B2", amp[k, "B2"])):
        q = natural(v)
        print(f"{k:8s} {name:26s} ratio {q.mean():.3f} +/- {q.std() / 15 ** 0.5:.3f}, median {np.median(q):.2f}, range {q.min():.2f} to {q.max():.2f}, "
              f"above 1 in {(q > 1).sum()} of 15; within 1.80 +/- 0.14: {abs(q.mean() - 1.80) <= 0.14}")
""","claim:fig1b-natural-ratio")
md("""**Result: reproduced.** The mean male/female ratio at natural f0 is 1.79 under reading (a), 1.80 under B3 and 1.78 under B2, against 1.80 in the paper, and it is above 1 in all 15 participants. With the code's order of filters reading (a) gives 1.80 +/- 0.14, the paper's value and standard error.""")
claim('fig1b-natural-male-earlier')
code("""
for k in abr:
    g = P.pick_b3(abr[k].mean(0))[1]
    l = lat[k, "B3"]
    d = l[:, MALE, 0] - l[:, FEMALE, 2]
    print(f"{k:8s} (a) grand average: male {g[MALE, 0]:.1f}, female {g[FEMALE, 2]:.1f}, difference {g[MALE, 0] - g[FEMALE, 2]:.1f} ms; "
          f"(b) mean of participants: male {l[:, MALE, 0].mean():.2f}, female {l[:, FEMALE, 2].mean():.2f}, difference {d.mean():.2f} ms, "
          f"male earlier in {(d < 0).sum()} of 15, equal in {(d == 0).sum()}")
print("B2 and B3 take the same peak:", all((lat[k, "B2"] == lat[k, "B3"]).all() for k in abr))
""","claim:fig1b-natural-male-earlier")
md("""**Result: reproduced.** Wave V to male speech is earlier by 0.5 ms on the grand average (7.5 against 8.0 ms) and by 0.46 ms on the mean of the participants (7.61 against 8.07 ms).""")
claim('fig3a-correlation-male-female',"Readings: (a) each narrator's ABR is the mean of the ABRs of the odd and of the even trials (the code); (b) the ABR of all trials.")
code("""
win = P.between(2, 12)
def corr(x, y):
    return np.array([[stats.pearsonr(x[s, f, win], y[s, f, win])[0] for f in range(3)] for s in range(x.shape[0])])
mf, eo = {}, {}
paper_mf, tol_mf = np.array([0.89, 0.89, 0.80]), np.array([0.089, 0.089, 0.08])
paper_eo, tol_eo = np.array([0.96, 0.93, 0.83]), np.array([0.096, 0.093, 0.083])
for k in abr:
    h = half[k]                                                    # participant, stimulus, f0, half, time
    mf[k, "a"] = corr(h[:, MALE].mean(2), h[:, FEMALE].mean(2))
    mf[k, "b"] = corr(abr[k][:, MALE], abr[k][:, FEMALE])
    eo[k] = corr(h[:, 1:, :, 0].mean(1), h[:, 1:, :, 1].mean(1))
    for r in "ab":
        m = np.median(mf[k, r], 0)
        print(f"{k:8s} ({r}) median male/female correlation {m.round(3)}, lowest {mf[k, r].min(0).round(2)}; "
              f"within tolerance of the paper {(abs(m - paper_mf) <= tol_mf).tolist()}")
print("paper, male/female:", paper_mf, "; paper, split-half:", paper_eo)
print("Mean distance of the code's medians (a) from the paper's male/female values:", abs(np.median(mf["code", "a"], 0) - paper_mf).mean().round(3),
      "; from its split-half values:", abs(np.median(mf["code", "a"], 0) - paper_eo).mean().round(3))
""","claim:fig3a-correlation-male-female")
md("""**Result: reproduced.** Under reading (a) the medians are 0.94, 0.92 and 0.88 at 123, 150 and 183 Hz, all within tolerance. The value at 183 Hz (0.877) is close to the upper limit of 0.88, and reading (b) passes it (0.882). With the code's order of filters reading (a) gives 0.90, 0.89 and 0.80, the paper's values to within 0.01, so the values printed as male/female in the text are the male/female ones and were not exchanged.""")
claim('fig3a-correlation-split-half')
code("""
tests = {}
for k in abr:
    m = np.median(eo[k], 0)
    print(f"\\n{k}: median split-half correlation {m.round(3)}, paper {paper_eo}; within tolerance {(abs(m - paper_eo) <= tol_eo).tolist()}")
    for r in "ab":
        t = [stats.wilcoxon(eo[k][:, f], mf[k, r][:, f]) for f in range(3)]
        q = stats.false_discovery_control([v.pvalue for v in t])
        tests[k, r] = q
        print(f"  male/female reading ({r}): W = {[float(v.statistic) for v in t]}, FDR-adjusted p = {q.round(3).tolist()}, "
              f"male/female lower in {(mf[k, r] < eo[k]).sum(0).tolist()} of 15; pattern (only 123 Hz) holds: {bool(q[0] < 0.05 and q[1] >= 0.05 and q[2] >= 0.05)}")
print("\\npaper: W = 10, 28, 44; p = 0.008, 0.109, 0.389")
""","claim:fig3a-correlation-split-half")
md("""**Result: partially reproduced.** Following the Methods, the pattern of tests holds: the male/female correlations are lower than the split-half ones at 123 Hz (adjusted p = 0.013) and not significantly so at 150 and 183 Hz (p = 0.60 and 0.23). The split-half median at 183 Hz is 0.94, outside the tolerance around 0.83; the other two are inside. With the code's order of filters the test statistics are exactly the paper's (W = 10, 28 and 44, p = 0.008, 0.109 and 0.389) and all three medians are within tolerance (0.96, 0.93 and 0.86). The paper's numbers therefore come from the code's order, not from the one the Methods describe. The printed 0.83 is not matched exactly by either.""")
claim('matched-f0-reduces-talker-difference')
code("""
for k in abr:
    for b in PICK:
        a, l = amp[k, b], lat[k, b]
        nat = [(a[:, MALE, 0] - a[:, FEMALE, 2]).mean(), natural(a).mean() - 1, (l[:, MALE, 0] - l[:, FEMALE, 2]).mean()]
        mat = [(a[:, MALE] - a[:, FEMALE]).mean(0), (a[:, MALE] / a[:, FEMALE]).mean(0) - 1, (l[:, MALE] - l[:, FEMALE]).mean(0)]
        for name, n0, m0 in zip(("(a) amplitude, nV", "(b) ratio - 1", "latency, ms"), nat, mat):
            print(f"{k:8s} {b} {name:18s} natural {n0:7.2f}; matched at 123, 150, 183 Hz {m0.round(2)}; removed {(100 * (1 - abs(m0) / abs(n0))).round().astype(int)} %; "
                  f"smaller at all three: {bool((abs(m0) < abs(n0)).all())}")
""","claim:matched-f0-reduces-talker-difference")
md("""**Result: reproduced.** At matched f0 the differences in amplitude, ratio and latency are all smaller than at natural f0, at all three f0s. The natural difference of 63 nV (B3) falls to 3, 21 and 13 nV, so 67 to 95% of it is removed; the latency difference of 0.46 ms falls to 0.11, 0.11 and 0.23 ms.""")
claim('fig3b-male-larger')
code("""
show("male - female", fit_amp)
print("paper: 16.3 +/- 5.1 nV, p = 0.002; tolerance 11.2 to 21.4")
d = (amp["Methods", "B3"][:, MALE] - amp["Methods", "B3"][:, FEMALE]).mean(1)
print(f"Methods, B3, mean over f0s per participant: male larger in {(d > 0).sum()} of 15, range {d.min():.0f} to {d.max():.0f} nV")
""","claim:fig3b-male-larger")
md("""**Result: reproduced.** Male wave V is larger by 12.0 nV (SE 4.5, p = 0.009) under B3 and by 14.5 nV (p = 0.001) under B2, both within 5.1 nV of the paper's 16.3. The code's order gives 14.4 and 16.5 nV.""")
claim('fig3b-male-earlier')
code("""
show("male - female", fit_lat, 3)
print("paper: -0.17 +/- 0.03 ms, p < 0.001; tolerance -0.20 to -0.14")
d = (lat["Methods", "B3"][:, MALE] - lat["Methods", "B3"][:, FEMALE]).mean(1)
print(f"Methods, mean over f0s per participant: male earlier in {(d < 0).sum()} of 15, range {d.min():.2f} to {d.max():.2f} ms")
""","claim:fig3b-male-earlier")
md("""**Result: reproduced.** Male wave V is earlier by 0.145 ms (SE 0.036, p = 1e-04), just inside the tolerance of 0.14 to 0.20 ms. The code's order gives 0.149 ms.""")
claim('fig3b-talker-difference-largest-at-150')
code("""
for k in abr:
    for b in PICK:
        d, e = amp[k, b][:, MALE] - amp[k, b][:, FEMALE], lat[k, b][:, MALE] - lat[k, b][:, FEMALE]
        print(f"{k:8s} {b} male - female at 123, 150, 183 Hz: amplitude {d.mean(0).round(1)} nV (SE {(d.std(0) / 15 ** 0.5).round(1)}), "
              f"largest at {P.RATES[d.mean(0).argmax()]} Hz; latency {e.mean(0).round(2)} ms")
""","claim:fig3b-talker-difference-largest-at-150")
md("""**Result: reproduced.** The amplitude difference is largest at 150 Hz under every variant: 3.0, 20.8 and 13.0 nV at 123, 150 and 183 Hz under B3. The latency difference is not largest there: it is 0.11, 0.11 and 0.23 ms.""")
for i,fits,dig,unit in (('fig3b-amplitude-falls-with-f0','fit_amp',2,'nV'),('fig3b-latency-rises-with-f0','fit_lat',4,'ms')):
    claim(i,"Readings of the test: (a) the coefficient of rate, which is the slope for male speech; (b) the main effect of rate in the model's ANOVA, which is the mean slope of the three stimuli (F = t squared, 1 numerator degree of freedom).")
    code(f"""
for term in ("slope male", "slope female", "mean slope (ANOVA)"):
    print("\\n" + term + " ({unit}/Hz)")
    show(term, {fits}, {dig})
""",f"claim:{i}")
    if unit=='nV': md("""**Result: reproduced.** Wave V falls by 0.85 nV per Hz for male and 1.00 nV per Hz for female speech (B3). The effect of f0 has p < 0.001 under both readings of the test and in every variant.""")
    else: md("""**Result: reproduced.** Wave V latency rises by 0.0038 ms per Hz for male and 0.0059 ms per Hz for female speech. The effect of f0 has p < 0.001 under both readings of the test. In the code's order the male slope is 0.0028 ms per Hz with p = 0.0065.""")
claim('fig3b-narrator-slopes-similar')
code("""
print("amplitude, nV/Hz (paper 0.07 +/- 0.21)")
show("slope female - male", fit_amp, 3)
print("\\nlatency, ms/Hz (paper 0.001 +/- 0.001); paper p > 0.419 for both")
show("slope female - male", fit_lat, 5)
""","claim:fig3b-narrator-slopes-similar")
md("""**Result: reproduced.** The interaction of narrator and f0 is not significant for amplitude (female minus male -0.15 nV/Hz, SE 0.18, p = 0.41) or latency (0.0022 ms/Hz, SE 0.0015, p = 0.14). The latency p-value is below the paper's bound of 0.419, and in the code's order it is 0.097.""")
claim('fig3b-female-smallest-latest')
code("""
for k in abr:
    for b in PICK:
        a, l = amp[k, b].mean(0), lat[k, b].mean(0)
        print(f"{k:8s} {b} female smallest at 123, 150, 183 Hz: {(a.argmin(0) == FEMALE).tolist()} (margin {(np.sort(a, 0)[1] - a[FEMALE]).round(1)} nV); "
              f"latest: {(l.argmax(0) == FEMALE).tolist()} (margin {(l[FEMALE] - np.sort(l, 0)[1]).round(2)} ms)")
""","claim:fig3b-female-smallest-latest")
md("""**Result: reproduced.** Female speech has the smallest mean amplitude and the longest mean latency at all three f0s in every variant. The margin at 123 Hz is small (3.0 nV under B3).""")
claim('fig3b-clicks-larger',"Readings of \"speech\": (a) male speech, the model's reference; (b) the mean of the two narrators.")
code("""
for term in ("clicks - male", "clicks - mean speech"):
    print("\\n" + term + " (nV)")
    show(term, fit_amp)
print("\\npaper: 35.1 +/- 5.1 nV, p < 0.001; tolerance 30.0 to 40.2")
""","claim:fig3b-clicks-larger")
md("""**Result: reproduced.** Wave V to clicks is larger than to male speech by 36.9 nV (B3) and 40.1 nV (B2), both within tolerance of 35.1, with p < 0.001. Against the mean of the narrators the difference is 42.9 nV, outside it.""")
claim('fig3b-clicks-earlier',"The same two readings of \"speech\".")
code("""
for term in ("clicks - male", "clicks - mean speech"):
    print("\\n" + term + " (ms)")
    show(term, fit_lat, 3)
print("\\npaper: -0.35 +/- 0.03 ms, p < 0.001; tolerance -0.38 to -0.32")
""","claim:fig3b-clicks-earlier")
md("""**Result: partially reproduced.** Clicks are earlier than speech with p < 0.001, but by more than the paper reports: 0.42 ms against male speech and 0.50 ms against both narrators, where the paper has 0.35 +/- 0.03. In the code's order the difference from male speech is 0.386 ms, just outside the tolerance. The automatic pick of the peak in place of the authors' picks by eye may explain it.""")
claim('fig3b-click-slopes-similar',"Readings: (a) the signed difference, clicks minus male speech; (b) its size.")
code("""
for term, fits, d in (("slope clicks", fit_amp, 3), ("slope clicks - male", fit_amp, 3), ("slope clicks", fit_lat, 5), ("slope clicks - male", fit_lat, 5)):
    print("\\n" + term, "(nV/Hz)" if fits is fit_amp else "(ms/Hz)")
    show(term, fits, d)
print("\\npaper: slope differences 0.32 +/- 0.21 nV/Hz and 0.003 +/- 0.001 ms/Hz, both p < 0.001")
print("t of the paper's amplitude difference:", round(0.32 / 0.21, 2), "; p with 115 degrees of freedom:", round(2 * stats.t.sf(0.32 / 0.21, 115), 3))
""","claim:fig3b-click-slopes-similar")
md("""**Result: partially reproduced.** Wave V to clicks becomes smaller (-0.54 nV/Hz) and later (0.0024 ms/Hz) with rate, as for speech. The amplitude slope difference is 0.31 nV/Hz (B3), against 0.32 in the paper. The latency slope difference is -0.0014 ms/Hz, outside 0.003 +/- 0.001 as a signed value and as a size. Neither difference is significant here (p = 0.097 and 0.36), where the paper prints p < 0.001 for both; its own amplitude difference and standard error give p = 0.13.""")
claim('fig3a-clicks-distinct-early-waves',"""Both readings use the grand average from 0 to 6.5 ms: (a) clicks have at least two local maxima, each followed by a trough, and each speech waveform has fewer; (b) the two largest peak-to-following-trough amplitudes are both larger for clicks than for either narrator. As a check of what the measure picks up, (b) is also shown from 2 ms, after the deflection that the speech ABRs have at 0 to 1 ms, which is too early to be neural.""")
code("""
def early(w, lo, hi=6.5):
    \"\"\"(latency, peak to following trough in nV) of every local maximum in the window that a local minimum follows.\"\"\"
    i = P.between(lo, hi)
    v, t = w[i] * 1e3, P.T_MS[i]
    up = [n for n in range(1, len(v) - 1) if v[n - 1] < v[n] >= v[n + 1]]
    down = [n for n in range(1, len(v) - 1) if v[n - 1] > v[n] <= v[n + 1]]
    return [(float(t[n]), round(float(v[n] - v[min(m for m in down if m > n)]), 1)) for n in up if any(m > n for m in down)]

for k in abr:
    for fi, r in enumerate(P.RATES):
        e = [early(abr[k].mean(0)[s, fi], 0) for s in range(3)]
        n = [len(v) for v in e]
        top = np.array([sorted([p for _, p in v] + [0, 0], reverse=True)[:2] for v in e])
        late = np.array([sorted([p for _, p in early(abr[k].mean(0)[s, fi], 2)] + [0, 0], reverse=True)[:2] for s in range(3)])
        print(f"\\n{k}, {r} Hz: maxima (clicks, male, female) {n}; (a) holds: {n[0] >= 2 and max(n[1:]) < n[0] and max(n[1:]) < 2}")
        print(f"   two largest, nV: clicks {top[0]}, male {top[1]}, female {top[2]}; clicks larger: first {bool((top[0, 0] > top[1:, 0]).all())}, second {bool((top[0, 1] > top[1:, 1]).all())}")
        print(f"   from 2 ms:       clicks {late[0]}, male {late[1]}, female {late[2]}; clicks larger: first {bool((late[0, 0] > late[1:, 0]).all())}, second {bool((late[0, 1] > late[1:, 1]).all())}")
        for s in range(3):
            print("     ", P.STIMULI[s], e[s])
""","claim:fig3a-clicks-distinct-early-waves")
code("""
fig, ax = plt.subplots(1, 3, figsize=(13, 3.4), sharey=True)
for fi, r in enumerate(P.RATES):
    for si, s in enumerate(P.STIMULI):
        ax[fi].plot(P.T_MS, G[:, si, fi].mean(0), color=COLOR[s], lw=2, label=s)
    ax[fi].set(title=f"{r} Hz", xlim=(0, 6.5), ylim=(-25, 45), xlabel="Latency (ms)")
ax[0].set_ylabel("Potential (nV)")
ax[0].legend(frameon=False, loc="upper left")
fig.suptitle("Early waves of the grand average ABRs", y=1.02)
plt.show()
w = G.mean(0)[..., P.between(0, 6.5)]
print(f"Means in this window range from {w.min():.0f} to {w.max():.0f} nV; {int(((w < -25) | (w > 45)).sum())} of {w.size} samples lie outside the axes (the rise of wave V).")
""")
md("""**Result: partially reproduced.** The largest early wave is larger for clicks than for either narrator at all three rates: 25.0, 18.6 and 20.1 nV near 2.9 ms, the latency of wave I in these ABRs, against 6 to 14 nV for speech. The rest of the criterion fails. Clicks have a second maximum at 5.4 ms, where wave III falls, but it is a shoulder on wave V with a following trough of about 2 nV, and the second largest deflection of speech exceeds it. Speech waveforms have more local maxima, not fewer, some of them at 0 to 1 ms. Reading (b), which is nearest to the Discussion's wording, is adopted as an assumption: it holds for the first wave and not for the second. Under reading (a) alone the claim would not be reproduced.""")
claim('fig2-isi-distributions',"Readings for speech: (a) the centre of the fullest of 100 bins lies within 10% of the inverse of the mean f0; (b) more than half of the intervals do. For clicks, the fullest bin is nearer to zero than to the inverse of the rate, and the SD is within 10% of the mean.")
code("""
isi, rows = {}, []
for (s, f), v in stim.items():
    x = np.concatenate([np.diff(p) for d in v for p in d["pinds"]]) * 1e3 / P.FS_STIM
    kept = x if s == "clicks" else x[x < 80]
    isi[s, f] = kept
    inv = 1000 / P.RATES[P.F0S.index(f)]
    def mode(bins):
        h, e = np.histogram(kept, bins)
        return (e[h.argmax()] + e[h.argmax() + 1]) / 2
    row = {"condition": f"{s}_{f}", "n": len(kept), "left out": len(x) - len(kept), "1/f0": inv, "fullest bin": mode(100),
           "deviation %": 100 * (mode(100) / inv - 1), "200 bins %": 100 * (mode(200) / inv - 1), "median": np.median(kept), "mean": kept.mean(), "SD": kept.std(),
           "within 10%": np.mean(abs(kept - inv) <= 0.1 * inv), "within 20%": np.mean(abs(kept - inv) <= 0.2 * inv)}
    row["holds"] = (mode(100) < abs(mode(100) - inv) and abs(kept.std() / kept.mean() - 1) <= 0.1) if s == "clicks" else abs(mode(100) / inv - 1) <= 0.1
    rows.append(row)
print("Intervals in ms. 'holds': the click condition for clicks, reading (a) for speech.")
print(pd.DataFrame(rows).round(3).to_string(index=False))

fig, ax = plt.subplots(1, 3, figsize=(13, 3.2), sharey=True)
for fi, r in enumerate(P.RATES):
    for s in P.STIMULI:
        ax[fi].hist(isi[s, P.F0S[fi]], bins=100, density=True, histtype="step", lw=2, color=COLOR[s], label=s)
    ax[fi].axvline(1000 / r, color="#999999", lw=1, ls=":")
    ax[fi].set(title=f"{r} Hz (dotted: 1/f0)", xlim=(0, 27), xlabel="Interval (ms)")
ax[0].set_ylabel("Density")
ax[0].legend(frameon=False)
plt.show()
print("Beyond 27 ms, not drawn:", {f"{s}_{f}": f"{100 * np.mean(v > 27):.1f} %" for (s, f), v in isi.items()})
""","claim:fig2-isi-distributions")
md("""**Result: reproduced.** The click intervals behave as an exponential at all three rates: the fullest bin is near 0.4 ms and the SD is within 2% of the mean. For speech, reading (a) holds in all six conditions: the fullest bin is 2 to 10% from the inverse of the mean f0, with male speech at 150 Hz and female speech at 183 Hz at 9.9%, just inside the limit. Reading (b) fails: only 29 to 32% of the speech intervals lie within 10% of the inverse, and 57 to 60% within 20%.""")
md("""
## Modeled ABRs

The paper runs the Zilany et al. (2014) auditory nerve model on each stimulus and passes its output through the brainstem stages of Verhulst et al. (2018). The dataset stores, for every stimulus, the nerve model's rate summed over the 43 characteristic frequencies (`anm`; `create_regressors.py` calls it with the settings of the modeled ABRs: human, high spontaneous rate fibers, 125 Hz to 16 kHz, 65 dB). The stages after the nerve are linear filters, the same at every frequency, so applying them to the sum gives the same result as applying them to each frequency and summing. The nerve model is therefore not run again here. Scale and shift of waves I, III and V are set by the paper's grid search against the measured grand average ABR to 123 per s clicks, and used for all nine stimuli. The model's readings of the peak are (b) maximum and minimum from 6 to 12 ms and (c) maximum from 6 to 12 ms and the lowest point after it. The authors' picks and modeled ABRs, reading (a), are not in the dataset.
""")
code("""
waves = {k: P.model_waves(np.stack([d["rates"] for d in v]).reshape(len(v), -1, P.DUR * P.FS)).astype("f4") for k, v in stim.items()}
pulses = {k: [d["pinds"] for d in v] for k, v in stim.items()}
grid = [np.arange(1.2, 1.6, .1), np.arange(1.8, 2.3, .1), np.arange(4.9, 5.4, .1),                 # create_model.py
        np.arange(0, .4, .1), np.arange(.4, .7, .1), np.arange(.3, .6, .1)]
# The model is linear in the three waves, so each wave's ABR is computed once per shift.
basis = [{sh: P.model_abr(waves["clicks", "low"], pulses["clicks", "low"], "clicks", [float(j == i) for j in range(3)], [sh * (j == i) for j in range(3)])
          for sh in grid[3 + i]} for i in range(3)]
i85 = P.between(0, 8.5)
model, params = {}, {}
for k in abr:
    target = abr[k][:, CLICKS, 0].mean(0)
    err = {g: np.abs(sum(g[i] * basis[i][g[3 + i]] for i in range(3)) - target)[i85].sum() for g in itertools.product(*grid)}
    params[k] = min(err, key=err.get)
    print(f"{k:8s} best of {len(err)}: scales {np.round(params[k][:3], 1).tolist()}, added shifts {np.round(params[k][3:], 1).tolist()} ms; "
          f"summed error {err[params[k]]:.2f} uV against {np.abs(target[i85]).sum():.2f} for no model")
params["unadjusted"] = (1, 1, 1, 0, 0, 0)
for k, g in params.items():
    model[k] = np.array([[P.model_abr(waves[s, f], pulses[s, f], s, g[:3], g[3:]) for f in P.F0S] for s in P.STIMULI])
m_amp, m_lat = {}, {}
for k in model:
    for b, pick in (("c", P.pick_b3), ("b", P.pick_b2)):
        a, l = pick(model[k], 6, 12)
        m_amp[k, b], m_lat[k, b] = a * 1e3, l
        print(f"\\n{k}, reading ({b})")
        print(pd.DataFrame(np.hstack([a * 1e3, l]).round(1), index=P.STIMULI, columns=[f"{r} Hz {u}" for u in ("nV", "ms") for r in P.RATES]).to_string())
""")
code("""
fig, ax = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)
for fi, r in enumerate(P.RATES):
    for si, s in enumerate(P.STIMULI):
        ax[fi].plot(P.T_MS, model["Methods"][si, fi] * 1e3, color=COLOR[s], lw=2, label=s)
    ax[fi].axhline(0, color="#cccccc", lw=0.8, zorder=0)
    ax[fi].set(title=f"Model, {r} Hz", xlim=(-2, 13), ylim=(-110, 110), xlabel="Latency (ms)")
ax[0].set_ylabel("Modeled potential (nV)")
ax[0].legend(frameon=False, loc="upper left")
plt.show()
w = model["Methods"][..., P.between(-2, 13)] * 1e3
print(f"Plotted values range from {w.min():.0f} to {w.max():.0f} nV; none lies outside the axes.")
""")
claim('fig4-model-speech-f0-trend')
code("""
for key in m_amp:
    a, l = m_amp[key], m_lat[key]
    for n, s in ((MALE, "male"), (FEMALE, "female")):
        falls = bool((np.diff(a[n]) < 0).all())
        d = np.diff(l[n]).round(1)
        rises = bool((d >= 0).all() and (d == 0).sum() <= 1 and d.sum() > 0)
        print(f"{key[0]:10s} ({key[1]}) {s:6s} amplitude {a[n].round(1)} nV falls: {falls}; latency {l[n]} ms rises (one tie allowed): {rises}")
""","claim:fig4-model-speech-f0-trend")
md("""**Result: reproduced.** For both narrators the modeled wave V falls and becomes later from 123 to 183 Hz: 101, 92 and 70 nV at 7.3, 7.3 and 7.5 ms for male speech, and 111, 88 and 58 nV at 7.3, 7.4 and 7.7 ms for female speech. The male latency has one tie of a sample, which the criterion allows. Readings (b) and (c) agree.""")
claim('fig4-model-clicks-larger-earlier')
code("""
for key in m_amp:
    a, l = m_amp[key], m_lat[key]
    print(f"{key[0]:10s} ({key[1]}) clicks larger than both narrators at each rate: {(a[CLICKS] > a[1:].max(0)).tolist()} (by {(a[CLICKS] - a[1:].max(0)).round(1)} nV); "
          f"earlier: {(l[CLICKS] < l[1:].min(0)).tolist()} (by {(l[1:].min(0) - l[CLICKS]).round(1)} ms)")
""","claim:fig4-model-clicks-larger-earlier")
md("""**Result: reproduced.** Modeled wave V to clicks is larger than to either narrator by at least 57 nV and earlier by at least 0.3 ms at all three rates.""")
claim('fig4-model-click-latency-flat')
code("""
for key in m_lat:
    l = m_lat[key][CLICKS]
    print(f"{key[0]:10s} ({key[1]}) click latency {l} ms; (a) range at most one sample: {round(float(np.ptp(l)), 1) <= 0.1}; (b) no rise at every step: {not bool((np.diff(l) > 0).all())}")
for k in abr:
    l = lat[k, "B3"][:, CLICKS].mean(0)
    print(f"measured, {k}: {l.round(2)} ms, change from 123 to 183 per s {l[2] - l[0]:.2f} ms")
""","claim:fig4-model-click-latency-flat")
md("""**Result: reproduced.** Modeled click latency is 7.0, 7.0 and 6.9 ms, within one sample, while the measured mean latency rises by 0.15 ms from 123 to 183 per s.""")
claim('fig4-model-no-talker-difference')
code("""
for key in m_amp:
    d = m_amp[key][MALE] - m_amp[key][FEMALE]
    r = [np.corrcoef(model[key[0]][MALE, f][win], model[key[0]][FEMALE, f][win])[0, 1].round(3) for f in range(3)]
    ref = fit_amp["code" if key[0] == "code" else "Methods", "B3"].loc["male - female", "estimate"]
    print(f"{key[0]:10s} ({key[1]}) male - female {d.round(1)} nV, mean {d.mean():.1f}, measured {ref:.1f}; (a) male not larger at one f0 or more: {bool((d <= 0).any())}; "
          f"(b) mean smaller than measured: {bool(d.mean() < ref)}; correlation of the waveforms, 2 to 12 ms {[float(v) for v in r]}")
""","claim:fig4-model-no-talker-difference")
md("""**Result: reproduced.** Both readings hold. In the model male wave V is smaller than female at 123 Hz (by 9.7 nV) and larger at 150 and 183 Hz, and the mean difference of 2.1 nV is below the measured 12.0 nV. The two modeled waveforms correlate at 0.98 or more. At 183 Hz the model does give a difference of 12 nV in the measured direction.""")
claim('fig1b-ratio-as-in-previous-work',"""**Blocked: dataset missing.** The test needs the ABRs of the 11 participants of Polonenko and Maddox (2021), experiment 2. The recordings are public on Dryad (doi:10.5061/dryad.12jm63xwd, version 106756: `Exp2_Peaky_Speech_Narrators_Dataset.zip`, 4.8 GB, with the stimuli in four more files of 8.8 to 9.1 GB), but Dryad answers a file download with 401 unless it carries an account's token, which this run does not have. The ratios of this dataset's side of the test are under fig1b-natural-ratio.""")
claim('click-speech-gap-smaller-than-before',"""**Blocked: data missing.** The claim can be judged only with the click and speech wave V amplitudes of the two studies the paper cites, and neither gives both. Maddox and Lee (2018, doi:10.1523/ENEURO.0441-17.2018) scale each speech response to the size of the click responses and say that "no direct amplitude comparisons were made between click- and speech-derived responses". Polonenko and Maddox (2021, doi:10.7554/eLife.62329) report no click ABRs. The matched ratios of this dataset are given as the criterion asks, without a judgment.""")
code("""
for k in abr:
    for n, s in ((MALE, "male"), (FEMALE, "female")):
        q = amp[k, "B3"][:, CLICKS] / amp[k, "B3"][:, n]
        print(f"{k:8s} B3 click / {s:6s} wave V amplitude at 123, 150, 183 Hz: {q.mean(0).round(2)} (SE {(q.std(0) / 15 ** 0.5).round(2)})")
""","claim:click-speech-gap-smaller-than-before")
OUT=yaml.safe_load(open('attempts/polonenko-2024-01.yaml'))['outcomes']
tab='\n'.join(f"| {o['claim']} | {claims[o['claim']].get('data','dataset')} | {o['outcome'].replace('_',' ')}{': '+o['blocked_by'].replace('_',' ') if 'blocked_by' in o else ''}{' (assumed)' if o.get('assumed') else ''} |" for o in OUT)
md(f"""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Data | Outcome |
|---|---|---|
{tab}

**How the analysis differs from the paper's.**

- Wave V is picked by rule, as the authors' picks by eye are not public. Both rules of the claims file give the same outcome for every claim.
- The outcomes follow the Methods' order of filtering. The paper's numbers follow the code's: with it the Wilcoxon statistics are the paper's exactly, and so are the natural ratio and its standard error. One outcome would change with it, fig3a-correlation-split-half, which would be reproduced.
- The mixed model is computed in closed form, checked against statsmodels, in place of lme4 and lmerTest.
- The modeled ABRs start from the nerve model's output stored in the dataset; the nerve model is not run again.

**What was found about the dataset.** It is complete for every measured result of the paper, and the trial table, triggers and pulse times agree. The problems are minor: the size of the tubing correction (0.8 ms, where the paper says 0.9) and the scale and shift of the stored nerve model output are not documented, the click trains differ between the ears and have 1 click per s fewer than their stated rate at 123 and 183 per s, the reference electrode is given as FCz where the paper says Fz, one trial of sub-02 holds amplifier saturation that nothing marks, and two descriptions name files that do not exist.
""")
nb=new_notebook(cells=cells); nb.metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}}
for i,c in enumerate(cells): c['id']=f'c{i:03d}'
nbformat.write(nb,'entries/polonenko-2024/reproduce_polonenko_2024.ipynb')
PYEOF
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
s=s.replace('''print(f"Read with amp_models.py (divide by {P.M1}): summed firing rate up to {a_max / P.M1:.0f} per s" if (a_max := P.model_rate_max(files)) else "")''','''print("Unit, scale, shift or meaning of the two rows given in the README:", False if not any(w in P.read_text(files, "README") for w in ("polarity", "spikes", "shifted by")) else True)''')
s=s.replace('''    print("anm:", a.shape, "range", a[0].min(), "to", a[0].max(), "; attributes:", dict(a.attrs))''','''    print("anm:", a.shape, "range", a[0].min(), "to", a[0].max(), "; attributes:", dict(a.attrs))
    print(f"Row 0 over the scale factor of amp_models.py ({P.M1}): up to {a[0].max() / P.M1:.0f} spikes per s, summed over {P.N_CF} frequencies")''')
open(p,'w').write(s)
E
cat > entries/polonenko-2024/entry.yaml <<'E'
schema_version: 1
name: polonenko-2024
type: reproduction
title: Brainstem responses to speech and clicks at matched f0 (Polonenko & Maddox 2024)
description: Tests the findings of Polonenko and Maddox (2024) on OpenNeuro ds005340, which holds the
  EEG of 15 participants listening to clicks and to peaky speech of two narrators at three mean f0s.
  It derives the auditory brainstem responses from the raw EEG, compares wave V between narrators,
  f0s and clicks, and models the responses from the auditory nerve output stored with the stimuli.
license: Apache-2.0
notebooks:
- path: reproduce_polonenko_2024.ipynb
  title: Reproducing Polonenko & Maddox (2024) from OpenNeuro ds005340
  runtime_minutes: 7
helpers:
- peaky.py
related:
- id: openneuro:ds005340/1.0.4
  relation: uses_data
- id: doi:10.1121/10.0034329
  relation: reproduces
E
printf 'h5py\nmatplotlib\nnumpy\npandas\nrequests\nscipy\nstatsmodels\n' > entries/polonenko-2024/requirements.in
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cat > attempts/polonenko-2024-01.yaml <<'E'
schema_version: 3
id: polonenko-2024-01
datasets:
- archive: openneuro
  id: ds005340
  version: 1.0.4
  doi: 10.18112/openneuro.ds005340.v1.0.4
  relation: primary
missing_datasets:
- archive: dryad
  id: 12jm63xwd
  name: EEG of Polonenko and Maddox (2021), doi:10.5061/dryad.12jm63xwd, version 106756
  why: The 11 participants of its experiment 2 are the comparison group of Figure 1(b). The files are
    public, but Dryad answers a download with 401 unless it carries an account's token, which this
    run does not have, and they were not staged.
paper: doi:10.1121/10.0034329
date: 2026-12-29
entry: polonenko-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52590761781
inputs:
- what: The brainstem stage of the ABR model (Verhulst et al., 2018; ic_cn2018.py), its default shifts
    (amp_models.py) and the grid of scales and shifts (create_model.py), rewritten in peaky.py. Also
    the paper's analysis code, read for the details the claims file cites.
  source: https://github.com/polonenkolab/peaky_pitchshift at commit
    052235eaf000754ef1899ab59ad8398b0d439568
outcomes:
- claim: fig1b-natural-ratio
  outcome: reproduced
  measured: 1.786
  notes: Mean male/female ratio 1.786 (SE 0.105) under reading (a), 1.797 under B3 and 1.778 under B2,
    above 1 in all 15 participants. With the code's order of filters reading (a) gives 1.797 (SE
    0.139), which rounds to the paper's 1.80 ± 0.14.
  deviations: &pick
  - Wave V is picked by rule (B2 and B3 of the claims file), not by eye. The authors' picks are not
    in the dataset or the code repository. Both rules give the same outcome.
- claim: fig1b-natural-male-earlier
  outcome: reproduced
  notes: On the grand average male 7.5 against female 8.0 ms; mean of participants 7.61 against 8.07
    ms, a difference of 0.46 ms. The code's order of filters gives the same direction.
  deviations: *pick
- claim: fig1b-ratio-as-in-previous-work
  outcome: blocked
  blocked_by: dataset_missing
  notes: Needs the ABRs of the 11 participants of Polonenko and Maddox (2021), experiment 2. That
    paper's data statement puts the recordings on Dryad (doi:10.5061/dryad.12jm63xwd). The listing of
    version 106756 is public and holds Exp2_Peaky_Speech_Narrators_Dataset.zip (4.8 GB) and the
    stimuli in four files of 8.8 to 9.1 GB; a download answers 401 without an account's token. The
    code's own file of these ABRs (exp_elife2_data.hdf5) is not in its repository.
- claim: fig3a-correlation-male-female
  outcome: reproduced
  measured: [0.944, 0.925, 0.877]
  notes: Medians under reading (a) 0.944, 0.925 and 0.877, all within tolerance, the last close to its
    limit of 0.88. Reading (b) gives 0.943, 0.930 and 0.882, the last just outside. With the code's
    order of filters reading (a) gives 0.895, 0.892 and 0.800, the paper's values to within 0.01. The
    printed values are therefore the male/female ones, although the code's print loop has its two
    labels exchanged.
  deviations:
  - Reading (a), the mean of the ABRs of odd and even trials, comes from analysis_plotting.py; the
    Methods do not say how each narrator's ABR is formed.
- claim: fig3a-correlation-split-half
  outcome: partially_reproduced
  measured: [0.977, 0.957, 0.939]
  notes: By the Methods' order of filters the pattern of tests holds (W = 12, 50 and 34, adjusted p =
    0.013, 0.599 and 0.227, male/female lower at 123 Hz in 14 of 15 participants), and the median at
    183 Hz (0.939) is outside 0.83 ± 0.083. With the code's order the statistics are exactly the
    paper's (W = 10, 28 and 44, p = 0.008, 0.109 and 0.389), the medians are 0.957, 0.927 and 0.863,
    all within tolerance, and the claim would be reproduced. The claims file makes the Methods the
    main result, so the outcome follows them.
  deviations:
  - The raw EEG is filtered at 150 to 2000 Hz before the ABRs are derived, as the Methods say; the
    paper's own numbers come from the code's order, shown as a variant.
- claim: matched-f0-reduces-talker-difference
  outcome: reproduced
  notes: Under B3 the natural difference of 63 nV falls to 3, 21 and 13 nV at 123, 150 and 183 Hz (67 to
    95% removed), the ratio of 1.80 to 1.03, 1.19 and 1.18, and the latency difference of 0.46 ms to
    0.11, 0.11 and 0.23 ms. The same holds under B2 and with the code's order of filters.
  deviations: *pick
- claim: fig3b-male-larger
  outcome: reproduced
  measured: 11.97
  notes: 12.0 nV (SE 4.5, p = 0.009) under B3 and 14.5 nV (SE 4.3, p = 0.001) under B2. With the code's
    order of filters 14.4 and 16.5 nV.
  deviations: &lmm
  - Wave V is picked by rule (B2 and B3 of the claims file), not by eye. The authors' picks are not
    in the dataset or the code repository. Both rules give the same outcome.
  - The mixed model is computed in closed form, which is exact for this balanced design, in place of
    lme4 and lmerTest. Coefficients and standard errors agree with statsmodels' REML fit.
- claim: fig3b-male-earlier
  outcome: reproduced
  measured: -0.145
  notes: -0.145 ms (SE 0.036, p = 1e-04), just inside the tolerance (-0.20 to -0.14). The code's order
    of filters gives -0.149 ms. B2 and B3 take the same peak.
  deviations: *lmm
- claim: fig3b-talker-difference-largest-at-150
  outcome: reproduced
  notes: Male minus female 3.0, 20.8 and 13.0 nV at 123, 150 and 183 Hz under B3, and largest at 150 Hz
    in every variant. The latency difference (0.11, 0.11 and 0.23 ms) is largest at 183 Hz, unlike the
    Discussion's "larger and earlier" at the middle f0.
  deviations: *pick
- claim: fig3b-amplitude-falls-with-f0
  outcome: reproduced
  notes: Slopes -0.85 nV/Hz for male and -1.00 for female speech (B3); p < 0.001 for the coefficient of
    rate and for its main effect, in every variant.
  deviations: *lmm
- claim: fig3b-latency-rises-with-f0
  outcome: reproduced
  notes: Slopes 0.0038 ms/Hz for male and 0.0059 for female speech; p = 4e-04 for the coefficient of rate
    and p < 0.001 for its main effect. With the code's order of filters the male slope is 0.0028
    ms/Hz, p = 0.0065.
  deviations: *lmm
- claim: fig3b-narrator-slopes-similar
  outcome: reproduced
  notes: Slope differences, female minus male, -0.15 nV/Hz (SE 0.18, p = 0.41) and 0.0022 ms/Hz (SE
    0.0015, p = 0.14), against 0.07 ± 0.21 and 0.001 ± 0.001 in the paper. The latency p-value is
    below the paper's bound of 0.419; with the code's order of filters it is 0.097.
  deviations: *lmm
- claim: fig3b-female-smallest-latest
  outcome: reproduced
  notes: Holds at all three rates in every variant. The smallest margins under B3 are 3.0 nV at 123 Hz
    and 0.11 ms at 123 and 150 Hz.
  deviations: *pick
- claim: fig3b-clicks-larger
  outcome: reproduced
  measured: 36.91
  notes: Against male speech, reading (a), 36.9 nV (SE 4.5) under B3 and 40.1 under B2, both within
    tolerance, p < 0.001. Against the mean of the narrators, reading (b), 42.9 and 47.3 nV, outside it.
  deviations: *lmm
- claim: fig3b-clicks-earlier
  outcome: partially_reproduced
  measured: -0.424
  notes: Clicks are earlier with p < 0.001, by 0.424 ms (SE 0.036) against male speech and 0.496 ms
    against the mean of the narrators, both outside 0.35 ± 0.03. With the code's order of filters the
    first is 0.386 ms, also outside. Picking by rule may explain the difference.
  deviations: *lmm
- claim: fig3b-click-slopes-similar
  outcome: partially_reproduced
  measured: [0.308, -0.00135]
  notes: Click wave V becomes smaller (-0.54 nV/Hz) and later (0.0024 ms/Hz) with rate. The amplitude
    slope difference is 0.308 nV/Hz under B3 and 0.261 under B2, within tolerance. The latency slope
    difference is -0.00135 ms/Hz, outside 0.003 ± 0.001 signed and as a size. Their p-values are 0.097
    and 0.36 where the paper prints p < 0.001 for both.
  deviations: *lmm
- claim: fig3a-clicks-distinct-early-waves
  outcome: partially_reproduced
  assumed: true
  notes: The largest early wave (at 2.9 ms) is larger for clicks at all three rates (25.0, 18.6 and 20.1
    nV against 6.1 to 13.9 for speech). The second is not (1.6 to 2.3 nV for clicks), and speech has
    more local maxima than clicks at two of the three rates or as many, never fewer than two, so
    reading (a) fails at every rate. Speech has deflections at 0 to 1 ms, too early to be neural,
    which both readings count. Question for the authors. In what latency windows were waves I and III
    picked, and by what measure are they more distinct for clicks?
  deviations:
  - Assumed that reading (b), nearest to the Discussion's "less distinct earlier component waves",
    decides, and that a larger first wave without a larger second is a partial reproduction. The
    paper gives no measure of distinctness. Under reading (a) alone the claim is not reproduced.
- claim: click-speech-gap-smaller-than-before
  outcome: blocked
  blocked_by: data_missing
  notes: Neither cited study gives click and speech amplitudes on one scale. Maddox and Lee (2018) scale
    speech responses to the click responses and state that no direct amplitude comparisons were made;
    Polonenko and Maddox (2021) report no click ABRs. Looked in the full text of both. The matched
    click/speech ratios of this dataset are printed in the notebook and not judged.
- claim: fig2-isi-distributions
  outcome: reproduced
  notes: Clicks hold at all rates (fullest bin near 0.4 ms, SD within 2% of the mean). Speech holds under
    reading (a) in all six conditions, with the fullest bin 2 to 10% from the inverse of the mean f0
    and two conditions at 9.9% (male 150 Hz, female 183 Hz). Reading (b) fails, as 29 to 32% of the
    speech intervals lie within 10% of the inverse.
  deviations:
  - The paper gives no measure of "close"; the readings and the 10% limit are the claims file's, and
    they differ. The criterion asks for one.
- claim: fig4-model-speech-f0-trend
  outcome: reproduced
  notes: Male 101, 92 and 70 nV at 7.3, 7.3 and 7.5 ms; female 111, 88 and 58 nV at 7.3, 7.4 and 7.7 ms.
    Readings (b) and (c) agree. The grid search against this attempt's click ABR gives scales 1.4, 2.2
    and 4.9 and added shifts 0, 0.6 and 0.3 ms.
  deviations: &model
  - The auditory nerve model is not run again. Its output for every stimulus is stored in the dataset
    (anm), made by the paper's create_regressors.py with the settings of the modeled ABRs, and the
    later stages are linear, so they are applied to the stored sum over frequencies.
  - Wave V is picked by rule (readings b and c), as the authors' picks and modeled ABRs are not in
    the dataset.
- claim: fig4-model-clicks-larger-earlier
  outcome: reproduced
  notes: Clicks larger by 57 nV or more and earlier by 0.3 ms or more than either narrator at each rate.
  deviations: *model
- claim: fig4-model-click-latency-flat
  outcome: reproduced
  notes: Modeled click latency 7.0, 7.0 and 6.9 ms, within one sample, so reading (a) holds. The
    measured mean latency rises by 0.15 ms from 123 to 183 per s.
  deviations: *model
- claim: fig4-model-no-talker-difference
  outcome: reproduced
  notes: Modeled male minus female -9.7, 3.8 and 12.1 nV at 123, 150 and 183 Hz, mean 2.1 against 12.0
    measured, so both readings hold. The two modeled waveforms correlate at 0.98 or more. At 183 Hz the
    model gives a difference in the measured direction.
  deviations: *model
findings:
- kind: code_mismatch
  statement: The Methods filter the raw EEG at 150 to 2000 Hz before deriving the ABRs. The code
    (analysis_eeg.py) filters it at 1 to 2000 Hz and filters the ABRs at 150 to 2000 Hz afterwards,
    which changes the trial weights. The published numbers come from the code's order. It gives the
    paper's Wilcoxon statistics exactly (W = 10, 28 and 44), where the Methods' order gives 12, 50
    and 34.
  notebook: reproduce_polonenko_2024.ipynb
  output: claim:fig3a-correlation-split-half
- kind: methods_unavailable
  statement: Wave V was picked by eye, and neither the picks nor a rule for them are in the paper, its
    code or the dataset. Two automatic rules were run here and agree on every outcome, but the click
    latencies differ from the paper's. Question for the authors. Can the picked peaks (peak_data.csv)
    be added to the dataset, and which latency windows were used for waves I, III and V?
- kind: paper_inconsistency
  statement: The Results print p < 0.001 for the difference of 0.32 ± 0.21 nV/Hz between the click and
    speech amplitude slopes. That estimate and standard error give p = 0.13; the same contrast here
    has p = 0.097. The text calls the slopes similar.
  notebook: reproduce_polonenko_2024.ipynb
  output: claim:fig3b-click-slopes-similar
- kind: paper_inconsistency
  statement: The split-half median at 183 Hz is printed as 0.83. The analysis that gives the paper's test
    statistics exactly, and its other five medians to within 0.01, gives 0.863.
  notebook: reproduce_polonenko_2024.ipynb
  output: claim:fig3a-correlation-split-half
- kind: code_mismatch
  statement: In analysis_plotting.py the loop that prints the correlation medians has its labels exchanged
    ("m/f" is printed for even/odd). The text of the paper is right.
  notebook: reproduce_polonenko_2024.ipynb
  output: claim:fig3a-correlation-male-female
- kind: code_mismatch
  statement: create_model.py cannot produce the modeled speech ABRs as deposited. Its speech loop passes the
    audio of all trials to the model in place of one trial's, indexes one condition's pulse times by
    narrator and f0, and the step that applies the fitted scales to the nine stimuli is missing.
- kind: metadata_insufficient
  severity: minor
  statement: The onsets in events.tsv are moved by 8 samples (0.8 ms) from the start triggers to correct
    the tubing delay. The README says they are corrected and not by how much, and the paper gives the
    delay as 0.9 ms.
  versions: [1.0.2, 1.0.4]
  notebook: reproduce_polonenko_2024.ipynb
  output: finding-tubing-delay
- kind: other
  about: data
  severity: minor
  statement: The click trains of the two ears are independent, where the paper says all stimuli were played
    diotically. The 123 and 183 per s trains hold 122 and 182 clicks per s in each ear, while the
    files' rate field says 123 and 183.
  versions: [1.0.2, 1.0.4]
  notebook: reproduce_polonenko_2024.ipynb
  output: finding-click-trains
- kind: metadata_insufficient
  severity: minor
  statement: The auditory nerve model output stored with each stimulus (anm) has no unit or description of
    its two rows (the audio and its inverse), its scale factor (4.2767e-14) or its 1 ms shift. They
    can be read only from the paper's code. With them, the paper's modeled ABRs can be made from the
    dataset without running the nerve model.
  notebook: reproduce_polonenko_2024.ipynb
  output: finding-anm-undocumented
- kind: metadata_insufficient
  severity: minor
  statement: One male_high trial of sub-02 holds 1.3 s of amplifier saturation (beyond 8000 µV) that no
    column or annotation marks. The other saturated stretches of that recording lie between trials.
    Weighting trials by inverse variance removes its effect.
  versions: [1.0.2, 1.0.4]
  notebook: reproduce_polonenko_2024.ipynb
  output: finding-saturation
- kind: metadata_error
  severity: minor
  statement: The sidecars give the EEG reference as FCz, where the paper records Fz against each earlobe.
    The token description in events.json names a file pattern (male001_highf0) and the README a
    sidecar (task-peaky_pitch_eeg.json) that are not in the snapshot.
  notebook: reproduce_polonenko_2024.ipynb
  output: finding-descriptions
E
cat > $TMPDIR/dev.py <<'E'
# execute the notebook's code with cached loads, to debug it quickly
import sys,pickle,os,nbformat,traceback
import matplotlib; matplotlib.use('Agg')
D=sys.argv[1]; sys.path.insert(0,'entries/polonenko-2024'); import peaky as P
P.load_stimuli=lambda f:pickle.load(open(D+'/stim.pkl','rb')); P.all_subjects=lambda f,s:pickle.load(open(D+'/subs.pkl','rb'))
g={'__name__':'nb'}
for c in nbformat.read('entries/polonenko-2024/reproduce_polonenko_2024.ipynb',4).cells:
    if c.cell_type=='code':
        print('\n#### ',c.metadata.get('tags'))
        try: exec(c.source,g)
        except Exception: traceback.print_exc()
    elif 'Result:' in c.source: print('>>>',c.source)
E
python3 $TMPDIR/build.py && $TMPDIR/env/bin/python $TMPDIR/dev.py $TMPDIR > $TMPDIR/dev.txt 2>&1; wc $TMPDIR/dev.txt; grep -n Traceback -A12 $TMPDIR/dev.txt | head -60; date -u
```

```
516  6254 42400 /tmp/claude-1001/dev.txt
Tue Dec 29 19:32:56 UTC 2026
```

**Agent**

No errors on the cached dry run. I'll compare every conclusion with its numbers while the real clean run goes on.

**Agent calls Bash**

```bash
cat $TMPDIR/dev.txt | cut -c1-900 | head -260
```

```
####  None
924 files in snapshot 1.0.4; 810 stimuli in 1 s, 15 recordings in 0 s

####  ['sanity']
Participants: 15, age 24.1 +/- 6.1 (paper 24.1 +/- 6.1), 19 to 35 years, {'Female': 10, 'Male': 5} (paper 5 male, 10 female)
Highest hearing threshold (dB HL): 20.0 ; missing: 1

Recordings:
 sub  minutes  trials per condition  tokens unique  triggers = table sample - marker  end triggers  clock ratio  raw min uV  raw max uV  median trial SD uV  max trial SD uV
   1  137.172     810        30/120           True               810             [8]           810     0.999975    -355.538     646.327             1.32928          32.0549
   2  145.217     810        30/120           True               810             [8]           810     0.999975     -8154.5      8152.4             1.37273          104.804
   3  139.382     810        30/120           True               810             [8]           810     0.999975    -1431.93     947.398             1.16012          31.0804
   4  140.124     810        30/120           True               810             [8]           810     0.999975    -407.935     581.641            0.929534          32.3739
   5  146.271     810        30/120           True               810             [8]           810     0.999975    -8151.35     8152.07             3.49088          38.4311
   6  139.563     810        30/120           True               810             [8]           810     0.999974    -485.378     860.913             2.52799          45.4432
   7  137.893     810        30/120           True               810             [8]           810     0.999975    -396.567     674.923             1.95161          16.4702
   8  150.225     810        30/120           True               810             [8]           810     0.999975    -516.285     466.428             1.15936          10.9862
   9  138.581     810        30/120           True               810             [8]           810     0.999975    -439.731     398.745             1.337
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 261,520p $TMPDIR/dev.txt | cut -c1-900
```

```
Methods, B3    0.0040  0.0006  6.80  115.0  4.9e-10
Methods, B2    0.0040  0.0006  6.80  115.0  4.9e-10
code, B3       0.0035  0.0006  5.95  115.0    3e-08
code, B2       0.0035  0.0006  5.95  115.0    3e-08
>>> **Result: reproduced.** Wave V latency rises by 0.0038 ms per Hz for male and 0.0059 ms per Hz for female speech. The effect of f0 has p < 0.001 under both readings of the test. In the code's order the male slope is 0.0028 ms per Hz with p = 0.0065.

####  ['claim:fig3b-narrator-slopes-similar']
amplitude, nV/Hz (paper 0.07 +/- 0.21)
             estimate     se     t     df     p
Methods, B3    -0.152  0.184 -0.83  115.0  0.41
Methods, B2    -0.078  0.175 -0.45  115.0  0.65
code, B3       -0.148  0.198 -0.75  115.0  0.46
code, B2       -0.083  0.190 -0.43  115.0  0.66

latency, ms/Hz (paper 0.001 +/- 0.001); paper p > 0.419 for both
             estimate       se     t     df      p
Methods, B3   0.00217  0.00145  1.49  115.0   0.14
Methods, B2   0.00217  0.00145  1.49  115.0   0.14
code, B3      0.00238  0.00142  1.67  115.0  0.097
code, B2      0.00238  0.00142  1.67  115.0  0.097
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
python3 tools/entry.py lock entries/polonenko-2024 2>&1 | tail -3; grep -n '^python' entries/polonenko-2024/entry.yaml; python3 tools/entry.py check entries/polonenko-2024 2>&1 | tail -20
```

```
wrote polonenko-2024/requirements.lock.txt (Python 3.13, with hashes)
10:python: "3.13"
error: attempts/polonenko-2024-01.yaml: claim 'fig3a-correlation-male-female' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3a-correlation-split-half' is 'partially_reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'matched-f0-reduces-talker-difference' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-male-larger' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-male-earlier' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-talker-difference-largest-at-150' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-amplitude-falls-with-f0' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-latency-rises-with-f0' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-narrator-slopes-similar' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-female-smallest-latest' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/polonenko-2024-01.yaml: claim 'fig3b-
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
b=os.environ['TMPDIR']+'/build.py'; s=open(b).read()
def rep(a,c):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,c)
rep("near 2.9 ms, the latency of wave I in these ABRs, against 6 to 14 nV for speech.","at 2.9 ms, about 4.3 ms before wave V and so consistent with wave I, against 6 to 14 nV for speech.")
rep("where wave III falls, but it is a shoulder","about 1.8 ms before wave V and so consistent with wave III, but it is a shoulder")
rep("Speech waveforms have more local maxima, not fewer, some of them at 0 to 1 ms.","Every speech waveform has at least three local maxima, one of them near 1 ms, before wave I, so reading (a) fails at every rate. In the code's order of filters that early deflection of male speech at 183 Hz is larger than the click wave (21.7 against 19.8 nV); from 2 ms on, the largest wave is the clicks' at every rate in both orders.")
rep("which is too early to be neural.","which comes before wave I of the click ABR.")
rep("at 9.9%, just inside the limit.","at 9.9%, just inside the limit; with 200 bins all six stay within 9%.")
rep("Readings (b) and (c) agree.\"\"\"","Readings (b) and (c) agree. Without the grid search's scales and shifts the amplitudes fall too, but male latency stays at 7.2 ms, so the latency part depends on the adjustment.\"\"\"")
rep("and so are the natural ratio and its standard error","and the natural ratio and its standard error agree to the printed digits")
open(b,'w').write(s)
p='attempts/polonenko-2024-01.yaml'; t=open(p).read()
for name in ('pick','lmm','model'):
    m=re.search(r'  deviations: &%s\n((?:  - .*\n|    .*\n)+)'%name,t); body=m.group(1)
    t=t.replace(m.group(0),'  deviations:\n'+body).replace('  deviations: *%s\n'%name,'  deviations:\n'+body)
a=t.index("    nV against 6.1 to 13.9 for speech). The second"); z=t.index("  deviations:\n  - Assumed that reading (b)")
t=t[:a]+'''    nV against 6.1 to 13.9 for speech). The second is not (1.6 to 2.3 nV for clicks, 4.2 to 10.5 for
    speech), and every speech waveform has at least three local maxima, so reading (a) fails at every
    rate. Both readings count a deflection of the speech ABRs near 1 ms, before wave I. From 2 ms on,
    both of the clicks' waves are the larger ones at 123 and 150 Hz and only the first at 183 Hz. With
    the code's order of filters the first wave is not the largest at 183 Hz (19.8 against 21.7 nV).
    Question for the authors. In what latency windows were waves I and III picked, and by what
    measure are they more distinct for clicks?
'''+t[z:]
t=t.replace("and 4.9 and added shifts 0, 0.6 and 0.3 ms.","and 4.9 and added shifts 0, 0.6 and 0.3 ms. Without them the amplitudes still fall, and male\n    latency stays at 7.2 ms.")
def add(m):
    c,o=m.group(1),m.group(2)
    if c=='fig1b-ratio-as-in-previous-work': return m.group(0)
    return f"- claim: {c}\n  outcome: {o}\n  notebook: reproduce_polonenko_2024.ipynb\n  output: claim:{c}\n"
t=re.sub(r'- claim: (\S+)\n  outcome: (\S+)\n',add,t); open(p,'w').write(t)
import yaml
O=yaml.safe_load(t)['outcomes']; C={c['id']:c for c in yaml.safe_load(open('claims/polonenko-2024.yaml'))['claims']}
tab='\n'.join(f"| {o['claim']} | {o['outcome'].replace('_',' ').capitalize()}{': '+o['blocked_by'].replace('_',' ') if 'blocked_by' in o else ''}{', on an assumption' if o.get('assumed') else ''} |" for o in O)
open('entries/polonenko-2024/README.md','w').write(f'''# Polonenko & Maddox (2024) from OpenNeuro ds005340

Tests the findings of [Polonenko and Maddox (2024)](https://doi.org/10.1121/10.0034329) on
[OPENNEURO:ds005340](https://openneuro.org/datasets/ds005340/versions/1.0.4), snapshot 1.0.4, which
holds the raw EEG of 15 participants listening to clicks and to peaky speech of a male and a female
narrator at mean rates or f0s of 123, 150 and 183 Hz, and the stimuli with their pulse times.

| Claim | Outcome |
|---|---|
{tab}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The outcomes follow the order of filtering in the paper's Methods. The paper's code filters in
another order, and with it the correlation tests of the paper come out exactly (W = 10, 28 and 44).
The authors picked wave V by eye and their picks are not public, so it is picked by rule here.

Checks made: ages and sexes against the paper; the trial table against the trigger codes of all 810
trials of each participant; the drift between the amplifier and sound card clocks; each participant's
ABRs against a null made with other trials' pulse times; the stimuli's f0s and rates; recordings
deposited twice (none); and snapshot 1.0.2, which the paper cites, against 1.0.4 (same data).

- `reproduce_polonenko_2024.ipynb`: the analysis. It streams about 20 GB and takes about seven minutes.
- `peaky.py`: loads the EEG and stimuli, derives the ABRs, picks wave V, fits the mixed model and
  computes the modeled ABRs. Other notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/polonenko-2024-01.yaml`](../../attempts/polonenko-2024-01.yaml).
''')
E
grep -n '\*\*\|—\|rather' entries/polonenko-2024/README.md attempts/polonenko-2024-01.yaml; grep -n '—\|rather' $TMPDIR/build.py entries/polonenko-2024/peaky.py
python3 $TMPDIR/build.py && python3 tools/entry.py check entries/polonenko-2024 2>&1 | tail; (time python3 tools/entry.py all entries/polonenko-2024) 2>&1 | tail -15; date -u
```

```
error: entries/polonenko-2024/reproduce_polonenko_2024.ipynb: names a local path; stream the data from the archive
1 error(s)
error: entries/polonenko-2024/reproduce_polonenko_2024.ipynb: names a local path; stream the data from the archive
1 error(s)

real	0m11.256s
user	0m10.917s
sys	0m0.329s
Tue Dec 29 19:34:02 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "LOCAL_PATH =" -A4 tools/entry.py; python3 - <<'E'
import re,nbformat,importlib.util,sys
sys.path.insert(0,'tools'); import entry
for c in nbformat.read('entries/polonenko-2024/reproduce_polonenko_2024.ipynb',4).cells:
    for m in entry.LOCAL_PATH.finditer(c.source): print(c.cell_type,repr(c.source[max(0,m.start()-60):m.end()+40]))
E
```

```
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76-LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
77-
78-
79-class Report:
code 'imes:\\n", (true_sd.mean(0) * 1e3).round(1), "\\nanother trial\'s:\\n", (null_sd.mean(0) * 1e3).round(1))\npr'
```

**Agent**

The checker has a false positive here: the text `trial's:\n` looks to it like a Windows drive path. I'll reword that label and run.

**Agent calls Bash**

```bash
sed -i "s/another trial's:\\\\\\\\n/pulse times of another trial:\\\\\\\\n/" $TMPDIR/build.py; grep -n "pulse times of another" $TMPDIR/build.py | cut -c1-160; grep -c "another trial's:" $TMPDIR/build.py
python3 $TMPDIR/build.py; (time python3 tools/entry.py all entries/polonenko-2024) 2>&1 | tail -15; date -u
```

```
106:print("own pulse times:\\n", (true_sd.mean(0) * 1e3).round(1), "\\npulse times of another trial:\\n", (null_sd.mean(0) * 1e3).round(1))
0
Installed kernelspec registry-polonenko-2024 in executed/polonenko-2024/.venv/share/jupyter/kernels/registry-polonenko-2024
0 error(s)
pass  reproduce_polonenko_2024.ipynb  (253 s)

real	4m30.341s
user	6m11.296s
sys	1m28.511s
Tue Dec 29 19:38:40 UTC 2026
```

**Agent**

The clean run passed in 253 s. Next I'll compare its outputs with the numbers I checked, look at the figures and build the handover.

**Agent calls Bash**

```bash
cat > $TMPDIR/cmp.py <<'E'
import nbformat,base64,sys,os,re
D=os.environ['TMPDIR']; nb=nbformat.read('executed/polonenko-2024/reproduce_polonenko_2024.ipynb',4)
dev=re.sub(r'\s+',' ',open(D+'/dev.txt').read()); k=0
for c in nb.cells:
    if c.cell_type!='code': continue
    for o in c.outputs:
        if o.output_type=='stream':
            if o.name=='stderr': print('STDERR',o.text[:300])
            for l in o.text.splitlines():
                if re.sub(r'\s+',' ',l).strip() not in dev: print('DIFF',c.metadata.get('tags'),l[:200])
        elif 'image/png' in o.get('data',{}): open(f'{D}/f{k}.png','wb').write(base64.b64decode(o.data['image/png'])); k+=1
print(k,'figures')
E
python3 $TMPDIR/cmp.py; python3 tools/entry.py handover entries/polonenko-2024 | tail -5; ls executed/polonenko-2024/handover
cd $TMPDIR && env/bin/python -c "
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
f,a=p.subplots(4,1,figsize=(11,13))
for i in range(4): a[i].imshow(p.imread(f'f{i}.png')); a[i].axis('off')
p.tight_layout(); p.savefig('all.png',dpi=80)"; cd - >/dev/null; git status --short | head; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
DIFF None 924 files in snapshot 1.0.4; 810 stimuli in 65 s, 15 recordings in 140 s
DIFF ['sanity'] pulse times of another trial:
4 figures
wrote executed/polonenko-2024/handover
peaky.py
polonenko-2024.yaml
reproduce_polonenko_2024.ipynb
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
Tue Dec 29 19:39:20 UTC 2026
```

Result: no output.

**Agent calls Bash**

```bash
git status --short entries attempts claims questions docs tools; python3 tools/entry.py check entries/polonenko-2024; ls entries/polonenko-2024; python3 -c "
import yaml,collections;d=yaml.safe_load(open('attempts/polonenko-2024-01.yaml'));print(len(d['outcomes']),collections.Counter(o['outcome'] for o in d['outcomes']),len(d['findings']))"
```

```
?? attempts/polonenko-2024-01.yaml
?? entries/polonenko-2024/
0 error(s)
README.md
__pycache__
entry.yaml
peaky.py
reproduce_polonenko_2024.ipynb
requirements.in
requirements.lock.txt
23 Counter({'reproduced': 17, 'partially_reproduced': 4, 'blocked': 2}) 11
```

**Agent**

The attempt is finished. Of the 23 claims, 17 are reproduced, 4 partially reproduced and 2 blocked. The clean run passed, `entry.py check` reports 0 errors, and the handover is built. Nothing is committed. The record is `attempts/polonenko-2024-01.yaml` and the entry is `entries/polonenko-2024/`.

## 1. Outcomes

"Order" below means the order in which the EEG is filtered: the Methods and the paper's code differ (section 2). Outcomes follow the Methods.

| Claim | Outcome | Main result (paper in brackets) |
|---|---|---|
| fig1b-natural-ratio | reproduced | 1.79 (1.80) |
| fig1b-natural-male-earlier | reproduced | 0.46 ms earlier |
| fig1b-ratio-as-in-previous-work | blocked, `dataset_missing` | 2021 recordings are on Dryad and need an account token |
| fig3a-correlation-male-female | reproduced | 0.94, 0.92, 0.88 (0.89, 0.89, 0.80) |
| fig3a-correlation-split-half | partially reproduced | test pattern holds; 183 Hz median 0.94 (0.83) |
| matched-f0-reduces-talker-difference | reproduced | 67 to 95% of the amplitude difference removed |
| fig3b-male-larger | reproduced | 12.0 nV (16.3 ± 5.1) |
| fig3b-male-earlier | reproduced | -0.145 ms (-0.17 ± 0.03) |
| fig3b-talker-difference-largest-at-150 | reproduced | 3, 21, 13 nV |
| fig3b-amplitude-falls-with-f0 | reproduced | p < 0.001 |
| fig3b-latency-rises-with-f0 | reproduced | p < 0.001 |
| fig3b-narrator-slopes-similar | reproduced | p = 0.41 and 0.14 |
| fig3b-female-smallest-latest | reproduced | at all three rates |
| fig3b-clicks-larger | reproduced | 36.9 nV (35.1) |
| fig3b-clicks-earlier | partially reproduced | -0.42 ms (-0.35 ± 0.03) |
| fig3b-click-slopes-similar | partially reproduced | amplitude slope matches, latency slope does not |
| fig3a-clicks-distinct-early-waves | partially reproduced, on an assumption | only the first early wave is larger for clicks |
| click-speech-gap-smaller-than-before | blocked, `data_missing` | neither cited study gives comparable click and speech amplitudes |
| fig2-isi-distributions | reproduced | two of six speech conditions at 9.9% against a 10% limit |
| fig4-model-speech-f0-trend | reproduced | amplitude falls and latency rises for both narrators |
| fig4-model-clicks-larger-earlier | reproduced | by at least 57 nV and 0.3 ms |
| fig4-model-click-latency-flat | reproduced | 7.0, 7.0, 6.9 ms |
| fig4-model-no-talker-difference | reproduced | mean 2.1 nV, against 12.0 measured |

## 2. Findings, assumptions and questions

**The paper**
- **Filter order:** the published correlation tests come from the code's order, not the one in the Methods. The code's order gives the paper's W = 10, 28 and 44 exactly. Under it, fig3a-correlation-split-half would be reproduced.
- **Exchanged labels:** the labels in the code's print loop are swapped, but the values printed in the paper are the right way round.
- **Printed numbers:** p < 0.001 for the amplitude slope difference does not fit 0.32 ± 0.21, which gives p = 0.13. The split-half median printed as 0.83 comes out as 0.86.
- **Model code:** the deposited `create_model.py` cannot produce the modeled speech ABRs.

**The dataset**
- It has all the measured data the paper needs, and triggers, trial tables and pulse times agree. Snapshots 1.0.2 (cited by the paper) and 1.0.4 hold the same data.
- There are five minor problems:
  - The amount of the tubing correction is not documented (0.8 ms in the files, 0.9 in the paper).
  - Click trains differ between the ears, and two of the three rates are 1 click per s below the stated rate.
  - The stored nerve-model output has no description.
  - One trial of sub-02 has unmarked amplifier saturation.
  - The metadata has a wrong-looking reference electrode (FCz, where the paper says Fz) and two wrong file names.

**Assumption:** for the early waves, I let the reading nearest the Discussion's wording decide, and counted one larger wave out of two as partial.

**Questions for the paper's authors**
- Can the wave V peaks picked by eye be shared, and which latency windows were used for waves I, III and V?
- By what measure are waves I and III "more distinct" for clicks?

I asked a reader no questions. The paper should also be listed on DRYAD:12jm63xwd, the 2021 recordings.

## 3. Protocol points

1. **Methods against code:** the protocol does not say what to do when the data show that the published numbers came from the code. I kept the Methods as the main result and reported both.
2. **Public data behind a login:** no block reason fits exactly. I used `dataset_missing` and listed the Dryad dataset.
3. **Criteria without a "partial" rule:** the early-waves criterion does not say what a part-match is. I used the general definition and marked the outcome as assumed.
4. **Stored intermediate data:** the protocol does not cover replacing a model run with output already in the dataset. I used the stored nerve-model output, since the later stages are linear, and recorded it as a deviation.
5. **Checker false positive:** the local-path check flagged the text `trial's:\n` as a Windows path. I reworded the label.
6. **Notebook reference:** the checker requires `notebook` and `output` on every tested outcome, which the protocol's field list does not mention. I added them.

## 4. Runtime and failures

- The notebook ran in 253 s, streaming about 20 GB, with no failed cells. No random numbers are used.
- The Python nerve-model package (`cochlea`) did not install in my one attempt. It was not needed, but it means the stored nerve-model output was not checked against a fresh run.
- The mixed models were computed in closed form in place of R's lme4, and match statsmodels.

## End of run

47 turns, 24 minutes, $4.65 at API prices, result: success.
