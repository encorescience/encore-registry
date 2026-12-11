# dunn-2025 · claims · run 48197239782

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/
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
wc -l paper/*.txt; head -c 60000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.10.018.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.10.018.txt",
 "offset": 208,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, STAR Methods and supplement (Figures S1–S6, Tables S1–S2) are all present. Next I'll look at the dataset listing and the paper's code.

**Agent calls Bash**

```bash
cat papers/datasets/dunn-2025.yaml 2>/dev/null; grep -n -A5 "dunn-2025" papers/keys.yaml; cd $TMPDIR && git clone -q https://github.com/focolab/2025-dunn-et-al-curr-biol code 2>&1 | tail -2; cd code && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.cub.2025.10.018
title: Short-term memory by distributed neural network oscillators in a simple nervous system
datasets:
- archive: dandi
  id: '001623'
  relation: primary
41:  10.1016/j.cub.2025.10.018: dunn-2025
42-  10.1016/j.cub.2026.08.040: seyedolmohadesin-2026
43-  10.1016/j.isci.2023.107329: arbabi-2023
44-  10.1016/j.isci.2025.112104: huang-2025
45-  10.1016/j.isci.2025.112767: martel-2025
46-  10.1016/j.isci.2026.117632: werner-2026
98016334b89ef087bdf39de938dad52a2cc8a47a Tue Oct 14 19:48:11 2025 -0700
./.gitignore
./data/.gitignore
./environment.txt
./__init__.py
./__pycache__/convert_clef.cpython-38.pyc
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001623/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(json.dumps(d,indent=1)[:1500])"; curl -s "https://api.dandiarchive.org/api/dandisets/001623/versions/draft/info/" | python3 -c "import json,sys;d=json.load(sys.stdin);m=d['metadata'];print(m.get('name'));print(m.get('description'));print(m.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent**

The dataset is whole-brain imaging (NeuroPAL plus time series, 95 subjects). Now the code.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat README.md; wc -c 20250915_paper_submission/*.ipynb 20250915_paper_submission/*.py 20250915_paper_submission/analysislib/*.py lib/*.py; cat 20250915_paper_submission/shared_globals_and_stylization_paper_20250915.py | head -150
```

```
# 2025-dunn-et-al-curr-biol

Code accompanying [Dunn et al. 2025 Curr Biol](https://authors.elsevier.com/c/1lxK83QW8SA4eC)

# Instructions for reproducing figures

Code for generating each figure is organized as separate notebooks under `./20250915_paper_submission/`

In the analysis code, I'm loading dataclass objects (commonly with variable name `dc` into a dict named `rec_data`) directly from postprocessing source files instead of the picked files. 

In order to make loading data analyzed in this paper easier, each of those recordings has been pickled and are located at `./data/pkl`. Each recording's unique identifier is listed in YYYYMMDD_HH-MM-SS format. 

So to reproduce figures you'll have to adjust this initial data load process, and local filepaths for e.g. intermediate data files, then everything from there should hopefully work as expected.

# Accompanying data

Raw data for these recordings (not used in these analyses) can be found [here](https://dandiarchive.org/dandiset/001623?pos=1).

Intermediate datafiles (various `.csv` files for convenience), and pickled dataclass objects can be found [here](https://zenodo.org/records/17353307), as `intermediate_datafiles.zip`. These files should be unzipped from the zenodo dataset and occasionally are referenced in the code to generate figures. Due to some last second changes to satisfy data upload constraints enforced by zenodo, the pathing on these files is also disrupted. A path for fixing this should be clear in the code.

[... 176 more lines not kept]
```

**Agent**

Notebooks are large because of embedded outputs; I'll extract only code cells and short text outputs.

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission; for f in *.ipynb; do python3 - "$f" > "$TMPDIR/${f%.ipynb}.code.txt" <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"### cell {i} [{c['cell_type']}]"); print(src)
    if c['cell_type']=='code':
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain')
            if t:
                t=''.join(t)
                print('--- out:'); print(t[:1500])
EOF
done; wc -c $TMPDIR/*.code.txt
```

```
3227 /tmp/claude-1001/figure_1.code.txt
 57953 /tmp/claude-1001/figure_2.code.txt
 72589 /tmp/claude-1001/figure_3.code.txt
 54477 /tmp/claude-1001/figure_4.code.txt
 28375 /tmp/claude-1001/figure_5.code.txt
 20989 /tmp/claude-1001/figure_6.code.txt
 40280 /tmp/claude-1001/figure_supplemental.code.txt
277890 total
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_1.code.txt"
}
```

```
1	### cell 0 [code]
2	# import custom modules and packages
3	import os, sys, importlib, os.path, random, string, copy, time
4	from datetime import datetime
5	sys.path.append('../../')
6	sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
7	import shared_globals_and_stylization_paper_20250915 as sg
8	### cell 1 [code]
9	todays_date = datetime.now().strftime('%Y%m%d')
10	fig_num = 1
11	# fig.savefig(os.path.join(sg.FIGURE_DIR, '{}_fig{}xyz.pdf'.format(todays_date, fig_num)), dpi=300)
12	### cell 2 [code]
13	import matplotlib.pyplot as plt
14	import numpy as np
15	importlib.reload(sg)
16	
17	%matplotlib qt
18	
19	# split data
20	angle_counts = [ 3,4,6, 6, 3,8,16, 9,  5,  5, 12, 13, 12,  8,  1,  0,  0, 2,  1,  3,  3,  3,  2,  6,  6,  4,  3,  1,  2,  1, 1,  1,  2,  5,  1,  3,  2, 10,  3,  7,  3,  2,  2,  1,  2,  5,  5,6,  8,  7, 10, 13,  8,  9,  5, 19,  9,  6,  2,  2]
[... 70 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_2.code.txt"
}
```

```
1	### cell 0 [code]
2	# imports
3	import os, sys, importlib, os.path, random, string, copy, time
4	import matplotlib.pyplot as plt
5	from datetime import datetime
6	import numpy as np
7	import seaborn as sns
8	import pandas as pd
9	import scipy.signal
10	# import pynumdiff
11	
12	# import custom modules and packages
13	sys.path.append('../../')
14	sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
15	import shared_globals_and_stylization_paper_20250915 as sg
16	importlib.reload(sg)
17	import wbliveDataClass
18	importlib.reload(wbliveDataClass)
19	import wbliveAggregateDataFunctions
20	importlib.reload(wbliveAggregateDataFunctions)
[... 1045 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_2.code.txt",
 "offset": 1066
}
```

```
1066	# params
1067	trace_datasource = 'derivs' # dff for FR derivs for hs
1068	deriv_ops = {
1069	    'tvregdiff': {
1070	        'deriv_iter': 20,
1071	        'deriv_alpha': 0.01
1072	    }
1073	}
1074	smooth_kernel = 5
1075	patch_yheight = 10
1076	smooth_type = 1
1077	ends = 1
1078	smooth_pca = True
1079	smooth_window_seconds = smooth_kernel
1080	USE_STANDARD_SCALER_BEFORE_RESIDUALS = False
1081	USE_STANDARD_SCALER_AFTER_RESIDUALS = False
1082	USE_STANDARD_SCALER_command = False
1083	
1084	# load files into dataclass 
1085	rec_data = wbliveAggregateDataFunctions.load_rec_data(resources_dir=sg.resources_dir, raw_datadir=sg.raw_datadir, ops={"pre_post_frames": 20, "baseline_window":3, 'rec id': rec_list})
[... 305 more lines not kept]
```

**Agent**

Figure 2 code matches the paper's "50 worms" (10 control + 25 AWA + 15 RIA recordings). Continuing with Figure 3.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_3.code.txt"
}
```

```
1	### cell 0 [code]
2	# imports
3	import os, sys, importlib, os.path, random, string, copy, time
4	import matplotlib.pyplot as plt
5	from datetime import datetime
6	import numpy as np
7	import seaborn as sns
8	import pandas as pd
9	import scipy.signal
10	# import pynumdiff
11	
12	# import custom modules and packages
13	sys.path.append('../../')
14	sys.path.append('C:[removed: a home directory path]/code/wb-live/analysis/notebooks/20250915_paper_submission/')
15	import shared_globals_and_stylization_paper_20250915 as sg
16	importlib.reload(sg)
17	import wbliveDataClass
18	importlib.reload(wbliveDataClass)
19	import wbliveAggregateDataFunctions
20	importlib.reload(wbliveAggregateDataFunctions)
[... 1089 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_3.code.txt",
 "offset": 1110
}
```

```
1110	    plt.scatter(xy_x1[0], xy_x1[1], c='grey', s=5, alpha=0.4)
1111	    ax.axis('equal')
1112	    ax.set_xlabel('cos($\phi \Delta(proj_{DOR-VEN})$ at stim onset)')
1113	    ax.set_ylabel('sin($\phi \Delta(proj_{DOR-VEN})$ at stim onset)')
1114	    
1115	    ax.spines['top'].set_visible(False)
1116	    ax.spines['right'].set_visible(False)
1117	
1118	    # draw lines between points
1119	    x_end_list = []
1120	    y_end_list = []
1121	    for i in range(len(xy_x1[0])):
1122	
1123	        # first scatter point
1124	        x_start = xy_x1[0][i] 
1125	        y_start = xy_x1[1][i]
1126	
1127	        # calculate second point which should be d units away from the first point
1128	        d = 0.1
1129	        x_end = x_start + d * np.cos(x2[i])
[... 590 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "^### cell\|rec_list\|read_csv\|print(\|pearsonr\|linregress\|ks_2samp\|shuffle\|n_perm\|--- out" figure_4.code.txt | head -300
```

```
1:### cell 0 [code]
32:rec_list = sg.FC134_recs_osc_fit_20241103
33:rec_data = wbliveAggregateDataFunctions.load_rec_data(resources_dir=sg.resources_dir, raw_datadir=sg.raw_datadir, ops={"pre_post_frames": 20, "baseline_window":3, 'rec id': rec_list})
35:### cell 1 [code]
44:### cell 2 [code]
66:    old_mdf = pd.read_csv(old_mdf_fname)
88:    if verbose: print('Num trials before filtering: {}'.format(len(view)))
95:        if verbose: print('explained_var removed {} trials'.format(num_trials - len(view)))
99:        if verbose: print('rev_duration_highpass removed {} trials'.format(num_trials - len(view)))
103:        if verbose: print('rev_duration_lowpass removed {} trials'.format(num_trials - len(view)))
109:        if verbose: print('explained_variance_linear removed {} trials'.format(num_trials - len(view)))
113:        if verbose: print('trace_variance removed {} trials'.format(num_trials - len(view)))
118:    if verbose: print('bad activity removed {} trials'.format(num_trials - len(view)))
125:    if verbose: print('Num trials after filtering: {}'.format(len(view['rev_code'].unique())))
144:### cell 3 [code]
172:sine_df = pd.read_csv(sine_fits_fname)
254:        # print('drawing {} to {}'.format(son, soff))
286:### cell 4 [code]
300:mdf = pd.read_csv(more_df_fname)
302:print()
[... 49 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_4.code.txt",
 "offset": 36,
 "limit": 600
}
```

```
36	todays_date = datetime.now().strftime('%Y%m%d')
37	fig_num = 4
38	# fig.savefig(os.path.join(sg.FIGURE_DIR, '{}_fig{}xyz.pdf'.format(todays_date, fig_num)), dpi=300)
39	
40	# 20250201 file lookups
41	# 20250201_all_sine_fits_fastsmooth.csv strong smoothing, set_minmax_w/a set to false, traces aren't rescaled during fitting (so -1:1), so goal here is omega 
42	# 20250131_all_sine_fits_fastsmooth_rescaled.csv strong smoothing, minma minmax w/a set to false, traces are rescaled during fittng, so goal here is A (also good for omega)
43	# 20241215_sine_fits_all_fastsmooth.csv most sensitive fitting, minmax w/a is set to true, traces aren't rescaled, so goal here is phi, don't use for A or omega without eliminating unfit traces
44	### cell 2 [code]
45	# utility function to evaluate the fit of our sine models and return well-described rev_codes
46	# more_df_fname = './data/20241211_sine_fits.csv'
47	# more_df_fname = './data/20241215_sine_fits_all_fastsmooth.csv'
48	mdf_fname = './data/20241108_rev_code_labeling.csv'
49	
50	# neurons we're fitting on
51	possible_ids_and_weights= {
52	    'PC_DV': 1,
53	    'SMDDL': 1,
54	    'SMDDR': 1,
55	    'SMDVL': -1,
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figure_4.code.txt",
 "offset": 729,
 "limit": 560
}
```

```
729	### cell 8 [code]
730	# 20250107 compare omega fit to front and back parts of a REV correlate?
731	import scipy
732	import scipy.stats as stats
733	
734	figsize = (2.25, 2.25)
735	x1 = 'fit_freq_rev_front'
736	x2 = 'fit_freq_rev_back'
737	front_back_fname = './data/20250131_all_sine_fits_fastsmooth_rescaled.csv'
738	front_back_df = pd.read_csv(front_back_fname)
739	view = front_back_df.copy()
740	
741	# thresholding params
742	explained_var_highpass = 0.409
743	explained_var_linear_highpass =  1.846
744	rev_duration_lowpass = 120
745	rev_duration_highpass = 10.0
746	explained_var_target = 'SMDV'
747	
748	# filter
[... 540 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission/analysislib; grep -n "def \|nelder\|minimize\|lmfit\|w_init\|0.18\|box\|fastsmooth\|explained_var\|front\|back" dv_oscillation.py | head -80; echo ----; grep -n "def \|KNeighbors\|SVC\|n_splits\|StratifiedKFold\|balanced\|window\|pre_post" linear_modeling_haltcont_dv.py | head -60
```

```
21:from thirdparty import fastsmooth
45:def calculate_neurons_with_high_pearsonr(dc, target_trace, trace_array=None, deriv_ops=None, smooth_ops=None, datasource='derivs', corr_thresh=0.5):
73:        trace = fastsmooth.fastsmooth(trace, smooth_window_size, smooth_type=smooth_type, ends=ends)
83:def calculate_pca_from_neuron_list(dc, neuron_ndx_list, trace_array=None, deriv_ops=None, smooth_ops=None, datasource='derivs', n_components=3, smooth_pca=False, USE_STANDARD_SCALER=True):
110:                trace = fastsmooth.fastsmooth(trace, smooth_window_size, smooth_type=smooth_type, ends=ends)
135:def calculate_dv_head_pca(dc, deriv_ops=None, smooth_ops=None, datasource='derivs', corr_thresh=0.5, smooth_pca=False, n_components=3, PC1_residuals=True):
157:        smdv_trace = fastsmooth.fastsmooth(smdv_trace, smooth_window_size, smooth_type=smooth_type, ends=ends)
179:        smdv_trace_deriv = fastsmooth.fastsmooth(smdv_trace_deriv, smooth_window_size, smooth_type=smooth_type, ends=ends)
220:def find_peaks_and_troughs_in_trace(pc_trace, peak_ops=None):
239:def get_instantaneous_dv_frequency(dc, deriv_ops=None, smooth_ops=None, corr_thresh=0.5, filter_ops={}):
264:    # target_trace = fastsmooth.fastsmooth(target_trace, smooth_ops['smooth_window_size'], smooth_type=smooth_ops['smooth_type'], ends=smooth_ops['ends'])
277:def bandpass_and_phase_estimation(dc, trace, filter_ops={}, normalize=False):
294:def plot_dv_pc_and_phase(dc):
393:def build_peak_ops():
401:def build_deriv_ops():
411:def build_smooth_ops(smooth_ops: dict={}):
----
37:from sklearn.model_selection import cross_val_score, StratifiedKFold
47:def get_stim_psth_df(rec_list, rec_data, df_all, psth_window=[-20, 20], deriv_ops={}, deriv_type='tvregdiff', stim_filter={}, pca_args={}, add_pca=True, add_dv_pca=True, add_unlabeled_neurons=False):
201:                trial_window = slice(stim_on + psth_window[0], stim_on + psth_window[1]) 
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rln "lmfit\|nelder" --include=*.py --include=*.ipynb . ; cd $TMPDIR; grep -n "^### cell\|rec_list =\|read_csv\|ks_2samp\|linregress\|pearsonr\|curve_fit\|exp(\|--- out" figure_5.code.txt | head -80
```

```
./20250915_paper_submission/figure_4.ipynb
1:### cell 0 [code]
31:rec_list = ['20230506-12-56-00']
39:--- out:
51:### cell 1 [code]
55:### cell 2 [code]
84:rec_list = [rec]
201:### cell 3 [code]
212:    rec_list = sg.FC111_recs
264:        rec_list = sg.FC121_recs
266:        rec_list = sg.FC128_recs
399:    from scipy.stats import ks_2samp
400:    ks_stat, ks_p = ks_2samp(control_to_plot, stim_to_plot)
410:--- out:
427:### cell 4 [code]
474:### cell 5 [code]
526:### cell 6 [code]
528:### cell 7 [code]
571:### cell 8 [code]
615:### cell 9 [code]
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "lmfit\|nelder\|Nelder" figure_4.code.txt | head; sed -n 201,700p figure_5.code.txt
```

```
11:from lmfit import Parameters, minimize, fit_report, Model
### cell 3 [code]
# 20250216 rev duration after stim with control
# adapted from pre_post_plot.ipynb

# iterate our neuron stims
neuron_id_list = ['SMDV', 'SMDD', 'RIV', 'nrV', 'nrD', ]
stim_to_plot_list = []
control_to_plot_list = []
for neuron_id in neuron_id_list:
    # neuron_id = 'SMDV'

    rec_list = sg.FC111_recs
    rec_data = wbliveAggregateDataFunctions.load_rec_data(resources_dir=sg.resources_dir, raw_datadir=sg.raw_datadir, ops={"pre_post_frames": 20, "baseline_window":3, 'rec id': rec_list})
    df_all = wbliveAggregateDataFunctions.get_expr_data_summary(rec_data)

    # can we generate a mariginal distribution of reversal duration?
    # computing this from state duration data for e.g. FC111
    importlib.reload(wbliveDataClass)

[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 700,900p figure_5.code.txt; sed -n 395,500p code/20250915_paper_submission/analysislib/linear_modeling_haltcont_dv.py
```

```
mat_df = pd.DataFrame(mat_dict_list)
    traces_df = pd.DataFrame(traces_dict_list)

    return mat_df, traces_df


# train models on timepoints e.g. leading up to stim to evaluate predictive value 
def model_halt_cont_turn(mat_df, to_model='turn_label', timepoint_list=[0, -1, -2, -3, -4, -5, -6, -7, -8, -9], fit_repeats=10, use_crossval=True, verbose=True, model_ops={}):

    # initialize output data
    model_dict_list = []

    # some local params
    model_type = model_ops.get('model_type', 'linear')
    STRAT = model_ops.get('STRAT', 'cumulative')

    # extract data from dataframe
    view = mat_df.copy()
    view = view[view['to_model'] == to_model]
    num_timepoints = len(view['timepoint'].unique())
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "curve_fit\|np.exp\|rise constant\|tau\b\|tau_" figure_*.code.txt | head -20; echo ---; grep -n "^### cell\|kappa\|k =\|coupling\|ks_2samp\|print(\|--- out" figure_6.code.txt | head -60; echo ---; grep -n "^### cell\|^# \|print(\|ks_2samp\|binom\|--- out" figure_supplemental.code.txt | head -120
```

```
figure_6.code.txt:122:def generate_ou_process(t, dt, mu, sigma, tau):
figure_6.code.txt:136:    tau : float
figure_6.code.txt:149:    theta = 1/tau  # Mean reversion rate
figure_6.code.txt:249:    iext0_tau = param_dict["iext0_tau"]
figure_6.code.txt:250:    iext0 = generate_ou_process(t, dt, iext0_mu, iext0_sigma, iext0_tau)
figure_6.code.txt:387:    "iext0_tau": 8.2,
---
1:### cell 0 [code]
14:--- out:
16:### cell 1 [code]
20:### cell 2 [code]
102:    Sinf1 = 0.5 * (1 + np.tanh((V2 - V_thresh) / V_slope))  # cross coupling
108:    Sinf2 = 0.5 * (1 + np.tanh((V1 - V_thresh) / V_slope))  # cross coupling
216:    Sinf1 = 0.5 * (1 + np.tanh((V2 - V_thresh) / V_slope))  # cross coupling
222:    Sinf2 = 0.5 * (1 + np.tanh((V1 - V_thresh) / V_slope))  # cross coupling
234:### cell 3 [code]
257:    ####### "coupling" via external input which is the voltage difference between the cells from another HCO
371:### cell 4 [code]
408:### cell 5 [code]
424:### cell 6 [code]
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 29,116p figure_supplemental.code.txt; sed -n 320,510p figure_supplemental.code.txt; sed -n 474,532p figure_6.code.txt
```

```
### cell 1 [code]
# fig: subpopulation of neurons which correlate with SMDV
# rec_list = sg.FC111_20240628
rec_list = ['20220426-11-32-18',
 '20230317-12-27-51',
 '20230317-12-51-42',
 '20230322-18-57-04',
 '20230322-20-16-50',
 '20230506-15-01-45',
 '20230506-15-33-51',
 '20230903-17-18-45',
 '20230904-14-30-52',
 '20230904-15-09-05']
rec_data = wbliveAggregateDataFunctions.load_rec_data(resources_dir=sg.resources_dir, raw_datadir=sg.raw_datadir, ops={"pre_post_frames": 20, "baseline_window":3, 'rec id': rec_list})
df_all = wbliveAggregateDataFunctions.get_expr_data_summary(rec_data)

smooth_traces = True
smooth_type = 2
ends = 1
deriv_normalize = 'plusminusone'
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/20250915_paper_submission; grep -n "^def \|_dict = \|^[a-zA-Z_]* = {" shared_globals_and_stylization_paper_20250915.py | head -40; grep -n "def get_state_matched_onsets_offsets\|tracestate_names\s*=\|def compute_state_duration_data\|def get_refn_tracestate" ../lib/wbliveDataClass.py | head
```

```
30:font_rc = {'font.family': 'sans-serif','font.sans-serif': [font]} # for seaborn
86:def average_hex_colors(hex1, hex2):
130:color_dict = {
269:halt_continue_dict = {
417:dorsal_ventral_dict = {
612:mip_video_params_dict = {
635:stim_localization_dict = {
678:xstart_dict = {
696:xend_dict = {
715:def get_stim_response_color(fname_root, stim_ndx):
730:def get_stim_response_label(fname_root, stim_ndx):
740:def get_stim_localization_label(fname_root, stim_ndx):
749:def get_stim_response_turn_color(fname_root, stim_ndx):
766:def get_stim_response_turn_label(fname_root, stim_ndx):
54:        self.tracestate_names = ["low", "rise", "high", "fall1 (V)", "fall2 (D)"]
555:    def compute_state_duration_data(
1160:    def get_refn_tracestate(self, neuron_id="AVAL", tracestate_method="", method_ops={}):
1304:    def get_state_matched_onsets_offsets(self, neuron_id, state_name):
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/lib; sed -n 1160,1230p wbliveDataClass.py
```

```
def get_refn_tracestate(self, neuron_id="AVAL", tracestate_method="", method_ops={}):

        # currently only grabbing ava or smd is supported
        if neuron_id[:3] == "AVA": 

            ndx = self.get_refn_ndx(neuron_id=neuron_id)

            # if ndx not valid, return empty vector
            if ndx == -1:
                return np.array([])

            # tracestate may be from wb-matlab tracestate (in tracestate directory), or saved in metadata, or both (in case of redoing old data)
            # quant_method tells us how it was quantified
            # md['postprocessing']['tracestate']['ava_tracestate'] gives us list of tracestate (1-6)
            if self.quant_method == "gcamp-extractor":

                # check for presence of ava tracestate
                if "tracestate" not in self.md["postprocessing"]:

                    logging.warning(
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; ls docs; grep -rn "kind:" claims/*.yaml | awk '{print $NF}' | sort | uniq -c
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

[... 81 more lines not kept]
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
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:11000])"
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

**Agent**

Schema understood (paper-first files omit `dataset`). Let me look at one recent claims file for the opening-comment convention, then write.

**Agent calls Bash**

```bash
ls -t claims/*.yaml | head -3; head -40 "$(ls -t claims/*.yaml | head -1)"
```

```
claims/peyrache-2015.yaml
claims/peron-2015.yaml
claims/zhuang-2025.yaml
# Claims for Peyrache, Lacroix, Petersen & Buzsaki (2015), Nature Neuroscience 18, 569-575,
# "Internally organized mechanisms of the head direction sense" (doi:10.1038/nn.3968), on dandiset
# 000056.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-15,
# protocol as stated in docs/protocol.md (Reader), version pilot-15.
#
# Text read. The NIH author manuscript (PMC4376557) as served by Europe PMC, under paper/: Results,
# Discussion, Methods and figure legends, with its three supplements from the PMC Open Access
# files: Supplementary Figures 1 to 8 (legends), Supplementary Table 1 (recordings by animal), and
# the Nature Neuroscience reporting checklist, which gives exact p-values and sample sizes per
# test. The checklist numbers figures as in an earlier draft (its "1e", "1f" are Supplementary
# Fig. 2b,c, its "4b" is Fig. 5b, its "4f" is Fig. 5d,e); the Methods also cite Fig. 4f,g and
# "readout windows in Fig. 4" for what the published legends show in Fig. 5d,e. The main figures
# themselves are not under paper/ (no PDF of the article), so values printed only inside figures
# (the r values of the Fig. 2a,b insets, the Fig. 4d errors) could not be read.
#
# Code. The paper links no analysis code, and its checklist answers N/A for custom software. No
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l -i "simulat" claims/*.yaml | head -5; grep -h -B2 -A8 -i "model simulation\|simulation alone\|no data" claims/*.yaml | grep -E "data:|criterion|where" | sort | uniq -c | head; cd $TMPDIR/code; grep -rn "phase_deriv_at_stim_onset\|def piecewise_pca_wrapper" --include=*.py . | head -5
```

```
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/athalye-2023.yaml
claims/bouchard-2013.yaml
claims/brudner-2026.yaml
      1   - Added anesth-primary-secondary-rate (elsewhere, CRCNS aa-4). The Results (paragraph 4) and the Discussion state the anesthetized finding that rate is lower and per-spike decoding higher in the secondary pallium, and it had no claim. Its values come from the SI Figure 6 legend.
      1   - Open. fig6a-acoustic-clusters is data with_inputs but uses no data from the dataset; it runs entirely on the lab vocalization database, for which the paper gives no deposit. Under the protocol it is elsewhere if the database is public and data dataset, blocked data_missing, if not. Whether it is public was not settled here.
      1   criterion: A simulation with priors the authors propose for other laboratories' experiments
      1   criterion: Prior (Equation 5) and posterior (Equation 3) of the inferential model on the rats'
      1   criterion: The mean DS from each source area to all target areas, and THS as the largest
      1   criterion: The paper shows no data ("data not shown") and gives no method beyond shifting the
      1   criterion: The paper shows no data and does not describe its color models. Reading, the
      1   criterion: The paper shows no data and gives no flash intensities. Reproduced when the data
      1   criterion: The paper shows no data and names no measure or test. The readings are (a) per cell,
      1   criterion: The paper shows no data and names no test. Within the compressive and divisive
./lib/useful_scripts/analysis_utils.py:300:def piecewise_pca_wrapper(dc, datasource='dff', traces_smooth_window_sec=5, n_components=4, PCA_window_highpass_seconds=10,PCA_segment_front_clip_seconds=10, post_stim_window_seconds=10, ENUM_TARGETS=['low','high'], rec_xstart=None, rec_xend=None, RETURN_MODELS=False, smooth_traces=True, smooth_type='fastsmooth', smooth_args={'fastsmooth_type': 2}, recalculate_deriv=False, USE_STANDARD
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/lib/useful_scripts; sed -n 300,420p analysis_utils.py
```

```
def piecewise_pca_wrapper(dc, datasource='dff', traces_smooth_window_sec=5, n_components=4, PCA_window_highpass_seconds=10,PCA_segment_front_clip_seconds=10, post_stim_window_seconds=10, ENUM_TARGETS=['low','high'], rec_xstart=None, rec_xend=None, RETURN_MODELS=False, smooth_traces=True, smooth_type='fastsmooth', smooth_args={'fastsmooth_type': 2}, recalculate_deriv=False, USE_STANDARD_SCALER_BEFORE_RESIDUALS=False, USE_STANDARD_SCALER_AFTER_RESIDUALS=False):
    
    # convert window timescale to frames for recording 
    traces_smooth_window_frames = int(np.round(traces_smooth_window_sec*dc.get_fps()))
    PCA_window_highpass_frames = int(np.round(PCA_window_highpass_seconds*dc.get_fps()))
    PCA_segment_front_clip_frames = int(np.round(PCA_segment_front_clip_seconds*dc.get_fps()))
    post_stim_window_frames = int(np.round(post_stim_window_seconds*dc.get_fps()))

    # recalculate derivs if necessary
    if datasource == 'derivs' and smooth_type != 'fastsmooth' and recalculate_deriv == False: 
        print('Warning! recalculate_deriv=False but smooth_type={} which is by usually incompatible with precomputed derivs. Make sure you precomputed derivs in memory!'.format(smooth_type))

    # get pca transform, adapted from analysis_utils.pca_wrapper
    traces_dff = []
    traces_derivs = []
    for n in range(dc.nn):
        trace_dff = dc.get_refn_trace(ndx=n,datasource=datasource,normalize='none',smooth_traces=smooth_traces,smooth_window_size=traces_smooth_window_frames,xstart=rec_xstart,xend=rec_xend, smooth_type=smooth_type, smooth_args=smooth_args, recalculate_deriv=recalculate_deriv)
        # trace_deriv = dc.get_refn_trace(ndx=n, datasource='derivs', normalize='none', smooth_traces=True, smooth_window_size=traces_smooth_window_frames, xstart=rec_xstart, xend=rec_xend, fastsmooth_type=2)
        traces_dff.append(trace_dff)
    X_dff = np.array(traces_dff).T
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; which pdftoppm pdftotext; for p in 22 23 24 25; do pdftotext -f $p -l $p -layout paper/10.1016-j.cub.2025.10.018.supp-mmc2.pdf - | grep -l "Figure S6" >/dev/null && echo page $p; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.10.018.supp-mmc2.pdf",
 "pages": "24-25"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
import fitz
d=fitz.open('paper/10.1016-j.cub.2025.10.018.supp-mmc2.pdf')
for i,p in enumerate(d):
    if 'Figure S6.' in p.get_text():
        print(i+1)
        for w in p.get_text('words'):
            if w[4] in ('38','24','30','65','VEN','DOR','p=0.35','TURN','direction','Class','stimulated'): print([round(x) for x in w[:4]], w[4])
        p.get_pixmap(dpi=110).save('s6.png')
" 2>&1 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import pypdf" 2>&1; python3 -c "import pdfplumber" 2>&1; python3 -c "import pdfminer" 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfminer
ModuleNotFoundError: No module named 'pdfminer'
```

**Agent**

No PDF tools are installed, so I'll test which arrangement of the four S6A counts gives the printed p = 0.35.

**Agent calls Bash**

```bash
python3 -c "
from scipy.stats import chi2_contingency, fisher_exact
for t in ([[38,24],[30,65]],[[38,30],[24,65]],[[38,65],[24,30]],[[38,24],[65,30]]):
    print(t, [round(chi2_contingency(t,correction=c)[1],3) for c in (True,False)], round(fisher_exact(t)[1],3))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import chi2_contingency, fisher_exact
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python3 -c "
import math
def chi(t,yates):
    a,b=t[0];c,d=t[1];n=a+b+c+d
    num=abs(a*d-b*c)-(n/2 if yates else 0); num=max(num,0)
    x=n*num**2/((a+b)*(c+d)*(a+c)*(b+d))
    return math.erfc(math.sqrt(x/2))
for t in ([[38,24],[30,65]],[[38,65],[24,30]],[[38,24],[65,30]],[[38,30],[65,24]]):
    print(t, round(chi(t,True),3), round(chi(t,False),3))
"
```

```
[[38, 24], [30, 65]] 0.0 0.0
[[38, 65], [24, 30]] 0.455 0.358
[[38, 24], [65, 30]] 0.455 0.358
[[38, 30], [65, 24]] 0.038 0.025
```

**Agent calls Bash**

```bash
grep -h -B12 "criterion: A simulation with priors" claims/*.yaml | grep -E "^- id|data:|where:"; grep -h -A3 "data: elsewhere" claims/*.yaml | grep "where:" | head -5
```

```
- id: supp-earlier-morph-studies
  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
  where: NCBI SRA BioProject PRJNA1204452; NCBI TSA GLBY01000000
  where: NCBI SRA BioProject PRJNA1204452; NCBI TSA GLBY01000000
  where: NCBI SRA BioProject PRJNA1204452; NCBI TSA GLBY01000000
  where: NCBI SRA BioProject PRJNA1204452; NCBI TSA GLBY01000000
```

**Agent**

I've read the full text, Methods and supplement, and the paper's code at commit 9801633. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/dunn-2025.yaml",
 "content": "# Claims for Dunn, Costello, Borchardt, Sprague, Chiu, Miller, L'Etoile & Kato (2025), Current\n# Biology 35, \"Short-term memory by distributed neural network oscillators in a simple nervous\n# system\" (doi:10.1016/j.cub.2025.10.018), tested on dandiset 001623.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read. The accepted author manuscript as served by PubMed Central (PMC12829590, JATS),\n# under paper/: Summary, Results, Discussion, STAR Methods and the figure legends. The\n# Supplemental Information (mmc2.pdf from the publisher, pages 18 to 28) was read from its\n# extracted text: Figures S1 to S6 with their legends, Table S1 (strains) and Table S2 (every\n# statistical comparison, with exact p-values and n). Figure-internal text that the extraction\n# kept (S1B \"84 worms, 945 turns\", S1C \"worms 124, total V 927, total D 403\", the S6A counts\n# 38, 24, 30 and 65 with p=0.35) is used; the S6A table layout was lost in extraction (no PDF\n# renderer was available) and is settled below from the counts. Table S1 numbers the figures as\n# an earlier draft did (FC121 \"Figure 4\" is the SMD/RIV stimulation of Figure 5, FC128 \"Figure\n# 3\" the RIA stimulation of Figure 5, FC134 \"Figure 1b, Figure 2\" the AWA strain of Figures 1B\n# and 3). Table S2 likewise labels the Figure 5I regression \"4 I\" and the Figure 4J/K tests \"4 J\",\n# \"4 K\".\n#\n# Code read. github.com/focolab/2025-dunn-et-al-curr-biol at commit\n# 98016334b89ef087bdf39de938dad52a2cc8a47a (2025-10-14). It holds one notebook per figure\n# (20250915_paper_submission/figure_1.ipynb to figure_6.ipynb, figure_supplemental.ipynb), the\n# shared globals (recording lists per strain, the manual halt/continue and stimulus-target\n# dictionaries), analysislib/ (decoder for Figure 5, oscillation helpers) and lib/ (the\n# recording class, PCA wrappers in lib/useful_scripts/analysis_utils.py, TV-regularized\n# derivative). Its README says the raw data on DANDI are \"not used in these analyses\": the\n# notebooks load the lab's processed recordings, and many panels read intermediate tables from\n# Zenodo record 17353307 (intermediate_datafiles.zip). Those tables hold per-trial features\n# (20241129_rev_df_fastsmooth.csv, 20241203_rev_df_butterlp.csv), the manual trial curation and\n# decoder outcomes (20241108_rev_code_labeling.csv, columns \"Possibly rejectable\" and\n# \"COMBINED\"), the sine fits of Figure 4 (20241215_sine_fits_all_fastsmooth.csv,\n# 20250131_all_sine_fits_fastsmooth_rescaled.csv), the projections (20250201_projections_df.csv)\n# and the Figure 5I decoder results (embedding_accuracy.csv). The code that made the sine fits,\n# the phase features of the trial tables and the exponential fit of Figure 5K (\"ramping see CMC\n# code\") is not in the repository. Figure 1B's turn counts and the Figure 5I, 5J and 5M decoder\n# accuracies are typed into the notebooks as numbers.\n#\n# Where Methods and code disagree, the Methods are the main reading and the code a variant.\n# Disagreements found. (1) Headswing projection. The Methods fit the PCA on residuals during\n# FWD states, dropping FWD states under 4 s; piecewise_pca_wrapper (analysis_utils.py) keeps,\n# through a loop variable, only REV plateau (\"high\") states longer than 10 s, clips their first\n# 10 s and drops stimulation frames plus 10 s. (2) Figure 3E-F control. The Methods build it\n# from unstimulated FWD states of control worms; figure_3.ipynb loads the AWA recordings\n# themselves (its FC111 load passes rec_list). (3) Figure 5 decoders. The Methods give 20-fold\n# cross-validation over 100 seeds; the SVM in linear_modeling_haltcont_dv.py uses 5 folds over\n# 10 seeds. (4) Figure 1B permutation. The code permutes the dorsal bin counts with the ventral\n# angles (np.concatenate((d_counts, v_vec))). (5) Figure 3I/3J feature-set names. In\n# figure_3.ipynb the names of feature sets 3 and 4 are swapped with their features, so the\n# Table S2 entry \"proj(headswing) at REV onset(4)\" is the set of headswing features taken\n# before stimulation onset, the bar labelled proj(headswing) in Figure 3I.\n#\n# Data the paper used. C. elegans day-1 adults on NeuroPAL backgrounds (Table S1). Freely\n# crawling behaviour (Figure 1B): AWA::WOrMsChRmine worms (FC134) on unseeded NGM agar, tracked\n# by a motorized stage on a stereo microscope, 1-2 recordings of 12 minutes each, widefield\n# optogenetic light triggered on dorsal or ventral head bends; 148 ventral- and 159\n# dorsal-triggered trials (Table S2, 30 worms). Whole-brain imaging (all other data figures):\n# worms paralyzed with 5 mM tetramisole in two-layer PDMS microfluidic chips, pan-neuronal\n# nuclear GCaMP6s with NeuroPAL, spinning disk, 10-12 z-planes (4 z-planes in some\n# half-brain recordings), about 1 volume/s (the code's example has 1.04 Hz), 16-24 minutes,\n# 45-140 neurons per recording, NeuroPAL identities assigned by hand (ambiguous ones in\n# parentheses), one NeuroPAL reference image per worm. Strains and recordings in the code:\n# FC111 (NeuroPAL, unstimulated controls; 10 recordings in the Figure 2 list, 13 in the\n# Figure 5 control list), FC134 (odr-10p::WOrMsChRmine, AWA; about 50 recordings, 25 of them\n# used for the sine fits and phase nesting), FC121 (flp-22p::Chrimson, SMDV, SMDD and RIV by\n# 5x5 um light; 15 recordings), FC128 (glr-3p::WOrMsChRmine, RIA nrV and nrD subcompartments;\n# 15 recordings). Measured variables. Per neuron dF/F0 time series with identities; command\n# states from the AVA trace by fictive behavioural decoding as in Kato et al. 2015, stored per\n# recording as five codes (FWD = \"low\"; REV = \"rise\" + \"high\"; ventral TURN = \"fall1 (V)\";\n# dorsal TURN = \"fall2 (D)\"); optogenetic stimulation onset and offset frames and their target.\n# The dandiset is titled \"C. elegans whole-brain imaging datasets (NeuroPAL and timeseries)\",\n# described as \"Data accompanying publication 2025 Dunn et al curr biol\", 95 subjects; whether\n# it also holds the freely crawling recordings of Figure 1B is for the author to find.\n#\n# Outside data (step 4). The paper's intermediate tables (Zenodo 17353307, above) hold the\n# trial curation, decoder outcomes, phase features and sine fits several panels were computed\n# from. The claims below are written to be computed from the recordings; where a claim needs a\n# label only those tables hold (the curation \"Possibly rejectable\", the decoder outcome\n# \"COMBINED\"), its criterion says so and names a reading without it. The model of Figure 6 is\n# code only (figure_6.ipynb).\n#\n# Details left open by the paper and its code, and the readings named for each, are in the\n# criteria. The main ones: how the command projection is formed for correlations (PC1 of\n# derivatives, integrated, or PC1 of dF/F); the phase estimate behind Figure 3H (phase of\n# proj(headswing) or of its derivative); the sine-fit windows, smoothing width and parameter\n# bounds of Figure 4; the form of the exponential and the time scaling of Figure 5K; the test\n# of Figure S6A; the Figure 1B statistic (77.32 in the legend, 124.14 in Table S2); and the\n# Figure 2J construction (legend against code).\nschema_version: 2\npaper: doi:10.1016/j.cub.2025.10.018\nclaims:\n- id: awa-recording-sample\n  statement: The closed-loop AWA stimulation experiments under whole-brain imaging comprise 39\n    worms, each recording 16-24 minutes long with 10-30 FWD-REV-TURN sequences, and 45-140\n    neurons are detected per recording.\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 1;\n    STAR Methods, Identification of neuron identities\n  quote: Each 16–24 minute recording (39 worms) captured 10–30 FWD-REV-TURN sequences ... In each\n    recording, we detected 45–140 neurons\n  expected:\n  - quantity: worms with AWA stimulation under whole-brain imaging\n    value: 39\n    tolerance: 3.9\n  criterion: Count the AWA (FC134) stimulation recordings, their durations, their neurons, and\n    per recording the FWD-REV-TURN sequences (a \"low\" state followed by \"rise\", \"high\" and a\n    \"fall1 (V)\" or \"fall2 (D)\" state in the stored command states). Reproduced when the worm\n    count is within tolerance and at least 90% of recordings fall inside each reported range\n    widened by 10% of each bound (14.4 to 26.4 minutes, 9 to 33 sequences, 40.5 to 154\n    neurons, the last over all whole-brain recordings); the 90% share is a choice, since the\n    paper states the ranges without saying whether every recording lies inside them. The\n    39 worms may be the worms of Figure 3E-F (39) or all FC134 recordings (the code's\n    FC134_recs_all); both are counted.\n- id: fig1b-directed-turns\n  statement: In freely crawling worms, AWA stimulation timed to dorsal or ventral head bends\n    during forward crawling biases the post-reversal turn toward the stimulation-biased side\n    (148 ventral- and 159 dorsal-triggered trials, permutation test p < 0.0001).\n  source: Results, C. elegans executes directed, sensory-guided reorientations while foraging,\n    paragraph 2; Figure 1B\n  quote: After posture-timed optogenetic stimulation during bouts of forward crawling, individuals\n    showed a strong preference for finishing the following reversal bout with a turn in the\n    stimulation-biased direction before resuming forward locomotion ... (N=148(V) 159(D), shuffle\n    (mean) = 77.32, p<0.0001)\n  statistics:\n  - test: shuffle (permutation of trial labels), difference of mean turn angle\n    statistic: shuffle (mean) = 77.32\n    p: 0.0001\n    p_relation: \"<\"\n    n: 148 ventral-triggered and 159 dorsal-triggered trials, 30 worms (Table S2)\n  expected:\n  - quantity: ventral-triggered trials\n    value: 148\n    tolerance: 14.8\n  - quantity: dorsal-triggered trials\n    value: 159\n    tolerance: 15.9\n  - quantity: absolute difference of mean post-reversal turn angle, dorsal- against ventral-triggered\n    value: 77.32\n    tolerance: 7.73\n    unit: degrees\n  criterion: As in figure_1.ipynb, the statistic is the absolute difference between the mean\n    turn angle of dorsal-triggered and of ventral-triggered trials, with a permutation p from\n    100000 shuffles of the trial labels (p = share of shuffles at least as large, plus\n    1/100000). The paper does not say how the turn angle is measured from the tracking (the\n    code holds only binned counts over -180 to 180 degrees); the reading is the change in\n    heading across the post-reversal turn, signed so that dorsal is positive. The legend gives\n    77.32 and Table S2 \"Mean; 124.14\"; the claim holds on either value. Reproduced when the\n    permutation p < 0.05, the dorsal-triggered trials turn more dorsally than the\n    ventral-triggered ones, and the statistic is within tolerance of either reported value.\n    The code permutes the dorsal bin counts with the ventral angles; that version is shown as a\n    variant only. Uses the freely crawling recordings, which may not be in the dandiset.\n- id: figs1-ventral-turn-bias\n  statement: Unstimulated worms under whole-brain imaging make more fictive ventral than dorsal\n    post-reversal turns, and the per-worm ventral turn ratio deviates from the binomial\n    distribution expected if turns were independent.\n  source: Figure S1B and S1C, legends and panel labels\n  quote: Deviation from the expected distribution of turn ratios if all turns were independent,\n    computational control, which we interpret as a hint that turning selection may be under\n    regulation ... Worms produced more fictive ventral turns on average\n  expected:\n  - quantity: fictive ventral turns before REV termination, Figure S1C (124 worms)\n    value: 927\n    tolerance: 92.7\n  - quantity: fictive dorsal turns, Figure S1C (124 worms)\n    value: 403\n    tolerance: 40.3\n  - quantity: worms in the turn-ratio distribution, Figure S1B\n    value: 84\n    tolerance: 8.4\n  - quantity: turns in the turn-ratio distribution, Figure S1B\n    value: 945\n    tolerance: 94.5\n  criterion: Turns are the \"fall1 (V)\" and \"fall2 (D)\" states of the stored command states. As\n    in figure_supplemental.ipynb (cell 4), Figure S1B counts per worm the turns not preceded by\n    stimulation in the REV (\"high\") state, keeping worms with more than 2 such turns; the\n    control draws, for each worm, 1000 binomial samples of its turn count at the pooled ventral\n    share. The paper reports no test for either part. Ventral majority is reproduced when the\n    pooled ventral share exceeds 0.5 by a two-sided binomial test at p < 0.05 (a standard\n    choice). For the deviation the readings are (a) a chi-square test of homogeneity of the\n    ventral share across worms at p < 0.05, (b) the variance of the per-worm ventral ratio above\n    the 95th percentile of the variance in the code's binomial simulation; reproduced when\n    either shows more spread than the binomial control. The counts depend on which recordings\n    the dandiset holds (the code's S1C list includes recordings from 2020 to 2024); they are\n    reported, and judged within tolerance only when the dandiset holds 124 (S1C) or 84 (S1B)\n    such worms.\n- id: fig2c-command-projection\n  statement: The first principal component of whole-brain activity (the command state\n    projection) reliably encodes the command state sequence of forward, reversal and turn.\n  source: Results, Distributed dynamical complexes encode motor command state and head bending,\n    paragraph 3; Figure 2C; Figure S2\n  quote: As reported previously, principal component analysis (PCA) reveals that the first principal\n    component of whole brain recordings reliably encodes the command state sequence\n  criterion: PCA as the Methods give it (Neural time series derivatives and embeddings) and\n    analysis_utils.pca_wrapper does it, on TV-regularized derivatives (20 iterations, alpha\n    0.01) of every neuron, smoothed over 5 s, detrended, with the sign set so that AVA loads\n    positive. The command projection is read as (a) the cumulative sum of the PC1 projection\n    of the derivatives (as in Kato et al. 2015, which the Methods follow) or (b) PC1 of the\n    detrended dF/F, as figure_2.ipynb uses for its correlations. The paper reports no test.\n    Reading, per recording, a two-sided Mann-Whitney test of the projection on REV frames\n    (\"rise\" and \"high\") against FWD frames (\"low\") at p < 0.05, REV higher. Recordings are the\n    50 of Figure 2D (code lists FC111_20240628, FC134_recs_osc_fit_20241103 and FC128_recs).\n    Reproduced when this holds in at least 90% of recordings under either reading (the paper\n    says \"In all trials\"; 90% allows for recordings the paper's own lists drop); partially\n    reproduced when it holds in at least half.\n- id: fig2d-command-complex\n  statement: Many neurons correlate with the command state projection; 10 neuron classes exceed\n    a mean correlation magnitude of 0.77 over 50 worms, mostly classes known to modulate forward\n    or reverse locomotion (RIM, RIB, AIB, RID, AVA, AVE, AVB, RME), with OLQ and URY strongly\n    positive as well.\n  source: Results, Distributed dynamical complexes encode motor command state and head bending,\n    paragraph 4; Figure 2D legend\n  quote: Most neurons exhibiting strong correlations with the command state projection have\n    previously been implicated in modulating forward or reverse locomotion ... the OLQ and URY\n    neuron classes were found to have strong positive correlation to the command state projection\n    ... 10 neuron classes exceed a mean correlation magnitude threshold of 0.77. Data aggregated\n    from 50 worms\n  expected:\n  - quantity: neuron classes with mean absolute correlation above 0.77\n    value: 10\n    tolerance: 1\n  - quantity: worms aggregated\n    value: 50\n    tolerance: 5\n  depends_on:\n  - fig2c-command-projection\n  criterion: As in the Methods (Correlation to linear projection analysis) and figure_2.ipynb\n    cells 12 and 13. Per recording and labelled neuron, the Pearson r between the neuron's dF/F\n    (smoothed with a 5 s box, linearly detrended, min-max scaled) and the detrended, min-max\n    scaled command projection (both readings of fig2c-command-projection), sign set so AVA is\n    positive; a class is the identity without its L/R suffix or \"?\"; classes with mean |r| <\n    0.1 are dropped; class value = mean r over its neurons. Tolerance of one class stands for\n    10% of 10. Reproduced when, under one reading, the count of classes with |mean r| > 0.77\n    is 9 to 11, at least 6 of the 8 locomotion classes named are among the 12 classes of\n    largest |mean r|, and OLQ and URY classes (OLQD, OLQV, URYD, URYV) have positive mean r.\n- id: fig2f-headswing-complex\n  statement: PCA of the residuals of the command projection during forward states gives a second,\n    faster oscillation (the headswing projection) distributed over 12 or more head neurons; SMDD\n    correlates most positively with it, SMDV strongly negatively, and 6 neuron classes exceed a\n    correlation magnitude of 0.45 over 50 worms.\n  source: Results, Distributed dynamical complexes encode motor command state and head bending,\n    paragraph 5; Figure 2E and 2F\n  quote: We found this faster oscillating component to be distributed across 12+ neurons in the head\n    of the animal ... The neuron class we observed with highest correlation to this faster\n    oscillating component was SMDD ... The corresponding contralateral sensorimotor neuron class\n    SMDV showed a large negative correlation ... 6 neuron classes exceeded a correlation magnitude\n    threshold of 0.45. Data aggregated from 50 worms\n  expected:\n  - quantity: neuron classes with correlation magnitude above 0.45\n    value: 6\n    tolerance: 1\n  criterion: Headswing projection as in the Methods (Neural time series derivatives and\n    embeddings), main reading. Subtract the PC1 reconstruction from the derivative time series,\n    keep FWD (\"low\") segments of at least 4 s, detrend, concatenate, PCA, project the full\n    series on the first component, sign set so SMDV loads negative. Variant, the code's\n    piecewise_pca_wrapper (REV plateau segments over 10 s, first 10 s clipped, stimulation\n    frames plus 10 s removed). Correlations as in figure_2.ipynb cells 12 and 14. Residual\n    derivative traces smoothed over 5 s, detrended, positive and negative ranges scaled to +1\n    and -1; Pearson r with the same-normalized projection over FWD frames only; neurons on the\n    side near the objective (or with D/V identities); classes with more than 3 neurons and mean\n    |r| of at least 0.05 kept. Tolerance of one class stands for 10% of 6. Reproduced when,\n    under one reading, 5 to 7 classes have |mean r| > 0.45, SMDD has the largest positive mean\n    r, SMDV is negative and among the three largest |mean r|, and at least 12 classes pass the\n    0.05 filter.\n- id: fig2h-turn-split\n  statement: TURN trajectories of the two directions are mixed in command projection space but\n    split in joint command and headswing state space, so that activity at TURN onset delineates\n    the future turn direction.\n  source: Results, Distributed dynamical complexes encode motor command state and head bending,\n    paragraph 6; Figure 2H and 2I; Figure S2A\n  quote: While TURN trajectories of different directions are mixed together in a single bundle when\n    plotted in command state projection phase space ... they strongly split when plotted in joint\n    command/headswing state space\n  depends_on:\n  - fig2c-command-projection\n  - fig2f-headswing-complex\n  criterion: The paper shows phase plots of one worm and names no test. Reading, over all turns\n    of the 50 recordings of Figure 2D, at the first frame of each \"fall1 (V)\" or \"fall2 (D)\"\n    state, a two-sided Mann-Whitney test of ventral against dorsal turns on (a) the headswing\n    projection (Figure 2H axis) or (b) its derivative (Figure 2I axis), and the same test on\n    the command projection and its derivative. Reproduced when the headswing measure separates\n    the turns at p < 0.05 under a reading and its AUROC lies further from 0.5 than that of the\n    command measure of the same kind.\n- id: fig2j-period-nesting\n  statement: Durations of command state cycles are enriched at integer multiples of the headswing\n    projection period, unlike a shuffled control (KS D = 0.15, p < 0.0001).\n  source: Results, Distributed dynamical complexes encode motor command state and head bending,\n    paragraph 7; Figure 2J; Table S2\n  quote: we found that distribution of the duration of FWD/REV epochs of the command state projection\n    was enriched at integer multiples of the headswing projection periods ... (N=353 (FWD/REV), 1060\n    (DOR/VEN), KS D = 0.15, p < 0.0001)\n  statistics:\n  - test: KS test\n    statistic: D = 0.15\n    p: 5.33e-07\n    n: 353 command (FWD/REV) intervals and 1060 headswing (DOR/VEN) peaks, 25 worms (Table S2)\n  expected:\n  - quantity: KS D, data against control\n    value: 0.15\n    tolerance: 0.015\n  - quantity: command intervals\n    value: 353\n    tolerance: 35.3\n  - quantity: headswing peaks\n    value: 1060\n    tolerance: 106\n  depends_on:\n  - fig2c-command-projection\n  - fig2f-headswing-complex\n  criterion: Reading (a), the code (figure_2.ipynb cell 11) on the 25 AWA recordings of its\n    sin_fit_recs list, with the Methods (Proj(command) ramping and phase analysis). The dF/F\n    command and headswing projections are smoothed with Gaussian filters of sigma 20 and 8\n    frames at the fastest frame rate (divided by the rounded frame-rate ratio for slower\n    recordings); peaks by scipy find_peaks with prominence 0.05, first and last peaks dropped;\n    for each pair of consecutive command peaks, the interval divided by the mean interval of\n    the headswing peaks inside it plus the one before. Control, the command and headswing\n    intervals shuffled against each other 1000 times (seed 0); KS of data against the pooled\n    list (the code pools data and shuffles; data against shuffles alone is a variant). Reading\n    (b), the legend, the duration of each FWD and REV state divided by the worm's mean\n    headswing period, against a control with mean periods drawn at random from other worms.\n    Reproduced when, under a reading, KS p < 0.05 with D within tolerance and the share of\n    ratios within 0.25 of an integer from 1 to 5 is higher in the data than in the control (the\n    0.25 window is a choice; the paper shows the enrichment as a histogram).\n- id: figs1d-nesting-correct-trials\n  statement: Period nesting of the command and headswing projections is still present when the\n    analysis is restricted to trials whose turn direction the Figure 3J decoder predicted\n    correctly.\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 5;\n    Figure S1D\n  quote: by repeating the analysis from Figure 2J using only trials correctly predicted ... nesting\n    was still observed\n  depends_on:\n  - fig2j-period-nesting\n  - fig3j-decode-with-rev-onset\n  criterion: The analysis of fig2j-period-nesting, reading (a), keeping command peaks that fall\n    inside a REV whose trial the decoder classified correctly. The code takes the outcome from\n    the paper's table (20241108_rev_code_labeling.csv, column COMBINED, Zenodo 17353307); the\n    reading without it uses the cross-validated predictions of fig3j-decode-with-rev-onset\n    (feature set 7). The paper prints no numbers for S1D (the notebook printed KS D 0.188, p\n    0.0186, 65 intervals, 23 worms). Reproduced when the KS test gives p < 0.05 under a\n    reading.\n- id: fig3c-awa-response\n  statement: Optogenetic AWA stimulation of about 4-8 s during whole-brain imaging evokes a\n    reliable AWA calcium response (189 trials, 35 worms, paired t-test, t = -8.12, p < 0.0001).\n  source: Figure 3C legend; Table S2\n  quote: Heatmap of sorted individual AWA ~4–8s stimulations during whole-brain imaging ... (N=189\n    trials, 35 worms, paired ttest (mean) = −8.12, p<0.0001)\n  statistics:\n  - test: paired t-test, two-sided\n    statistic: t = -8.12\n    p: 1.82e-09\n    n: 189 trials, 35 worms\n  expected:\n  - quantity: paired t statistic, baseline against stimulation window\n    value: -8.12\n    tolerance: 0.81\n  - quantity: stimulation trials\n    value: 189\n    tolerance: 18.9\n  - quantity: worms\n    value: 35\n    tolerance: 3.5\n  criterion: As in figure_3.ipynb cell 4. AWA neurons on the side near the objective; widefield\n    stimulations with 40 s of recording on either side; dF/F minus its value one frame before\n    onset, interpolated at 20 Hz from -10 to 30 s; per neuron the first third of its trials,\n    averaged; a two-sided paired t-test of the mean before onset (-10 to 0 s) against the mean\n    in the window at stimulation offset (mean duration plus 1 s, plus and minus 20 times the\n    SEM of durations, as coded). Reading (b), the same test with each trial as a row. Reproduced\n    when, under a reading, p < 0.05 with the response above baseline and t within tolerance.\n- id: fig3ef-awa-shifts-rev-timing\n  statement: AWA stimulation during fictive forward crawling shifts the distribution of times to\n    the next reversal relative to spontaneous transitions, sometimes eliciting immediate\n    reversals (KS D = 0.29, p < 0.0001, 213 trials, 39 worms).\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 2;\n    Figure 3E and 3F\n  quote: Stimulation of AWA shifted the distribution of times until the next REV ... sometimes\n    eliciting immediate reversals\n  statistics:\n  - test: KS test against a computational control\n    statistic: D = 0.29\n    p: 8.84e-17\n    n: 213 trials, 39 worms\n  expected:\n  - quantity: KS D, stimulated against control\n    value: 0.29\n    tolerance: 0.029\n  - quantity: trials\n    value: 213\n    tolerance: 21.3\n  criterion: The Methods (Evaluating the effect of neuron stimulation on global state\n    transition) and figure_3.ipynb cells 6 to 8. Trials, every stimulation onset inside the FWD\n    (\"low\") state before a REV; the stimulated value is the time from onset to REV onset. The\n    control, for each such onset at time t into its FWD state, every spontaneous FWD duration\n    of at least t, minus t, pooled. Control durations from the unstimulated FC111 recordings\n    (Methods, main) or from the AWA recordings themselves (the code, variant). The code keeps\n    REVs passing the paper's manual curation (\"Possibly rejectable\" = 0, Zenodo 17353307); the\n    reading without it keeps all REVs. Which onsets count is open; (a) every onset in the FWD\n    state (code), (b) the last onset only (the axis reads \"Last AWA stim to REV\"). Reproduced\n    when, under a reading, the two-sample KS test gives p < 0.05, D is within tolerance and the\n    stimulated distribution has more mass in the first 5 s than the control. The secondary\n    bump near 20 s the Results describe is reported, not judged.\n- id: fig3g-turn-delay\n  statement: The turn whose direction is evaluated follows the last AWA stimulation by about 30\n    to 90 s, after the intervening reversal.\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 3;\n    Figure 3G\n  quote: We evaluated the direction of the TURN produced after the intervening REV state, about 30\n    to 90 seconds in the future\n  criterion: As in figure_3.ipynb cell 10, per curated trial the time from the onset of the last\n    stimulation in the preceding FWD state to REV onset plus the REV duration. Reproduced when\n    the median lies within 27 to 99 s (the reported range widened by 10% of each bound) and at\n    least half of the trials fall in that interval (the half is a choice). Curation as in\n    fig3ef-awa-shifts-rev-timing, with and without it.\n- id: fig3h-phase-biases-turn\n  statement: The direction of the turn after the reversal depends on the headswing projection\n    phase at the last stimulation onset; a logistic regression on the sine of phase is\n    significant (n = 132, LLR p = 0.018), with dorsal turns more likely near 3pi/2 and ventral\n    near pi/2 (beta = -0.724, z = -2.294, p = 0.022).\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 3;\n    Figure 3H legend; Table S2\n  quote: found that our stimulations could bias the DOR/VEN ratio in both directions, depending on\n    the value of the estimated headswing phase at the time of last stimulation before a reversal\n    ... A circular logistic regression model predicting turn direction based on the sine of phase\n    was significant (N=132, LLR p=0.018). The fitted model showed that dorsal turns were more\n    likely near 3π/2 and ventral turns were more likely near π/2 (β = −0.724, z = −2.294, p =\n    0.022)\n  statistics:\n  - about: model against null (likelihood ratio)\n    test: circular logistic regression, LLR test\n    statistic: log-likelihood -74.55 against null -77.35, pseudo R2 0.036\n    p: 0.018\n    n: 132 trials, 39 worms\n  - about: coefficient of sin(phase)\n    test: Wald z\n    statistic: beta = -0.724, z = -2.294\n    p: 0.022\n  expected:\n  - quantity: coefficient of sin(phase) for P(dorsal)\n    value: -0.724\n    tolerance: 0.072\n  - quantity: trials\n    value: 132\n    tolerance: 13.2\n  depends_on:\n  - fig2f-headswing-complex\n  criterion: As in figure_3.ipynb cell 9, logistic regression (statsmodels Logit) of dorsal turn\n    (1) against ventral (0) on a constant and sin(phase), phase at the onset of the last\n    stimulation before the REV, over trials with a stimulation in the preceding FWD state. The\n    code reads the phase from the paper's table (column PC_DV_phase_deriv_at_stim_onset, Zenodo\n    17353307), whose computation is not in the repository. Readings, the Methods' phase\n    estimate (Gaussian smoothing, peaks and valleys by find_peaks, linear interpolation, peak =\n    0, valley = pi; sigma 8 frames as in fig2j-period-nesting) applied to (a) the derivative of\n    the headswing projection, as the column name says, or (b) the projection itself. Curation\n    as in fig3ef-awa-shifts-rev-timing, with and without it. Reproduced when, under a reading,\n    the LLR p < 0.05 and the coefficient is negative and within tolerance.\n- id: fig3i-decode-at-stim\n  statement: The direction of the turn after the reversal can be decoded from activity at\n    stimulation onset; AWA features beat shuffled labels, and adding headswing projection\n    features improves on AWA alone, while AVA is barely above chance.\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 4;\n    Figure 3I; Table S2, multiple comparisons in Figure 3I/J\n  quote: We found that the dorsal/ventral identity of fictive post-reversal turns could be predicted\n    by evoked AWA neural responses when combined with phase information of headswing projection at\n    the time of stimulation\n  statistics:\n  - about: AWA at stimulation against shuffled labels\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.088\n    p: 1.0e-05\n  - about: AWA plus proj(headswing) at stimulation against shuffled labels\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.153\n    p: 1.0e-05\n  - about: AWA plus proj(headswing) against AWA alone\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.0737\n    p: 2.0e-05\n  - about: AVA at stimulation against shuffled labels\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.0086\n    p: 0.0376\n  expected:\n  - quantity: balanced accuracy gain over shuffled labels, AWA at stimulation\n    value: 0.088\n    tolerance: 0.0088\n  - quantity: balanced accuracy gain over shuffled labels, AWA plus proj(headswing)\n    value: 0.153\n    tolerance: 0.0153\n  - quantity: balanced accuracy gain over shuffled labels, proj(headswing) at stimulation (Table S2\n      set 4)\n    value: 0.135\n    tolerance: 0.0135\n  depends_on:\n  - fig2f-headswing-complex\n  criterion: The Methods (Linear predictive modeling framework) and figure_3.ipynb cells 13 to\n    15. K-nearest neighbours (k = 5), 20-fold stratified cross-validation, balanced accuracy,\n    100 iterations with random seeds, the same with shuffled turn labels as control; p by a\n    permutation test (100000 resamples) of the difference in mean of the per-fold accuracies,\n    one-sided against shuffle, two-sided between feature sets. Feature sets as coded: set 0\n    AWA z-score at stimulation onset; set 2 AWA minimum derivative during stimulation, AWA\n    derivative 2 s before onset, proj(headswing) derivative 7 s after onset and its phase 2 s\n    before onset; set 4 proj(headswing) phase 5 s and 6 s before onset and z-score 1 s and 7 s\n    before onset; set 8 AVA z-score at onset. The code takes these from the paper's trial table\n    (Zenodo 17353307); the reading without it computes them from the recordings by their names\n    (z-score over the recording, TV-regularized derivative, phase as in fig3h-phase-biases-turn),\n    curation as in fig3ef-awa-shifts-rev-timing with and without it. Reproduced when, under a\n    reading, sets 0, 2 and 4 beat shuffle at p < 0.05 with gains within tolerance and set 2\n    beats set 0 at p < 0.05. The AVA result is reported, not judged.\n- id: fig3j-decode-with-rev-onset\n  statement: Adding headswing state at reversal onset to features at stimulation improves turn\n    prediction, and adding individual headswing complex neurons (SMD, RIA) with the command\n    projection improves it further, while AVA does not predict the turn.\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 4;\n    Figure 3J; Table S2, multiple comparisons in Figure 3I/J\n  quote: Prediction improved by including headswing state at REV onset ... Including features of\n    individual headswing complex neuronal activity alongside the headswing projection further\n    increased prediction performance\n  statistics:\n  - about: proj(headswing) at stimulation and REV onset against shuffled labels\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.190\n    p: 1.0e-05\n  - about: proj(headswing), proj(command), SMD and RIA against shuffled labels\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.274\n    p: 1.0e-05\n  - about: proj(headswing), proj(command), SMD and RIA against proj(headswing) at stimulation and REV\n      onset\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference 0.0817\n    p: 2.0e-05\n  - about: AVA at stimulation and REV onset against shuffled labels\n    test: permutation test on cross-validated balanced accuracy\n    statistic: difference -0.00566\n    p: 0.886\n  expected:\n  - quantity: balanced accuracy gain over shuffled labels, proj(headswing) at stimulation and REV\n      onset (set 5)\n    value: 0.19\n    tolerance: 0.019\n  - quantity: balanced accuracy gain over shuffled labels, proj(headswing) with proj(command), SMD\n      and RIA (set 7)\n    value: 0.274\n    tolerance: 0.0274\n  - quantity: gain of set 7 over set 5\n    value: 0.0817\n    tolerance: 0.0082\n  depends_on:\n  - fig3i-decode-at-stim\n  criterion: Decoder, tests and trials as in fig3i-decode-at-stim. Feature sets as coded. Set 5,\n    proj(headswing) maximum derivative during stimulation, derivative at and 1 s before onset,\n    derivative 5 s before REV onset. Set 7, proj(headswing) maximum derivative during\n    stimulation, proj(command) derivative at stimulation offset, SMDD z-score at offset, RIA\n    z-score 5 s before onset and derivative 7 s after onset. Set 9, AVA z-score at\n    stimulation onset and derivative at REV onset. \"Improved by including headswing state at\n    REV onset\" is read as set 5 above set 2 of fig3i-decode-at-stim (the paper lists no direct\n    test; the two-sided permutation test is run and reported). Reproduced when, under a\n    reading, sets 5 and 7 beat shuffle at p < 0.05 with gains within tolerance, set 7 beats set\n    5 at p < 0.05, and set 5's accuracy exceeds set 2's; AVA (set 9) not above shuffle at p <\n    0.05 is reported.\n- id: figs4a-reversal-delay\n  statement: Among trials with a successful deferred turn, the delay from stimulation to reversal\n    onset is broad; only 19% of reversals start within 5 s of stimulation and 44% after more than\n    20 s.\n  source: Results, Decoding deferred, sensory-driven action in immobilized worms, paragraph 5;\n    Figure S4A\n  quote: We found the distribution of reversal initiation delay following stimulation to be broad,\n    with only 19% of reversals occurring within 5 s of stimulation, and 44% of reversals >20 s\n  expected:\n  - quantity: share of reversals starting within 5 s of the last stimulation\n    value: 0.19\n    tolerance: 0.019\n  - quantity: share of reversals starting more than 20 s after the last stimulation\n    value: 0.44\n    tolerance: 0.044\n  depends_on:\n  - fig3ef-awa-shifts-rev-timing\n  - fig3j-decode-with-rev-onset\n  criterion: Time from the onset of the last stimulation to REV onset, as in Figure 3E-F. The\n    trials are (a) those whose turn the decoder predicted correctly (Results; COMBINED column\n    of the paper's table, or the cross-validated predictions of fig3j-decode-with-rev-onset),\n    or (b) those that turned toward the stimulated side (S4A legend, \"turns in the direction of\n    the incepted stimulus\", with the side read from the stimulation's head-swing phase as in\n    fig3h-phase-biases-turn). The S4A code is not in the repository. Reproduced when both\n    shares are within tolerance under a reading.\n- id: fig4bc-fwd-rev-amplitude-frequency\n  statement: The amplitude and frequency of sinusoids fit to headswing activity during forward\n    crawling correlate with those fit during the following reversal (amplitude r = 0.47, n = 78,\n    p < 0.0001; frequency r = 0.26, n = 70, p = 0.029).\n  source: Results, Internalized headswing oscillation phase is set after REV onset, paragraph 2;\n    Figure 4B and 4C; Table S2\n  quote: We observed statistically significant correlations between amplitude and frequency between\n    headswing during FWD and REV ... (B, N=78, worms=16, r=0.47, p<0.0001), frequency (C, N=70,\n    worms=15, r=0.26, p=0.029)\n  statistics:\n  - about: amplitude, FWD against REV\n    test: linear regression\n    statistic: r = 0.47, slope 0.38\n    p: 1.75e-05\n    n: 78 FWD-REV pairs, 16 worms\n  - about: frequency, FWD against REV\n    test: linear regression\n    statistic: r = 0.26, slope 0.21\n    p: 0.029\n    n: 70 FWD-REV pairs, 15 worms\n  expected:\n  - quantity: Pearson r, amplitude FWD against REV\n    value: 0.47\n    tolerance: 0.047\n  - quantity: Pearson r, frequency FWD against REV\n    value: 0.26\n    tolerance: 0.026\n  criterion: Sine fits as the Methods give them (Sinusoid fitting). A sin(wt + phi) fit jointly,\n    with one amplitude per trace, to the TV-regularized derivatives, box-smoothed, of SMDVL,\n    SMDVR, SMDDL, SMDDR, RIVL, RIVR and proj(headswing), by Nelder-Mead (lmfit); initial w =\n    0.18, phi = pi, amplitudes 1 (proj(headswing), SMDD), -1 (SMDV), -0.5 (RIV); fit separately\n    on each FWD segment and the REV segment that follows, on continuous time. The fitting code\n    is not in the repository, so these are open. The box width (reading, 9 s as in the code's\n    diagram), the FWD window (the whole FWD state before the REV, with the last 10 frames of\n    the preceding turn counted as FWD, as the diagram does), and the bounds on w (fits stuck\n    at 0.5 or 2.5 times the initial w are dropped, as figure_4.ipynb does). Amplitude is the\n    mean absolute amplitude over the fitted traces. Trial filters as in figure_4.ipynb cells 4\n    and 10 (variance explained by the sine above that of a linear fit, REV duration bounds,\n    the curated \"bad activity\" recordings removed); the reading without the paper's curation\n    keeps all recordings. Reproduced when, under a reading, each Pearson r is within tolerance\n    with p < 0.05 by linear regression; partially reproduced when one of the two holds.\n- id: fig4d-fwd-rev-phase-uncorrelated\n  statement: The phase of the headswing sine fit during forward crawling does not correlate with\n    its phase in the following reversal (r = -0.18, n = 86, p = 0.103), suggesting the phase is\n    reset.\n  source: Results, Internalized headswing oscillation phase is set after REV onset, paragraph 2;\n    Figure 4D; Table S2\n  quote: but we found no correlation between phase from FWD to the subsequent REV, suggesting a\n    change of phase ... phase (D, N=86, worms=15, r=−0.18, p=0.103)\n  statistics:\n  - test: linear regression\n    statistic: r = -0.18, slope -0.15\n    p: 0.103\n    n: 86 FWD-REV pairs, 15 worms\n  depends_on:\n  - fig4bc-fwd-rev-amplitude-frequency\n  criterion: A claim of absence, judged on the paper's test as figure_4.ipynb cell 5 runs it.\n    Phases from the fits of fig4bc-fwd-rev-amplitude-frequency, trials filtered as in that\n    cell, both phases rotated by 3.427 rad modulo 2 pi (the rotation taken from Figure 4K),\n    linear regression of REV phase on FWD phase. Reproduced when p >= 0.05; not reproduced when\n    p < 0.05. The r is reported either way, with the circular correlation as a variant.\n- id: fig4fgh-early-late-rev\n  statement: Within a reversal, the amplitude, frequency and phase of sine fits to the first and\n    second halves correlate (amplitude r = 0.43, frequency r = 0.45, phase r = 0.52, all p <\n    0.001), so the internalized headswing oscillation is somewhat stable over a reversal.\n  source: Results, Internalized headswing oscillation phase is set after REV onset, paragraph 3;\n    Figure 4F, 4G and 4H; Table S2\n  quote: We found small but statistically significant correlations in amplitude, frequency, and\n    phase between early and late REV\n  statistics:\n  - about: amplitude, early against late REV\n    test: linear regression\n    statistic: r = 0.43, slope 0.48\n    p: 0.000102\n    n: 78 REVs, 16 worms\n  - about: frequency, early against late REV\n    test: linear regression\n    statistic: r = 0.45, slope 0.22\n    p: 0.000789\n    n: 57 REVs, 15 worms\n  - about: phase, early against late REV\n    test: linear regression\n    statistic: r = 0.52, slope 0.63\n    p: 0.0001\n    p_relation: \"<\"\n    n: 57 REVs, 16 worms\n  expected:\n  - quantity: Pearson r, amplitude early against late REV\n    value: 0.43\n    tolerance: 0.043\n  - quantity: Pearson r, frequency early against late REV\n    value: 0.45\n    tolerance: 0.045\n  - quantity: Pearson r, phase early against late REV\n    value: 0.52\n    tolerance: 0.052\n  depends_on:\n  - fig4bc-fwd-rev-amplitude-frequency\n  criterion: Sines fit separately to the first and second halves of each REV, otherwise as in\n    fig4bc-fwd-rev-amplitude-frequency (early-half fits stuck at 0.25 or 3 times the initial w\n    dropped for frequency, as coded); trial filters as in figure_4.ipynb cells 8, 9 and 10. For\n    phase the code rotates both phases by the pair of shifts (100 by 100 grid over 0 to 2 pi)\n    that maximizes Pearson r before the regression; that is the paper's test, and a test\n    without the rotation search (circular correlation, which the notebook printed as 0.05) is\n    a variant. Reproduced when, under a reading, all three r are within tolerance with p < 0.05;\n    partially reproduced when two are.\n- id: fig4jk-phase-stratifies-turn\n  statement: The phase of the headswing sine fit stratifies the direction of the next turn,\n    more strongly in the reversal (shuffle statistic 2.11, p < 0.0001) than in the preceding\n    forward state (1.77, p = 0.00323), with phases clustered into [0, pi] or [pi, 2pi] by turn\n    direction.\n  source: Results, Internalized headswing oscillation phase is set after REV onset, paragraph 4;\n    Figure 4J and 4K; Table S2\n  quote: we found that the phase of our sinusoid fits stratified turn choice, particularly during REV\n    ... (J,K N=66, worms=16, shuffle (mean) =1.77(J) 2.11(K), p=0.00323(J), p<0.0001(K))\n  statistics:\n  - about: REV phase, dorsal against ventral turns (Figure 4K)\n    test: shuffle (permutation of turn labels)\n    statistic: absolute difference of mean phase = 2.11\n    p: 0.0001\n    p_relation: \"<\"\n    n: 66 REVs, 16 worms\n  - about: FWD phase, dorsal against ventral turns (Figure 4J)\n    test: shuffle (permutation of turn labels)\n    statistic: absolute difference of mean phase = 1.77\n    p: 0.00323\n    n: 66 trials, 16 worms\n  expected:\n  - quantity: absolute difference of mean REV phase, ventral against dorsal\n    value: 2.11\n    tolerance: 0.211\n    unit: rad\n  - quantity: absolute difference of mean FWD phase, ventral against dorsal\n    value: 1.77\n    tolerance: 0.177\n    unit: rad\n  depends_on:\n  - fig4bc-fwd-rev-amplitude-frequency\n  criterion: As in figure_4.ipynb cells 6 and 11. Phases from the sine fits (REV fits for K,\n    FWD fits for J), trials filtered as coded there; phases rotated by the shift (100 steps over\n    0 to 2 pi) that maximizes the absolute difference of mean phase between ventral and dorsal\n    turns; that difference is the statistic; p from 100000 permutations of the turn labels at\n    the chosen rotation (seed 0). A variant repeats the rotation search inside each\n    permutation. Reproduced when, under a reading, both p < 0.05, both statistics are within\n    tolerance and the REV statistic exceeds the FWD one; partially reproduced when the REV test\n    alone holds.\n- id: fig5cg-stimulation-terminates-rev\n  statement: Selective stimulation of headswing complex neurons SMDV, SMDD, and the RIA nrV and\n    nrD subcompartments during fictive reversals often terminates the reversal immediately,\n    shifting the time to reversal termination relative to spontaneous reversals.\n  source: Results, Headswing complex neurons terminate the REV command state; Figure 5C to 5F and\n    5H; Table S2\n  quote: Unexpectedly, despite the inability to bias turn direction, stimulation of either SMD neuron\n    class often elicited immediate reversal terminations ... We found that spatially localized\n    optogenetic stimulations of ventral or dorsal subcompartments of RIA nerve ring neurite (nrV,\n    nrD), as well as RIV, also often immediately terminated reversals\n  statistics:\n  - about: SMDV\n    test: KS test against a computational control\n    statistic: D = 0.43\n    p: 5.24e-22\n    n: 131 stimulations, 14 worms\n  - about: SMDD\n    test: KS test against a computational control\n    statistic: D = 0.21\n    p: 0.0296\n    n: 45 stimulations, 7 worms\n  - about: RIA nrV\n    test: KS test against a computational control\n    statistic: D = 0.25\n    p: 0.000193\n    n: 74 stimulations, 10 worms\n  - about: RIA nrD\n    test: KS test against a computational control\n    statistic: D = 0.1474\n    p: 0.0144\n    n: 112 stimulations, 14 worms\n  expected:\n  - quantity: KS D, SMDV\n    value: 0.43\n    tolerance: 0.043\n  - quantity: KS D, SMDD\n    value: 0.21\n    tolerance: 0.021\n  - quantity: KS D, RIA nrV\n    value: 0.25\n    tolerance: 0.025\n  - quantity: KS D, RIA nrD\n    value: 0.1474\n    tolerance: 0.0147\n  criterion: The Methods (Evaluating the effect of neuron stimulation on global state\n    transition) and figure_5.ipynb cell 3. Control, spontaneous REVs (\"rise\" followed by\n    \"high\") of the unstimulated FC111 recordings; for each stimulation at time t after its REV\n    onset, every control REV duration of at least t, minus t, pooled. Stimulated value, time\n    from stimulation onset to the next turn (\"fall1 (V)\" or \"fall2 (D)\"), kept below 80 s.\n    Stimulations by target (SMDV, SMDD in FC121; nrV, nrD in FC128) from the recordings'\n    stimulus metadata; the code keeps those listed in its manual halt/continue dictionary\n    (shared globals), and the reading without it keeps every REV-timed stimulation of that\n    target. Reproduced when, for each of the four targets, the two-sample KS test gives p <\n    0.05, D is within tolerance, and the stimulated distribution has more mass in the first 5 s\n    than the control; partially reproduced for two or three targets.\n- id: fig5g-riv-terminates-rev\n  statement: RIV stimulation during fictive reversals is also reported to terminate reversals,\n    though its shift against the control does not reach significance (KS D = 0.248, p = 0.078,\n    11 stimulations in 4 worms).\n  source: Results, Headswing complex neurons terminate the REV command state; Figure 5G; Table S2\n  quote: as well as RIV, also often immediately terminated reversals ... RIV N=11, worms=4, KS\n    D=0.248, p=0.078\n  statistics:\n  - test: KS test against a computational control\n    statistic: D = 0.248\n    p: 0.078\n    n: 11 stimulations, 4 worms\n  expected:\n  - quantity: KS D, RIV\n    value: 0.248\n    tolerance: 0.0248\n  - quantity: RIV stimulations\n    value: 11\n    tolerance: 1.1\n  criterion: As fig5cg-stimulation-terminates-rev for RIV (FC121). The paper's own test is not\n    significant; the claim is judged on the reported values. Reproduced when D is within\n    tolerance with p above 0.05 as reported; the notebook printed D 0.368 for the same p, which\n    is reported. Whether the stimulated distribution has more mass in the first 5 s than the\n    control is reported.\n- id: fig5l-no-turn-bias\n  statement: Selective stimulation of headswing complex neurons during reversals, though it\n    depolarizes them, does not bias the direction of the following turn (p = 0.35).\n  source: Results, Headswing complex neurons terminate the REV command state; Figure 5L legend;\n    Figure S6A\n  quote: did not bias the subsequent TURN direction ... Phase-timed stimulation had no effect on\n    biasing future turn identity\n  statistics:\n  - test: not named (contingency of stimulated neuron class against turn direction)\n    p: 0.35\n    n: 157 stimulations (counts 38, 24, 30, 65 in Figure S6A)\n  depends_on:\n  - fig5cg-stimulation-terminates-rev\n  criterion: A claim of absence. Figure S6A tabulates stimulations by the class of the neuron\n    stimulated (VEN or DOR, by whether its activity correlates with ventral or dorsal head\n    curvature) against the next turn's direction. The test is not named; an uncorrected\n    chi-square test of independence on a 2x2 table where one class has 38 and 24 and the other\n    65 and 30 gives p = 0.358, matching the printed 0.35, so that is the paper's test (Fisher's\n    exact test is a variant). Classes, ventral (SMDV, RIA nrV, RIV) and dorsal (SMDD, RIA nrD);\n    which of the two the printed counts belong to is not settled by the text. Stimulations as in\n    fig5cg-stimulation-terminates-rev followed by a turn. Reproduced when p >= 0.05; not\n    reproduced when p < 0.05. The ventral share of turns after each class is reported either way.\n- id: fig5i-termination-loading\n  statement: After RIA subcompartment stimulation, how well a neuron's activity at stimulation\n    predicts whether the reversal terminates correlates with the neuron's command projection\n    loading (23 neurons, r = 0.517, p = 0.0113).\n  source: Results, Command state dynamics serve as a reference clock for headswing oscillations,\n    paragraph 1; Figure 5I legend; Table S2\n  quote: Furthermore, individual neuron predictivity was positively correlated with command state\n    projection loading ... (Avg N=45 (halt), 40 (cont.), 23 neurons, r=0.517, p=0.0113)\n  statistics:\n  - test: linear regression\n    statistic: r = 0.517, slope 0.981\n    p: 0.0113\n    n: 23 neurons, on average 45 halt and 40 continue trials each\n  expected:\n  - quantity: Pearson r, balanced accuracy against command projection loading\n    value: 0.517\n    tolerance: 0.052\n  - quantity: neurons\n    value: 23\n    tolerance: 2.3\n  depends_on:\n  - fig2c-command-projection\n  - fig5cg-stimulation-terminates-rev\n  criterion: Trials, RIA nrV and nrD stimulations during REV, labelled halt (REV terminated\n    right after stimulation) or continue; the code takes the labels from its manual\n    halt/continue dictionary, and the reading without it labels halt when the turn begins\n    within the stimulation or the 5 s after it (a choice). Per neuron class with enough trials,\n    a linear SVM (balanced accuracy, stratified cross-validation, shuffled-label control) on\n    dF/F and its derivative at the stimulation frame; 20 folds over 100 seeds (Methods, main)\n    or 5 folds over 10 seeds (linear_modeling_haltcont_dv.py, variant). Loading, the neuron's\n    mean command projection loading over recordings. Reproduced when, under a reading, the\n    Pearson r is positive with p < 0.05 and within tolerance.\n- id: fig5ij-command-neurons-predict-halt\n  statement: Command state complex neurons OLQV, RMEV and URX individually predict immediate\n    reversal termination after RIA stimulation with high accuracy, while AVA is not strongly\n    predictive.\n  source: Results, Command state dynamics serve as a reference clock for headswing oscillations,\n    paragraph 2; Figure 5I and 5J\n  quote: Command state complex neurons OLQV and RME, and URX, individually show high accuracy for\n    predicting immediate reversal terminations ... Notably, AVA, the command state complex neuron\n    that signals body motor neurons to execute sinusoidal reversal crawling motor patterns, was not\n    strongly predictive of the reversal termination\n  depends_on:\n  - fig5i-termination-loading\n  criterion: Decoders as in fig5i-termination-loading, fit per neuron at each second from 0 to\n    9 s before stimulation onset (figure_5.ipynb cell 8 plots these, with a chance band of 0.5\n    plus or minus 0.02; its typed values at onset are RMEV 0.78, proj(command) 0.74, URX 0.721,\n    OLQV 0.712, AVA 0.536). Reproduced when, at stimulation onset, OLQV, RMEV and URX each have\n    balanced accuracy above 0.54 (the top of the chance band) and above AVA, and AVA is below\n    0.6 (a choice for \"not strongly\"); partially reproduced when two of the three hold.\n- id: fig5k-ramp-time-constant\n  statement: The time constant of the command projection's ramp during a reversal correlates with\n    the reversal's duration (r = 0.62, n = 167 reversals, 25 worms, p < 0.0001).\n  source: Results, Command state dynamics serve as a reference clock for headswing oscillations,\n    paragraph 2; Figure 5K; Table S2\n  quote: We fit an exponential to the command state projection during REV ... and found that the\n    time constant of command state projection ramping is correlated with reversal duration\n  statistics:\n  - test: linear regression\n    statistic: r = 0.62\n    p: 0.0001\n    p_relation: \"<\"\n    n: 167 reversals, 25 worms\n  expected:\n  - quantity: Pearson r, ramp time constant against reversal duration\n    value: 0.62\n    tolerance: 0.062\n  - quantity: reversals\n    value: 167\n    tolerance: 16.7\n  depends_on:\n  - fig2c-command-projection\n  criterion: The Methods say a single exponential is fit to proj(command) traces \"scaled to each\n    reversal\"; the fitting code is not in the repository. Open, and read as (a) y = a(1 -\n    exp(-t/tau)) + c fit by least squares from REV onset to termination, t in seconds,\n    amplitude min-max scaled per reversal, or (b) the same with time also scaled to the\n    reversal (Figure S6B normalizes both), tau then converted to seconds by the reversal's\n    duration. REVs are \"rise\" plus \"high\" states; the 25 worms read as the AWA recordings of the\n    sine fits. Reproduced when, under a reading, Pearson r is positive with p < 0.05 and within\n    tolerance.\n- id: fig5m-headswing-predicts-turn\n  statement: For RIA stimulations that terminated the reversal, the headswing projection and\n    individual headswing neurons before stimulation predict the direction of the evoked turn.\n  source: Results, Command state dynamics serve as a reference clock for headswing oscillations,\n    paragraph 3; Figure 5M\n  quote: Focusing next on stimulations that elicited a TURN by terminating REV, we found that the\n    activity level of the headswing projection, as well as the activity of individual neurons with\n    high headswing loadings, was predictive of the TURN direction\n  depends_on:\n  - fig2f-headswing-complex\n  - fig5i-termination-loading\n  criterion: Decoders as in fig5i-termination-loading with the turn direction as label, on RIA\n    nrV and nrD stimulations labelled halt, per feature (proj(headswing), SMDV, RMDV, SMDD,\n    RIV) at each second from 0 to 9 s before stimulation onset (figure_5.ipynb cell 7 plots\n    these; its typed proj(headswing) values fall from 0.693 at onset to chance by 4 s).\n    Reproduced when proj(headswing) at onset and at least one individual neuron at some\n    timepoint have balanced accuracy above 0.54 (the top of the plotted chance band).\n- id: fig6c-model-nesting\n  statement: A model of two coupled half-center oscillators with noise produces a nested\n    distribution of slow-oscillator state durations at integer multiples of the fast period,\n    unlike the uncoupled model (KS D = 0.36, p < 0.0001, n = 635).\n  source: Results, A dual half-center oscillator model reproduces nested projection dynamics;\n    Figure 6C; Table S2\n  quote: When we injected random current into a unit, representing fluctuations from sensory input\n    and other internal processes, the model produced a nested distribution of state durations\n    resembling the experimental distribution ... (N=635, KS D=0.36, p<0.0001)\n  statistics:\n  - test: KS test, coupled (k > 0) against uncoupled (k = 0) model\n    statistic: D = 0.36\n    p: 0.0001\n    p_relation: \"<\"\n    n: 635 state durations\n  expected:\n  - quantity: KS D, coupled against uncoupled model\n    value: 0.36\n    tolerance: 0.036\n  data: elsewhere\n  where: GitHub focolab/2025-dunn-et-al-curr-biol, commit 98016334b89ef087bdf39de938dad52a2cc8a47a,\n    20250915_paper_submission/figure_6.ipynb (model and parameters; no recorded data)\n  criterion: Run the paper's model as figure_6.ipynb gives it (two Morris-Lecar half-center\n    oscillators, Ornstein-Uhlenbeck input current, coupling from the fast to the slow\n    oscillator), with its parameters, at its k and at k = 0. Positive-state durations of the\n    slow unit divided by the fast period, KS test between the two. The random seed is not\n    fixed; it is a standard choice that cannot change whether nesting appears but can move D\n    (the notebook printed 0.329 in one run and 0.361 in another). Reproduced when KS p < 0.05,\n    D is within tolerance or the run's D is reported beside it, and the k > 0 durations peak\n    near integers.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/dunn-2025.yaml paper/10.1016-j.cub.2025.10.018.txt; echo EXIT $?; grep -n "—\|rather" claims/dunn-2025.yaml; python3 - <<'EOF'
import yaml,re
d=yaml.safe_load(open('claims/dunn-2025.yaml'))
# find plain scalars with ': ' by scanning raw lines of multi-line values
raw=open('claims/dunn-2025.yaml').read().split('\n')
for i,l in enumerate(raw):
    if l.startswith('#'): continue
    s=l.strip()
    if s.startswith('- '): s=s[2:]
    m=re.match(r'^[a-z_]+: ',s)
    rest=s[m.end():] if m else s
    if ': ' in rest: print(i+1,l)
print(len(d['claims']))
EOF
```

Result: not kept, because it reads the paper's text.

**Agent**

A colon-space slipped into a criterion. Listing every such occurrence:

**Agent calls Bash**

```bash
grep -n -v "^#" claims/dunn-2025.yaml | sed -E 's/^([0-9]+):\s*(- )?[a-z_]+: /\1:/' | grep -E "^[0-9]+:.*: "
```

```
496:    one-sided against shuffle, two-sided between feature sets. Feature sets as coded: set 0
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/dunn-2025.yaml",
 "old_string": "Feature sets as coded: set 0",
 "new_string": "Feature sets as coded. Set 0"
}
```

```
The file claims/dunn-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/dunn-2025.yaml paper/10.1016-j.cub.2025.10.018.txt; echo EXIT $?; grep -c "—" claims/dunn-2025.yaml; grep -ci "rather" claims/dunn-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Counting statistics and criteria for the report:

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/dunn-2025.yaml'))['claims']
print(len(d), sum('quote' in c for c in d), sum('statistics' in c for c in d), sum(len(c.get('statistics',[])) for c in d), sum('criterion' in c for c in d), sum('expected' in c for c in d), [c['id'] for c in d if c.get('data')])"; git status --short
```

```
28 28 17 31 28 20 ['fig6c-model-nesting']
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
?? claims/dunn-2025.yaml
?? scripts
```

**Agent**

I wrote `claims/dunn-2025.yaml`, and `tools/claims_check.py` reports 0 problems: every quote matches the text word for word and all 31 p-values are found in the paper. Nothing is committed.

**Text read.** The accepted author manuscript from PubMed Central (PMC12829590): Results, Discussion, STAR Methods and figure legends. The supplement (mmc2.pdf, pages 18–28) was read from its extracted text: Figures S1–S6, Table S1 and Table S2. No PDF renderer was available, so the S6A table layout was lost. Only one arrangement of its counts gives the printed p = 0.35 (uncorrected χ² gives 0.358), and that is how I read it. Table S1 numbers the figures as an earlier draft did; the file notes this.

**Code read.** github.com/focolab/2025-dunn-et-al-curr-biol at commit 98016334. It disagrees with the Methods in five places. The Methods are the main reading each time and the code's choice is named as a variant:
- **Headswing projection:** the code fits it only on reversal segments longer than 10 s, not on forward segments of at least 4 s.
- **Fig 3E–F control:** the code builds it from the AWA recordings, not the unstimulated control worms.
- **Fig 5 decoders:** 5-fold cross-validation over 10 seeds in the code, 20-fold over 100 in the Methods.
- **Fig 1B permutation:** the code shuffles the wrong vector.
- **Fig 3I/J feature-set names:** two names are swapped, so Table S2's "proj(headswing) at REV onset" is actually the stimulation-onset set.

**Counts.** 28 claims, all with quotes. 17 carry statistics (31 entries), 20 have expected values, and all 28 have criteria. One claim, the Fig 6C model, uses no recorded data (`data: elsewhere`, pointing to the model notebook).

**Details the paper leaves open, and the readings named:**
- **Command projection for correlations:** integrated PC1 of the derivatives, or PC1 of ΔF/F.
- **Fig 1B:** the statistic is 77.32 in the legend and 124.14 in Table S2; either counts. How the turn angle is measured is unstated; I read it as the heading change across the turn, dorsal positive.
- **Fig 2J:** the code's peak-interval ratios, or the legend's state durations over each worm's mean headswing period.
- **Fig 3C:** each neuron's average as a row (code), or each trial as a row.
- **Fig 3E–F:** every stimulation onset in the forward state, or the last one only. Also run with and without the paper's manual trial curation.
- **Fig 3H phase:** the phase of the headswing projection's derivative, or of the projection itself.
- **Fig 4 sine fits:** smoothing width, forward window and frequency bounds are read from the code's diagram and filters.
- **Fig 5K exponential:** time in seconds, or time scaled to each reversal.
- **Fig S4A trial set:** correctly predicted trials (Results), or turns toward the stimulated side (legend).
- **Fig S6A test:** uncorrected χ² as the paper's test, Fisher's exact as a variant.
- **Thresholds I chose where the paper gives none** (each marked as a choice in the file): the 90% share of recordings, the 0.25 window around integer ratios, the 0.54 chance-band edge, and the 5 s cutoff for an immediate reversal end when not using the paper's manual labels.

**Missing from the paper and its code:**
- **Code not in the repository:** the code that made the Fig 4 sine fits, the phase and feature columns used in Fig 3H–J, the Fig 5K exponential fit, and the Fig S4A analysis.
- **Labels only in the Zenodo tables (17353307), not in the dataset:** the manual trial curation, the decoder outcomes, and the halt/continue labels. Each affected criterion gives a reading that works without them.
- **Numbers typed into the notebooks:** Figure 1B's turn counts and the Fig 5I/5J/5M decoder accuracies are entered by hand.
- **Fig 1B data:** these come from freely crawling recordings, and the dandiset's description (whole-brain imaging) may not include them.

## End of run

47 turns, 9 minutes, $4.75 at API prices, result: success.
