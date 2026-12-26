# baratham-2022 · claims · run 51799365502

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
ls -la paper claims tools; wc paper/*.txt; grep -rl "ac-7" --include=* . 2>/dev/null | grep -v .git/ | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls papers/datasets/ | grep -i barath; cat papers/datasets/baratham-2022.yaml; grep -rln "ac-7\|baratham" --include=*.yaml --include=*.md --include=*.py --include=*.json . | head; ls claims | grep -c yaml; grep -l "crcns" claims/*.yaml | head
```

**Agent calls Bash**

```bash
head -c 1500 paper/*.txt; cat tools/claims_check.py | head -80; grep -o "https\?://[^ ]*" paper/*.txt | sort | uniq | head -40; grep -n -i "github\|bitbucket\|crcns\|code avail\|zenodo" paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1787-21.2022.txt",
 "limit": 190
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.1787-21.2022.txt",
 "offset": 191
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/ac-7.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/crcns-ac-7.yaml; sed -n 1,200p tools/claims_check.py
```

```
# Whether each paper CRCNS.org:ac-7 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: crcns
  id: ac-7
date: '2026-12-25'
papers:
- doi: 10.1523/jneurosci.1787-21.2022
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names CRCNS.org:ac-7 and no other dataset.
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
[... 109 more lines not kept]
```

**Agent**

The full text includes the Methods, and it cites no supplement. Next I'll read the linked code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/BouchardLab/OriginsOfECoG.git repo; cd repo && git log -3 --format='%H %ad %s'; git ls-files | head -200; wc -l $(git ls-files '*.py' '*.m' '*.sh'); cat README*
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -70 claims/asari-2009.yaml; which pdftotext
```

```
Exit code 1
199ab7cc7d6fa1c8cf899868572d031a83a05d55 Thu Jul 29 13:22:57 2021 -0700 rename directories
a2c0230b83bb41b603367bb83181f50c98ad0678 Wed Jul 21 08:39:06 2021 -0700 first commit
analysis/io_tools/io/common.py
analysis/io_tools/io/nsenwb.py
analysis/io_tools/preprocess.py
analysis/io_tools/preprocess_100um.sh
analysis/io_tools/preprocess_layer_ei.py
analysis/io_tools/preprocess_layers.sh
analysis/io_tools/preprocess_slices.py
analysis/io_tools/signal_processing/__init__.py
analysis/io_tools/signal_processing/bandpass.py
analysis/io_tools/signal_processing/common_referencing.py
analysis/io_tools/signal_processing/fft.py
analysis/io_tools/signal_processing/hilbert_transform.py
analysis/io_tools/signal_processing/linenoise_notch.py
analysis/io_tools/signal_processing/resample.py
analysis/io_tools/signal_processing/smooth.py
analysis/io_tools/utils/bands.py
analysis/io_tools/wn/wn_tokenize.py
[... 147 more lines not kept]
```

```
Exit code 1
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
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; git ls-files | grep -v '^brain-modeling-tooolkit/' | grep -v '^simulation.*\(hoc\|asc\|swc\|mod\)$' | awk -F/ '{print $1"/"$2"/"$3}' | sort | uniq -c | head -60; cd analysis; wc -l $(find . -name '*.py' -o -name '*.sh'); cat io_tools/preprocess.py io_tools/preprocess_layer_ei.py io_tools/utils/bands.py io_tools/wn/wn_tokenize.py
```

```
2 analysis/io_tools/io
      1 analysis/io_tools/preprocess.py
      1 analysis/io_tools/preprocess_100um.sh
      1 analysis/io_tools/preprocess_layer_ei.py
      1 analysis/io_tools/preprocess_layers.sh
      1 analysis/io_tools/preprocess_slices.py
      8 analysis/io_tools/signal_processing
      1 analysis/io_tools/utils
      1 analysis/io_tools/wn
      1 analysis/simulation_analysis/ampl_vary.py
      1 analysis/simulation_analysis/analysis.py
      1 analysis/simulation_analysis/layer_reader.py
      1 analysis/simulation_analysis/power_spectrum.py
      1 analysis/simulation_analysis/power_spectrum_100um.py
      1 analysis/simulation_analysis/power_spectrum_layers.py
      1 analysis/simulation_analysis/raw_ecp.py
      1 analysis/simulation_analysis/tone_avg_ecp.py
      1 analysis/simulation_analysis/tone_figure.py
      1 analysis/simulation_analysis/tone_power_spectrum.py
      1 analysis/simulation_analysis/tone_spectrogram.py
[... 641 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/analysis; cat io_tools/preprocess_slices.py io_tools/*.sh io_tools/signal_processing/hilbert_transform.py io_tools/signal_processing/resample.py; cat simulation_analysis/utils.py simulation_analysis/ampl_vary.py
```

```
"""Script to preprocess a 100um slice contributions file so it has
processed contributions and lesions """
import sys

from pynwb import NWBHDF5IO

from mars.io import NSENWB
from mars.wn import tokenize
from preprocess import _hilbert_transform, _get_cfs, _get_sds
from layer_reader import LayerReader

FIRST_RESAMPLE = 3200.0
FINAL_RESAMPLE = 400.0
BLOCK = 'Simulation_v1'
THICKNESS = 200
NSLICES = 11

if __name__ == '__main__':
    nwbfile = sys.argv[1]
    cfs = _get_cfs(None)
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/analysis/simulation_analysis; cat power_spectrum.py power_spectrum_layers.py power_spectrum_100um.py
```

```
"""
z-scored power spectrum during peak Hg response
"""

import os
import numpy as np
import matplotlib.pyplot as plt

from analysis import BasePlotter, PlotterArgParser

def find_peak_signal(stim_data, rate, search_window=.005, avg_window=1, time_shift_samp=0):
    """
    Average the signal on each channel/band around the peak,
    where peak is defined as the maximum within some time (search_window)
    of the peak response (across ALL times) of the high gamma signal

    stim_data: data during the stimulus period
        shape (n_stims, n_timepts, n_channels, n_bands)
    search_window: number of SECONDS to search around the high gamma peak
    avg_window: number of SAMPLES around the high gamma peak to avg over
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/analysis/simulation_analysis; cat analysis.py layer_reader.py tone_power_spectrum.py tone_spectrogram.py tone_avg_ecp.py raw_ecp.py
```

```
"""
Base classes for analysis objects
"""
import os
import h5py
from pynwb import NWBHDF5IO
from argparse import ArgumentParser

import numpy as np
import matplotlib.pyplot as plt

class BasePlotter(object):
    def __init__(
            # TODO: remove outdir as an arg (saving should happen manually in the calling script)
            self, nwbfile, outdir, mode='r', device='ECoG', auxfile=None,
            raw_dset_name='Raw', proc_dset_name='Hilb_54bands', block=None,
            filetype='pdf', identifier='', no_baseline_stats=False,
            channel=None, stim_i=None, tstart=None, tstop=None,
            figsize=None, ax=None,
            color=None, linewidth=None, label=None, nosave=False, show=False,
[... 727 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/; cat analysis/io_tools/signal_processing/common_referencing.py analysis/simulation_analysis/tone_figure.py; grep -rn "baseline_start\|baseline_end\|mua_rate\|def mua" analysis cortical-column | head -20; sed -n 1,68p analysis/io_tools/signal_processing/linenoise_notch.py
```

```
from __future__ import division
import numpy as np


__all__ = ['subtract_CAR',
           'subtract_common_median_reference']

def subtract_CAR(X, mean_frac=0.95, round_fcn=np.ceil):
    """
    Compute and subtract common average reference
    mean_frac - average is calculated over the middle X percent. This is X.
    """
    timepts, channels = X.shape
    nchs_excl = int(round_fcn(channels*(1-mean_frac)/2.0))
    avg = np.mean(np.sort(X)[:, nchs_excl:-nchs_excl], axis=1)

    return X - np.tile(avg, (channels, 1)).T


def subtract_common_median_reference(X, channel_axis=-2):
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo/cortical-column; cat layers.py stimulus.py count_layer_segments.py cells.json | head -330; grep -rniE "UoI|lasso|FRA\b|ridge|tuned|permut|wilcoxon|kruskal" --include=*.py ../analysis . | head; python3 -c "
import numpy as np
c=2.6308*2**(np.arange(54)/6);print(np.round(c,1), [ (i,round(x,1)) for i,x in enumerate(c) if 65<x<170])"
```

```
Exit code 1
import numpy as np

# Middle of each layer
layer_depths = {
    1: -82.5,
    2: -239.5,
    3: -490.5,
    4: -762,
    5: -1119.5,
    6: -1732,
}

layer_thicknesses = {
    1: 165.0,
    2: 149.0,
    3: 353.0,
    4: 190.0,
    5: 525.0,
    6: 700.0,
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/"data": {/,$p' schemas/claims.schema.json; grep -n -i "partially\|partial" docs/agents/*.md | head; ls docs/agents; grep -l "simulat" claims/*.yaml | head -5; git status --short
```

```
"data": {
            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
            "enum": [
              "dataset",
              "with_labels",
              "with_inputs",
              "elsewhere"
            ]
          },
          "where": {
            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
            "type": "string",
            "minLength": 1
          },
          "datasets": {
            "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
            "type": "array",
            "items": {
              "type": "string"
            },
[... 230 more lines not kept]
```

**Agent**

The repository holds the simulation and spectral code. It has none of the FRA, tuning, UoI Lasso, statistics or thresholded-multiunit code. Now I'll write the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/baratham-2022.yaml",
 "content": "# Claims for Baratham, Dougherty, Hermiz, Ledochowitsch, Maharbiz & Bouchard (2022), \"Columnar\n# Localization and Laminar Origin of Cortical Surface Electrical Potentials\", J Neurosci.\n#\n# Provenance: written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub\n# Actions\"), 2026-12-25, protocol as stated in docs/protocol.md. The dataset's data and files\n# were not looked at; only its published description (CRCNS ac-7, version 0.6) was read.\n#\n# Text read: the version of record, as the PubMed Central web page flattened to text, main text\n# with Materials and Methods, legends and Table 1. The paper cites no supplement. No PDF was\n# supplied, so figures and their axes were not seen; every value used here is printed in the text\n# or a legend. The text prints the sample size at -40 dB in Figure 5c as an ellipsis.\n#\n# Code read: https://github.com/BouchardLab/OriginsOfECoG at commit\n# 199ab7cc7d6fa1c8cf899868572d031a83a05d55. It holds the column model (cortical-column/), the\n# spectral preprocessing (analysis/io_tools/) and the spectrum and simulation figures\n# (analysis/simulation_analysis/). It does NOT hold code for the frequency response areas, their\n# boundaries, best frequency by Eq. 6, bandwidth, the tuning permutation test, the UoI Lasso fits,\n# the statistical tests, the L2 regressions of Figures 6 and 7, or the thresholding of multiunit\n# activity (it calls mua_signal and mua_rate, which are not in the repository).\n#\n# Data the paper used.\n# - Experiment: four anesthetized (ketamine and xylazine) female Sprague Dawley rats, five\n#   placements of a 128-channel (8 x 16) uECoG grid on right primary auditory cortex, contact\n#   diameter 40 um, pitch 200 um, sampled at 12 kHz. Tone pips of 50 ms, 30 frequencies from 500 Hz\n#   to 32 kHz, eight attenuations from 0 to -70 dB (0 dB is 80 dB SPL), 25 presentations of each\n#   pair in pseudorandom order, 250 ms of silence between stimuli. The dataset's description lists\n#   four recordings from three animals (R6_B10, R6_B16, R18_B12, R32_B7), fewer than the paper.\n# - Simulation: the surface potential of one simulated column (a Blue Brain Project column with 80%\n#   of its cells), 50 ms of thalamic input per 1000 ms (35 Hz during the stimulus, 1 Hz otherwise),\n#   60 stimuli in Figure 4; runs with other thalamic rates (Figure 5); the same potential split by\n#   the layer of the neurons (Figure 6) and by 200 um depth slices of the segments (Figure 7).\n#\n# SHARED METHODS. The criteria refer to these by letter.\n# [S] Spectral amplitude. Methods, Spectral analysis of CSEPs: a constant-Q wavelet transform, 54\n#   bins, 4 to 1200 Hz. The code settles the bins (io_tools/utils/bands.py): Gaussian filters in\n#   the frequency domain with centres 2.6308 * 2^(k/6) Hz, k = 0 to 53, and SD centre/8, the\n#   magnitude of the analytic signal, input resampled to 3200 Hz and output to 400 Hz. The \"band\n#   centered at 94 Hz\" of the Results is k = 31 of this set. The Methods describe no re-referencing\n#   and say 60 Hz noise was not significant, so neither is applied in the main result. The code's\n#   preprocess.py by default subtracts a common average (the middle 95% of channels) and notches\n#   60 Hz and its harmonics; for experimental data that is a variant. Its scripts for simulated\n#   data turn both off.\n# [Z] Normalization. Per electrode and bin, z-score against the baseline, which is the silence\n#   between stimuli without the first 50 ms after each stimulus (Methods, same section): with the\n#   stated timing, 100 to 300 ms after tone onset.\n# [B] Components (Methods, same section): beta 10 to 27, gamma 30 to 57, high gamma 65 to 170,\n#   ultra-high gamma 180 to 450 and multiunit range 500 to 1100 Hz; each is the mean z-score over\n#   bins whose centre is in the range. The code's bands.py has other limits; the Methods are followed.\n# [M] tMuA. Results, Robust frequency tuning, paragraph 1: tMuA is multiunit activity \"after\n#   application of a threshold to the MuA band for event detection; see above, Materials and\n#   Methods\", but the Methods give no threshold. OPEN. Readings: (a) the multiunit range component of\n#   [B], without a threshold; (b) threshold crossings of the band-passed signal, counted as a rate\n#   and z-scored as in [Z]. For (b) the band is 500 to 1100 Hz (Methods) or 500 to 5000 Hz\n#   (preprocess.py, Butterworth of order 8); no source gives the threshold, so any value is an\n#   assumption to be stated, with its effect shown.\n# [P] Response spectrum. The peak time is the maximum of the trial-averaged high gamma within the\n#   50 ms stimulus (code, power_spectrum.py and tone_power_spectrum.py); the response is the\n#   mean over +/-5 ms around it (Methods; Results, first section, paragraph 2). power_spectrum.py\n#   uses +/-2.5 ms by default, a variant for the simulated data.\n# [F] Frequency response area (FRA). Eq. 1: for each stimulus the maximum of the component between\n#   10 and 20 ms after onset, averaged over the presentations of each frequency and amplitude.\n# [T] Tuned electrode. Eq. 5 and the text above it: the SD over frequency of the FRA averaged over\n#   amplitudes exceeds the 95th percentile of the same SD in 100 random shuffles of the FRA. (Eq. 5\n#   as printed multiplies by 0.95; the text's 95th percentile is followed.) \"Along both the\n#   frequency and amplitude axes\" is OPEN: (a) all entries shuffled together; (b) entries shuffled\n#   along frequency within each amplitude, then along amplitude within each frequency. Moving whole\n#   rows and columns would leave the SD unchanged, so it is not a reading. Tuning is assessed per\n#   component; all tone analyses use tuned electrodes only.\n# [A] FRA boundary. Eqs. 2 to 4 (after Guo et al., 2012): the FRA averaged over amplitudes, negated,\n#   height-normalized with its minimum at 0, shifted so the minimum sits at a_b, the inflection\n#   point (zero second derivative) of the FRA averaged over frequencies; parts outside the FRA\n#   removed. OPEN: how the normalized height is scaled to attenuation steps (\"used to scale and\n#   shift\"). Readings: (a) to the distance from a_b to the loudest amplitude; (b) to the full range\n#   of eight amplitudes, clipped at the FRA's edge. How the inflection is found on eight points, and\n#   which is taken if there are several, is also not given.\n# [Q] Best frequency and bandwidth. Eq. 6: BF is the average of frequency weighted by the boundary\n#   B(f); BW is the full width of the boundary at half maximum. OPEN: (a) B(f) as the height of\n#   the responsive region above the boundary, or (b) B(f) exactly as in Eq. 4; and frequency\n#   averaged (i) in Hz or (ii) in octaves. The Results also define BF as the frequency that\n#   \"maximally drives activity on that electrode\"; the code (tone_power_spectrum.py, bf_tone) takes\n#   that one from high gamma, as the maximum over frequency of the per-trial maximum during the\n#   stimulus, averaged over all trials of the frequency at every amplitude. This is [Q-max].\n# [G] Linear model. Eqs. 7 and 8; Results, CSEPs are anisotropically localized, paragraph 2: for\n#   each tuned target electrode and each component, single-trial responses standardized to mean 0\n#   and variance 1 and fitted with UoI Lasso (Bouchard et al., 2017), no intercept, as a linear\n#   function of the other electrodes' responses; 80-10-10 train, validate and test split; weights\n#   placed by position relative to the target. The weights of each target are \"normalized to their\n#   maximum value across frequency\", read as its largest weight over the five components. OPEN:\n#   the regressors, (a) \"all other active electrodes\" (Methods) as those tuned in the component or\n#   (b) \"all other electrodes\" (Results); and the single-trial response, (a) the mean +/-5 ms around\n#   the peak response time or (b) the 10 to 20 ms maximum of Eq. 1. UoI settings (numbers of\n#   bootstraps, the penalty path) are not given.\n# [C] Laminar and slice contributions. Eqs. 13, 16 and 17: the contribution's amplitude per bin\n#   during the stimulus divided by the baseline mean amplitude of the full simulated signal in\n#   that bin (PowerSpectrumRatio in the code). A layer's signal is the sum of its excitatory and\n#   inhibitory parts before the transform (layer_reader.py). OPEN: the 10 ms window \"surrounding\n#   the response peak\" is centred on (a) the high-gamma peak of the full signal, or (b) each\n#   contribution's own peak, as the code does.\n#\n# Inconsistencies in the paper, noted for the author: Methods give six simulated input rates (5,\n# 10, 15, 26, 35, 44 Hz) and the Figure 5 legend eight simulations (the code has eight, 20, 23, 26,\n# 29, 32, 35, 38, 44 Hz); the Results give the last 14% of high gamma to \"layers I and IV\", which\n# reads as I to IV; the simulated tokenizer in the code spaces onsets by 0.3 s while the Methods\n# say 1000 ms. The onsets to use are those stored with the data.\nschema_version: 2\npaper: doi:10.1523/jneurosci.1787-21.2022\nclaims:\n- id: tuned-electrode-counts\n  statement: Across five grid placements in four rats, 333 electrodes were tuned to tone frequency\n    in high gamma, 260 in beta, 292 in gamma, 302 in ultra-high gamma and 113 in tMuA.\n  source: Results, Robust frequency tuning, paragraph 3; also Results, Stimulus-evoked cortical\n    surface electrical potentials, paragraph 2\n  quote: The average FRA boundaries for different frequency components across all tuned channels (β =\n    260, γ = 292, Hγ = 333, uHγ = 302, tMuA = 113)\n  expected:\n  - quantity: electrodes tuned in high gamma\n    value: 333\n    tolerance: 33\n    unit: electrodes\n  - quantity: electrodes tuned in beta\n    value: 260\n    tolerance: 26\n    unit: electrodes\n  - quantity: electrodes tuned in gamma\n    value: 292\n    tolerance: 29\n    unit: electrodes\n  - quantity: electrodes tuned in ultra-high gamma\n    value: 302\n    tolerance: 30\n    unit: electrodes\n  - quantity: electrodes tuned in tMuA\n    value: 113\n    tolerance: 11\n    unit: electrodes\n  criterion: Electrodes tuned by [T] on the FRA of [F], components of [B], tMuA as in [M], after [S]\n    and [Z]. Readings are those of [T] and [M]. The counts are totals over all five placements, so\n    they can only be compared when all five are available. With fewer, the counts per recording\n    are reported and the totals are not rescaled into a match. Reproduced when all five counts\n    are within tolerance under one combination of readings, partially reproduced when the high\n    gamma count and at least two others are.\n- id: hg-most-tuned\n  statement: High gamma is the component with the largest number of tuned electrodes.\n  source: Results, Robust frequency tuning, paragraph 2\n  quote: As Hγ activity had the largest number of tuned channels\n  criterion: Counts of electrodes tuned by [T] per component of [B] and tMuA as in [M], pooled over\n    recordings, with [F], [S] and [Z]. Reproduced when the high gamma count is the largest of the five\n    under every reading of [T] and [M]. The paper gives no test. Counts per recording are reported.\n- id: fig1e-hg-peak\n  statement: The grand-average evoked spectrum of tuned electrodes, in z-scores, has a single\n    dominant peak in the high gamma band.\n  source: Figure 1e; Results, Stimulus-evoked cortical surface electrical potentials, paragraph 2\n  quote: On average, we found that evoked responses were unimodally peaked around the Hγ band\n  criterion: Per electrode tuned in high gamma [T], the response spectrum [P] for presentations of\n    its best frequency at one amplitude, z-scored [Z], then the mean over electrodes, from 10 to 1100\n    Hz (Results, first section, paragraph 1). The best frequency is [Q-max], as in this figure's code.\n    The amplitude is \"a single amplitude\" in the text and amplitude code 7 in\n    tone_power_spectrum.py, which tone_figure.py draws as the tallest of 0 to 7; that this is the\n    loudest (0 dB) is read from the code. Reproduced when the maximum of the grand average is at\n    a bin centred between 65 and 170 Hz and the mean over each other component of [B] is lower than\n    over high gamma. The paper gives no test of unimodality, so any other local maximum is\n    reported with its height. The code averages electrodes whose spectrum exceeds 3 at any\n    bin, instead of tuned ones; that is a variant.\n- id: fig1e-multiunit-response\n  statement: Evoked responses are also notable in the multiunit activity range, above 500 Hz.\n  source: Figure 1e; Results, Stimulus-evoked cortical surface electrical potentials, paragraph 2\n  quote: with notable responses in the multiunit activity range (MuA; >500 Hz)\n  criterion: The grand average of fig1e-hg-peak (mean and SE over electrodes, as in the figure) over\n    the bins from 500 to 1100 Hz [B]. The paper sets no size for \"notable\". The least it can mean is a\n    response above baseline, so the claim is reproduced when the mean exceeds 0 by more than two SE at\n    every bin in the range, and partially reproduced when it does at some. The size in z-scores and as\n    a fraction of the high gamma peak is reported.\n- id: fig1-hg-exceeds-5sd\n  statement: The high gamma component is the most robust part of the evoked response, often\n    exceeding 5 SD of the baseline in response to an electrode's best frequency.\n  source: Results, Stimulus-evoked cortical surface electrical potentials, paragraph 1; Figure 1b and\n    1d\n  quote: The Hγ (65–170 Hz) component of the evoked response was observed to be the most robust, often\n    exceeding 5 SDs of the baseline in response to the best frequency\n  criterion: Per electrode tuned in high gamma [T], the peak of the high gamma z-score ([S], [Z],\n    [B]) during each single presentation of its best frequency [Q-max] at one amplitude, as in\n    fig1e-hg-peak. How often is \"often\" is open, and the paper shows one electrode. Readings are\n    (a) more than half of these presentations, pooled over tuned electrodes, exceed 5, or (b) more\n    than half do on at least one electrode, as in the paper's example. Reproduced when\n    high gamma has the largest mean response of the components of [B] and the readings agree\n    that 5 is often exceeded. The fraction of presentations over 5 is reported per recording.\n- id: fig1-low-frequencies-unmodulated\n  statement: Frequencies below 10 Hz show little to no modulation by the tones.\n  source: Results, Stimulus-evoked cortical surface electrical potentials, paragraph 1; Figure 1b and\n    1d\n  quote: Frequencies below 10 Hz exhibited little to no response modulation\n  criterion: The grand average of fig1e-hg-peak at the bins of [S] centred below 10 Hz. The paper\n    names no test or threshold and reads this from an example electrode. Readings of \"little to no\"\n    are (a) every such bin is lower than the mean of every component of [B], and (b) every such bin\n    is below 1 baseline SD in absolute value, 1 SD being a standard choice and not the paper's.\n    Reproduced when both hold.\n- id: fig2-v-shaped-tuning\n  statement: High gamma and multiunit frequency response areas show clear frequency tuning with the\n    V-shaped profile expected of auditory cortical neurons.\n  source: Figure 2a and 2b; Results, Robust frequency tuning, paragraph 1\n  quote: We found that the response profiles exhibited clear frequency tuning and the canonical\n    V-shaped profiles expected of auditory cortical neurons\n  criterion: The paper shows FRAs by eye. The FRA [F] of tuned electrodes [T], for high gamma and\n    tMuA [M], each normalized and averaged over electrodes as in Figure 2e and 2f, with the\n    boundary [A]. The normalization of the average FRA is not described; division by each FRA's\n    maximum is taken as standard. Reproduced when, for both components, the range of frequencies\n    inside the average boundary narrows at every step from the loudest to the softest\n    responsive amplitude, or stays equal, with the lowest threshold away from the edges of the\n    frequency range. Partially reproduced when it holds for one component. FRAs of single\n    electrodes are shown.\n- id: fig2g-boundaries-overlap\n  statement: The average FRA boundaries of the beta, gamma, high gamma, ultra-high gamma and tMuA\n    components are highly overlapping.\n  source: Figure 2g; Results, Robust frequency tuning, paragraph 3\n  quote: The average FRA boundaries for different frequency components across all tuned channels ...\n    are displayed in Figure 2 g (mean ± SE) and were highly overlapping\n  criterion: The boundary [A] of each electrode tuned [T] in a component, mean and SE over electrodes\n    at each of the 30 tone frequencies, under each reading of [A] and [M]. The paper names no test or\n    measure of overlap. Readings are (a) the ranges mean +/- SE of two components overlap at more\n    than half of the frequencies, for every pair, and (b) the mean boundaries of every pair differ by\n    less than one attenuation step (10 dB) at every frequency. The cut-offs are standard choices, not\n    the paper's. Reproduced when both hold, partially reproduced when one does.\n- id: fig2c-tonotopy\n  statement: Within an auditory field, best frequency from high gamma changes smoothly along the\n    anteroposterior axis, low posterior and high anterior, and is largely similar along the\n    dorsoventral axis.\n  source: Figure 2c; Results, Robust frequency tuning, paragraph 2\n  quote: Within a given auditory cortical field, there was a smooth gradation of best frequencies,\n    with low frequencies posterior and high frequencies anterior. Tuning across the dorsoventral\n    direction was largely similar within an auditory field.\n  criterion: Best frequency [Q] of electrodes tuned in high gamma [T], mapped on the 8 x 16 grid with\n    its anteroposterior and dorsoventral orientation, which must be known for the recording. The paper\n    shows one map and judges by eye, with field boundaries drawn functionally (after Polley et al.,\n    2007) by a rule it does not give, and names no statistic. Any statistic is therefore an\n    assumption. The readings of the region are (a) one contiguous field delimited on the map and\n    stated before testing, and (b) the whole grid. In each, the rank correlation of best frequency with\n    posterior to anterior position, and the median absolute difference in octaves between\n    neighbours 200 um apart along each axis. Reproduced when, in at least one recording, the\n    correlation is positive (p < 0.05) and dorsoventral neighbours differ less than anteroposterior\n    ones under reading (a). Every recording is reported, and so is the result with [Q-max].\n- id: fig2d-neighbours-differ\n  statement: Neighbouring electrodes, 200 um apart and located in different auditory fields, can have\n    very different frequency tuning.\n  source: Figure 2d; Results, Robust frequency tuning, paragraph 2\n  quote: neighboring electrodes (1 vs 2, 3 vs 4) can have different response properties, with 3 versus\n    4 being a particularly stark contrast\n  criterion: A claim that such pairs exist, shown by the paper with two pairs and no measure. Pairs\n    of adjacent electrodes both tuned in high gamma [T], with their FRAs [F] and best frequencies\n    [Q]. The size of a difference that counts is open; a difference in best frequency larger\n    than 1.5 octaves, the paper's median bandwidth, is used as an assumption. Reproduced when at least\n    two pairs exceed it, with their FRAs shown. Whether the pair crosses a field border is reported\n    where the map allows it.\n- id: fig2h-median-bf\n  statement: The median best frequency of tuned electrodes is about 8.5 kHz.\n  source: Figure 2h; Results, Robust frequency tuning, paragraph 3\n  quote: We found that median BFs (auditory, extracted from FRA) were ∼8.5 kHz\n  expected:\n    quantity: median best frequency\n    value: 8.5\n    tolerance: 0.85\n    unit: kHz\n  criterion: Best frequency from the FRA boundary, by each reading of [Q] and [A], for electrodes tuned\n    in each component [T]. The one value for five components can be read as (a) the median of each\n    component, all within tolerance, (b) the median over all electrodes and components pooled, or\n    (c) the median of the five medians. Reproduced when one reading is within tolerance.\n- id: fig2h-bf-by-component\n  statement: Best frequency depends mildly on the CSEP component.\n  source: Figure 2h; Results, Robust frequency tuning, paragraph 3\n  quote: there was a mild effect of CSEP component on BF (Kruskal–Wallis, df = 4, χ 2 = 28, p < 0.001)\n  statistics:\n  - test: Kruskal-Wallis\n    statistic: chi2 = 28, df = 4\n    p: 0.001\n    p_relation: \"<\"\n    n: tuned electrodes, 260 beta, 292 gamma, 333 high gamma, 302 ultra-high gamma, 113 tMuA\n  criterion: Kruskal-Wallis test of best frequency ([Q], [A], [T]) across the five components, tMuA as\n    in [M]. Reproduced when p < 0.05; the paper states no alpha, so 0.05 is the standard choice, and\n    whether p < 0.001 also holds is reported. Chi-squared, the medians and the interquartile\n    ranges are reported, since the paper calls the effect marginal against the spread.\n- id: bf-correlated-across-components\n  statement: The best frequencies extracted from different components at the same electrode are\n    highly correlated (median R 0.89, range 0.80 to 0.93).\n  source: Results, Robust frequency tuning, paragraph 3\n  quote: the best frequencies extracted from different components at an electrode were highly\n    correlated (R, median = 0.89; range = [0.8, 0.93], p < 10 −5 for all)\n  statistics:\n  - test: correlation (R), each pair of components\n    statistic: median R = 0.89, range 0.8 to 0.93\n    p: 0.00001\n    p_relation: \"<\"\n  expected:\n    quantity: median correlation of best frequency between components\n    value: 0.89\n    tolerance: 0.089\n  criterion: For each of the ten pairs of the five components, the correlation over electrodes tuned\n    in both [T] of their best frequencies ([Q], [A], [M]), and the median and range of the ten. That\n    the ten pairs are the samples is read from \"different components\" and \"for all\". The paper writes\n    R without naming it; Pearson's is taken, as it is the coefficient named elsewhere in the Methods.\n    Readings are best frequency (a) in Hz and (b) in octaves. The tolerance is 10%. Reproduced when the\n    median is within tolerance under one reading and every pair has p < 0.00001; partially reproduced\n    when only the median matches.\n- id: fig2i-median-bandwidth\n  statement: The median auditory bandwidth of tuned electrodes, full width at half maximum of the FRA,\n    is about 1.5 octaves.\n  source: Figure 2i; Results, Robust frequency tuning, paragraph 3\n  quote: the median (auditory) BWs (extracted from FRA as full-width at half-maximum) were ∼1.5\n    octaves\n  expected:\n    quantity: median bandwidth\n    value: 1.5\n    tolerance: 0.15\n    unit: octaves\n  criterion: Full width at half maximum of the FRA boundary ([Q], under each reading of [A]) for\n    electrodes tuned in each component [T]. The one value can be read as (a) the median of each\n    component, all within tolerance, (b) the median over all electrodes and components pooled, or\n    (c) the median of the five medians. Reproduced when one reading is within tolerance.\n- id: fig2i-bandwidth-decreases\n  statement: Bandwidth depends on the CSEP component and decreases systematically from lower to higher\n    frequency components.\n  source: Figure 2i; Results, Robust frequency tuning, paragraph 3\n  quote: there was a robust effect of CSEP component on BW (Kruskal–Wallis, df = 4, χ 2 = 116, p < 10\n    −22 ). Thus, there was a systematic decrease in bandwidth with increasing CSEP component\n  statistics:\n  - test: Kruskal-Wallis\n    statistic: chi2 = 116, df = 4\n    p: 1.0e-22\n    p_relation: \"<\"\n    n: tuned electrodes, 260 beta, 292 gamma, 333 high gamma, 302 ultra-high gamma, 113 tMuA\n  criterion: Kruskal-Wallis test of bandwidth ([Q], [A], [T]) across the five components, tMuA as in\n    [M]. The paper states no alpha; 0.05 is the standard choice. Reproduced when p < 0.05 and the\n    median bandwidth does not rise at any step from beta through gamma, high gamma and ultra-high gamma\n    to tMuA, with tMuA below beta. Partially reproduced when p < 0.05 and tMuA is below beta but some\n    step rises.\n- id: fig3-model-fit-quality\n  statement: The sparse linear models of single-trial responses at one electrode from the other\n    electrodes fit well, with R2 above 0.9 for every fit.\n  source: Results, CSEPs are anisotropically localized to a cortical column, paragraph 2\n  quote: which provides accurate estimates of parameter values ( R 2 > 0.9 for all fits)\n  criterion: Models of [G], R2 on the held-out test part of the 80-10-10 split (Methods, The UoI Lasso\n    algorithm), for every tuned target electrode and component, under each reading of [G] and [M].\n    Reproduced when every R2 exceeds 0.9, partially reproduced when the median does for every\n    component. The distribution of R2 per component is reported.\n- id: fig3-weights-localized\n  statement: About 70% of the model weight magnitude lies at electrodes within 200 um of the target,\n    four of 143 relative positions, so evoked signals are localized to about one cortical column.\n  source: Figure 3a to 3c; Results, CSEPs are anisotropically localized to a cortical column, paragraph\n    3\n  quote: Across frequency components, we found that ∼70% of the parameter magnitudes were concentrated\n    at ±200 μm (4/143 grid locations with nonzero values, ∼3%)\n  expected:\n    quantity: share of weight magnitude at the four positions 200 um from the target\n    value: 70\n    tolerance: 7\n    unit: percent\n  criterion: Weights of [G]. The four positions are the nearest neighbours along the anteroposterior\n    and dorsoventral axes. The share is the sum of absolute weight at the four over the sum at all\n    positions. The paper does not say how it is pooled. Readings are (a) from the map of median\n    weights over target electrodes, as in Figure 3a and 3b, for each component; (b) from the median\n    weights along the two axes only, as in Figure 3c; (c) per target electrode, then the median. \"Across\n    frequency components\" is read as every component, and the mean over components is also given.\n    Targets at the grid's edge lack some neighbours; the paper does not say they were left out, so\n    they are kept. Reproduced when the share is within tolerance under one reading.\n- id: fig3c-dv-exceeds-ap\n  statement: Weights are larger in the dorsoventral than in the anteroposterior direction for every\n    CSEP component.\n  source: Figure 3c; Results, CSEPs are anisotropically localized to a cortical column, paragraph 3\n  quote: the parameter values were significantly greater in the dorsoventral than the anteroposterior\n    direction for all CSEP components (Wilcoxon signed-rank test, p < 10 −4-10−28 )\n  statistics:\n  - about: DV against AP weights, largest p over components\n    test: Wilcoxon signed-rank test\n    p: 0.0001\n    p_relation: \"<\"\n  - about: DV against AP weights, smallest p over components\n    test: Wilcoxon signed-rank test\n    p: 1.0e-28\n    p_relation: \"<\"\n  criterion: Weights of [G] at 200 um, paired by target electrode, dorsoventral against\n    anteroposterior, by a two-sided Wilcoxon signed-rank test per component. The paper does not say\n    which weights are paired. Readings are (a) the mean of the two neighbours on each axis at 200 um,\n    the distance its next test uses, and (b) the mean over all distances on each axis. No alpha or\n    sidedness is stated; 0.05, two-sided, is the standard choice. The orientation of the grid must be\n    known. Reproduced when dorsoventral is larger with p < 0.05 for all five components, partially\n    reproduced for three or four.\n- id: fig3c-lower-frequencies-spread\n  statement: At 200 um, weights depend on the CSEP component in both directions, with lower frequency\n    components having larger weights, so lower frequencies spread farther.\n  source: Figure 3c; Results, CSEPs are anisotropically localized to a cortical column, paragraph 3\n  quote: a significant effect of CSEP frequency component on parameter magnitude at 200 μm was\n    observed, with lower frequencies having larger values (Kruskal–Wallis; df = 4; DV, χ 2 = 35, p <\n    10 −6 ; AP, χ 2 = 51, p < 10 −12 )\n  statistics:\n  - about: component, dorsoventral weights at 200 um\n    test: Kruskal-Wallis\n    statistic: chi2 = 35, df = 4\n    p: 0.000001\n    p_relation: \"<\"\n  - about: component, anteroposterior weights at 200 um\n    test: Kruskal-Wallis\n    statistic: chi2 = 51, df = 4\n    p: 1.0e-12\n    p_relation: \"<\"\n  criterion: Weights of [G] at 200 um, one Kruskal-Wallis test over the five components per direction.\n    Readings of the sample are (a) the mean of the two neighbours per target electrode and (b) each\n    neighbour as a sample. No alpha is stated; 0.05 is the standard choice. Reproduced when both tests\n    have p < 0.05 and, in both directions, the median weight falls from beta to tMuA with a negative\n    rank correlation between component order and the five medians. Partially reproduced when this holds\n    in one direction.\n- id: fig3ab-tmua-weights-smaller\n  statement: Weights are larger for high gamma than for tMuA, so the multiunit signal is explained\n    less by surrounding electrodes and is more localized.\n  source: Figure 3a and 3b; Results, CSEPs are anisotropically localized to a cortical column,\n    paragraph 2\n  quote: parameters were larger for Hγ than for tMuA (grayscale), indicating that less tMuA variance\n    could be explained by surrounding electrodes\n  criterion: The maps of median normalized weights [G] over electrodes tuned in high gamma and in tMuA\n    [M]. The paper compares the grayscale maps and gives no test of the pair. Reproduced when the\n    median weight for high gamma exceeds that for tMuA at all four positions 200 um from the target,\n    partially reproduced for two or three. The held-out R2 of the two components is reported.\n- id: fig4f-peak-near-100hz\n  statement: The mean-normalized evoked spectra of the recorded and the simulated surface potentials\n    both peak at about 100 Hz.\n  source: Figure 4f, top; Results, Biophysical in silico cortical column, paragraph 3\n  quote: Both experimental and simulated CSEPs exhibit a peak frequency of ∼100 Hz, and the spread of\n    the signal around the peaks are highly overlapping\n  expected:\n  - quantity: peak frequency, experimental grand average\n    value: 100\n    tolerance: 10\n    unit: Hz\n  - quantity: peak frequency, simulated average\n    value: 100\n    tolerance: 10\n    unit: Hz\n  criterion: Response spectra [P] of [S]. Mean normalization is the ratio of the response to the mean\n    baseline amplitude in each bin, as Eq. 17 and the last sentence of \"Normalization of\n    simulated CSEP components\" apply it to Figure 4. Experimental grand average over electrodes tuned\n    in high gamma [T], best stimulus at one amplitude as in fig1e-hg-peak; simulated average over all\n    stimuli of the 35 Hz run (N = 60, Figure 4d). The baseline is that of [Z] in both. Reproduced when\n    both peaks are within tolerance; the bins of [S] at 94.5 and 106 Hz qualify. \"Highly overlapping\"\n    has no measure and is reported as the frequencies at which each spectrum falls to half its peak.\n- id: fig4g-correlation-mean-normalized\n  statement: The simulated mean-normalized spectrum correlates strongly with those of individual\n    electrodes (median R 0.91, interquartile range 0.85 to 0.93).\n  source: Figure 4g; Results, Biophysical in silico cortical column, paragraph 3\n  quote: mean normalization, median R = 0.91, (IQR) = [0.85, 0.93]\n  expected:\n    quantity: median correlation, mean normalization\n    value: 0.91\n    tolerance: 0.04\n  criterion: The correlation coefficient between the average simulated spectrum and each tuned\n    electrode's average spectrum, both as in fig4f-peak-near-100hz, over frequency bins, and its\n    median over electrodes. The tolerance is half the reported interquartile range. Pearson's\n    coefficient is taken, as in the Methods. The range of bins is not stated. Readings are (a) 10 to\n    1100 Hz, the range the Results say is analysed, and (b) all 54 bins. Reproduced when the median is\n    within tolerance under one reading. A median above 0.95 would be a closer agreement than the\n    paper's and is described as such.\n- id: fig4g-correlation-zscored\n  statement: With z-score normalization the correlation of simulated and recorded spectra is lower\n    (median R 0.70, interquartile range 0.60 to 0.83).\n  source: Figure 4g; Results, Biophysical in silico cortical column, paragraph 3\n  quote: z -score normalization, median R = 0.70, IQR = [0.60, 0.83]\n  expected:\n    quantity: median correlation, z-score normalization\n    value: 0.7\n    tolerance: 0.115\n  criterion: As fig4g-correlation-mean-normalized, with both spectra z-scored [Z], and the same two\n    readings of the frequency range. The tolerance is half the reported interquartile range. Whether\n    this median is below that of mean normalization is reported.\n- id: fig4f-simulation-lacks-low-frequency-zscore\n  statement: In z-scores the simulation has reduced responses at the lower frequencies compared with\n    the recordings.\n  source: Figure 4e and 4f, bottom; Results, Biophysical in silico cortical column, paragraph 3\n  quote: although the high-frequency structure was well preserved, the simulation had reduced z -scored\n    responses in the lower frequency ranges compared with the experimental data\n  criterion: The z-scored average spectra of fig4g-correlation-zscored, each divided by its maximum\n    (Figure 4 legend). \"Lower frequency ranges\" is not defined. Readings are (a) beta, 10 to 27 Hz,\n    and (b) beta and gamma, 10 to 57 Hz [B]. Reproduced when the mean of the simulated spectrum is below\n    the experimental grand average under both readings, partially reproduced under one.\n- id: fig4c-layer-time-to-peak\n  statement: In the simulated column, spiking in most layers peaks 15 to 20 ms after stimulus onset\n    and stays slightly elevated until stimulus offset.\n  source: Figure 4c, iv; Results, Biophysical in silico cortical column, paragraph 2\n  quote: For most cortical layers, the time to peak of 15–20 ms ( Fig. 4 civ ), as well as the\n    following period of slightly elevated activity until stimulus offset, are both consistent with\n    the in vivo recordings\n  criterion: Needs the spike times of the simulated neurons by layer. The cell-averaged spike rate per\n    layer (Figure 4 legend), and its time to peak after stimulus onset. The rate's bin and smoothing,\n    and whether one stimulus (as the figure shows) or the average is used, are not given.\n    Reproduced when at least four of the six layers peak between 13.5 and 22 ms (the range widened by\n    10%) and their rate stays above baseline until 50 ms.\n- id: fig5a-simulation-magnitude-and-frequency\n  statement: In the simulations the magnitude of the evoked response rises monotonically with the\n    thalamic input rate, and the frequency at which the response peaks rises with it.\n  source: Figure 5a and 5c; Results, In silico cortical column predicts, paragraph 2\n  quote: We observed that the magnitude of CSEP response depended monotonically on input magnitude.\n    More interestingly, we found that as the magnitude of the response increased, so did the\n    frequency content of that response.\n  criterion: Per input rate, the response spectrum [P] z-scored [Z] and averaged over stimuli; its\n    maximum between 10 and 200 Hz and the frequency of that maximum (Methods, Dependence of response\n    magnitude and frequency). The rates are six in the Methods (5, 10, 15, 26, 35, 44 Hz) and eight in\n    the legend and code (20 to 44 Hz); all the runs available are used, and the Methods' six alone when\n    all are there. The averages are over 20 stimuli in the Methods; readings are (a) all stimuli of a\n    run and (b) the first 20. Reproduced when the magnitude rises at every step of input and the peak\n    frequency never falls (it moves in whole bins) and is higher at the strongest than at the\n    weakest input. Partially reproduced when the rank correlations with input are positive at p <\n    0.05 but some step fails.\n- id: fig5c-experiment-magnitude-and-frequency\n  statement: In the recordings, increasing the sound amplitude at an electrode's best frequency\n    increases both the magnitude of the peak response and the frequency at which it peaks.\n  source: Figure 5b and 5c; Results, In silico cortical column predicts, paragraph 3\n  quote: As in the simulations, we observed that increasing the input magnitude resulted in an increase\n    in both the magnitude of the peak response and frequency at the peak response\n  criterion: Per tuned electrode [T] and attenuation, the mean z-scored spectrum ([P], [Z]) over\n    presentations of its best frequency, its maximum between 10 and 200 Hz and the frequency of that\n    maximum, both scaled to 0 to 1 within the electrode. Only attenuations inside the FRA [A], and\n    electrodes whose maximum response exceeds 3 and whose boundary spans more than two attenuations\n    (Methods, Dependence of response magnitude and frequency). Mean over electrodes for each of the six\n    attenuations from -50 to 0 dB (Figure 5c). Best frequency is open here, (a) [Q-max] or (b) Eq. 6\n    moved to the nearest tone. The time of the peak is open too, (a) found per attenuation or (b)\n    once per electrode. The paper gives no test. Reproduced when both means rise at every step from\n    -50 to 0 dB, partially reproduced when both are higher at 0 than at -50 dB but some step falls. The\n    numbers of electrodes are reported against the paper's (206 at -50, 289 at -30, 299 at -20, -10\n    and 0 dB, from five placements; the -40 dB number is not legible in the text) and are not judged.\n- id: fig5c-curves-correspond\n  statement: The concave relation of normalized response frequency to normalized response magnitude is\n    closely similar in simulations and recordings.\n  source: Figure 5c; Results, In silico cortical column predicts, paragraph 3; Discussion, paragraph 6\n  quote: there is a striking correspondence in the curvature of response frequency versus response\n    magnitude plots derived from experimental and simulation data\n  depends_on:\n  - fig5a-simulation-magnitude-and-frequency\n  - fig5c-experiment-magnitude-and-frequency\n  criterion: The points of the two claims it depends on, with the simulated magnitudes and frequencies\n    scaled to 0 to 1 across the simulations (Methods). The paper compares by eye, against the unity line\n    and the experimental mean and SD drawn in the figure, and names no measure; those are used. Magnitude\n    is on the horizontal axis and frequency on the vertical, as in the code (ampl_vary.py).\n    Reproduced when (a) the intermediate points of both curves lie on the same side of unity on\n    average, and (b) each simulated point lies within the experimental mean +/- SD of frequency,\n    interpolated linearly between the experimental points at its magnitude. Partially reproduced when\n    only one of these holds.\n- id: fig6a-infragranular-largest-raw\n  statement: Neurons of layers V and VI produce the largest evoked potentials at the simulated surface,\n    although they are farthest from it, and superficial layers contribute very little.\n  source: Figure 6a; Results, Evoked uECoG responses originate in infragranular layers, paragraph 2\n  quote: we found that layers V and VI produce the largest evoked potentials, despite being the farthest\n    away, whereas neurons in superficial layers contribute very little to the total CSEP\n  criterion: The signal of each layer (Eq. 13, excitatory plus inhibitory neurons) averaged over\n    stimuli in the 35 Hz run, and its evoked amplitude. The paper reads this from the traces and does\n    not define the amplitude. Readings are (a) the largest absolute deviation from the pre-stimulus\n    mean during the 50 ms stimulus and (b) the peak-to-peak range in that window. Reproduced when\n    layers V and VI have the two largest amplitudes under both readings. The amplitudes of layers I to\n    III as fractions of the largest are reported, as \"very little\" has no stated size.\n- id: fig6b-layer-shares-high-gamma\n  statement: At the 94 Hz apex of the simulated high gamma peak, layer V contributes 51%, layer VI 35%\n    and the other layers 14%, so infragranular layers contribute about 86%.\n  source: Figure 6b, inset; Results, Evoked uECoG responses originate in infragranular layers,\n    paragraph 2\n  quote: infragranular layers also contribute most to the high-gamma component of ECoG responses, 51%\n    from layer V, 35% from layer VI, and the remaining 14% coming from layers I and IV\n  expected:\n  - quantity: share of layer V\n    value: 51\n    tolerance: 5.1\n    unit: percent\n  - quantity: share of layer VI\n    value: 35\n    tolerance: 3.5\n    unit: percent\n  - quantity: share of the remaining layers\n    value: 14\n    tolerance: 1.4\n    unit: percent\n  criterion: Contributions [C] of the six layers in the 35 Hz run, in the bin centred at 94 Hz, in a 10 ms\n    window around the response peak, averaged over stimuli. A share is a layer's contribution over the\n    sum of the six, since the shares add to 100%. The remaining 14% is taken over layers I to IV. The\n    readings are the window's centre in [C]. The code's narrower window (+/-2.5 ms) is a variant.\n    Reproduced when all three shares are within tolerance under one reading. Partially reproduced\n    when layer V is largest, VI second and the two sum to within 10% of 86%.\n- id: fig6-layer5-lesion\n  statement: Removing layer V from the simulated signal causes the largest reduction in high gamma of\n    any single-layer lesion.\n  source: Results, Evoked uECoG responses originate in infragranular layers, paragraph 2 (data not shown)\n  quote: lesion studies examining the CSEP produced when activity in one cortical layer is excluded,\n    which confirmed that layer V lesions caused the largest reduction in high-gamma (data not shown)\n  criterion: For each layer, the full simulated signal minus that layer's signal (Eq. 15;\n    layer_reader.py, raw_lesion), its amplitude [S] over the full signal's baseline mean (as in\n    [C]), in the 10 ms response window. High gamma is read as (a) the bin at 94 Hz and (b) the mean over\n    65 to 170 Hz. Reproduced when the drop from the full signal is largest for layer V under both.\n- id: fig6d-contribution-grows-with-depth\n  statement: Across layers of the simulated column, the peak high gamma contribution increases with\n    distance from the electrode.\n  source: Figure 6d; Results, Evoked uECoG responses originate in infragranular layers, paragraph 3\n  quote: in Figure 6 d the peak high-gamma response versus depth shows a positive slope, contrary to the\n    physical principle that individual neurons farther from the electrode will contribute less to the\n    signal\n  criterion: The maximum over frequency bins of each layer's contribution [C] (Methods, Dependence of\n    simulated CSEP contributions) against the average depth of the layer's cell bodies. The averages are\n    not printed; the code's layers.py gives the middle of each layer (82.5, 239.5, 490.5, 762, 1119.5\n    and 1732 um), used in their place. Reproduced when the least-squares slope over the six layers is\n    positive under both readings of the window in [C].\n- id: fig6f-layer-regression\n  statement: Across layers, the number of neurons and their synchrony are the dominant factors that\n    determine the simulated high gamma contribution, and depth is a minor one, in a linear model with R2\n    of 0.98.\n  source: Figure 6c to 6f; Results, Evoked uECoG responses originate in infragranular layers, paragraph 3\n  quote: which fit the data well ( R 2 = 0.98). The relative magnitudes of the fit coefficients are\n    plotted in Figure 6 f , which shows that the number of segments and between-cell synchrony are the\n    dominant factors that determine source contributions to CSEPs, whereas depth was a minor factor\n  expected:\n    quantity: R2 of the regression over layers\n    value: 0.98\n    tolerance: 0.098\n  criterion: L2-regularized regression (alpha 0.01) of each layer's peak high gamma contribution (as in\n    fig6d-contribution-grows-with-depth) on the number of simulated neurons in the layer, the average\n    depth of its segments and the synchrony of somatic membrane potentials (mean Pearson correlation\n    over all pairs of somas), each divided by its maximum over layers (Methods, Dependence of simulated\n    CSEP contributions). Whether an intercept is fitted is not stated; readings are (a) with and (b)\n    without. The number of neurons and the membrane potentials come from the simulation itself, and the\n    paper prints neither. Reproduced when R2 is within tolerance and the coefficients of number and\n    synchrony both exceed that of depth in magnitude, under one reading.\n- id: fig7ab-segments-by-depth\n  statement: The slices between 800 and 1200 um below the surface hold the most neuronal segments, and\n    the top slice is dominated by segments of layer V neurons.\n  source: Figure 7a and 7b; Results, Evoked uECoG responses originate in sources 800-1400 um below the\n    surface, paragraph 2\n  quote: the top slice is dominated by segments from layer V neurons ... The total number of neuronal\n    segments in each slice is shown in Figure 7 b , which makes clear that the slices between 800 and\n    1200 μm have the most segments\n  criterion: Needs the depth and layer of every segment of the simulated column, which the paper's code\n    writes to a file (count_layer_segments.py, layer_slice_counts.json) that is not in its repository.\n    Counts of segments by the depth of their midpoint in 200 um slices (Eq. 16). Reproduced when the\n    slices 800 to 1000 and 1000 to 1200 um have the two largest counts and layer V has the largest\n    count of any layer in the slice 0 to 200 um.\n- id: fig7c-slices-largest-raw\n  statement: The largest contributors to the simulated evoked potential are the slices 800 to 1400 um\n    below the surface.\n  source: Figure 7c; Results, Evoked uECoG responses originate in sources 800-1400 um below the surface,\n    paragraph 2\n  quote: The largest contributors to the evoked responses are the slices located from 800 to 1400 μm below\n    the surface\n  criterion: The signal of each 200 um slice (Eq. 16) averaged over stimuli in the 35 Hz run, with evoked\n    amplitude by the two readings of fig6a-infragranular-largest-raw. Reproduced when the three slices\n    800 to 1000, 1000 to 1200 and 1200 to 1400 um have the three largest amplitudes under both readings,\n    partially reproduced when they do under one, or when two of them are among the three largest.\n- id: fig7d-slices-share-high-gamma\n  statement: The slices from 800 to 1400 um below the surface contribute most to the simulated high gamma\n    peak, 56% in total.\n  source: Figure 7d, inset; Results, Evoked uECoG responses originate in sources 800-1400 um below the\n    surface, paragraph 2\n  quote: the slices spanning 800–1400 μm are also the ones contributing most to the high-gamma peak (56%\n    total), which is where layer V somas are located\n  expected:\n    quantity: summed share of the three slices from 800 to 1400 um\n    value: 56\n    tolerance: 5.6\n    unit: percent\n  criterion: Contributions [C] of the 200 um slices in the 35 Hz run in the bin centred at 94 Hz, in a 10 ms\n    window around the response peak. The share is the sum for the three slices over the sum for all\n    slices. The readings are the window's centre in [C]. Reproduced when the share is within tolerance\n    under one reading and the three slices are the three largest, partially reproduced when only one of\n    the two holds.\n- id: fig7h-slice-regression\n  statement: Across 200 um slices, the number of segments and their synchrony are the most important\n    factors for the simulated high gamma contribution, more than depth, in a linear model with R2 of\n    0.91.\n  source: Figure 7e to 7h; Results, Evoked uECoG responses originate in sources 800-1400 um below the\n    surface, paragraph 3\n  quote: The results of a regularized linear regression predicting high-gamma peak from those parameters (\n    R 2 = 0.91) are shown in Figure 7 h ... we find that the number of segments and the synchrony are the\n    most important factors determining the magnitude of the contribution of a slice to the CSEP\n  expected:\n    quantity: R2 of the regression over slices\n    value: 0.91\n    tolerance: 0.091\n  criterion: As fig6f-layer-regression, over the 200 um slices, with the number of neuronal segments in\n    each slice, the average depth of the segments and the synchrony within the slice. Synchrony is of\n    somatic membrane potentials in the Methods and \"of segments within the slice\" in the Results; these\n    are readings (a) and (b), and the intercept is open as there. Segment counts and membrane\n    potentials come from the simulation and the paper prints neither. Reproduced when R2 is within\n    tolerance and the coefficients of number and synchrony both exceed that of depth in magnitude, under\n    one reading.\n- id: secondary-peak-375hz\n  statement: Some recorded responses have a pronounced secondary peak at about 375 Hz, which the\n    simulation does not reproduce.\n  source: Discussion, paragraph 10; Figure 5b\n  quote: in some cases we observed a pronounced secondary peak at ∼375 Hz in the experimental data ( Fig.\n    5 b ); this novel spectral component has not been previously characterized and was not reproduced by\n    the simulation\n  expected:\n    quantity: frequency of the secondary peak\n    value: 375\n    tolerance: 37.5\n    unit: Hz\n  criterion: The z-scored response spectrum ([P], [Z]) of each electrode tuned in high gamma [T] at its\n    best frequency, as in fig1e-hg-peak, and of the simulated runs. The paper shows an example electrode\n    and does not define a peak or \"pronounced\". A local maximum over the bins of [S], separate from the\n    high gamma one and centred within tolerance of 375 Hz, is taken as a peak. Reproduced when at least\n    one electrode has one in the trial average and no simulated run does. The number of electrodes\n    and the height of each peak above the trough before it, against its SE over trials, are\n    reported, since a small bump also counts under this rule.\n"
}
```

```
File created successfully at: claims/baratham-2022.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/baratham-2022.yaml paper/10.1523-jneurosci.1787-21.2022.txt; grep -n "—\|rather" -i claims/baratham-2022.yaml; awk '/\[A\]|\[Q\]/{n++} END{print n}' claims/baratham-2022.yaml; grep -c "^  statistics" claims/baratham-2022.yaml; grep -c "^  criterion" claims/baratham-2022.yaml; grep -c "^  expected" claims/baratham-2022.yaml; grep -n "Hermiz" paper/10*.txt | cut -c1-80; git status --short claims papers
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. One thing to fix: I listed "Hermiz" as an author in the opening comment, and neither the text nor the dataset description supports that.

**Agent calls Bash**

```bash
sed -i '1,2c # Claims for Baratham et al. (2022), "Columnar Localization and Laminar Origin of Cortical Surface\n# Electrical Potentials", J Neurosci.' claims/baratham-2022.yaml
sed -i 's|^#   stated timing, 100 to 300 ms after tone onset\.|#   stated timing, 100 to 300 ms after tone onset (100 to 1000 ms for the simulated stimuli).|' claims/baratham-2022.yaml
sed -n 1,8p claims/baratham-2022.yaml; grep -n "100 to 1000 ms" claims/baratham-2022.yaml
python tools/claims_check.py claims/baratham-2022.yaml paper/10.1523-jneurosci.1787-21.2022.txt; git status --short claims papers
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/baratham-2022.yaml` from the paper's full text. The checker reports 38 claims, 38 quotes, 7 statistical values and 0 problems.

**Text read**
- I read the version of record (PMC web page as text), including the Methods, legends and Table 1. The paper cites no supplement.
- No PDF was supplied, so I did not see the figures. Every value used is printed in the text or a legend.
- I read the linked code at commit `199ab7c` (https://github.com/BouchardLab/OriginsOfECoG). It covers the column model, the spectral transform and the simulation spectra.
- The code has nothing for frequency response areas (FRAs), tuning, bandwidth, UoI Lasso, the statistical tests, the regressions or multiunit thresholding.
- From the dataset I read only its published description.

**Claims**
- There are 38: 21 on the recordings or their weights, and 17 that use the simulation. Three of those 17 also use the recordings, and one is about a feature missing from the simulation.
- All 38 have a quote and a criterion, 5 have statistics and 13 have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Multiunit (tMuA) threshold, never given | No threshold (500 to 1100 Hz component), or threshold crossings with an assumed value |
| Tuning shuffle | All entries together, or along each axis in turn |
| FRA boundary scaling | To the loudest amplitude, or over the full amplitude range. How to find the inflection point is also open |
| Best frequency | Weighting by the responsive region or by the boundary itself; averaging in Hz or octaves. The Results' "maximally drives" definition is used where that figure's code uses it |
| Lasso model | Regressors are tuned or all electrodes; response is ±5 ms around the peak or the 10 to 20 ms maximum. UoI settings are not given |
| 70% weight share | From the median map, the two axes, or each electrode |
| Weights in the direction and component tests | Neighbours averaged, all distances, or each neighbour separately |
| Spectrum correlation | 10 to 1100 Hz, or all 54 bins |
| Layer and slice window | Centred on the full signal's peak, or on each contribution's own peak (as in the code) |
| Regressions | With or without an intercept; for slices, synchrony of somas or segments |

Several claims are worded without a measure ("highly overlapping", "often", "notable", tonotopy, "stark contrast"). Their criteria say so, and mark any cut-off as an assumption or standard choice.

**Missing from the paper**
- **Simulation internals:** neuron and segment counts, layer spike times and membrane potentials are not printed or in the repository. Four claims need them: `fig4c-layer-time-to-peak`, `fig6f-layer-regression`, `fig7ab-segments-by-depth` and `fig7h-slice-regression`.
- **Grid orientation and auditory field borders:** the paper gives no rule for drawing the borders.
- **Sample size at −40 dB (Figure 5c):** it is not legible in the text.
- **Recordings:** the paper uses five placements in four rats, but the dataset description lists four recordings from three. The tuned-electrode totals may therefore not be testable.

**Inconsistencies in the paper**, noted in the opening comment:
- The Methods give six simulated input rates; the Figure 5 legend and the code give eight.
- The last 14% of high gamma is attributed to "layers I and IV", which I read as I to IV.
- The code spaces simulated stimuli 0.3 s apart, while the Methods say 1 s.

## End of run

22 turns, 4 minutes, $2.19 at API prices, result: success.
