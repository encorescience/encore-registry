# sorensen-2026 · claims-check · run 51774152669

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do echo $f; python tools/claims_check.py claims/sorensen-2026.yaml $f | tail -20; done; grep -n -A60 'Reader' docs/protocol.md | head -200
```

**Agent calls Read**

```json
{
 "file_path": "claims/sorensen-2026.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Sorensen, Gouwens, Wang et al. (2026), "Connecting single-cell transcriptomes to
2	# projectomes in the mouse visual cortex", Nature, doi:10.1038/s41586-026-10424-8.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader did not open the
6	# dataset's files. It saw the archive's version listing for the dandiset (title, versions, number of
7	# assets).
8	#
9	# Text read: the version of record, full text from PubMed Central (PMC13877491): main text, figure
10	# legends, Methods and Extended Data legends. The supplement supplied is the Reporting Summary
11	# (three pages, read as images). Supplementary Tables 1 to 5, the Supplementary Data gallery and the
12	# Source Data files were not supplied. The text describes them, and no finding here is taken from
13	# them. Table 1 holds the per-cell T-type and MET-type labels, Table 4 the projection
14	# statistics and Table 5 the classifier hyperparameters. The figures themselves were not seen.
15	# The text's citations of Extended Data Figs. 2 and 3 are swapped against the legends (the
16	# classifier workflow is the legend of Fig. 3).
17	#
18	# Code read: github.com/AllenInstitute/exc_vis_manuscript at commit
19	# 7f187ac1efdc0d81b18b5d539fa602b3bae1a550 (2025-11-25), scripts/ and figures/. It also holds
20	# processed per-cell tables (data/, derived_data/), of which only column names were looked at, and
[... 1510 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 88,330p docs/protocol.md; tail -c 1500 tools/claims_check.py; ls claims | head; grep -ln '^checks' claims/*.yaml | head -3
```

```
- `inferred`: every finding has a quote or, when no sentence of the paper
     states it (numbers only in a table, a result spread over several
     legends), a short note under `inferred` saying so. The statement is
     then a reading of the paper, and the note says what it was
     read from.
   - `statistics`: the statistical support the paper reports for the
     finding, one entry per test or interval: what it compares (`about`,
     when there is more than one), the `test` and `statistic` as named, the
     `p`-value as a number (a bound such as "p < 0.05" is `p: 0.05` with
     `p_relation: "<"`; a printed "P = 0" is recorded as 0), any `corrected`
     for multiple comparisons, a confidence interval (`ci`), and `n` in
     words. It records the paper; the
     numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | fold -s -w 1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-026-10424-8.txt",
 "allow_large": true
}
```

**Agent calls Bash**

```bash
sed -n '/^checks/,$p' claims/aimon-2019.yaml claims/aksenov-2026.yaml | head -60; git status --short; ls ~/ 2>/dev/null; ls
```

Result: not kept, because it reads the paper's text.

```
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header. It said S1 Data was not supplied; the xlsx is under paper/ and was read, so the header now says so and the claims point to its sheets.
  - s2-psf-resolution. The where field now points to the S1 Data file under paper/. The criterion now says that the expected bounds are judged as a range widened by 10% of each bound (protocol, expected), since the per-bound tolerances alone would fail the paper's own S1 Data (20x axial 6.7 to 31.1 um against 6 and 35 um). The S1 Data ranges are given.
  - fig2c-stimulus-regions. Added a pointer to the per-fly values in S1 Data (sheet Figure S7). They fit the criterion (light OL median 0.090, the largest; odor LH, MB, AL and SNP 0.13 to 0.19, all above OL 0.004).
  - s9-calcium-voltage-similar and s23-arclight-components-similar. The ArcLight sign flip is now applied once, as the preprocessing does (Methods, Analysis, paragraph 2), so preprocessed data are not flipped twice.
  - s23-arclight-components-similar. "In the median fly" was unclear; it now reads as a median over flies above zero, as S23 Fig plots medians. Added a pointer to S1 Data (sheet Figure S23).
  - th-walk-locked. Part (3) used R2 > 0.1 and said the 0.1 was the S14 Fig B threshold, but S14 Fig B thresholds the correlation coefficient (the square root of R2, S14 Fig C legend). It now uses the correlation coefficient.
  - s22-component-counts. The statement said "fewer per brain region"; the paper says "typically smaller" and S1 Data shows ArcLight above GCaMP6 in MB (median 19 against 16), so "typically" was added. The criterion now gives the S22 Fig totals for the five GCaMP6 flies with stimuli (mean 131) and the six ArcLight flies (mean 52.5).
  - s14-stimulus-components and s14c-pn-components. Added pointers to S1 Data (sheets FigureS14B and Figure S14C); the S14B medians (MB, LH, AL the top three for odor, OL for light) fit the criterion.
  - s28-fast-activity. 
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q --filter=blob:none --no-checkout https://github.com/AllenInstitute/exc_vis_manuscript 2>&1 | tail -3; cd exc_vis_manuscript 2>/dev/null && git log -1 --format='%H %ci' && git sparse-checkout set --no-cone '/scripts/' '/figures/' '/README*' && git checkout -q 7f187ac1efdc0d81b18b5d539fa602b3bae1a550 && ls . figures scripts scripts/*; git ls-tree -r --name-only HEAD | grep -E 'data/' | head -120; pwd
```

```
7f187ac1efdc0d81b18b5d539fa602b3bae1a550 2025-11-25 10:33:28 -0800
scripts/calculate_cell_cell_correlations.py
scripts/callaway_ps_pcs.py
scripts/choose_representative_met_cells.py
scripts/collect_l6b_subthresh_traces.py
scripts/collect_rheo_ap_waveforms.py
scripts/combine_data_files_for_glm_lf.py
scripts/consolidate_single_feature_cv_results.py
scripts/find_subthresh_depol_rise_time.py
scripts/fit_subthresh_hump.py
scripts/fit_subthresh_time_constants.py
scripts/flatmap_coordinates.py
scripts/flatmap_dist_test.py
scripts/flatten_morphologies.py
scripts/full_morph_latent_factors.py
scripts/generate_wnm_and_pseq_umap_coords.py
scripts/glm_lf_subclass_loo.R
scripts/glmnet_lf_fitting_subclass.R
scripts/infer_met_types.py
scripts/local_axon_predicts_predicted_met_type_confmat.py
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && git clone -q --filter=blob:none https://github.com/AllenInstitute/ipfx 2>&1 | tail -3; cd ipfx && git checkout -q v1.0.2 2>&1 | tail -2 || git tag; git log -1 --format=%H\ %ci; cat ipfx/subthresh_features.py | sed -n 1,260p; grep -n "baseline\|subthresh_min_amp\|SUBTHRESH\|v_baseline" -r ipfx/stimulus_protocol_analysis.py ipfx/bin/run_feature_collection.py
```

```
75a3ea77a6cda2335523a3fd624ca77733fff03b 2021-01-06 10:35:22 -0800
import numpy as np
import logging
from . import time_series_utils as tsu
from scipy.optimize import curve_fit
from . import error as er

def baseline_voltage(t, v, start, baseline_interval=0.1, baseline_detect_thresh=0.3, filter_frequency=1.0):
    # Look at baseline interval before start if start is defined
    if start is not None:
        return tsu.average_voltage(v, t, start - baseline_interval, start)

    logging.info("computing baseline voltage interval")

    # Otherwise try to find an interval where things are pretty flat
    dv = tsu.calculate_dvdt(v, t, filter_frequency)
    non_flat_points = np.flatnonzero(np.abs(dv >= baseline_detect_thresh))
    flat_intervals = t[non_flat_points[1:]] - t[non_flat_points[:-1]]
    long_flat_intervals = np.flatnonzero(flat_intervals >= baseline_interval)

[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/ipfx; sed -n 105,250p ipfx/stimulus_protocol_analysis.py; cat ipfx/bin/run_feature_collection.py | sed -n 30,330p; grep -n "min_peak\|min_height\|thresh" ipfx/feature_extractor.py ipfx/data_set_features.py | head -40
```

```
for k in [ "spiking_sweeps" ]:
            out[k] = self._sweeps_to_dict(out[k], extra_params)

        return out


class LongSquareAnalysis(StimulusProtocolAnalysis):

    SUBTHRESH_MAX_AMP = 0
    SAG_TARGET = -100.
    HERO_MIN_AMP_OFFSET = 39.0
    HERO_MAX_AMP_OFFSET = 61.0

    def __init__(self, spx, sptx, subthresh_min_amp, tau_frac=0.1,
                 require_subthreshold=True, require_suprathreshold=True):
        super(LongSquareAnalysis, self).__init__(spx, sptx)
        self.subthresh_min_amp = subthresh_min_amp
        self.sptx.stim_amp_fn = stf._step_stim_amp
        self.tau_frac = tau_frac
        self.require_subthreshold = require_subthreshold
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat README.md | head -80; cat scripts/find_subthresh_depol_rise_time.py scripts/fit_subthresh_hump.py scripts/fit_subthresh_time_constants.py scripts/measure_inst_avg_rates.py
```

```
# Code repository for Sorensen et al.

This is the code repository accompanying the manuscript [Sorensen et al.](https://www.biorxiv.org/content/10.1101/2023.11.25.568393v1), containing  analysis scripts, data files, file manifest, and figure generation code.

## Makefile

The example Makefile in the `figures` directory illustrates the inputs, outputs, and dependencies of most of the code in the repository. It is organized by figure, where each section contains the figure generation script along with additional scripts used to generate the required inputs. Note that some of the file path variables that refer to internal systems have placeholder values.

## File manifest

The file manifest contains links to specific data files for each specimen in the appropriate data archives. These can be associated with values in the processed data files in this repository by specimen ID.

The links for Patch-seq morphology SWC files are links to directories for each cell specimen that contain several versions of the morphological reconstructions (e.g., original orientation, upright orientation, upright and aligned to a common set of layer thicknesses).

## Level of support

This code is provided for reference purposes only. Parts of the code base rely on internal Allen Institute for Brain Science systems and are not expected to run without modification outside of those systems.

## System requirements

[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat figures/fig_met_it.py | sed -n 1,420p; cat figures/fig_ephys_supplement_it.py | sed -n 1,260p
```

```
import json
import os
import re
import h5py
import warnings
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.colors as colors
import matplotlib.gridspec as gridspec
import matplotlib.cm as cm
import seaborn as sns
import argschema as ags
import allensdk.core.swc as swc
import ipfx.script_utils as su
from scipy.stats import kruskal
from scikit_posthocs import posthoc_dunn
from morph_plotting import basic_morph_plot, adjust_lightness

[... 662 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat figures/fig_ephys_supplement_nonit.py | sed -n 1,200p; cat figures/fig_met_non_it.py | sed -n 1,330p; cat figures/Makefile.example | head -90
```

```
import json
import os
import re
import h5py
import warnings
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.colors as colors
import matplotlib.gridspec as gridspec
import matplotlib.cm as cm
import seaborn as sns
import argschema as ags
import allensdk.core.swc as swc
import ipfx.script_utils as su
from scipy.stats import kruskal
from scikit_posthocs import posthoc_dunn
from morph_plotting import basic_morph_plot, adjust_lightness
from matplotlib.lines import Line2D
[... 601 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat scripts/flatmap_dist_test.py scripts/met_types_by_graph.py scripts/local_axon_predicts_predicted_met_type_confmat.py scripts/glmnet_lf_fitting_subclass.R scripts/glm_lf_subclass_loo.R
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/66099146-1b52-423d-a8e3-5e182ee8a648/tool-results/bxjd1d4as.txt

Preview (first 2KB):
import numpy as np
import pandas as pd
import scipy.stats as stats
from statsmodels.stats.multitest import multipletests
import argschema as ags
from tqdm import tqdm

class MetFlatmapDistTestParameters(ags.ArgSchema):
    inf_met_type_file = ags.fields.InputFile(
        description="csv file with inferred met type text labels",
    )
    ccf_flat_coords_file = ags.fields.InputFile(
        description="csv file with ccf flatmap coordinates",
    )
    output_file = ags.fields.OutputFile()

[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat figures/fig_wnm_lf.py scripts/ref_de_ion_channels.R figures/plot_SuppFig_ITLocalLongRangeScatter.py scripts/me_umap_embedding.py; cat figures/fig_sparse_rrr.py | sed -n 1,700p
```

```
<persisted-output>
Output too large (72KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/66099146-1b52-423d-a8e3-5e182ee8a648/tool-results/b0tve7m7e.txt

Preview (first 2KB):
import os
import h5py
import json
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
import argschema as ags
import allensdk.core.swc as swc
from fig_sparse_rrr import plot_morph_lineup_with_lf
from morph_plotting import basic_morph_plot
from ccf_streamlines.projection import BoundaryFinder
from scipy.stats import spearmanr
from statsmodels.stats.multitest import multipletests
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat figures/plot_SuppFig_ContraCellTypes.py scripts/subclass_sparse_rrr_cv_holdout.R figures/fig_srrr_methods.py figures/fig_resp_gene.py scripts/infer_met_types.py scripts/callaway_ps_pcs.py figures/fig_srrr_lf_vs_tx_pc.py scripts/met_consensus_from_coclustering.py
```

```
<persisted-output>
Output too large (91.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/66099146-1b52-423d-a8e3-5e182ee8a648/tool-results/b3xriv46t.txt

Preview (first 2KB):
from skeleton_keys.io import load_default_layer_template
import shutil
import ccf_streamlines.morphology as ccfmorph
import ccf_streamlines.projection as ccfproj
from ccf_streamlines.angle import coordinates_to_voxels
from ccf_streamlines.coordinates import coordinates_to_voxels
from allensdk.core.reference_space_cache import ReferenceSpaceCache
from pathlib import Path
from ccf_streamlines.angle import find_closest_streamline
import os
import json
import seaborn as sns
import re
import numpy as np
import seaborn as sns
import pandas as pd
[... 48 more lines not kept]
```

**Agent**

The checker passes, and I've read the full paper. The paper's code is public, so I'm now checking the criteria that cite scripts against the code, at the commit the file names.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n "min_peak" -r ipfx/ipfx/script_utils.py ipfx/ipfx/bin/run_feature_collection.py; grep -n "def preprocess_long_square_sweeps" -A40 ipfx/ipfx/script_utils.py; sed -n 181,216p ipfx/ipfx/data_set_features.py; grep -n "SUBTHRESHOLD_LONG" -A8 ipfx/ipfx/data_set_features.py | head -12
cd exc_vis_manuscript; sed -n 60,140p scripts/flatmap_dist_test.py; grep -n "resolution\|weight\|top_\|seed\|default" scripts/met_types_by_graph.py; grep -n "coclust\|0\.5\|thresh" scripts/met_consensus_from_coclustering.py | head -30
```

```
ipfx/ipfx/script_utils.py:225:        min_peak=-25,
212:def preprocess_long_square_sweeps(data_set, sweep_numbers, extra_dur=0.2, subthresh_min_amp=-100.):
213-    if len(sweep_numbers) == 0:
214-        raise er.FeatureError("No long square sweeps available for feature extraction")
215-
216-    lsq_sweeps, lsq_start, lsq_end = validate_sweeps(data_set, sweep_numbers, extra_dur=extra_dur)
217-    if len(lsq_sweeps.sweeps) == 0:
218-        raise er.FeatureError("No long square sweeps were long enough or did not end early")
219-    lsq_sweeps.select_epoch("recording")
220-
221-    lsq_spx, lsq_spfx = dsf.extractors_for_sweeps(
222-        lsq_sweeps,
223-        start=lsq_start,
224-        end=lsq_end,
225-        min_peak=-25,
226-        **dsf.detection_parameters(data_set.LONG_SQUARE)
227-    )
228-    lsq_an = spa.LongSquareAnalysis(lsq_spx, lsq_spfx,
229-        subthresh_min_amp=subthresh_min_amp)
230-    lsq_features = lsq_an.analyze(lsq_sweeps)
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat scripts/local_axon_predicts_predicted_met_type_confmat.py; cat scripts/glmnet_lf_fitting_subclass.R
```

```
import os
import json
import pandas as pd


from sklearn.model_selection import StratifiedKFold, RandomizedSearchCV, train_test_split
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from collections import defaultdict
import json
import os
import time

from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier
from sklearn.model_selection import cross_val_score
from scipy import stats
import pandas as pd
import os
import numpy as np
import matplotlib.pyplot as plt
[... 701 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat scripts/ref_de_ion_channels.R; cat scripts/me_umap_embedding.py; grep -n "spearman\|multipletests\|method=\|>= 10\|< 10\|len(" figures/fig_wnm_lf.py; grep -n "min_dist\|n_neighbors\|me_umap" -B2 -A10 figures/Makefile.example | head -70
```

```
library(limma)
library(arrow)
library(tibble)
suppressPackageStartupMessages(library(dplyr))
library(scrattch.hicat)


vgc_genes <- read.table("../data/gene_lists/voltage_gated_ion_channel_genes.txt")
my_de_param <- de_param(
    q.diff.th = 0,
)

args <- commandArgs(trailingOnly = TRUE)

# Load reference data

message("loading reference data")

facs_dir <- args[1]
facs_anno <- arrow::read_feather(file.path(facs_dir, "anno.feather"))
[... 358 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat figures/plot_SuppFig_ITLocalLongRangeScatter.py; grep -n "dunn\|kruskal\|p_adjust\|mannwhit\|frac" figures/plot_SuppFig_ContraCellTypes.py; sed -n 1,200p scripts/subclass_sparse_rrr_cv_holdout.R
```

```
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import matplotlib.lines as mlines


import scikit_posthocs  as sp

import json

import warnings
warnings.filterwarnings('ignore')
def get_tt_color_dict(hex_color):

    contrast_level = 0.6

    bright_rgb = (tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))) 

[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; grep -n "holdout_r2\|r2\|ap_mean\|bins\|input_resist\|width\|MET_\|kim\|eigengene" figures/fig_sparse_rrr.py | head -120; grep -n "spearman\|corr" figures/fig_srrr_methods.py figures/fig_srrr_lf_vs_tx_pc.py figures/fig_resp_gene.py; cat scripts/callaway_ps_pcs.py | sed -n 30,140p; cat scripts/infer_met_types.py | sed -n 30,220p; cat scripts/ps_ref_resp_de.R | head -80
```

```
50:        description="csv file with target projection related eigengenes",
64:MET_TYPE_ORDER = [
85:MET_TYPE_COLORS = {
181:def holdout_r2(w, v, gene_data, feature_data, train_specimen_ids, test_specimen_ids,
194:    r2 = 1 - np.sum((y_test - x_test @ w @ v.T) ** 2) / np.sum(y_test ** 2)
195:    return r2
236:        "spiking_width": "AP width",
247:        "apical_dendrite_extent_x": "apical width",
276:        "basal_dendrite_extent_x": "basal width",
344:        s=5, edgecolors=edge_color, linewidths=0.25)
354:def plot_binned_ap(ax, specimen_ids, values_for_binning, bins, ap_v, ap_v_spec_ids,
364:    binned_filt = np.digitize(values_for_binning, bins)
366:    for bin_idx in range(1, len(bins)):
376:        ax.plot(np.arange(400) * 0.02 - 4, avg_ap_v, c=color, lw=0.5, label=f"{bins[bin_idx - 1]} to {bins[bin_idx]}")
392:def plot_binned_subthresh(specimen_ids, values_for_binning, bins, trace_file, ax,
402:    binned_filt = np.digitize(values_for_binning, bins)
405:    for bin_idx in range(1, len(bins)):
435:        ax.plot(t, avg_v, c=color, lw=0.5, label=f"{bins[bin_idx - 1]} to {bins[bin_idx]}")
457:        vmin=None, vmax=None, cbar_label="", cbar_width=0.05, cbar_label_pos="default"):
496:        ax.axhline(-e, zorder=-5, color=path_color, linewidth=0.75)
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; sed -n 735,765p figures/fig_sparse_rrr.py; sed -n 181,196p figures/fig_sparse_rrr.py; sed -n 600,664p figures/fig_sparse_rrr.py; sed -n 200,290p scripts/subclass_sparse_rrr_cv_holdout.R; sed -n 140,230p scripts/callaway_ps_pcs.py
```

```
ax = plt.subplot(gs_lower_a[3])
    plot_binned_ap(
        ax,
        all_specimen_ids,
        gene_lf[:, 0],
        [-1.5, -0.5, 0.5, 1.5],
        ap_v, ap_v_spec_ids,
        show_scale_bars=True,
        legend_title="L2/3 IT\nE-LF-1",
    )

    ax = plt.subplot(gs_lower_a[5])
    sns.regplot(
        x=gene_lf[:, 0],
        y=l23it_proj_pcs_df.loc[all_specimen_ids, "PC1"],
        ci=None,
        scatter_kws=dict(s=5, color=cell_colors, edgecolors=edge_colors, linewidths=0.25),
        line_kws=dict(lw=1, color="black"),
        ax=ax,
    )
[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; cat scripts/combine_data_files_for_glm_lf.py | sed -n 20,120p; sed -n 60,260p scripts/glm_lf_subclass_loo.R; grep -n "nodiam\|no_diam" -r figures/Makefile.example scripts/*.py scripts/*.R | head -20; grep -n "drop_region\|surface" scripts/*.py | head
```

```
"L6-CT",
    "L6b",
)

MET_GROUP_PRED_TYPES = {
    "L23-IT": ("L2/3 IT",),
    "L4-L5-IT": ("L4 IT", "L4/L5 IT", "L5 IT-1", "L5 IT-2", "L5 IT-3 Pld5"),
    "L6-IT": ("L6 IT-1", "L6 IT-2", "L6 IT-3"),
    "L5-ET": ("L5 ET-1 Chrna6", "L5 ET-2", "L5 ET-3"),
    "L6-CT": ("L6 CT-1", "L6 CT-2",),
    "L6b": ("L6b",),
}


def main(args):
    surface_df = pd.read_csv(args['input_surface_file'], index_col=0)
    surface_df.index = [i[:-4] for i in surface_df.index]

    lf_df =  pd.read_csv(args['input_latent_factor_file'], index_col=0)
    lf_df.index = [i[:-4] for i in lf_df.index]
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; for f in voltage_gated_ion_channel_genes; do git show HEAD:data/gene_lists/$f.txt | grep -nE '^(Trpc[356]|Cacna1a|Kcnc4|Kcnf1|Cacna1h)$'; done; git show HEAD:data/gene_lists/exc_inc_response_genes_hrvatin.txt | grep -nE '^(Fos|Fosb|Npas4)$'; git show HEAD:data/patchseq/spca_components_used_mMET_exc_visp.json | python3 -c "
import json,sys
d=json.load(sys.stdin); print(type(d),len(d)); 
print(json.dumps(d)[:900])"; grep -n "ps_ref_resp_de" -A12 figures/Makefile.example | head -30; grep -rln "Agg\|projection class" scripts figures | head; grep -n "top_cor\|0\.7\|lfc\|consistent" figures/fig_resp_gene.py | head -20; cd ../ipfx; grep -n "sag" ipfx/feature_extractor.py ipfx/sweep_props.py ipfx/data_set_features.py | head; grep -n "baseline_interval" ipfx/feature_extractor.py ipfx/data_set_features.py | head
```

```
1:Cacna1a
8:Cacna1h
38:Kcnc4
42:Kcnf1
122:Trpc3
124:Trpc5
125:Trpc6
18:Fos
19:Fosb
34:Npas4
<class 'list'> 12
[{"key": "first_ap_v", "indices": [0, 1, 2, 3, 4, 5, 6]}, {"key": "first_ap_dv", "indices": [0, 1, 2, 3, 4, 5, 6]}, {"key": "isi_shape", "indices": [0, 1, 2]}, {"key": "step_subthresh", "indices": [0, 1]}, {"key": "subthresh_norm", "indices": [0, 1, 2]}, {"key": "inst_freq", "indices": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}, {"key": "spiking_upstroke_downstroke_ratio", "indices": [0, 1, 2, 3]}, {"key": "spiking_peak_v", "indices": [0, 1, 2]}, {"key": "spiking_fast_trough_v", "indices": [0, 1, 2, 3]}, {"key": "spiking_threshold_v", "indices": [0, 1, 2]}, {"key": "spiking_width", "indices": [0, 1, 2, 3, 4, 5, 6, 7]}, {"key": "inst_freq_norm", "indices": [0, 1, 2, 3, 4, 5, 6]}]
814:../derived_data/response_gene_consistent_lfc.csv: ../scripts/ps_ref_resp_de.R $(RESPONSE_GENE_FILE) $(REF_TX_DATA_FILE) $(PS_TX_DATA_FILE) ../derived_data/ref_dataset_subclass_labels.csv ../derived_data/ps_dataset_subclass_labels.csv
815-	Rscript $< $(RESPONSE_GENE_FILE) $(REF_TX_DATA_FILE) $(PS_TX_DATA_FILE) ../derived_data/ref_dataset_subclass_labels.csv ../derived_data/ps_dataset_subclass_labels.csv $@
816-
817-fig_resp_gene.pdf: fig_resp_gene.py $(REF_TX_ANNO_FILE) $(REF_TX_DATA_FILE) $(PS_TX_ANNO_FILE) $(PS_TX_DATA_FILE) ../derived_data/ref_exc_umap_coordinates.csv ../derived_data/tx_umap_coordinates_patchseq_facs_co-embedded.csv ../derived_data/exc_response_gene_pc_weights.csv ../derived_data/exc_response_gene_pc_means.csv ../derived_data/inferred_met_types.csv  ../derived_data/response_gene_consistent_lfc.csv $(RECLUSTER_FILE)
818-	python $< \
819-	--ref_tx_anno_file $(REF_TX_ANNO_FILE) \
820-	--ref_tx_data_file $(REF_TX_DATA_FILE) \
821-	--ps_tx_anno_file $(PS_TX_ANNO_FILE) \
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/exc_vis_manuscript; grep -n "Fos\|Npas4\|n_per_dir" figures/fig_resp_gene.py | head; sed -n 60,125p scripts/full_morph_latent_factors.py; grep -n "diam" scripts/subclass_sparse_rrr_selected_nodiam.R | head; sed -n 262,297p figures/fig_wnm_lf.py; sed -n 60,110p figures/plot_SuppFig_ContraCellTypes.py; sed -n 258,300p figures/plot_SuppFig_ContraCellTypes.py
```

```
463:    n_per_dir = 4
464:    gs_de = gridspec.GridSpecFromSubplotSpec(n_per_dir * 2, 2, subplot_spec=gs_rows[5],
488:    genes_to_plot = lfc_sort_mean.index[-n_per_dir:].tolist()[::-1] + lfc_sort_mean.index[:n_per_dir].tolist()
492:    up_ax = plt.subplot(gs_de[:n_per_dir, 0])
493:    down_ax = plt.subplot(gs_de[n_per_dir:, 0])

def main(args):
    ps_morph_df = pd.read_csv(args["patchseq_morph_file"], index_col=0)

    h5f = h5py.File(args["srrr_fits_file"], "r")
    h5f_no_diam = h5py.File(args["srrr_fits_no_diam_file"], "r")
    with open(args["srrr_features_file"], "r") as f:
        select_features = json.load(f)

    print()
    print()

    full_morph_axon_df = pd.read_csv(args["input_axon_file"], index_col=0)
    full_morph_dend_df = pd.read_csv(args["input_dend_file"], index_col=0)
    full_morph_dend_df.set_index("swc_path", inplace=True)
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re,yaml
s=open('claims/sorensen-2026.yaml').read()
for k in ['regions targeted by at least four cells of a subclass with at least 10 cells;','Methods, Sparse RRR; sp_rrr_full_morph_latent_factors.csv']:
    print(k,s.count(k))
print([l for l in s.split('\n') if '—' in l or 'rather' in l.lower()])
E
sed -n 1,60p schemas/claims*.json; grep -n "checks" -A25 schemas/claims*.json | head -60
```

```
regions targeted by at least four cells of a subclass with at least 10 cells; 6
Methods, Sparse RRR; sp_rrr_full_morph_latent_factors.csv 4
[]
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
[... 69 more lines not kept]
```

**Agent**

Now the edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import re,textwrap,yaml
P='claims/sorensen-2026.yaml'
s=open(P).read()
def rng(cid):
    a=s.index(f'- id: {cid}\n'); m=re.search(r'\n- id: ',s[a+5:]); return a,(a+5+m.start()+1 if m else len(s))
def sub(cid,old,new,count=1):
    global s
    a,b=rng(cid); block=s[a:b]
    pat=r'\s+'.join(re.escape(w) for w in old.split())
    ms=list(re.finditer(pat,block)); assert len(ms)==count,(cid,old,len(ms))
    m=ms[0]
    block=block[:m.start()]+new+block[m.end():]
    # rewrap the folded field that holds the change
    ls=block.split('\n'); pos=block[:m.start()].count('\n')
    i=pos
    while not re.match(r'  [a-z_]+: ',ls[i]): i-=1
    j=i+1
    while j<len(ls) and ls[j].startswith('    '): j+=1
    txt=' '.join(' '.join(ls[i:j]).split())
    ls[i:j]=textwrap.wrap(txt,95,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
    s=s[:a]+'\n'.join(ls)+s[b:]
def hdr(old,new):
    global s
    assert s.count(old)==1,old; s=s.replace(old,new)

hdr("""leaving out signal-to-noise ratios below 20; sag is (peak - steady state) / (peak - baseline) on the sweep whose
#   peak is nearest -100 mV; resting""","""leaving out signal-to-noise ratios below 20 and fits with a
#   root mean square error above 1 mV; sag is (peak - steady state) / (peak - baseline) on the sweep whose
#   peak is nearest -100 mV, with the peak averaged over 5 ms, and the baseline and steady state over the
#   30 ms before the step and before its end; resting""")

for c in ['ed16a-latent-factor-models','ed16c-location-models','ed16d-nearer-regions','ed16f-cortical-best-predicted','fig6a-l4l5-latent-factor-predictions','fig6c-l5et-lgd-lp-latent-factors']:
    sub(c,'regions targeted by at least four cells of a subclass with at least 10 cells;','regions targeted by at least four cells of a subclass with at least 10 cells (the code leaves out ipsilateral VISp, the fiber tracts, and the ipsilateral TH, MB and P labels that name no nucleus);')
for c in ['fig5c-l23-local-axon-depth','fig5e-l4l5-local-axon-depth','fig5g-l23-visual-axon-length','fig5i-l4l5-axon-length']:
    sub(c,'(Methods, Sparse RRR; sp_rrr_full_morph_latent_factors.csv)','(Methods, Sparse RRR; sp_rrr_full_morph_latent_factors.csv). The code takes them from fits without the dendrite diameter and surface area features, which fMOST does not capture (full_morph_latent_factors.py)')
    sub(c,'(full_morph_latent_factors.py), for all whole neurons','(full_morph_latent_factors.py). They are taken for all whole neurons')

sub('ed15e-activity-genes-higher-patchseq',
 '''Mean log expression per subclass in the two datasets (Extended Data Fig. 15e legend). Reproduced when Fos, Fosb and Npas4 are each higher in the Patch-seq data in at least six of the eight subclasses; partially reproduced for one or two genes. The legend's "consistently across subclasses" gives no number; six is fixed here.''',
 '''As ps_ref_resp_de.R. log2(CPM + 1) expression, Patch-seq against reference cells within each of the eight subclasses, scrattch.hicat differential expression with q.diff.th = 0; a gene counts as consistently changed when it is differentially expressed in the same direction in at least seven of the eight (min_group in the script; the Extended Data Fig. 15e legend says "consistently across subclasses"). Reproduced when Fos, Fosb and Npas4 are each higher in the Patch-seq data by that rule; partially reproduced for one or two genes. The mean log expression per subclass (Extended Data Fig. 15e) is reported.''')

sub('ed8d-local-axon-classifier','maximum depth 30 and balanced weights; five stratified folds, repeated 100 times; types with more than four cells','maximum depth 30, square-root feature sampling and balanced weights; five stratified folds, repeated 100 times, with 32% of the L6 CT-2 cells dropped at random in each repeat; types with more than four cells')

sub('fig2j-car3-ion-channels','keeping genes found in both the reference and the Patch-seq data (Methods, Differential gene expression analysis; ref_de_ion_channels.R).','keeping genes found in both the reference and the Patch-seq data (Methods, Differential gene expression analysis). The script (ref_de_ion_channels.R) writes the genes found in either dataset, with a flag for each; the Methods come first. In the reference it compares Car3 with the T-types of L6 IT-1, L6 IT-2 and L6 IT-3 pooled.')
sub('fig2j-car3-ion-channels',"The legend compares Car3 with L6 IT-1, while the code's Patch-seq pair is L6 IT-2 against Car3. Readings,","The legend compares Car3 with L6 IT-1, while the code's Patch-seq pair is L6 IT-2 against Car3. Readings of the Patch-seq pair,")

sub('t-types-map-to-single-met-type','L4 IT Rspo1, L6 IT Car3 and L5 ET Chrna6 correspond nearly one to one, and only four L6 IT and two L5 ET T-types split.','L4 IT Rspo1 and L6 IT Car3 correspond nearly one to one with MET-types, L5 ET-1 Chrna6 is made up of a single T-type, and four L6 IT and two L5 ET T-types split across two MET-types.')
sub('t-types-map-to-single-met-type','Methods, MET-type definition, paragraph 2; Figures 2d and 3d','Methods, MET-type definition, paragraph 2; Results, IT MET-types, paragraph 2 and Figure 2d; Results, ET, NP, CT and L6b MET-types, paragraph 1 and Figure 3d')
sub('t-types-map-to-single-met-type','and L4 IT VISp Rspo1, L6 IT VISp Car3 and L5 ET VISp Chrna6 each have a share of at least 0.9 in L4 IT, L5/L6 IT Car3 and L5 ET-1 Chrna6.','L4 IT VISp Rspo1 and L6 IT VISp Car3 each have a share of at least 0.9 in L4 IT and L5/L6 IT Car3 and make up at least 0.9 of the cells of those types, and L5 ET VISp Chrna6 makes up at least 0.9 of L5 ET-1 Chrna6.')

sub('et2-hypothalamus','predicted L5 ET-2 neurons more often target the hypothalamus, caudoputamen and pons.','predicted L5 ET-2 neurons tend to have a higher proportion of neurons targeting the hypothalamus, caudoputamen and pons.')
sub('it-axon-fraction-in-visp','partially reproduced when the second part holds with at least three types of the first.','partially reproduced when the second part holds with at least three types of the first. The sentence names L6 IT-1 to L6 IT-3, but the paper finds L6 IT-3 only in VISli and one cell of each L6 IT type (Results, WNMs of predicted IT MET-types, paragraphs 3 and 8), so "L6 IT" here is the VISp L6 IT cells there are.')
sub('ed10-car3-more-contralateral-axon','Cells with axon in contralateral cortex, in four groups (type by VISp or HVA),','Cells with axon in contralateral cortex, in four groups (type by VISp or HVA). The fraction is the projection matrix length in contralateral cortex over its total length without fiber tracts (plot_SuppFig_ContraCellTypes.py).')
sub('ed10-car3-more-contralateral-axon','(plot_SuppFig_ContraCellTypes.py). Kruskal-Wallis then','(plot_SuppFig_ContraCellTypes.py). The tests are Kruskal-Wallis, then')
sub('ephys-62-spcs',"are not in the text or in the paper's repository; the defaults of DRCME are used and said to be so.","are not in the text or in the paper's repository; the defaults of DRCME are used and said to be so. The repository does list the kept components (data/patchseq/spca_components_used_mMET_exc_visp.json), 7 first_ap_v, 7 first_ap_dv, 3 isi_shape, 2 step_subthresh, 3 subthresh_norm, 11 inst_freq, 7 inst_freq_norm, 4 spiking_upstroke_downstroke_ratio, 3 spiking_peak_v, 4 spiking_fast_trough_v, 3 spiking_threshold_v and 8 spiking_width; the counts per category are shown against these.")

new1='''- id: fig3j-et1-et3-ion-channels
  statement: Several voltage-gated ion channel genes are differentially expressed between L5 ET-1
    Chrna6 and L5 ET-3 neurons, including Cacna1h, which L5 ET-3 cells express and L5 ET-1 Chrna6
    cells do not.
  source: Results, ET, NP, CT and L6b MET-types, paragraph 3; Figure 3j
  quote: several voltage-gated ion channels were differentially expressed between L5 ET-1 Chrna6
    and L5 ET-3 (Fig. 3j ), including a T-type calcium channel ( Cacna1h ) that was expressed in
    L5 ET-3 but not in L5 ET-1 Chrna6 cells
  data: elsewhere
  where: NeMO archive, https://data.nemoarchive.org/other/grant/aibs_internal/zeng/transcriptome/scell/PATCHseq/mouse/raw/
    (Patch-seq transcriptomes, as the Data availability section gives it); derived tables
    in GitHub AllenInstitute/exc_vis_manuscript, commit 7f187ac1efdc0d81b18b5d539fa602b3bae1a550,
    derived_data; reference cells of Tasic et al. (reference 16)
  criterion: scrattch.hicat differential expression with q.diff.th = 0 over the genes of data/gene_lists/voltage_gated_ion_channel_genes.txt,
    keeping genes found in both the reference and the Patch-seq data (Methods, Differential gene
    expression analysis; ref_de_ion_channels.R). The Patch-seq pair is L5 ET-1 Chrna6 against
    L5 ET-3; the reference pair is the Chrna6 T-type against the T-types of L5 ET-2 and L5
    ET-3 pooled (the script). "Several" is not defined; three is fixed here. Reproduced when at
    least three genes are differentially expressed and Cacna1h is one of them, higher in L5 ET-3;
    partially reproduced when one part holds. The share of cells of each type that express
    Cacna1h is reported.
'''
new2='''- id: fig6c-l5et-subcortical-latent-factors
  statement: For L5 ET neurons, the probability of projecting to subcortical targets is affected
    more by variation in latent factor values than the probability of projecting to cortical
    targets.
  source: Results, Predicting projection probabilities from individual cell characteristics,
    paragraph 6; Figure 6c
  quote: the probability of projecting to a subcortical target was more affected by variation in
    latent factor values than projections to cortical targets
'''
a,b=rng('fig6c-l5et-lgd-lp-latent-factors'); blk=s[a:b]
w=blk[blk.index('  data: elsewhere'):blk.index('  criterion:')]
c=blk[blk.index('  criterion:'):]
i=re.search(r'Coefficients\s+of',c).start()
c=' '.join(c[:i].split())+' Best model by AICc for each region whose model beats the null, with probabilities at the average cortical location of the L5 ET neurons (Methods). The paper shows maps and gives no measure, so one is fixed here, the range of the predicted probability over the latent factor values of the L5 ET neurons (zero for a best model without latent factors). Reproduced when the median range is larger for subcortical than for ipsilateral cortical regions.'
new2+=w+'\n'.join(textwrap.wrap(c,95,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))+'\n'
s=s[:b]+('' if s[:b].endswith('\n') else '\n')+new2+s[b:]
a,b=rng('fig3i-et-bursting'); s=s[:b]+new1+s[b:]

ch=[
"Read for this check, the full text, and the scripts of exc_vis_manuscript at the cited commit and of ipfx 1.0.2. Of the repository's data files only gene lists and the list of kept sparse components were opened. The dataset was not looked at.",
"Header. The time constant and sag were not fully described. Added the 1 mV limit on the fit error and the averaging windows of sag, from ipfx 1.0.2 (subthresh_features.py).",
"ed15e-activity-genes-higher-patchseq. The criterion said that no number is given for a consistent change and fixed six of eight subclasses. The paper's code fixes it (ps_ref_resp_de.R, differential expression in at least seven of eight), so the criterion now follows the code.",
"ed8d-local-axon-classifier. Added two settings of the cited script that were left out, the random removal of 32% of L6 CT-2 cells in each repeat and square-root feature sampling.",
"ed16a, ed16c, ed16d, ed16f, fig6a and fig6c (LGd-co and LP). Added the regions that glmnet_lf_fitting_subclass.R leaves out, since they change which regions are counted.",
"fig5c, fig5e, fig5g and fig5i. Added that the whole-neuron latent factors come from fits without diameter and surface area features (full_morph_latent_factors.py).",
"fig2j-car3-ion-channels. Added that the reference comparison pools the three L6 IT types, and that the script writes genes found in either dataset while the Methods require both.",
"t-types-map-to-single-met-type. The statement gave L5 ET Chrna6 as nearly one to one; the paper says that of L4 IT Rspo1 and L6 IT Car3, and says that L5 ET-1 Chrna6 is composed of a single T-type. Statement, source and criterion now say so, and the criterion also tests the make-up of the MET-types.",
"et2-hypothalamus. The statement now says \"tend to\", as the paper does; only the hypothalamus has a P value.",
"it-axon-fraction-in-visp. Noted that the paper names L6 IT-3 among the VISp types here but elsewhere finds it only in VISli.",
"ed10-car3-more-contralateral-axon. Added the denominator of the fraction, from the cited script.",
"ephys-62-spcs. Added the components kept per category, which the repository lists and which sum to 62.",
"New claim fig3j-et1-et3-ion-channels. The ion channel differences between L5 ET types (Figure 3j) had no claim, while the matching Car3 result had one.",
"New claim fig6c-l5et-subcortical-latent-factors. The finding that latent factors matter more for subcortical than for cortical targets of L5 ET neurons, which the Discussion takes up, had no claim.",
"Open. Several criteria use limits or measures the paper does not give, each labelled in its criterion as fixed here or as not the paper's (UMAP neighbours, 100 spikes/s for a burst, 0.05 for similar R2, 0.9 for a strong T-type association, the shares of local axon by layer, a quarter for rarely, the projection model measures). Outcomes that turn on them rest on an assumption.",
"Open. Where the paper names no test, some criteria accept a result under one of the readings and others ask for all. Where readings disagree, the outcome should be marked as resting on an assumption (protocol, Reader, step 3).",
"Open. Which sweeps entered the paper's feature table cannot be settled from the text or the code; the two readings in the header stand.",
"Open. The set of types behind the Dunn tests of et1-fewer-targets-than-et2 and l6ct-fewer-targets-than-et, and the pair behind the hypothalamus P value, are in Supplementary Table 4, which was not supplied.",
"Open. The paper's own counts disagree, 1,053 against 1,090 inferred labels, and 140 with 202 whole neurons against 341. The claims name both.",
"Open. Smaller findings have no claim, among them the morphology UMAPs, the location models for caudoputamen and pontine grey, the models with both predictors (Extended Data Fig. 16e), Figure 6b and 6d, and the missing latent factor counterpart of the first L2/3 IT component.",
]
s=s.rstrip('\n')+'\nchecks:\n- date: 2026-12-25\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n'+''.join('\n'.join(textwrap.wrap(x,95,initial_indent='  - ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))+'\n' for x in ch)
yaml.safe_load(s)
open(P,'w').write(s)
E
python3 $TMPDIR/edit.py && python tools/claims_check.py claims/sorensen-2026.yaml paper/*.txt; git diff --stat; git diff | grep '^[-+]' | head -330; grep -nE '—|\brather\b' claims/sorensen-2026.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/sorensen-2026.yaml'));print(type(d['checks'][0]['date']),all(isinstance(x,str) for x in d['checks'][0]['changes']),len({c['id'] for c in d['claims']}))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/sorensen-2026.yaml: 72 claims, 72 quotes, 35 statistical values, 0 problems` (it was 70 claims and 0 problems before my edits).

I checked the claims against the full paper text. I checked most of the criteria that cite code against the scripts at the cited commit and ipfx 1.0.2. I did not look at the dataset, and I found no wrong quotes, statistics or expected values.

**The file is ready for an attempt** (`ready: true`, recorded under `checks`). Nothing was committed, and no claim ids changed.

## Changes
- **`ed15e-activity-genes-higher-patchseq`**: the criterion said the paper gives no number for a consistent change and set six of eight subclasses. The code sets seven of eight with a differential expression test, so the criterion now follows it.
- **`t-types-map-to-single-met-type`**: the statement called L5 ET Chrna6 nearly one to one. The paper says that MET-type is composed of a single T-type. Statement, source and criterion are corrected.
- **`et2-hypothalamus`**: now says "tend to", as the paper does.
- **`ed8d-local-axon-classifier`**: added the 32% undersampling of L6 CT-2 cells and the feature sampling setting, both from the script.
- **`ed16a`, `ed16c`, `ed16d`, `ed16f`, `fig6a`, `fig6c` (LGd-co and LP)**: added the regions the code leaves out.
- **`fig5c`, `fig5e`, `fig5g`, `fig5i`**: added that the fits leave out diameter and surface area features.
- **`fig2j-car3-ion-channels`**: named the pooled reference comparison, and where the script differs from the Methods.
- **`ed10-car3-more-contralateral-axon`**: added the denominator of the axon fraction.
- **`ephys-62-spcs`**: added the components kept per category, which sum to 62.
- **`it-axon-fraction-in-visp`**: noted the paper's inconsistency about where L6 IT-3 is found.
- **Header**: added the time constant fit limit and the sag averaging windows.
- **New claims**: `fig3j-et1-et3-ion-channels` and `fig6c-l5et-subcortical-latent-factors`. Both are findings in the Results that had no claim.

## Still open
- **Limits set by the reader:** several criteria use limits the paper does not give, such as 100 spikes/s for a burst. Each is labelled, and outcomes that turn on one rest on an assumption.
- **Untested trends:** where the paper names no test, some criteria accept one reading and others require all.
- **Sweep selection:** neither the text nor the code settles which sweeps entered the feature table. The two readings in the header stand.
- **Missing table:** Supplementary Table 4 was not supplied. The types behind two sets of Dunn tests, and the pair behind the hypothalamus P value, are therefore unknown.
- **Paper's own counts disagree:** 1,053 against 1,090 inferred labels, and 140 + 202 whole neurons against 341.
- **No claim for smaller findings:** these include the morphology UMAPs, Extended Data Fig. 16e, and Figures 6b and 6d.

## End of run

27 turns, 4 minutes, $2.98 at API prices, result: success.
