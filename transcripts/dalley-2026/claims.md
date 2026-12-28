# dalley-2026 · claims · run 51692288629

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims; wc paper/*.txt; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; grep -rl "002018\|dalley" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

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
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
P=docs/protocol.md; grep -n '^#' $P; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' $P
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; cat tools/claims_check.py | head -150; cat papers/match/002018.yaml papers/datasets/dalley-2026.yaml; head -c 1500 paper/*.txt; grep -n "=====\|supp" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat papers/match/002018.yaml papers/datasets/dalley-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -120 tools/claims_check.py; ls tools; grep -n "Supplement\|STAR\|github\|=====" paper/*.txt | cut -c1-200 | head -80
```

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | head -c 28000
```

**Agent calls Bash**

```bash
tail -c +28001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +56001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +85001 paper/*.txt | head -c 29000 | sed -n '/STAR★METHODS/,$p'
```

**Agent calls Bash**

```bash
sed -n '2315,2560p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '2560,2800p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '5480,5748p' paper/*.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete: main text, Methods and supplementary figures. Tables S1 to S3 aren't in it, so I'll check the linked code next.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && (GIT_LFS_SKIP_SMUDGE=1 git clone --depth 50 https://github.com/AllenInstitute/human_patchseq_excitatory.git repo 2>&1 | tail -5); cd repo && git log | head -20; git ls-files | grep -v '\.swc$' | head -150; git ls-files | wc -l; cat README.md; du -sh .; cd  git status --short
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat .gitignore | head -40; curl -s https://api.dandiarchive.org/api/dandisets/002018/ | head -c 1500; curl -s https://api.dandiarchive.org/api/dandisets/002018/versions/draft/ | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description')); print(d.get('assetsSummary'))"
```

```
Cloning into 'repo'...
Updating files:  10% (205/2037)
Updating files:  11% (225/2037)
Updating files:  12% (245/2037)
Updating files:  13% (265/2037)
Updating files:  14% (286/2037)
Updating files:  15% (306/2037)
Updating files:  16% (326/2037)
Updating files:  17% (347/2037)
Updating files:  18% (367/2037)
Updating files:  18% (371/2037)
Updating files:  19% (388/2037)
Updating files:  20% (408/2037)
Updating files:  21% (428/2037)
Updating files:  22% (449/2037)
Updating files:  23% (469/2037)
Updating files:  24% (489/2037)
Updating files:  25% (510/2037)
Updating files:  26% (530/2037)
Updating files:  27% (550/2037)
[... 276 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; git ls-files | grep -v '\.swc$\|_svgs/' | tail -n +50 | grep -v '^code' | head -150; cat data/human/electrophysiology/fi_features/20260807/notes.txt; cat data/human/electrophysiology/features/20260807/ephys_feature_map.csv; cat data/formatting_dicts/ephys_feature_rename.csv data/formatting_dicts/ttype_layer_dict.json
```

```
data/colors/lobe_colors.json
data/colors/modality_colors.json
data/colors/paradigm_colors.json
data/formatting_dicts/L23_ttype_rename.json
data/formatting_dicts/L4_axon_viewer_cells.txt
data/formatting_dicts/ephys_feature_rename.csv
data/formatting_dicts/morpho_feature_description.csv
data/formatting_dicts/morpho_feature_rename.csv
data/formatting_dicts/subclass_order.txt
data/formatting_dicts/ttype_layer_dict.json
data/formatting_dicts/ttype_order.txt
data/formatting_dicts/ttype_subclass_dict.json
data/human/electrophysiology/ap/20260807/human_exc_ap_phase_data.npy
data/human/electrophysiology/features/20260807/ephys_feature_map.csv
data/human/electrophysiology/features/20260807/ephys_features.csv
data/human/electrophysiology/features/20260807/ephys_features_imputed.csv
data/human/electrophysiology/features_cross_species/20260908/ephys_features.csv
data/human/electrophysiology/fi_features/20260807/ephys_fi_curve_data.csv
data/human/electrophysiology/fi_features/20260807/notes.txt
data/human/electrophysiology/sparce_pca/20260807/ephys_sparse_pca.csv
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; mkdir -p src; python3 -I - <<'E'
import json,glob,os
for f in glob.glob('repo/code/**/*.ipynb',recursive=True):
    d=json.load(open(f)); o='src/'+os.path.basename(f)[:-6]+'.py'
    with open(o,'w') as h:
        for i,c in enumerate(d['cells']):
            h.write(f"\n#### cell {i} {c['cell_type']}\n"+''.join(c['source'])+'\n')
E
wc -l src/* repo/code/figures/*.py; cat src/ephys_statistics.py
```

```
<persisted-output>
Output too large (124.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d7637ace-372b-49c3-8dd1-934cc8b88c13/tool-results/b25tfx65a.txt

Preview (first 2KB):
   2509 src/0_human_excitatory_figures.py
     84 src/0_make_input_files.py
    725 src/0_slice_surface_depth.py
    436 src/0_species_depth_match_depth_from_pia_norm_morpho.py
    270 src/0_subclass_slice_plot.py
    263 src/1_make_input_jsons.py
    891 src/1_species_box_plots_depth_matched_morpho.py
    109 src/1_species_dendrite_length_raw.py
    600 src/2_species_viewer_upright_depth_matched_morpho.py
   1211 src/3_apical_in_l1.py
    571 src/4_species_box_plots_depth_matched_ephys.py
    609 src/5_input_resistance_dendrite_length_species_interaction.py
    174 src/6_river_plot.py
   1358 src/axon_statistics.py
   3138 src/dendrite_statistics.py
   1558 src/ephys_classifiers.py
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; sed -n 30,620p ephys_statistics.py | cut -c1-220
```

```
plt.rcParams['pdf.fonttype'] = 42 # ensures that the text is editable when imported into Illustrator


#### cell 1 markdown
Data prep

#### cell 2 code
#HANN mapping
class_col = 'class_label_Hierarchical'
subclass_col = 'subclass_label_Hierarchical'
cluster_col = 'cluster_label_Hierarchical'

#### cell 3 code
#load data# Save root 
output_dir = Path('/root/capsule/scratch') / '20260807' / 'ephys'
os.makedirs(output_dir, exist_ok=True)

# Data paths
DATA_ROOT = Path('/root/capsule/data')

[... 572 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; for f in ephys_statistics dendrite_statistics axon_statistics; do echo "== $f"; grep -n -A6 "cell .* markdown" $f.py | cut -c1-200 | grep -v '^--'; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; sed -n 1,420p ephys_classifiers.py | cut -c1-200
```

```
== ephys_statistics
34:#### cell 1 markdown
35-Data prep
36-
37-#### cell 2 code
38-#HANN mapping
39-class_col = 'class_label_Hierarchical'
40-subclass_col = 'subclass_label_Hierarchical'
132:#### cell 6 markdown
133-Subclass x feature box plots with stats
134-
135-#### cell 7 code
136-# subclass x feature stats
137-x_var = 'subclass_label' #what to do box plots on 
138-x_var_order = group_order[x_var]
316:#### cell 10 markdown
317-Subclasses within Layer 5
318-
319-#### cell 11 code
320-# subclass x feature stats
[... 439 more lines not kept]
```

```
#### cell 0 code
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import json
from pathlib import Path

from matplotlib.backends.backend_pdf import PdfPages
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.metrics import confusion_matrix, accuracy_score, f1_score, classification_report
from sklearn.ensemble import RandomForestClassifier

import sys 
sys.path.append('/root/capsule/code/figures') 
from core_utils import get_seaad_colors, get_tx_order, find_ttype_key

[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; sed -n 1,420p me_interaction.py | cut -c1-200; sed -n 1,400p 5_input_resistance_dendrite_length_species_interaction.py | cut -c1-200
```

```
#### cell 0 code
import os
import json
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from statsmodels.stats.multitest import multipletests
import statsmodels.formula.api as smf
from matplotlib.backends.backend_pdf import PdfPages
import warnings
from pathlib import Path

from statsmodels.formula.api import ols
import statsmodels.api as sm
import matplotlib.ticker as ticker
import statsmodels.api as sm
from scipy.stats import pearsonr

import sys 
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/; sed -n 1,300p src/multimodal_dprime_analysis.py | cut -c1-200;  sed -n 1,260p src/paradigm_ratios.py | cut -c1-200; cat repo/code/analysis/dprime/pipelines.py | head -150
```

```
#### cell 0 markdown
# Multimodal d-prime Analysis

This notebook computes d-prime discriminability for:
- E: Electrophysiology features
- M: Morphology features
- ME: Combined morphology + electrophysiology features

And generates multimodal comparison plots.

#### cell 1 markdown
## Imports and Setup

#### cell 2 code
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import json
[... 683 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -rln "KCND\|nucleated\|voltage.clamp\|partial_eta\|eta_sq\|KNNImputer" src repo/code --include=*.py; grep -n "def \|KCND" repo/code/figures/electrophysiology_utils.py repo/code/figures/summary_stats_utils.py repo/code/figures/morphology_utils.py; cat repo/data/human/morphology/*/2026*/notes.txt; grep -n "eta" -A12 repo/code/figures/summary_stats_utils.py | head -80; cut -d, -f1-3 repo/data/formatting_dicts/morpho_feature_rename.csv | head -80
```

```
src/0_human_excitatory_figures.py
repo/code/analysis/dprime/pipelines.py
repo/code/figures/summary_stats_utils.py
repo/code/figures/electrophysiology_utils.py:41:def plot_ephys_subthresh(ax, subthreshold_data, subthreshold_metadata, groups, group_column, color_dict):
repo/code/figures/electrophysiology_utils.py:113:def plot_ephys_gallery(fig, ax_morpho_gallery, svg_root, ttypes, color_dict, end_xoffset=None, plot_scalebar=True):
repo/code/figures/electrophysiology_utils.py:187:def process_fi_curves(ephys_feat_df):
repo/code/figures/electrophysiology_utils.py:254:def plot_avg_fi_for_mets(ax, ephys_fi_data_formatted, group_col, groups,
repo/code/figures/electrophysiology_utils.py:321:def align_to_peak(voltage, dv):
repo/code/figures/electrophysiology_utils.py:350:def resample_around_peak(voltage_arrays, dv_arrays):
repo/code/figures/electrophysiology_utils.py:412:def plot_ap_subclass(subclass_dict, color_dict, ax, plot_type):
repo/code/figures/electrophysiology_utils.py:462:def plot_ap_ttype(subclass_dict, ttypes, ttype_to_subclass_dict, color_dict, ax, plot_type):
repo/code/figures/electrophysiology_utils.py:527:def plot_ap_width(voltage_arrays, dv_arrays, class_name=None, class_color=None,
repo/code/figures/electrophysiology_utils.py:560:def plot_ap_phase(voltage_arrays, dv_arrays, class_name=None, class_color=None,
repo/code/figures/electrophysiology_utils.py:608:def svg_path_to_mpl_path(svg_path):
repo/code/figures/electrophysiology_utils.py:623:def translate_path(mpl_path, dx, dy):
repo/code/figures/electrophysiology_utils.py:631:def get_svg_bounding_box(paths):
repo/code/figures/electrophysiology_utils.py:642:def plot_svg_on_ax(ax, svg_path, xoffset=0, yoffset=0, color='black', invert_y=True):
repo/code/figures/summary_stats_utils.py:22:def plot_donor_lobe_counts(ax, df, color_dict):
repo/code/figures/summary_stats_utils.py:65:def plot_subclass_eta2_topn(eta_squared_ttypes_df, ax, n=10, label_right=True):
repo/code/figures/summary_stats_utils.py:132:def abundanc
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n "cell .* markdown" -A4 src/0_human_excitatory_figures.py | grep -v "^--" | cut -c1-180 | head -150; sed -n 632,700p src/ephys_statistics.py; sed -n 936,1010p src/ephys_statistics.py; sed -n 1289,1370p src/ephys_statistics.py
```

```
230:#### cell 2 markdown
231-Params
232-
233-#### cell 3 code
234-# Configuration flags
239:#### cell 4 markdown
240-## Path Configuration
241-
242-#### cell 5 code
243-# Transcriptomic label columns 
353:#### cell 7 markdown
354-## Load Raw Data
355-
356-#### cell 8 code
357-# Load Raw Data
503:#### cell 10 markdown
504-## Organize Data for Plotting
505-
506-#### cell 11 code
507-# Organize morphology data
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 100,330p src/4_species_box_plots_depth_matched_ephys.py | cut -c1-180; sed -n 560,1027p src/me_interaction.py | cut -c1-170 | grep -v "^ *ax\.\|^ *plt\." | head -330
```

```
macaque_feature_file =          DATA_ROOT / 'macaque' / 'electrophysiology' / '20260908' / 'ephys_features.csv'

# MOUSE TEa
mouse_metadata_file =     DATA_ROOT / 'mouse' / 'metadata'   / '20260826' / 'mouse_metadata.csv'
mouse_feature_file =      DATA_ROOT / 'mouse' / 'electrophysiology' / '20260908' / 'ephys_features.csv'

# depth alignment
l23_grouping_file =         OUT_DIR / f'l23_comparison_{depth_type}.csv'

#colors
color_file = DATA_ROOT / 'colors' / 'HMBA_colors.csv'

#subclass order
subclass_order_file =         DATA_ROOT / 'formatting_dicts' / 'subclass_order.txt'

#### cell 6 code
# Load feature files only (taxonomy already included in cross_subclass column)
# HUMAN TemL
human_raw_feature_wide = pd.read_csv(human_feature_file)

[... 543 more lines not kept]
```

**Agent calls Bash**

```bash
which pdftoppm; python3 -c "import fitz; print(fitz.__doc__)"; mkdir -p $TMPDIR/fig; P=$PWD/paper; for p in 5 6 8 10; do pdftoppm -r 170 -f $p -l $p -png $P/10.1016-j.celrep.2026.118269.pdf $TMPDIR/fig/m & done; wait; ls $TMPDIR/fig; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
/bin/bash: line 1: pdftoppm: command not found
/bin/bash: line 1: pdftoppm: command not found
/bin/bash: line 1: pdftoppm: command not found
/bin/bash: line 1: pdftoppm: command not found
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2026.118269.pdf",
 "pages": "5-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1974,2050p src/0_human_excitatory_figures.py; sed -n 1074,1155p src/0_human_excitatory_figures.py; sed -n 180,320p repo/code/figures/electrophysiology_utils.py; sed -n 360,502p src/0_human_excitatory_figures.py | cut -c1-200
```

```
#### cell 46 markdown
Ephys Eta2 and FDR corrected KW of ttypes within each subclass

#### cell 47 code
#Exclude the two features where < 25% of cells have a value
exclude_features = ['Chirp peak','ZAP (peak impedance)']
features = [f for f in ephys_feature_cols if f not in exclude_features]

group_data = ephys_sorted_clean_data 

# Get subclasses
x_var = 'subclass_label'
x_var_order =  list(tx_order_dict.keys())

# Initialize dictionaries for Kruskal-Wallis H test and p-values
kw_hvals = dict()
kw_pvals = dict()

# Iterate over features to calculate KW test and eta-squared
for f in features:
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 2237,2300p src/ephys_statistics.py; sed -n 2489,2560p src/ephys_statistics.py; sed -n 420,520p src/ephys_classifiers.py | cut -c1-160; sed -n 330,420p src/4_species_box_plots_depth_matched_ephys.py; cat repo/code/analysis/dprime/cluster_pairs.py | head -120; python3 -c "
import yaml;d=yaml.safe_load(open('repo/x')) if 0 else 0"; ls paper
```

```
#### cell 58 markdown
KW functions

#### cell 59 code
def compute_kw_stats(sorted_clean_data, x_var, x_var_order, group_var, group_order, features):

    # STORE RESULTS
    kw_pvals = {}
    kw_hvals = {}
    dunn_tables = {}

    # KW per (subclass, feature)
    for subclass in x_var_order:
        sub_df = sorted_clean_data[sorted_clean_data[x_var] == subclass]

        for f in features:
            groups = [
                sub_df[sub_df[group_var] == g][f].dropna()
                for g in group_order
            ]
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; pip install -q --target $TMPDIR/py pypdfium2 pillow 2>&1 | tail -3; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,'/tmp/claude-1001/py')
import pypdfium2 as p
f,o,s=sys.argv[1],sys.argv[2],float(sys.argv[3])
d=p.PdfDocument(f); print(len(d))
for n in map(int,sys.argv[4:]): d[n-1].render(scale=s).to_pil().convert('RGB').save(f'{o}_{n}.jpg',quality=85)
E
D=paper/10.1016-j.celrep.2026.118269
time (python3 -I r.py $D.pdf fig/m 2.2 5 6 8 10 11 13 & python3 -I r.py $D.supp.pdf fig/s 2 32 35 36 & python3 -I r.py $D.supp.pdf fig/t 2 38 40 41 & python3 -I r.py $D.supp.pdf fig/u 2 43 45 34; wait); ls fig; grep -n "ephys_path\|acute_only" code/src/0_human_excitatory_figures.py | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/m_5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/m_6.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/m_8.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/m_13.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s_35.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/u_34.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/t_38.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/t_41.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s_36.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s_32.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/u_43.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/u_45.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > z.py <<'E'
import sys; sys.path.insert(0,'/tmp/claude-1001/py')
import pypdfium2 as p
D='paper/10.1016-j.celrep.2026.118269'
m=p.PdfDocument(D+'.pdf'); s=p.PdfDocument(D+'.supp.pdf')
def c(d,n,box,o,sc=5):
    im=d[n-1].render(scale=sc).to_pil().convert('RGB'); w,h=im.size
    im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))).save(o,quality=88)
c(m,8,(.36,.58,.9,.75),'fig/z4g.jpg'); c(m,8,(.08,.43,.92,.59),'fig/z4e.jpg'); c(m,11,(.08,.38,.92,.75),'fig/z6.jpg',3.5)
c(s,34,(.1,.71,.9,.86),'fig/zs5f.jpg',4.5); c(s,34,(.35,.33,.9,.72),'fig/zs5e.jpg',3.2)
E
python3 -I z.py; ls fig | grep z
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/t_40.jpg"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z4g.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z4e.jpg"
}
```

Result: no output.

## Prompt

[Image: original 2532x626, displayed at 2000x494. Multiply coordinates by 1.27 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z6.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/zs5f.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/zs5e.jpg"
}
```

Result: no output.

Result: no output.

**Message**

[Image: original 2203x535, displayed at 2000x486. Multiply coordinates by 1.10 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/m_10.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  for f in armstrong-2026 barzo-2025 bakker-2025; do head -60 claims/$f.yaml; echo ----; done; grep -h "where:" claims/*.yaml | sort | uniq -c | sort -rn | grep -i "brain image\|nemo\|blocked\|not avail\|supp\|DOI\|github" | head -12
```

```
# Claims for Armstrong & Vlasov (2026), "Neural correlates of perceptual decision-making in the
# primary somatosensory cortex", PNAS 123(18) e2514107123, on dandiset 001341.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read. The accepted author manuscript in PubMed Central (NIHMS2207436, PMC13142948, as served
# by Europe PMC), full text with figure legends, and its SI Appendix (NIHMS2207436-supplement-1.pdf,
# extracted to text in the same file), which holds Figures S1 to S12, Table S1, the SI Materials and
# Methods and the SI Data Analysis. The main text's Materials and Methods is a short pointer to the
# SI; the methods below come from the SI. Tables S2 and S3 (fitted DDM parameters, animals 489 and
# 503) are images with no extracted text, and the PDF page could not be rendered in this run, so
# their numbers are known only where the main text repeats them. The bioRxiv preprint
# (10.1101/2025.03.29.646003, version 1) was searched for method details the published text lacks;
# it gives none beyond the published text, and no claim rests on it.
#
# Code. The paper links no analysis code of its own. It names third-party tools only: Kilosort 3,
# the Allen Institute ecephys_spike_sorting package, Phy, the Pillow lab GLM tutorial
# (github.com/pillowlab/GLMspiketraintutorial_python), PyDDM (github.com/mwshinn/PyDDM) and SLEAP.
# None of these holds the paper's settings, so no repository was read and no detail below is
# settled by code.
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 215,372p docs/protocol.md; grep -n "with_labels\|with_inputs" docs/protocol.md docs/archives.md | head -20
```

```
### 1. Establish what can be tested

Do this before any analysis.

1. List the dataset's files and read its metadata from the archive. Open a
   file and list everything it holds, including every column of every table.
2. Work out which of the subjects, sessions, conditions and measured
   variables that the claims file describes are in the dataset. A dataset
   that names a paper may hold only part of its data. Check for recordings
   deposited more than once (identical traces, frame counts or annotations),
   report each pair, and count each recording once. Where the analysis treats
   a unit as the same across sessions, show that it is, or state it as an
   assumption and also give results per session.
3. Choose the version to pin. Pin the version the paper cites, as the claims
   file gives it. If it cites none, pin the most recent published version,
   unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/src; sed -n 155,330p 3_apical_in_l1.py | cut -c1-150; grep -n "fdr\|filter\|TemL" 1_species_box_plots_depth_matched_morpho.py | head -40; sed -n 943,993p ../repo/code/figures/morphology_utils.py; grep -n "stratify_types =\|min_num_cells =\|me_filter =" *classifiers.py
```

```
#### cell 7 markdown
Get average L1 apical per subclass

#### cell 8 code
#human
h_subclass_col = 'subclass_label_Hierarchical' #'subclass_Corr_label_RSC_122-389'
h_cluster_col = 'cluster_label_Hierarchical' #'cluster_Corr_label_RSC_122-389'

#macaque
p_subclass_col =  'subclass_Corr_label_RSC_204_389'
p_cluster_col =   'cluster_Corr_label_RSC_204_389'

#mouse
m_subclass_col =  'subclass'
m_cluster_col =  't_type'

#rename to
subclass_col =  'subclass'
cluster_col =   'cluster'

[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -lis "patch-seq" claims/*.yaml | while read f; do echo "$f $(grep -c 'data: with_labels' $f) $(grep -c 'data: with_inputs' $f) $(grep -c 'data: elsewhere' $f)"; done | head -20; F=$(grep -lis "patch-seq" claims/*.yaml | head -40 | xargs grep -l "with_labels\|with_inputs" | head -3); grep -n -i -B12 "data: with_" $F | head -110; sed -n 1130,1290p docs/protocol.md | head -5; cut -d, -f1-6 $TMPDIR/code/repo/data/formatting_dicts/subclass_order.txt; cat .github/workflows/papers.yml | grep -n "claims_check"
```

```
claims/arbabi-2023.yaml 0 14 19
claims/berg-2020.yaml 12 4 17
claims/calvigioni-2023.yaml 0 1 1
claims/chartrand-2023.yaml 15 8 18
claims/dembrow-2024.yaml 30 0 10
claims/lee-2023.yaml 18 5 23
claims/mansvelder-2026.yaml 6 23 9
claims/scala-2021.yaml 0 16 9
claims/yang-2026-electrophysiological.yaml 0 0 0
claims/yang-2026-flexible.yaml 0 23 0
claims/arbabi-2023.yaml-27-# output/supplementary_tables/) and a bioRxiv draft. The per-cell IPFX feature tables for all cells
claims/arbabi-2023.yaml-28-# (ephys_features_berg_w_QC.csv, ephys_features_gouwens_w_QC.csv) are read by the code from a lab
claims/arbabi-2023.yaml-29-# server path; copies with the same names are committed under data/processed_ephys/. The script that
claims/arbabi-2023.yaml-30-# made them is not in the repository. None of the data files were opened here.
claims/arbabi-2023.yaml-31-#
claims/arbabi-2023.yaml-32-# The datasets, from their archive descriptions. DANDI:000020, "Patch-seq recordings from mouse
claims/arbabi-2023.yaml-33-# visual cortex", whole-cell Patch-seq recordings from the Allen Institute released June 2020, mostly
claims/arbabi-2023.yaml-34-# GABAergic interneurons with a few layer 2/3 glutamatergic neurons. DANDI:000209,
claims/arbabi-2023.yaml-35-# "20211223_AIBS_Patchseq_human", the Allen human Patch-seq upload of December 2021. The paper names
claims/arbabi-2023.yaml-36-# these two as the sources of its raw human and mouse traces (STAR Methods, Electrophysiology
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; git ls-files | grep -i "isodepth\|abundance\|macaque\|mouse" | grep -v "swc\|svg\|png" ; git log -1 --format=%cd; git status --short | head -3
cat > $TMPDIR/head.txt <<'E'
# Claims for Dalley, Walling-Bell, Miller et al. (2026), Cell Reports 45, 118269, "Human neocortical
# glutamatergic neurons revealed through multimodal profiling", doi:10.1016/j.celrep.2026.118269,
# on DANDI:002018.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md.
#
# Text read: the version of record with its supplement (Figures S1 to S12 and their legends), from
# the supplied PDFs and their extracted text. Figures 2 to 7, S3, S5, S6, S8 to S12 were seen as
# rendered pages. Tables S1 (cells), S2 (full statistics) and S3 (feature tables and descriptions)
# are separate files that were not supplied. The claims rest on the text, the legends and the
# figures; where a figure prints a p-value that the extracted text lacks, "about" says it was read
# from the figure, and the quote checker cannot find it.
#
# What the writer saw of the dataset: its title, description and archive summary only (human,
# NWB, current and voltage clamp series, 163 files from 59 subjects). No file or file list was
# opened. The summary is far below the paper's cell count, so the dataset may hold a part of the
# cells; no criterion was fitted to that.
#
# Code read: github.com/AllenInstitute/human_patchseq_excitatory at commit
# a80766e28a480cd151761df6d50de6663987419d (2026-11-10). It holds the statistics notebooks
# (code/analysis/statistics), classifiers, d-prime, depth_interaction/me_interaction.ipynb,
# cross_species and the figure code. It does NOT hold the IPFX feature extraction, the nucleated
# patch analysis, the KCND2/KCND3 regressions, the two-way ANOVAs of Figure S3, or the KNN
# imputation. It also carries the paper's per-cell metadata and feature tables (data/human,
# data/macaque, data/mouse) and reconstructions; these tables and the notebooks' stored outputs
# were not opened. File names below are from this commit.
#
# Data the paper used. Patch-seq neurons from neurosurgical human cortex (epilepsy or tumor
# resections; temporal 71%, frontal 17%; acute slices 87%, slice cultures 13%), recorded in Seattle,
# Amsterdam and Szeged, new and previously published; 1504 glutamatergic neurons sampled. 728 have
# transcriptome and electrophysiology, 45 transcriptome and morphology, 316 all three. Whole-cell
# current clamp at 34 C, 50 kHz, 10 kHz Bessel, no junction potential correction; 1 s long square
# steps, 3 ms short pulses, a slow ramp, and in some cells a chirp; for a subset, voltage clamp of
# nucleated patches. Labels per neuron: subclass (nine) and supertype (39 of 42), from mapping its
# transcriptome to the SEA-AD MTG taxonomy (Table S1; human_metadata.csv, columns
# subclass_label_Hierarchical and cluster_label_Hierarchical). 23 published L5 ET patch-clamp
# neurons without transcriptome are added as "L5 ET(ME)". Deposits: electrophysiology DANDI:002018;
# sequencing NEMO dat-ewxo56a; reconstructions Brain Image Library doi:10.35077/g.1223.
#
# How "data" is set. Claims on electrophysiology by type are with_labels: the recordings are the
# dataset's, the type, depth, lobe and paradigm of each cell are labels from Table S1 or the
# repository. Claims that add morphology, expression or other species' cells are with_inputs.
# Claims on morphology, transcriptomes or spatial data alone are elsewhere.
#
# Common methods, cited by name in the criteria.
# FEAT (STAR Methods, Electrophysiology feature generation; IPFX package). APs by dV/dt > 20 mV/ms,
#   then refined. Per AP: threshold, height (threshold to peak), width at half height, upstroke,
#   downstroke, and their ratio (AP up/down ratio). From 1 s long squares: input resistance (steady
#   state, -10 to -90 pA), sag ratio (sweep closest to -100 mV, generally -90 pA), rheobase, F-I
#   slope (all spiking sweeps up to rheobase + 80 pA), latency to first AP, average firing rate
#   (inverse of the mean ISI), initial instantaneous rate (inverse of first ISI), mean ISI,
#   adaptation index, and ISI adaptation ratio (first against third AP, on the lowest sweep with at
#   least four spikes). ephys_feature_map.csv says which sweep is used: average rate and mean ISI on
#   the "hero" (suprathreshold, rheobase + 40 pA) sweep; latency, AP width, upstroke, downstroke on
#   the rheobase sweep. Cell and sweep inclusion as in STAR Methods, Patch clamp recording.
#   Open details: (1) the AP and passive features are named "combined_..." in the tables, and neither
#   Methods nor code says what is combined. Readings: (a) the long square value; (b) the mean of
#   the values from the stimuli that yield the feature (long square, short square, ramp).
#   (2) The membrane time constant is not defined. IPFX's own, an exponential fit to the onset of
#   the hyperpolarizing long squares averaged over sweeps, is the package standard. (3) Resting
#   potential is (a) the first-minute sweep before bias current (Patch clamp recording) or (b) the
#   mean baseline of the sweeps ("combined_baseline"). A claim touched by one of these runs each
#   reading.
# KW (STAR Methods, Morphoelectric feature comparisons; ephys_statistics.ipynb). Per feature a
#   Kruskal-Wallis test over the groups; Benjamini-Hochberg across all features of the set (the
#   electrophysiology features listed in ephys_feature_map.csv; dendrite and axon sets apart); for
#   features with q < 0.05, Dunn's pairwise tests with Benjamini-Hochberg over the pairs of that
#   feature. The code runs it on unimputed values, cells pooled over donors, lobes and paradigms.
# ETA (STAR Methods, Effect size). eta2 = (H - k + 1)/(N - k) from the Kruskal-Wallis H. Chirp peak
#   and peak impedance left out; missing values imputed within subclass by KNN (up to 100
#   neighbours). The features ranked include normalized depth from pia. The code takes k and N once,
#   from the last feature, which equals the Methods' formula when values are imputed.
# RF (STAR Methods, Random forest classifier; ephys_classifiers.ipynb). Imputed features plus depth
#   from pia, the one von Economo neuron removed, types with at least 4 cells (across layers) or 3
#   (within a layer), 80/20 stratified split, z-scored on the training set, class-balanced random
#   forest, grid search (n_estimators 50/100/150, max_depth 5/10/15, min_samples_split 2/5/10,
#   min_samples_leaf 1/2/4) with 3-fold stratified CV, all seeds 42, refit on weighted F1 (code).
#   Open detail: the code makes one version stratified by type and one by type and paradigm, and the
#   paper does not say which is shown. Both are readings.
# DEPTH (STAR Methods, Feature x depth regression; Figure S8 legend; me_interaction.ipynb). Type II
#   two-way ANOVA, feature ~ group * normalized depth from pia; Benjamini-Hochberg over the p-values
#   of all terms and features of the modality (code; the Methods say only that p-values were
#   corrected). Within group, OLS with HC3 errors, robust F-test, BH over features per group,
#   Pearson r.
# DP (STAR Methods, Discriminability; dprime/). Per pair of supertypes a balanced random forest,
#   3-fold cross-validated probabilities, d' = sqrt(2) * z(ROC AUC), absolute value, averaged over
#   pairs. The Methods and Results take supertypes with at least 3 cells; the code keeps only those
#   with more than 3. The Methods' rule is the main result, the code's a variant.
# SPECIES (STAR Methods, Cross species; cross_species/). Human temporal cortex, macaque temporal
#   cortex, mouse TEa; Kruskal-Wallis across species within L5 IT and within L5 ET, BH across
#   features within each subclass (Methods), Dunn with BH. The code applies one BH across features
#   and both subclasses together; that is a variant.
schema_version: 2
paper: doi:10.1016/j.celrep.2026.118269
claims:
E
```

```
data/human/spatial/20250624/20250624_isodepths.csv
data/macaque/average_cortical_layers/20250314/macaque_average_layers.json
data/macaque/electrophysiology/20260908/ephys_features.csv
data/macaque/metadata/20260722/macaque_metadata.csv
data/macaque/morphology/dendrite/20260722/AlignedHistogram.csv
data/macaque/morphology/dendrite/20260722/AlignedSomaDepths.csv
data/macaque/morphology/dendrite/20260722/RawFeatureWide.csv
data/macaque/slice_surface_depth/20260921/cell_depth_from_cut_surface.csv
data/macaque/soma_depth/20260827/macaque_soma_depths.csv
data/mouse/electrophysiology/20260908/ephys_features.csv
data/mouse/metadata/20260826/mouse_metadata.csv
data/mouse/morphology/dendrite/20260826/AlignedHistogram.csv
data/mouse/morphology/dendrite/20260826/AlignedHistogram_inclusive.csv
data/mouse/morphology/dendrite/20260826/AlignedSomaDepths.csv
data/mouse/morphology/dendrite/20260826/AlignedSomaDepths_inclusive.csv
data/mouse/morphology/dendrite/20260826/RawFeatureWide.csv
data/mouse/morphology/dendrite/20260826/RawFeatureWide_inclusive.csv
data/mouse/slice_surface_depth/20260921/cell_depth_from_cut_surface.csv
Tue Nov 10 13:34:56 2026 -0800
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import yaml,sys,os
T=os.environ.get('TMPDIR','/tmp/claude-1001')
C=[]
GH="GitHub AllenInstitute/human_patchseq_excitatory, commit a80766e28a480cd151761df6d50de6663987419d"
BIL="Brain Image Library doi:10.35077/g.1223 (reconstructions); the paper's computed morphology features are in "+GH
SEA="Allen Brain Map SEA-AD human MTG reference taxonomy (https://brain-map.org/consortia/sea-ad/human-mtg-10x-sea-ad), as the STAR Methods give it; the paper gives no version"
ISO=GH+", data/human/spatial (isodepths; also Table S3)"
def ex(q,v,t=None,u=None):
    d=dict(quantity=q,value=v,tolerance=round(abs(v)*.1,6) if t is None else t)
    if u:d['unit']=u
    return d
def st(test,p,about=None,rel=None,stat=None,corr=None,n=None):
    d={}
    if about:d['about']=about
    d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def c(id,statement,source,quote=None,inferred=None,statistics=None,data=None,where=None,dep=None,expected=None,criterion=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if statistics:d['statistics']=statistics
    if data:d['data']=data
    if where:d['where']=where
    if dep:d['depends_on']=dep
    if expected:d['expected']=expected
    if criterion:d['criterion']=criterion
    C.append(d)
L='with_labels';I='with_inputs';X='elsewhere';F='FDR (Benjamini-Hochberg)';KW='Kruskal-Wallis'
R1='Results, A patch-seq resource spanning human glutamatergic diversity, paragraph '
R2='Results, Morphoelectric features distinguish transcriptomic subclasses, paragraph '
RS='Results, Supertype discriminability varies across subclasses, paragraph 1'
RL2='Results, L2-enriched IT supertypes differ in dendritic complexity and intrinsic excitability, paragraph '
RL3='Results, L3-enriched IT supertypes exhibit depth-associated diversity, paragraph '
R23='Results, L2- and L3-enriched IT supertypes exhibit distinct morphoelectric organization, paragraph '
R4='Results, L4 IT supertypes exhibit diverse AP kinetics, paragraph '
R5='Results, L5 neurons have diverse IT, ET, and high-excitability NP phenotypes, paragraph '
R6='Results, L6 neurons exhibit diverse morphologies and distinct subthreshold membrane properties, paragraph '
R7='Results, Cross-species differences reveal distinct patterns in L5 IT and ET subclasses, paragraph '
fig=lambda f:f'(p read from Figure {f})'

# --- resource
c('fig1c-supertype-coverage','The electrophysiology and morphology data cover 39 of the 42 glutamatergic supertypes, with 728 neurons having transcriptome and electrophysiology, 45 transcriptome and morphology, and 316 all three.',
 R1+'1; Figure 1C','E and M data covered 39 of 42 glutamatergic supertypes, including 728 neurons with transcriptomic and electrophysiological data, 45 with transcriptomic and morphological data, and 316 neurons characterized across all three modalities',
 data=L,expected=[ex('supertypes covered',39,0),ex('neurons with transcriptome and electrophysiology only',728),ex('neurons with transcriptome and morphology only',45),ex('neurons with all three modalities',316)],
 criterion='Count neurons per modality and the supertypes they cover, with supertypes from Table S1 or human_metadata.csv. The electrophysiology side, 728 + 316 = 1044 neurons (the N of Figure 2B), is what the electrophysiology deposit can show; morphology counts come from the labels. Whether the 23 L5 ET(ME) cells, which have no transcriptome, are inside 1044 is not said; both counts are given. Reproduced when all four values are within tolerance; partially reproduced when the coverage is 39 but a count is not within tolerance.')
c('fig1d-lobes','Most neurons were sampled from the temporal lobe (71%) and the frontal lobe (17%).',R1+'1; Figure 1D','Neurons were predominantly sampled from temporal (71%) and frontal (17%) lobes',data=L,
 expected=[ex('share from temporal lobe',71,7.1,'%'),ex('share from frontal lobe',17,1.7,'%')],
 criterion='Share of neurons per lobe (metadata column lobe). The denominator is not stated. Readings are (a) the 1504 sampled neurons with a transcriptome, as paradigm_ratios.ipynb selects for its counts by lobe, and (b) the neurons with electrophysiology or morphology of Figure 1C.')
c('res-acute-culture','Most neurons (87%) came from acute slices and 13% from slice cultures.',R1+'1','Most neurons (87%) were collected from acute ex vivo slices, while 13% were collected from ex vivo brain slice cultures',data=L,
 expected=[ex('share from acute slices',87,8.7,'%'),ex('share from slice cultures',13,1.3,'%')],
 criterion='Share of neurons per recording paradigm (metadata column paradigm). The denominator is not stated, so the readings are those of fig1d-lobes.')
c('figs3-subclass-drives-ephys','For most electrophysiological features, transcriptomic subclass explains more variance (partial eta2) than recording paradigm, cortical lobe, medical condition or contributing laboratory.',
 R1+'1; Figure S3; STAR Methods, Electrophysiology feature generation and analysis','Two-way ANOVAs found electrophysiological variation was primarily driven by transcriptomic subclass identity, which exhibited larger partial η2 values than recording paradigm, lobe, medical condition or contributing laboratory for most features',
 data=L,criterion='Per FEAT feature and per factor (paradigm, medical condition, lobe, laboratory), a two-way ANOVA with the factor, subclass and their interaction, and partial eta2 of each term (STAR Methods). Reproduced when, for each of the four factors, subclass has the larger partial eta2 in more than half of the features; partially reproduced when that holds for two or three factors. Figure S3 lists 22 features (no chirp features, no depth). The sum of squares type is not stated and the code is not in the repository, so types II and III are both readings. Figure S3 shows the levels used, namely acute and culture; epilepsy, hydrocephalus, tumor and other; temporal, frontal, parietal and occipital; and four laboratory groups.')
c('res-morphology-no-covariate-effect','Morphological features do not differ significantly across recording paradigm, lobe, medical condition or laboratory.',R1+'1; Table S2','we did not detect significant morphological feature differences across these variables',data=X,where=BIL,
 criterion='A claim of absence. The sentence follows the two-way ANOVAs, but the code tests morphology per subclass with Mann-Whitney (two groups, subclasses with at least 3 cells in each) or Kruskal-Wallis tests (more groups), with BH over all subclass and feature pairs (dendrite_statistics.ipynb). Table S2, which would settle the test, was not supplied, so the code\'s tests are used. Reproduced when no feature has q < 0.05 for any of the four variables.')
# --- subclass
c('fig2a-laminar-distribution','MERFISH shows that the nine glutamatergic subclasses have distinct laminar distributions across cortical depth.',R2+'1; Figure 2A','revealed their laminar distribution and relative densities across cortical depth',data=X,where=ISO,
 criterion='Kernel density of GASTON isodepth per subclass in the one MTG section (STAR Methods, Spatial transcriptomic isodepth calculation). Reproduced when the order of the density peaks from pia to white matter puts L2/3 IT first, then L4 IT, then L5 IT, with L6 IT, L6 CT and L6b deepest (Figure 2A). The bandwidth is a plotting choice.')
c('fig2c-ephys-classifier','A random forest predicts the nine subclasses from electrophysiological features (with depth) with accuracy 0.933 and weighted F1 0.932.',R2+'1; Figure 2C',
 'Models were trained and evaluated on n = 1043, 321, and 282 neurons, achieving accuracies of 0.933, 0.846, and 0.873 and weighted F1 scores of 0.932, 0.836, and 0.854, respectively',data=L,
 expected=[ex('test accuracy, electrophysiology',.933),ex('weighted F1, electrophysiology',.932)],criterion='Method RF across layers (at least 4 cells per subclass), on the electrophysiology features with normalized depth from pia. Reproduced when both values are within tolerance under a reading of RF.')
c('fig2c-morpho-classifier','A random forest predicts subclass from morphological features with accuracy 0.846 and weighted F1 0.836.',R2+'1; Figure 2C','Models were trained and evaluated on n = 1043, 321, and 282 neurons, achieving accuracies of 0.933, 0.846, and 0.873',data=X,where=BIL,
 expected=[ex('test accuracy, morphology',.846),ex('weighted F1, morphology',.836)],criterion='Method RF across layers, dendrite features (morpho_classifiers.ipynb).')
c('fig2c-me-classifier','A random forest predicts subclass from combined morphoelectric features with accuracy 0.873 and weighted F1 0.854.',R2+'1; Figure 2C','Models were trained and evaluated on n = 1043, 321, and 282 neurons, achieving accuracies of 0.933, 0.846, and 0.873',data=I,
 expected=[ex('test accuracy, morphoelectric',.873),ex('weighted F1, morphoelectric',.854)],criterion='Method RF across layers, electrophysiology and dendrite features of the cells with both (morphoelectric_classifiers.ipynb); the morphology comes from the Brain Image Library or the repository tables.')
c('figs5b-same-cells-classifier','With the classifiers restricted to the same 282 neurons, accuracies stay similar across modalities, 0.895 for electrophysiology, 0.807 for morphology and 0.873 combined (81% to 90%).',R2+'1; Figure S5B','Similar prediction accuracies were observed when the classifier was restricted to the same neurons across modalities (81%–90%',data=I,
 expected=[ex('accuracy, electrophysiology, same cells',.895),ex('accuracy, morphology, same cells',.807),ex('accuracy, morphoelectric, same cells',.873)],criterion='Method RF across layers on the neurons with both electrophysiology and dendrite reconstruction (me_filter in the code). The three values were read from Figure S5B. Reproduced when all three are within tolerance.')
c('figs5d-depth-removed-ephys','Removing cortical depth lowers the electrophysiology classifier only slightly, to accuracy 0.876 and weighted F1 0.871.',R2+'3; Figure S5D','removing cortical depth only slightly reduced subclass classification accuracy across modalities by 3%–6%',data=L,dep=['fig2c-ephys-classifier'],
 expected=[ex('accuracy without depth, electrophysiology',.876),ex('weighted F1 without depth, electrophysiology',.871)],criterion='Method RF without normalized depth. The values were read from Figure S5D. Reproduced when both are within tolerance and the accuracy is below the with-depth accuracy by no more than 6.6 percentage points (the reported upper bound widened by 10%).')
c('figs5d-depth-removed-morpho-me','Removing depth also lowers the morphology and morphoelectric classifiers only slightly, to accuracies 0.815 and 0.845.',R2+'3; Figure S5D','removing cortical depth only slightly reduced subclass classification accuracy across modalities by 3%–6%',data=I,dep=['fig2c-me-classifier','fig2c-morpho-classifier'],
 expected=[ex('accuracy without depth, morphology',.815),ex('accuracy without depth, morphoelectric',.845)],criterion='Method RF without the soma depth features. Values read from Figure S5D (the last digit of 0.845 is partly hidden).')
c('fig2d-apical-reach','The apical dendrites of L2/3 IT and L5 ET neurons reach closest to the pia; those of the other subclasses generally end deeper.',R2+'2; Figure 2D; STAR Methods, Apical reach','the apical dendrites of L2/3 IT and L5 ET neurons reached the most superficial positions while other subclasses generally terminated deeper in cortex',data=X,where=BIL,
 criterion='Per layer-aligned reconstruction, the most superficial apical node; Kruskal-Wallis across subclasses, then Dunn tests with BH (STAR Methods, Apical reach). Reproduced when the omnibus test has p < 0.05 and L2/3 IT and L5 ET have the two most superficial medians; the significant pairs are reported.')
c('figs5c-np-axon','L5/6 NP axons extend further vertically and branch more than those of L2/3 IT and L5 IT neurons, with a distinct depth profile.',R2+'2; Figures 2D and S5C','L5/6 NP neurons stood out among deep-layer subclasses, with greater vertical axonal extent, more branching, and a distinct axon-depth profile compared with L2/3 and L5 IT neurons',
 statistics=[st(KW,3.9e-5,'vertical axon extent across subclasses '+fig('S5C'),corr=F),st(KW,1.4e-4,'number of axon branches across subclasses '+fig('S5C'),corr=F),st(KW,.0015,'axon depth pc 3 across subclasses '+fig('S5C'),corr=F)],data=X,where=BIL,
 criterion='Method KW on the axon features (axon_statistics.ipynb; axons of at least 4.3 mm). Reproduced when L5/6 NP exceeds both L2/3 IT and L5 IT by Dunn q < 0.05 in vertical extent and in number of branches. Figure S5C draws NP against L2/3 IT and L5 IT brackets for extent, and brackets for branches whose ends were hard to read; partially reproduced when the medians are ordered so but a pair is not significant.')
c('fig2e-ephys-top-features','Among electrophysiological features, rheobase has the largest subclass effect size, followed by input resistance and F-I slope.',R2+'3; Figure 2E','Among electrophysiological features, rheobase exhibited the largest subclassdependent effect size',data=L,
 criterion='Method ETA across the nine subclasses. Normalized depth from pia, which Figure 2E ranks first, is not an electrophysiological feature and is set aside. Reproduced when rheobase ranks first; the ranks of input resistance, F-I slope and average spike rate (second to fourth in Figure 2E) are reported.')
c('fig2e-morpho-top-features','The morphological features that best separate subclasses are soma depth and apical dendrite features.',R2+'3; Figure 2E','Morphoelectric features that best distinguish glutamatergic subclasses include soma depth, apical dendrite features, and features related to intrinsic excitability',data=X,where=BIL,
 criterion='Method ETA on the dendrite features. Reproduced when soma aligned distance from pia ranks first and at least eight of the ten largest are apical features or soma depth (all ten are in Figure 2E).')
c('fig2f-l6b-ap','L6b neurons have the greatest spike height and maximum rate of rise but also the longest half-width among subclasses.',R2+'3; Figures 2F and S5E','L6b neurons had the greatest spike height and maximum rate of rise, but also the longest half-width for subclass-averaged single action potentials',
 statistics=[st(KW,8.7e-16,'AP width across subclasses '+fig('S5E'),corr=F)],data=L,criterion='The claim is about subclass-averaged single action potentials. Readings are (a) the averaged waveform per subclass (APs aligned to peak, as electrophysiology_utils.py does) and (b) the subclass median of the per-cell features height, upstroke and width (FEAT). Reproduced when L6b ranks first on all three under a reading; partially reproduced on two. Method KW for AP width is reported.')
c('fig2f-l5et-sag','L5 ET neurons show substantial voltage sag.',R2+'3; Figure 2F','L5 ET neurons had substantial voltage sag, corroborating previous reports',data=L,
 criterion='Sag ratio (FEAT) per subclass. Figure 2F shows L5 ET with the largest sag of the normalized hyperpolarizing responses. Reproduced when L5 ET has the largest median sag ratio of the nine subclasses; partially reproduced when it is among the largest three. KW and Dunn results are reported.')
c('fig2e-rheobase-3-4-fold','L4 IT and L5/6 NP neurons need the least current to fire, and L2/3 IT and L5 ET neurons need on average 3 to 4 times more.',R2+'3; Figure 2E right','L4 IT and L5/6 NP neurons required the least current to initiate AP firing, whereas L2/3 IT and L5 ET ... required, on average, 3- to 4-fold greater current to reach firing threshold',data=L,
 criterion='Rheobase (FEAT) per subclass. Reproduced when L4 IT and L5/6 NP have the two lowest averages and the fold increase of L2/3 IT and L5 ET over them lies in 2.7 to 4.4 (the range 3 to 4 widened by 10% of each bound). Open is how the fold is formed. Readings are means or medians, and the ratio of the pooled groups (L2/3 IT with L5 ET over L4 IT with L5/6 NP) or of each subclass to the pooled low pair. Partially reproduced when the order holds and the fold does not.')
c('fig2f-fastest-firing','L4 IT and L5/6 NP neurons have the fastest AP firing rates.',R2+'3; Figures 2F and S5E','L4 IT and L5/6 NP subclasses exhibited the fastest AP firing rates',
 statistics=[st(KW,2.6e-76,'average spike rate across subclasses '+fig('S5E'),corr=F)],data=L,criterion='Average firing rate on the rheobase + 40 pA sweep, method KW across subclasses. Reproduced when L4 IT and L5/6 NP have the two highest medians and each exceeds L2/3 IT and L5 IT with Dunn q < 0.05 (Figure S5E).')
c('figs5e-np-accommodation','L5/6 NP neurons show spike-frequency accommodation, a gradual slowing of firing.',R2+'3; Figure S5E','L5/6 NP also exhibiting spike-frequency accommodation, characterized by a gradual slowing of firing rate over time',
 statistics=[st(KW,5.9e-28,'ISI adaptation ratio across subclasses '+fig('S5E'),corr=F)],data=L,
 criterion='The paper names no measure for "gradual" slowing. Figure S5E shows the ISI adaptation ratio, on which L5/6 NP is among the lowest, near 1. Readings are (a) the adaptation index (FEAT, "adaptation mean") above 0 in L5/6 NP cells (one-sample Wilcoxon test, p < 0.05), and (b) an ISI adaptation ratio that shows later intervals longer than earlier ones, with a lower value than L2/3 IT and L4 IT by Dunn q < 0.05, read as slowing that is gradual where others slow abruptly. The one-sample test is the reader\'s standard choice, not the paper\'s. Reproduced when both hold; partially when one does.')
c('fig2f-l6it-slowest','L6 IT neurons have the slowest firing rates.',R2+'3; Figures 2F and S5E','L6 IT had the slowest firing rates, despite some exhibiting a burst at the onset of AP firing',
 statistics=[st(KW,2.6e-76,'average spike rate across subclasses '+fig('S5E'),corr=F)],data=L,criterion='Readings are (a) the F-I curves of Figure 2F, mean rate per 20 pA bin of current above rheobase over cells, bins with at least 5 cells (electrophysiology_utils.py), and (b) the median average spike rate at rheobase + 40 pA. In Figure S5E L5 ET (n = 4) lies at or below L6 IT under (b). Reproduced when L6 IT is the lowest under a reading. The bursts of some cells are reported (initial firing frequency), not judged.')
c('figs5f-k-currents-subclass','Nucleated-patch potassium currents differ between subclasses, with overlap; total current is larger in L5 IT than L2 IT, and A-type current is larger in L4 IT than in L2 IT, L3 IT and L6 CT and larger in L5 IT than L2 IT.',R2+'3; Figure S5F','Potassium current measurements obtained from perisomatic voltage-clamp recordings, on a subset of neurons, revealed subclass-dependent differences in current composition, but within-subclass variability and substantial overlap between groups',
 statistics=[st("Dunn's post hoc test",.05,'pairs starred in Figure S5F (total current, L2 IT against L5 IT; A-type current, L4 IT against L2 IT, L3 IT and L6 CT, and L5 IT against L2 IT)','<',corr=F)],data=L,
 criterion='Voltage clamp of nucleated patches (STAR Methods, Patch clamp recording). Total current from -90 mV steps, delayed rectifier current after the -20 mV prepulse, A-type current by subtraction, at the +70 mV step, leak subtracted, divided by the nucleated patch surface area. Kruskal-Wallis over the groups of Figure S5F (L2 and L3 IT apart), then Dunn with BH, as the legend of Figure 4G states for the same measure. Open are the time at which each current is read (peak, or for the delayed rectifier the end of the 1 s step) and the scope of the FDR; both times are readings. Reproduced when at least three of the five starred pairs have q < 0.05 in the stated direction; partially when any does. The areas were measured on images; without them the currents cannot be normalized as the paper does.')
c('fig2e-passive-subclass','Input resistance and membrane time constant also distinguish the subclasses.',R2+'3; Figures 2E and 2F','Additional differences in passive electrophysiological properties such as input resistance and the membrane time constant also distinguished subclasses',data=L,
 criterion='Method KW across subclasses. Reproduced when both features have q < 0.05 and are among the ten largest ETA values (Figure 2E). The time constant has the open definition of FEAT.')
# --- dprime
c('figs5g-l4-discriminability-ephys','Within subclasses, L4 IT supertypes are the most discriminable by electrophysiology (mean d\').',RS+'; Figure S5G','L4 IT supertypes were the most discriminable within a subclass using electrophysiological, morphological, and ME features',data=L,
 criterion='Method DP on the electrophysiology features. Reproduced when L4 IT has the highest mean d\' among subclasses with at least two eligible supertypes.')
c('figs5g-l4-discriminability-m-me','L4 IT supertypes are also the most discriminable by morphology and by combined features.',RS+'; Figure S5G','L4 IT supertypes were the most discriminable within a subclass using electrophysiological, morphological, and ME features',data=I,
 criterion='Method DP on dendrite features and on the combined features. Reproduced when L4 IT has the highest mean d\' in both.')
c('figs5g-car3-np-ct-discriminability','In electrophysiological space L6 IT Car3 supertypes have high discriminability, L5/6 NP and L6 CT supertypes low.',RS+'; Figure S5G','L6 IT Car3 supertypes also had high discriminability whereas L5/6 NP and L6 CT supertypes had lower discriminability in electrophysiological space',data=L,
 criterion='Method DP, electrophysiology. Reproduced when L6 IT Car3 has a higher mean d\' than both L5/6 NP and L6 CT, and those two have the two lowest means among the subclasses with at least two eligible supertypes; partially when only the first holds.')
c('figs5h-across-l2-l3','L2/3 IT supertypes are more discriminable across L2 and L3 than within either layer.',RS+'; Figures S5G and S5H','Supertypes were more distinguished across L2 and L3 than within layer, indicating that laminar depth was a major source of variation among L2/3 IT neurons',data=L,
 criterion='Method DP, electrophysiology. The mean d\' over all pairs of L2/3 IT supertypes (Figure S5G) against the means within the Layer 2 supertypes (1, 2, 6, 7) and the Layer 3 supertypes (3, 5, 8, 10, 12, 13) (Figure S5H; ttype_layer_dict.json). A second reading compares the between-layer pairs alone. Reproduced when the across value exceeds both within-layer means. Morphology and combined features, which the sentence also covers, need outside data and are variants.')
# --- L2
c('fig3a-l23-bimodal','L2/3 IT neurons have a bimodal laminar distribution in MERFISH, the superficial peak being the L2-enriched supertypes L2/3 IT_1, _6 and _7.',RL2+'2; Figures 2A, 3A and S6A','MERFISH spatial transcriptomic data showed a bimodal laminar L2/3 IT distribution',data=X,where=ISO,
 criterion='Kernel density of isodepth for L2/3 IT cells and for each supertype. Reproduced when the L2/3 IT density has two modes and the modes of supertypes 1, 6 and 7 lie at the superficial one.')
c('fig3e-l2it6-dendrites','L2 IT_6 neurons have more dendritic branches and greater total dendritic length than L2 IT_1.',RL2+'3; Figures 3D, 3E and S6B','L2 IT_6 neurons had more dendritic branches and total length than L2 IT_1',
 statistics=[st(KW,2.7e-6,'basal total length across L2 supertypes '+fig('S6B'),corr=F,n='34, 41, 4 and 13 neurons'),st(KW,7.6e-5,'number of basal branches '+fig('S6B'),corr=F),st(KW,2.7e-5,'total apical length '+fig('S6B'),corr=F)],data=X,where=BIL,
 criterion='Method KW on dendrite features among the Layer 2 supertypes. Reproduced when L2 IT_6 exceeds L2 IT_1 by Dunn q < 0.05 in basal total length, number of basal branches and total apical length.')
c('fig3g-l2it1-2-excitability','L2 IT_1 and L2 IT_2 have higher input resistance, lower rheobase and steeper F-I slope than the other L2-enriched supertypes.',RL2+'3; Figures 3F, 3G and S6B','L2 IT_1 and L2 IT_2 showed higher input resistance, lower rheobase, and steeper frequency-current (F-I) slope than other L2-enriched types',
 statistics=[st(KW,1.76e-9,'input resistance across L2 supertypes '+fig('S6B'),corr=F,n='94, 106, 4 and 47 neurons'),st(KW,4.63e-9,'F-I slope '+fig('S6B'),corr=F),st(KW,1.29e-8,'rheobase '+fig('S6B'),corr=F)],data=L,
 criterion='Method KW among L2 IT_1, _2, _6 and _7. Reproduced when all three features have q < 0.05, and L2 IT_1 and L2 IT_2 each differ from L2 IT_6 by Dunn q < 0.05 in the stated directions; partially when the medians are so ordered for all three features but not every pair is significant. L2 IT_7 has 4 cells; its comparisons are reported.')
c('figs6c-l2-classifier-ephys','L2-enriched supertypes are classified from electrophysiology with modest accuracy (62%).',RL2+'3; Figure S6C','Morphoelectric differences were sufficient to classify L2-enriched supertypes with modest accuracy using random forest (62%, 79%, and 40% accuracy for E, M, and ME features, respectively',data=L,
 expected=[ex('accuracy, L2 supertypes, electrophysiology',.62)],criterion='Method RF within Layer 2, at least 3 cells per supertype (Figure S6C gives 0.615 on 260 cells).')
c('figs6c-l2-classifier-m-me','L2-enriched supertypes are classified with 79% accuracy from morphology and 40% from combined features.',RL2+'3; Figure S6C','classify L2-enriched supertypes with modest accuracy using random forest (62%, 79%, and 40% accuracy for E, M, and ME features, respectively',data=I,
 expected=[ex('accuracy, L2 supertypes, morphology',.79),ex('accuracy, L2 supertypes, morphoelectric',.40)],criterion='Method RF within Layer 2, at least 3 cells per supertype.')
# --- L3
c('fig3i-l3-gradient','L3 supertypes form a depth-ordered gradient in the integrated transcriptomic UMAP, from upper L3 supertypes to L4 IT neurons.',RL3+'1; Figure 3I','L3 supertypes formed a depth-ordered gradient from upper L3 supertypes to L4 IT neurons',data=X,where='NEMO dat-ewxo56a (patch-seq transcriptomes), with the SEA-AD human MTG reference',
 criterion='Judged by eye in the paper, with no measure. In the Seurat-integrated UMAP (STAR Methods, Reference dataset and patch-seq transcriptome integration), reproduced when the supertype centroids of L3 IT_8, 10, 12, then 13, 5, 3 come successively nearer the L4 IT centroid, by a rank correlation between MERFISH depth order and distance to L4 IT that is negative with p < 0.05. This measure is the reader\'s, as the paper gives none.')
c('fig3k-l3-morphology','Soma depth, mean apical branch distance and number of apical outer branches account for much of the morphological variation among L3 supertypes.',RL3+'2; Figures 3J and 3K','Soma depth, mean apical branch distance from soma and outer apical branch number, accounted for much of the morphological variation among L3 IT supertypes',data=X,where=BIL,
 criterion='Method ETA among the Layer 3 supertypes, dendrite features. Reproduced when the three features are among the five with the largest eta2 (first, third and fourth in Figure 3K).')
c('fig3m-l3-ephys-top-features','Among L3 supertypes, AP up/down ratio, rheobase, membrane time constant and sag have the largest electrophysiological effect sizes.',RL3+'2; Figure 3M','with AP upstroke/downstroke ratio, rheobase, membrane time constant, and sag showing the largest effect sizes',data=L,
 criterion='Method ETA among the Layer 3 supertypes. Reproduced when the four features have the four largest eta2 values; partially when at least three do.')
c('fig3m-l3-updown-ratio','AP up/down ratio is higher in L3 IT_3, _5 and _12 and lower in L3 IT_13 and L3 IT_8.',RL3+'2; Figures 3L and 3M','AP up/down ratios were higher in L3 IT_3, 5, and 12 and lower in L3 IT_13 and L3 IT_8',data=L,
 criterion='Median AP up/down ratio per supertype (FEAT). Reproduced when each of L3 IT_3, 5 and 12 is above each of L3 IT_13 and 8 and method KW gives q < 0.05 for the feature among Layer 3 supertypes; partially when only the order of the medians holds.')
c('figs6d-l3-burst','L3 IT_12 and L3 IT_5 have elevated initial instantaneous firing rates, but the differences from other L3 supertypes are not significant.',RL3+'2; Figure S6D','Elevated initial instantaneous firing rates were seen in L3 IT_12 and L3 IT_5 (Figure S6D), suggesting greater burst propensity than many other L3-enriched IT supertypes, although these differences did not reach statistical significance',
 statistics=[st(KW,.018,'initial firing frequency across L3 supertypes '+fig('S6D'),corr=F,n='5, 24, 27, 43, 45 and 9 neurons')],data=L,criterion='Initial instantaneous rate (FEAT), method KW among Layer 3 supertypes. Reproduced when L3 IT_12 and _5 have the two highest medians and no Dunn pair with either has q < 0.05. Figure S6D prints an omnibus p of 0.018, so the absence is judged on the pairs.')
# --- L2 v L3
c('figs8a-morpho-depth-interactions','Of 52 morphological features, 22 have a significant depth by layer interaction between L2- and L3-enriched supertypes, among them mean apical branch distance and basal branch number.',R23+'1; Figure S8A','using a twoway ANOVA, we found 22 of 52 morphological features had significant depth-layer interactions',
 statistics=[st('two-way ANOVA, depth by layer interaction',7.8e-8,'mean apical branch distance '+fig('S8A'),corr=F,n='92 L2 and 50 L3 neurons'),st('two-way ANOVA, depth by layer interaction',.033,'number of basal branches '+fig('S8A'),corr=F,n='92 L2 and 50 L3 neurons')],data=X,where=BIL,
 expected=[ex('features with a significant interaction, of 52',22)],criterion='Method DEPTH with group Layer 2 against Layer 3, interaction q < 0.05, on the raw dendrite features. The 52 features are those of the dendrite table.')
c('figs8a-sag-depth','Sag is the only electrophysiological feature significantly correlated with depth in both L2- and L3-enriched supertypes, increasing with depth.',R23+'1; Figure S8A','Sag was the only electrophysiological feature significantly correlated with depth in both L2- and L3-enriched supertypes, increasing with cortical depth',
 statistics=[st('linear regression on depth, HC3 F-test',6.42e-3,'sag ratio in L2-enriched supertypes '+fig('S8A'),stat='r = 0.26',corr=F,n='213 neurons'),st('linear regression on depth, HC3 F-test',2.21e-4,'sag ratio in L3-enriched supertypes '+fig('S8A'),stat='r = 0.42',corr=F,n='115 neurons')],data=L,
 expected=[ex('Pearson r, sag against depth, L2',.26,.026),ex('Pearson r, sag against depth, L3',.42,.042)],criterion='Method DEPTH, within-layer regressions. Reproduced when sag has q < 0.05 with a positive slope in both layers, both r are within tolerance and no other electrophysiological feature has q < 0.05 in both; partially when sag rises significantly in both but another part fails.')
c('figs8a-rmp-interaction','Resting membrane potential is the only electrophysiological feature with a significant depth by layer interaction; it becomes less hyperpolarized with depth in L2-enriched supertypes but not significantly in L3-enriched ones.',R23+'1; Figure S8A','resting membrane potential (RMP) was the only electrophysiology feature with a significant depth-layer interaction',
 statistics=[st('two-way ANOVA, depth by layer interaction',.0474,'resting membrane potential '+fig('S8A'),corr=F,n='213 L2 and 115 L3 neurons'),st('linear regression on depth, HC3 F-test',3.98e-4,'L2-enriched supertypes '+fig('S8A'),stat='r = 0.36',corr=F),st('linear regression on depth, HC3 F-test',.308,'L3-enriched supertypes '+fig('S8A'),stat='r = 0.21',corr=F)],data=L,
 criterion='Method DEPTH, with the resting potential readings of FEAT. Reproduced when its interaction has q < 0.05 and no other electrophysiological feature does, and the within-layer regression is positive with q < 0.05 in L2 and not significant in L3. Partially reproduced when the interaction and the two regressions hold but another feature is also significant. The interaction FDR over all terms (code) decides; an FDR over interaction terms alone, which the Methods also allow, is shown.')
c('figs8b-l2-l3-morphology','L2-enriched supertypes have less total dendritic length, fewer dendritic branches, smaller dendritic and axonal horizontal extents and more highly branched axons than L3-enriched supertypes.',R23+'2; Figure S8B','L2-enriched supertypes had less total dendritic length, fewer dendritic branches, smaller dendritic, and axonal horizontal extents and interestingly, more highly branched axons than L3-enriched supertypes',
 statistics=[st(KW,3e-26,'basal total length across layers 2 to 6 '+fig('S8B'),corr=F),st(KW,1.7e-29,'number of basal branches '+fig('S8B'),corr=F),st(KW,5.4e-19,'total apical length '+fig('S8B'),corr=F),st(KW,3.3e-25,'number of apical branches '+fig('S8B'),corr=F),st(KW,2.95e-12,'horizontal apical extent '+fig('S8B'),corr=F),st(KW,1.6e-7,'max axon branch order '+fig('S8B'),corr=F),st(KW,3.3e-10,'horizontal axon extent '+fig('S8B'),corr=F)],data=X,where=BIL,
 criterion='Method KW across layers 2 to 6 (Figure S8B; dendrite_statistics and axon_statistics, "Layer x feature"). Reproduced when the Dunn pair Layer 2 against Layer 3 has q < 0.05 in the stated direction for all seven features of Figure S8B listed here; axon branching is judged on max axon branch order, the feature shown.')
c('figs8b-l2-l3-ephys','L2-enriched supertypes have steeper F-I slopes, higher firing rates and less spike-frequency adaptation than L3-enriched supertypes.',R23+'2; Figure S8B','L2-enriched supertypes exhibited steeper F-I slopes, higher firing rates and reduced spikefrequency adaptation relative to L3-enriched supertypes',
 statistics=[st(KW,8.8e-84,'F-I slope across layers 2 to 6 '+fig('S8B'),corr=F,n='229, 125, 264, 244 and 93 neurons'),st(KW,3.3e-72,'average spike rate '+fig('S8B'),corr=F,n='229, 125, 264, 244 and 93 neurons'),st(KW,4.7e-38,'ISI adaptation ratio '+fig('S8B'),corr=F,n='214, 97, 261, 224 and 83 neurons')],data=L,
 criterion='Method KW across layers 2 to 6, cells assigned to the layer of their supertype (ttype_layer_dict.json). Reproduced when the Dunn pair Layer 2 against Layer 3 has q < 0.05 for F-I slope and average spike rate (Layer 2 higher) and ISI adaptation ratio (Layer 2 lower); partially for two of three.')
# --- L4
c('fig4a-l4it2-abundance','L4 IT_2 makes up 75% of the L4 IT cells of the snRNA-seq reference.',R4+'1; Figure 4A','L4 IT_2 was the most abundant supertype, comprising 75% of the L4 IT reference dataset',data=X,where=SEA,
 expected=[ex('L4 IT_2 share of reference L4 IT nuclei',75,7.5,'%')],criterion='Share of L4 IT nuclei in the reference taxonomy labelled L4 IT_2 (Figure 4A prints 0.755).')
c('figs9b-l4it2-axon','L4 IT_2 axons have a stronger bias toward the pia and more bifurcations than L4 IT_4 axons.',R4+'1; Figures 4D and S9B','L4 IT_2 axons exhibiting significantly stronger bias toward pia and more bifurcations',
 statistics=[st(KW,5.5e-4,'vertical axon bias across L4 supertypes '+fig('S9B'),corr=F,n='4, 16, 23 and 8 neurons'),st(KW,.015,'max axon branch order across L4 supertypes '+fig('S9B'),corr=F,n='4, 16, 23 and 8 neurons')],data=X,where=BIL,
 criterion='Method KW on axon features among L4 supertypes. Reproduced when the pair L4 IT_2 against L4 IT_4 has Dunn q < 0.05, L4 IT_2 higher, for vertical axon bias and for bifurcations, shown in Figure S9B as max axon branch order.')
c('fig4e-l4it4-apical','L4 IT_4 neurons have greater apical path and Euclidean distance than other L4 IT supertypes, several reaching L1.',R4+'2; Figures 4D and 4E','Several L4 IT_4 neurons had apical dendrites that reached L1, resulting in greater apical path and Euclidean distance than other L4 IT supertypes',data=X,where=BIL,
 criterion='Method KW on dendrite features among L4 supertypes. The text gives no test. Reproduced when L4 IT_4 has the highest median max apical path distance and max apical euclidean distance and several (at least three) of its cells have an apical node in L1.')
c('fig4e-l4it4-broad-ap','L4 IT_4 neurons have broader APs than the other L4 IT supertypes.',R4+'2; Figures 4E and 4F','L4 IT_4 had broader APs on average relative to other L4 IT supertypes',data=L,
 criterion='AP width (FEAT) per L4 supertype. Reproduced when L4 IT_4 has the greatest mean and median width; method KW among L4 supertypes is reported, as the text names no test here.')
c('fig4e-l4-ap-kinetics-top','The three electrophysiological features that best separate the L4 IT supertypes are all AP kinetics (width, up/down ratio, downstroke).',R4+'2; Figure 4E','the three most discriminating features separating L4 IT supertypes were all related to AP kinetics',data=L,
 criterion='Method ETA among L4 supertypes. Reproduced when AP width, AP up/down ratio and AP downstroke have the three largest eta2 values; partially when two of them are in the top three.')
c('fig4g-l4-k-current','Outward K+ current density at +70 mV is lowest in L4 IT_4 and highest in L4 IT_1; total and A-type currents are significantly lower in L4 IT_4 than in L4 IT_2 and L4 IT_1.',R4+'2; Figures 4G.2 and 4G.3','L4 IT_4 exhibited the lowest peak outward K+ current density, whereas L4 IT_1 exhibited the highest',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",.05,'total K+ current, L4 IT_4 against L4 IT_2 (one star)','<',corr='FDR',n='7 L4 IT_4, 10 L4 IT_2 and 9 L4 IT_1 neurons'),st("Kruskal-Wallis with post hoc Dunn's test",.01,'total K+ current, L4 IT_4 against L4 IT_1 (two stars)','<',corr='FDR'),st("Kruskal-Wallis with post hoc Dunn's test",.05,'A-type current, L4 IT_4 against L4 IT_2 and against L4 IT_1 (one star each)','<',corr='FDR')],data=L,
 criterion='Current densities as in figs5f-k-currents-subclass. Kruskal-Wallis with Dunn\'s post hoc test, FDR-corrected (Figure 4G legend). Total current is read at its peak ("peak outward"). Reproduced when the median peak total density is lowest in L4 IT_4 and highest in L4 IT_1 and L4 IT_4 against L4 IT_1 has q < 0.05; the other starred pairs are reported. Partially when only the order holds.')
c('fig4g-ik-ia-l4it1-2','L4 IT_1 and L4 IT_2 have similar slowly inactivating K+ current, but L4 IT_1 has the most A-type current.',R4+'2; Figure 4G.3','although L4 IT_1 and L4 IT_2 had similar slow inactivating current, L4 IT_1 also had the most rapidly inactivating A-type K+ current',data=L,dep=['fig4g-l4-k-current'],
 criterion='The absence is judged on the paper\'s test, Kruskal-Wallis with FDR-corrected Dunn tests on the delayed rectifier density. Reproduced when L4 IT_1 against L4 IT_2 has q >= 0.05 for that current and L4 IT_1 has the highest median A-type density; not reproduced when the former is significant.')
c('fig4g4-ia-downstroke','A-type K+ current density is associated with the speed of the AP downstroke in L4 IT neurons.',R4+'2; Figure 4G.4','This current was associated with the speed of the AP downstroke',
 statistics=[st('ordinary least-squares linear regression',3.2e-4,fig('4G.4'),stat='r = 0.50 as printed (the legend says R2)')],data=L,dep=['fig4g-l4-k-current'],expected=[ex('R2 of AP downstroke on A-type current',.5)],
 criterion='OLS regression of AP downstroke (FEAT, mV/ms, negative) on A-type density over L4 IT nucleated-patch cells (Figure 4G legend). The panel prints "r=0.50" and the legend calls it R2; the line falls, so 0.50 is read as R2, and |r| is the other reading. Reproduced when the slope is negative (faster downstroke with more current), p < 0.05 and the value is within tolerance under a reading; partially when only the value fails.')
c('fig4g5-kcnd-downstroke','KCND2 and KCND3 expression are each significantly associated with AP downstroke speed across L4 IT neurons.',R4+'2; Figure 4G.5','Expression of both KCND2 and KCND3 was significantly associated with AP downstroke speed',
 statistics=[st('ordinary least-squares linear regression',9.1e-4,'KCND2 '+fig('4G.5'),stat='r = 0.04 as printed (the legend says R2)'),st('ordinary least-squares linear regression',7.9e-7,'KCND3 '+fig('4G.5'),stat='r = 0.09 as printed (the legend says R2)')],data=I,
 expected=[ex('R2, AP downstroke on KCND2',.04,.005),ex('R2, AP downstroke on KCND3',.09,.009)],criterion='OLS regression of AP downstroke on log2(CPM + 1) of each gene over all L4 IT patch-seq neurons (Figure 4G legend); expression from NEMO dat-ewxo56a. The printed values are read as R2, as the legend says. The tolerance for KCND2 is the rounding of the printed value. Reproduced when both slopes are negative with p < 0.05 and both R2 are within tolerance; partially when only the R2 values fail.')
c('figs9d-l4-classifier-ephys','L4 IT supertypes are classified from electrophysiology with accuracy 0.833.',R4+'3; Figure S9D','these morphoelectric differences enabled accurate L4 IT supertypes classification for all modalities (83%–88% accuracy',data=L,
 expected=[ex('accuracy, L4 supertypes, electrophysiology',.833)],criterion='Method RF within Layer 4, at least 3 cells per supertype. The text says L4 IT_3 was excluded for too few cells; Figure S9D shows it in the electrophysiology matrix (4 test cells) and not in the other two, so the run with L4 IT_3 is the main one and the run without it is the other reading.')
c('figs9d-l4-classifier-m-me','L4 IT supertypes are classified with accuracy 0.857 from morphology and 0.875 from combined features.',R4+'3; Figure S9D','these morphoelectric differences enabled accurate L4 IT supertypes classification for all modalities (83%–88% accuracy',data=I,
 expected=[ex('accuracy, L4 supertypes, morphology',.857),ex('accuracy, L4 supertypes, morphoelectric',.875)],criterion='Method RF within Layer 4, at least 3 cells per supertype, which leaves out L4 IT_3. Values read from Figure S9D.')
# --- L5
c('fig5b-l5-abundance','In the reference, L5 IT makes up 85% of layer 5 glutamatergic neurons, L5/6 NP 13.4% and L5 ET 1.6%, and L5 ET_2 is 71% of L5 ET.',R5+'1 and 4; Figure 5B','L5 IT accounted for 85% of reference dataset neurons in layer 5, compared with 13.4% for L5/6 NP and 1.6% for L5 ET ... L5 ET_2 was the predominant supertype (71% of reference dataset L5 ET neurons)',data=X,where=SEA,
 expected=[ex('L5 IT share',85,8.5,'%'),ex('L5/6 NP share',13.4,1.34,'%'),ex('L5 ET share',1.6,.16,'%'),ex('L5 ET_2 share of L5 ET',71,7.1,'%')],criterion='Shares of the reference nuclei of the 13 supertypes assigned to layer 5 (ttype_layer_dict.json).')
c('fig5d-l5-subclass-classifier-ephys','The three layer 5 subclasses are classified from electrophysiology with accuracy 0.944 and weighted F1 0.943.',R5+'2; Figure 5D','achieving accuracies of 0.944, 0.857, and 0.938 and weighted F1 scores of 0.943, 0.828, and 0.934, respectively',data=L,
 expected=[ex('accuracy, L5 subclasses, electrophysiology',.944),ex('weighted F1, L5 subclasses, electrophysiology',.943)],criterion='Method RF within Layer 5 with the subclass as label.')
c('fig5d-l5-subclass-classifier-m-me','The layer 5 subclasses are classified with accuracy 0.857 from morphology and 0.938 from combined features.',R5+'2; Figure 5D','achieving accuracies of 0.944, 0.857, and 0.938 and weighted F1 scores of 0.943, 0.828, and 0.934, respectively',data=I,
 expected=[ex('accuracy, L5 subclasses, morphology',.857),ex('accuracy, L5 subclasses, morphoelectric',.938)],criterion='Method RF within Layer 5 with the subclass as label.')
c('figs10b-l5-supertypes-harder-ephys','Layer 5 supertypes are classified less accurately than subclasses; from electrophysiology the accuracy is 0.585.',R5+'2; Figure S10B','Morphoelectric features distinguished layer 5 subclasses more accurately (86%–94% depending on modality; Figure 5D) than individual supertypes (54%–71%',data=L,dep=['fig5d-l5-subclass-classifier-ephys'],
 expected=[ex('accuracy, L5 supertypes, electrophysiology',.585)],criterion='Method RF within Layer 5 with the supertype as label, at least 3 cells per supertype. Reproduced when the value is within tolerance and below the subclass accuracy; partially when only the order holds.')
c('figs10b-l5-supertypes-harder-m-me','Layer 5 supertypes are classified with accuracy 0.538 from morphology and 0.714 from combined features, below the subclass accuracies.',R5+'2; Figure S10B','than individual supertypes (54%–71%',data=I,dep=['fig5d-l5-subclass-classifier-m-me'],
 expected=[ex('accuracy, L5 supertypes, morphology',.538),ex('accuracy, L5 supertypes, morphoelectric',.714)],criterion='Method RF within Layer 5 with the supertype as label. Values read from Figure S10B.')
c('fig5f-l5-basal-dendrites','Basal branch number and basal total length have the largest morphological effect sizes across layer 5 supertypes.',R5+'2; Figures 5E and 5F','Basal dendrite features displayed the largest morphological differences across layer 5 supertypes, with basal branch number and total length having the largest effect sizes',data=X,where=BIL,
 criterion='Method ETA across Layer 5 supertypes, L5 ET(ME) as its own group, dendrite features. Reproduced when the two features have the two largest eta2 values.')
c('fig5h-l5-firing-features','Firing properties, particularly F-I slope, adaptation and firing rate, contribute most to separating layer 5 supertypes electrophysiologically.',R5+'2; Figures 5G and 5H','The electrophysiological features contributing most to supertype discrimination were associated with neuronal firing properties, particularly the F-I slope, adaptation and firing rate',data=L,
 criterion='Method ETA across Layer 5 supertypes. Reproduced when F-I slope ranks first and adaptation mean, ISI adaptation ratio and average spike rate are all in the top five, as in Figure 5H; partially when F-I slope and one adaptation feature are in the top three.')
c('fig5h-np-excitability','L5/6 NP neurons have some of the highest average spike rates and the steepest F-I slopes among layer 5 neurons.',R5+'3; Figures 5E to 5H','some of the highest average spike rates and the steepest F-I slopes among layer 5 neurons',data=L,
 criterion='Average spike rate and F-I slope (FEAT) by layer 5 subclass, with method KW over the three subclasses (ephys_statistics.ipynb, "Subclasses within Layer 5"). Reproduced when L5/6 NP has the highest median of both and exceeds L5 IT by Dunn q < 0.05 in both; partially when the medians only are so ordered. Values per supertype are reported.')
c('figs10c-np-a-type','In preliminary recordings (n = 2) L5/6 NP neurons have a larger A-type relative to delayed rectifier current than other subclasses.',R5+'3; Figure S10C','Preliminary (n = 2) voltage-clamp recordings in L5/6 NP neurons revealed enhanced A-type potassium current relative to other subclasses',
 statistics=[st(KW,9.35e-3,'A-type over delayed rectifier current ratio across subclasses '+fig('S10C'),corr='FDR',n='2 L5/6 NP neurons')],data=L,criterion='Ratio of A-type to delayed rectifier current per cell (Figure S10C), which needs no surface area; currents as in figs5f-k-currents-subclass. Reproduced when L5/6 NP has the highest median ratio and the Kruskal-Wallis test over the groups of Figure S10C has p < 0.05; partially when only the order holds.')
c('figs10c-np-latency','L5/6 NP neurons have prolonged latencies to the first spike.',R5+'3; Figure S10C','consistent with prolonged spike latencies observed in L5/6 NP neurons',statistics=[st(KW,2.2e-14,'latency across subclasses '+fig('S10C'),corr=F)],data=L,
 criterion='Latency to first AP on the rheobase sweep, method KW across the nine subclasses. Reproduced when L5/6 NP has the highest median and exceeds L2/3 IT, L4 IT and L5 IT by Dunn q < 0.05 (Figure S10C).')
c('figs10d-np-ap-depth','Deeper L5/6 NP neurons have larger and faster APs.',R5+'3; Figure S10D top','L5/6 NP neurons exhibited depth-dependent variation in AP waveform properties, with deeper neurons having larger and faster APs',
 statistics=[st('linear regression on depth, HC3 F-test',2.5e-5,'AP peak, L5/6 NP '+fig('S10D'),stat='r = 0.55',corr=F,n='42 neurons'),st('linear regression on depth, HC3 F-test',5.02e-6,'AP upstroke, L5/6 NP '+fig('S10D'),stat='r = 0.60',corr=F,n='42 neurons'),st('linear regression on depth, HC3 F-test',9.86e-4,'AP height, L5/6 NP '+fig('S10D'),stat='r = 0.51',corr=F,n='42 neurons')],data=L,
 expected=[ex('r, AP peak against depth',.55,.055),ex('r, AP upstroke against depth',.60,.06),ex('r, AP height against depth',.51,.051)],criterion='Method DEPTH within L5/6 NP. Reproduced when all three regressions are positive with q < 0.05 and the r values are within tolerance; partially when the three are significant but an r is outside. The subclass by depth interactions are reported.')
c('fig2e-l5et-signature','L5 ET neurons differ from other layer 5 subclasses by a faster AP and a higher rheobase, with a higher resonance frequency and burst firing.',R5+'4; Figures 2E and 2F','L5 ET neurons were separated by a faster AP, higher rheobase, and characteristic features such as higher resonance frequency and burst firing',data=L,
 criterion='Method KW over the three layer 5 subclasses. AP width is lower and rheobase higher in L5 ET than in L5 IT and L5/6 NP by Dunn q < 0.05 (Figure S5E shows this for width). Resonance is the chirp peak frequency (FEAT), present in fewer than 25% of cells, compared the same way. The paper gives no burst measure; initial firing frequency is reported. Reproduced when width, rheobase and resonance hold; partially when width and rheobase hold.')
c('res-l5et1-et2-no-difference','L5 ET_1 and L5 ET_2 do not differ electrophysiologically.',R5+'4','while L5 ET_1 and _2 were transcriptomically distinct, we did not identify electrophysiological differences between them',data=L,
 criterion='A claim of absence. The Methods give Mann-Whitney U tests for two groups, BH across the feature set. The code compares supertypes within each subclass by Kruskal-Wallis with BH, the same comparison for two groups, shown as a variant. Reproduced when no electrophysiological feature has q < 0.05; not reproduced when any has. The numbers of cells and effect sizes are reported.')
c('figs10e-ven','One insular L5 ET_2 neuron has the morphology of a von Economo neuron, with its axon leaving a basal dendrite more than 70 um from the soma center.',R5+'4; Figure S10E','an insular cortex cell had morphological characteristics of a von Economo neuron (VEN), with a spindle or fusiform-shaped soma, one large primary basal dendrite and an axon originating from the basal dendrite more than 70 μm from the soma center',data=X,where=BIL,
 criterion='On the reconstruction of this cell (specimen 1263702688 in ephys_classifiers.ipynb), the path from soma center to axon origin is over 70 um on a basal dendrite and there is one dominant primary basal dendrite; its label is L5 ET_2.')
c('figs10f-l5it-ephys-heterogeneity','L5 IT_1 and L5 IT_2 have relatively narrow APs; L5 IT_1 has the highest initial firing frequency and L5 IT_2 the highest sustained firing rate.',R5+'5; Figure S10F','L5 IT_1 and L5 IT_2 both exhibited relatively narrow APs, but differed in firing dynamics, with L5 IT_1 showing the highest initial firing frequencies and L5 IT_2 exhibiting the highest sustained firing rates',
 statistics=[st(KW,1.3e-8,'AP width across L5 IT supertypes '+fig('S10F'),corr=F),st(KW,3.9e-4,'initial firing frequency '+fig('S10F'),corr=F),st(KW,3e-7,'average spike rate '+fig('S10F'),corr=F)],data=L,
 criterion='Method KW among L5 IT supertypes. Reproduced when all three features have q < 0.05, L5 IT_1 has the highest median initial frequency, L5 IT_2 the highest median average rate, and the two have the two lowest median widths; "relatively narrow" is also met when both are below the widths of L5 IT_5 and _6. Partially when two of the three parts hold.')
c('figs10f-l5it-morphology','L5 IT_1, _2 and _5 are smaller with sparse dendrites, and L5 IT_3, _6 and _7 branch more extensively.',R5+'5; Figure S10F','L5 IT_1, _2, and _5 were smaller, with sparse dendrites and steep F-I slopes, whereas L5 IT_3, _6, and _7 showed more extensive dendritic branching',
 statistics=[st(KW,7.2e-4,'basal total length across L5 IT supertypes '+fig('S10F'),corr=F),st(KW,6.7e-4,'number of basal branches '+fig('S10F'),corr=F),st(KW,.004,'total apical length, and number of apical branches '+fig('S10F'),corr=F)],data=X,where=BIL,
 criterion='Method KW among L5 IT supertypes. Reproduced when the four features have q < 0.05 and every supertype of the first group has a lower median than every one of the second in all four.')
c('fig5h-l5it-fi-slope','L5 IT_1, _2 and _5 have steeper F-I slopes than L5 IT_3, _6 and _7.',R5+'5; Figure 5H','L5 IT_1, _2, and _5 were smaller, with sparse dendrites and steep F-I slopes',data=L,
 criterion='The text gives no test and does not name the comparison; the contrast with the second group of the sentence is the reading. Median F-I slope per supertype. Reproduced when each of the first group is above each of the second and method KW among L5 IT supertypes gives q < 0.05; partially when only the pooled group medians are ordered so.')
c('figs10d-l5it-depth-morphology','Apical shape and basal arborization of L5 IT neurons vary with cortical depth.',R5+'5; Figure S10D bottom','L5 IT neurons exhibited depth-dependent variation in apical dendritic shape, basal dendritic arborization and AP waveform properties',
 statistics=[st('linear regression on depth, HC3 F-test',8.41e-4,'apical depth pc 1, L5 IT '+fig('S10D'),stat='r = -0.69',corr=F,n='47 neurons'),st('linear regression on depth, HC3 F-test',2.96e-2,'horizontal basal extent, L5 IT '+fig('S10D'),stat='r = 0.47',corr=F,n='47 neurons'),st('linear regression on depth, HC3 F-test',2.04e-2,'max basal branch order, L5 IT '+fig('S10D'),stat='r = 0.48',corr=F,n='47 neurons')],data=X,where=BIL,
 criterion='Method DEPTH within L5 IT. Reproduced when the three regressions have q < 0.05 with the signs of the r values given.')
c('figs10d-l5it-depth-ap','AP waveform properties of L5 IT neurons vary with cortical depth.',R5+'5; Figure S10D','L5 IT neurons exhibited depth-dependent variation in apical dendritic shape, basal dendritic arborization and AP waveform properties',data=L,
 criterion='Method DEPTH within L5 IT on the AP features (peak, height, width, upstroke, downstroke, up/down ratio, threshold, troughs). The paper does not name the property; in Figure S10D the L5 IT regressions of AP peak, upstroke and height are not significant (q 0.769, 0.813 and 0.297), so the statement can rest only on another AP feature. Reproduced when at least one has q < 0.05; all are reported.')
# --- L6
c('fig6a-l6-abundance','In the reference, one supertype dominates each layer 6 subclass (L6 CT_2, L6 IT Car3_3, L6 IT_2 and L6b_6).',R6+'1; Figure 6A','abundance was concentrated in one dominant supertype per subclass (L6 CT_2, L6 IT Car3_3, L6 IT_2, and L6b_6',data=X,where=SEA,
 criterion='Reproduced when the named supertype has the most nuclei of its subclass in the reference taxonomy, for all four.')
c('fig6d-l6-classifier-ephys','Layer 6 subclasses are predicted best from electrophysiology, with accuracy 0.895 and weighted F1 0.888.',R6+'1; Figure 6D','achieving accuracies of 0.895, 0.444, and 0.8 and weighted F1 scores of 0.888, 0.434, and 0.76, respectively',data=L,
 expected=[ex('accuracy, L6 subclasses, electrophysiology',.895),ex('weighted F1, L6 subclasses, electrophysiology',.888)],criterion='Method RF within Layer 6 with the subclass as label. The Results give 86% for the same classifier and the legend 0.895. The matrix of Figure 6D (6, 5, 5 and 1 correct of 6, 6, 5 and 2) gives 17 of 19, or 0.895, so the legend is followed; 0.86 is inside the tolerance.')
c('fig6d-l6-classifier-m-me','Layer 6 subclasses are predicted less reliably from morphology (accuracy 0.444) than from combined features (0.8) or electrophysiology.',R6+'1; Figure 6D','Layer 6 subclasses were most reliably predicted using electrophysiology features (86%) and less reliably using morphological features (44%',data=I,dep=['fig6d-l6-classifier-ephys'],
 expected=[ex('accuracy, L6 subclasses, morphology',.444),ex('accuracy, L6 subclasses, morphoelectric',.8)],criterion='Method RF within Layer 6 with the subclass as label. Reproduced when both values are within tolerance and electrophysiology has the highest accuracy; partially when only the order holds.')
c('fig6f-l6-morphology','Morphological diversity across layer 6 supertypes is driven mostly by apical dendrite distribution and branch complexity.',R6+'2; Figures 6E and 6F','Morphological diversity across layer 6 supertypes was largely driven by apical dendrite distributions and branch complexity',data=X,where=BIL,
 criterion='Method ETA across Layer 6 supertypes. Reproduced when at least eight of the ten largest eta2 values belong to apical features (nine or more in Figure 6F).')
c('res-l6ct-morphology-no-difference','Morphological differences among the L6 CT supertypes are not significant.',R6+'2','Morphological differences among the CT supertypes were not significant, likely reflecting the limited sample size',data=X,where=BIL,
 criterion='A claim of absence. Method KW on dendrite features among the L6 CT supertypes. Reproduced when no feature has q < 0.05.')
c('fig6e-noncanonical-l6','L6 IT Car3 neurons are mostly stellate without a prominent apical dendrite, and some L6 IT neurons have long "tap-root" basal dendrites directed to the white matter, some over 1 mm.',R6+'3; Figures 6E and 6H','L6 IT Car3 neurons lacked a prominent apical dendrite and were stellate in shape ... unusually long basal dendrites that generally extended toward white matter, occasionally exceeding 1 mm in length',data=X,where=BIL,
 criterion='A description by eye. For the second part, reproduced when at least one L6 IT neuron has a basal dendrite of more than 1 mm path length whose tip lies deeper than the soma. For the first, L6 IT Car3 must have the lowest median max apical euclidean distance or total apical length of the layer 6 subclasses; this measure is the reader\'s, as the paper gives none. Partially reproduced when one part holds.')
c('figs11e-l6b-apical','L6b neurons tend to have greater apical dendritic length than the other layer 6 subclasses.',R6+'4; Figure S11E','L6b neurons showed a trend toward greater apical dendritic length compared with other layer 6 subclasses',
 statistics=[st(KW,.018,'total apical length across layer 6 subclasses '+fig('S11E'),corr=F,n='17, 13, 9 and 6 neurons')],data=X,where=BIL,criterion='Method KW over the layer 6 subclasses. Reproduced when L6b has the highest median total apical length; Dunn pairs are reported, as the paper calls it a trend.')
c('figs11d-l6b2-orexin','L6b_2 is the only L6b supertype without enriched orexin receptor type 2 (HCRTR2) expression.',R6+'4; Figure S11D','The unsampled L6b_2 supertype was the only member of its subclass lacking enriched orexin receptor type 2 expression',data=X,where=SEA,
 criterion='Trimmed mean (25% to 75%) of log2(CPM + 1) of HCRTR2 per supertype in the reference (Figure S11D legend). No threshold for "enriched" is given. Reproduced when L6b_2 has the lowest value of the L6b supertypes and lies within the range of the supertypes outside L6b and L6 CT, while the other L6b supertypes lie above it.')
c('fig6f-l6-passive-top','Membrane time constant and input resistance are the most discriminating electrophysiological features across layer 6 supertypes.',R6+'5; Figure 6F','membrane time constant and input resistance were the most discriminating features',data=L,
 criterion='Method ETA across Layer 6 supertypes. Reproduced when the two features have the two largest eta2 values (either order); partially when both are in the top four.')
c('fig6f-l6-passive-types','L6 IT Car3 and some L6b supertypes have the highest membrane time constant and input resistance in layer 6, and L6 CT neurons have shorter time constants.',R6+'5; Figures 6F and S11F','with L6 IT Car3 and select L6b supertypes among the highest values for these properties, whereas L6 CT neurons were distinguished by shorter membrane time constants',
 statistics=[st(KW,4.1e-6,'input resistance across layer 6 subclasses '+fig('S11F'),corr=F,n='28, 29, 24 and 13 neurons')],data=L,criterion='Medians per supertype and method KW over the layer 6 subclasses. Reproduced when L6 IT Car3 exceeds L6 IT, L6 CT and L6b in input resistance by Dunn q < 0.05 (Figure S11F), its median time constant is the highest of the four subclasses, at least one L6b supertype lies in the upper half of the layer 6 supertypes for both features, and L6 CT has the lowest median time constant; partially when the Car3 parts hold.')
c('figs11f-l6it-adaptation','L6 IT neurons have the highest average AP firing adaptation in layer 6.',R6+'5; Figures 6F and S11F','L6 IT supertypes had the highest average AP firing adaptation',
 statistics=[st(KW,.0015,'adaptation mean across layer 6 subclasses '+fig('S11F'),corr=F,n='25, 27, 24 and 12 neurons')],data=L,criterion='Adaptation index ("adaptation mean"), method KW over the layer 6 subclasses. Reproduced when L6 IT has the highest mean and median and exceeds the other three subclasses by Dunn q < 0.05 (Figure S11F); partially when only the order holds. The text cites Figure S11E, which shows apical length; S11F is the panel meant.')
# --- species
SP='the macaque and mouse data are the repository tables data/macaque and data/mouse'
c('fig7b-l5it-basal','Macaque L5 IT neurons have greater basal dendritic length and more basal branches than human ones.',R7+'2; Figure 7B','Macaque L5 IT neurons had greater basal dendritic length and branch number than human neurons',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",.01,'basal total length and number of basal branches, human against macaque (two stars each)','<',corr=F,n='35 human and 10 macaque L5 IT neurons')],data=X,where=BIL+' (human, macaque and mouse tables)',criterion='Method SPECIES on dendrite features within L5 IT. Reproduced when macaque exceeds human by Dunn q < 0.05 in both.')
c('fig7b-l5it-tuft','Mouse L5 IT neurons have more apical outer bifurcations than human and macaque ones.',R7+'2; Figure 7B','mouse L5 IT neurons exhibited greater branching in the distal apical arbor, suggesting greater elaboration of the apical tuft (number of apical outer bifurcations',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",1e-4,'mouse against human (four stars)','<',corr=F,n='11 mouse and 35 human L5 IT neurons'),st("Kruskal-Wallis with post hoc Dunn's test",.05,'mouse against macaque (one star)','<',corr=F)],data=X,where=BIL+' (human, macaque and mouse tables)',criterion='Method SPECIES within L5 IT. Reproduced when mouse exceeds both by Dunn q < 0.05.')
c('fig7c-l5it-l1-reach','Apical dendrites reach layer 1 in 23% of human, 60% of macaque and 100% of mouse L5 IT neurons, all pairs differing significantly.',R7+'2; Figure 7C','apical dendrites reached layer 1 in 23% of human, 60% of macaque, and 100% of mouse L5 IT neurons, with significant differences in all pairwise comparisons',
 statistics=[st("pairwise Fisher's exact tests",.05,'all three species pairs (STAR Methods, Layer 1 apical; values in Table S2)','<',corr=F,n='35 human, 10 macaque and 11 mouse neurons')],data=X,where=BIL+' (human, macaque and mouse tables)',
 expected=[ex('human L5 IT reaching L1',23,2.3,'%'),ex('macaque L5 IT reaching L1',60,6,'%'),ex('mouse L5 IT reaching L1',100,10,'%')],criterion='Per cell, whether the most superficial apical node lies in the layer 1 of its species template; chi-squared test, then pairwise Fisher tests with BH (STAR Methods, Layer 1 apical). Reproduced when the shares are within tolerance and all pairs have q < 0.05; partially when the shares hold only.')
c('fig7d-l5it-l1-length','Among L5 IT neurons that reach layer 1, mouse neurons have more apical dendrite there than human or macaque ones.',R7+'2; Figure 7D','among neurons that reached L1, mouse L5 IT neurons had more apical dendrite in L1 than human or macaque neurons',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",.001,'mouse against human (three stars)','<',corr=F,n='11 mouse and 8 human neurons'),st("Kruskal-Wallis with post hoc Dunn's test",.01,'mouse against macaque (two stars)','<',corr=F,n='11 mouse and 6 macaque neurons')],data=X,where=BIL+' (human, macaque and mouse tables)',criterion='Apical length in layer 1 of the cells that reach it, Kruskal-Wallis and Dunn with BH (STAR Methods, Layer 1 apical). Reproduced when mouse exceeds both by q < 0.05.')
c('fig7e-l5it-rin-sag','Macaque L5 IT neurons have lower input resistance and larger sag than human ones.',R7+'2; Figure 7E','macaque L5 IT neurons exhibiting lower input resistance and larger sag than human neurons, despite similar membrane time constants',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",.001,'input resistance, human against macaque (three stars)','<',corr=F,n='162 human and 37 macaque neurons'),st("Kruskal-Wallis with post hoc Dunn's test",1e-4,'sag ratio, human against macaque (four stars)','<',corr=F,n='162 human and 37 macaque neurons')],data=I,criterion='Method SPECIES on electrophysiology within L5 IT; '+SP+', the human cells are the temporal lobe L5 IT neurons. Reproduced when macaque is lower in input resistance and higher in sag ratio than human by Dunn q < 0.05; partially for one.')
c('fig7e-tau-conserved','Membrane time constants of L5 IT and of L5 ET neurons do not differ across species.',R7+'2 and 4; Figure 7E','membrane time constants remained largely conserved across species despite variation in dendritic architecture and passive membrane properties',data=I,
 criterion='A claim of absence, judged on method SPECIES. Reproduced when the time constant has no significant species difference (Kruskal-Wallis q >= 0.05, or no Dunn pair with q < 0.05) within L5 IT and within L5 ET; Figure 7E shows no bracket for either. The time constant has the open definition of FEAT; '+SP+'.')
c('fig7f-rin-basal-length','In L5 IT neurons input resistance falls with basal dendritic length in all three species, with no species difference.',R7+'2; Figure 7F and its legend','Basal dendritic length significantly predicted input resistance (ANCOVA, p = 2.47 × 10−7); species was not significant after accounting for basal dendritic length (p = 0.31, FDR-corrected)',
 statistics=[st('ANCOVA',2.47e-7,'basal dendritic length'),st('ANCOVA',.31,'species term in the legend; the panel prints the same value as the species by length interaction',corr=F),st('linear regression',1.52e-4,'human',stat='r = -0.60',n='34 neurons'),st('linear regression',.011,'macaque',stat='r = -0.79',n='9 neurons'),st('linear regression',.001,'mouse',stat='r = -0.84',n='11 neurons')],data=I,
 expected=[ex('r, human',-.60,.06),ex('r, macaque',-.79,.079),ex('r, mouse',-.84,.084)],criterion='Input resistance ~ basal length * species with HC3 errors, type II ANOVA, BH over the two subclasses, Pearson r per species (STAR Methods, Input resistance x dendrite length regression; 5_input_resistance_dendrite_length_species_interaction.ipynb). p = 0.31 is the interaction in the panel and Methods and the species term in the legend; both are readings. Reproduced when basal length has p < 0.05, the three r are within tolerance with p < 0.05, and the term under a reading is not significant. Morphology and '+SP+'.')
c('figs12-rin-apical-length','In L5 IT neurons input resistance also falls with apical dendritic length, with no significant species interaction.',R7+'2; Figure S12','input resistance decreased with increasing apical and basal dendritic length, which was conserved across species',
 statistics=[st('two-way ANOVA, species by apical length interaction',.99,'L5 IT '+fig('S12'),corr=F),st('linear regression',1.58e-4,'human '+fig('S12'),stat='r = -0.60',n='34 neurons'),st('linear regression',.047,'macaque '+fig('S12'),stat='r = -0.67',n='9 neurons'),st('linear regression',.316,'mouse '+fig('S12'),stat='r = -0.33',n='11 neurons')],data=I,
 criterion='As fig7f-rin-basal-length with apical length. Reproduced when r is negative in all three species, significant (p < 0.05) in human and macaque, and the interaction has q >= 0.05. The mouse correlation is not significant in the paper.')
c('fig7b-l5et-morphology','Human and macaque L5 ET neurons do not differ in basal or apical dendritic length and both exceed mouse; human ones have the greatest vertical apical and horizontal basal extent.',R7+'3; Figure 7B','Although human L5 ET neurons had the greatest vertical apical and basal horizontal extent, human and macaque L5 ET neurons did not differ significantly in basal or apical dendritic length, and both exceeded mouse neurons',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",.05,'basal and apical total length, human and macaque each against mouse (one star each)','<',corr=F,n='9 human, 14 macaque and 3 mouse neurons')],data=X,where=BIL+' (human, macaque and mouse tables)',criterion='Method SPECIES on dendrite features within L5 ET. Reproduced when human against macaque has Dunn q >= 0.05 for both lengths, both exceed mouse with q < 0.05, and human exceeds both others in the two extents with q < 0.05; partially when the lengths hold.')
c('fig7cd-l5et-l1','All L5 ET neurons of the three species reach layer 1, with no significant difference in apical length within it.',R7+'3; Figures 7C and 7D','all L5 ET neurons reached layer 1 (Figure 7C; Table S2) with no significant difference in apical dendrite length within layer 1',data=X,where=BIL+' (human, macaque and mouse tables)',expected=[ex('L5 ET neurons reaching L1',100,0,'%')],
 criterion='Tests as in fig7c-l5it-l1-reach and fig7d-l5it-l1-length. The absence is judged on the Kruskal-Wallis test, FDR-corrected across subclasses. Reproduced when all reach layer 1 and that test has q >= 0.05.')
c('fig7e-l5et-rin-sag','Human and macaque L5 ET neurons have similar input resistance and sag ratio, and both differ significantly from mouse.',R7+'3; Figure 7E','Human and macaque L5 ET neurons had similar input resistance and sag ratios, both significantly greater than mouse',
 statistics=[st("Kruskal-Wallis with post hoc Dunn's test",1e-4,'input resistance, human against mouse (four stars)','<',corr=F,n='13 human and 8 mouse neurons'),st("Kruskal-Wallis with post hoc Dunn's test",.001,'input resistance, macaque against mouse (three stars)','<',corr=F,n='38 macaque and 8 mouse neurons'),st("Kruskal-Wallis with post hoc Dunn's test",.01,'sag ratio, human against mouse (two stars)','<',corr=F),st("Kruskal-Wallis with post hoc Dunn's test",1e-4,'sag ratio, macaque against mouse (four stars)','<',corr=F)],data=I,
 criterion='Method SPECIES on electrophysiology within L5 ET; '+SP+'. The text says both properties are greater than in mouse, but Figure 7E shows input resistance lower in human and macaque (medians below 50 MOhm) than in mouse (above 100 MOhm); sag is greater. Readings for input resistance are the direction of the figure and that of the sentence. Reproduced when human against macaque has q >= 0.05 for both, sag is greater than in mouse and input resistance differs from mouse in the direction of a reading, all with q < 0.05. The direction found is reported, and a match to the figure alone is recorded as a deviation from the text.')
c('figs12-l5et-rin-length','In L5 ET neurons input resistance is not associated with apical or basal dendritic length in any species, and there is no species by length interaction.',R7+'3; Figure S12','input resistance in L5 ET was not associated with apical or basal length in any species, with no significant species-dendritic length interactions',
 statistics=[st('two-way ANOVA, species by basal length interaction',.85,fig('S12'),corr=F,n='4 human, 9 macaque and 3 mouse neurons'),st('two-way ANOVA, species by apical length interaction',.99,fig('S12'),corr=F,n='4 human, 9 macaque and 3 mouse neurons')],data=I,
 criterion='A claim of absence, tests as in fig7f-rin-basal-length within L5 ET. Reproduced when no species has a correlation with p < 0.05 for either compartment and both interactions have q >= 0.05.')

out=open(T+'/head.txt').read()
import re
out+=yaml.safe_dump(C,sort_keys=False,allow_unicode=True,width=98)
open('claims/dalley-2026.yaml','w').write(out)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('expected' in x for x in C),sum('criterion' in x for x in C))
import collections;print(collections.Counter(x['data'] for x in C))
E
python3 $TMPDIR/build.py; python tools/claims_check.py claims/dalley-2026.yaml paper/10.1016-j.celrep.2026.118269.txt; grep -n "—\|\brather\b" claims/dalley-2026.yaml; awk 'length>100' claims/dalley-2026.yaml | head; sed -n 120,150p claims/dalley-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Five quotes failed because I dropped line-break hyphens; I'll fix those. The other flags are p-values printed only in figures, so I'm checking each against enlarged panels.

**Agent calls Bash**

```bash
cd $TMPDIR; cat >> z.py <<'E'
c(s,38,(.02,.02,.72,.33),'fig/y8a.jpg',4); c(s,38,(.02,.33,.72,.9),'fig/y8b.jpg',3.2)
c(s,41,(.07,.34,.72,.6),'fig/y10d.jpg',4); c(s,41,(.07,.59,.88,.89),'fig/y10f.jpg',3.6)
c(s,36,(.3,.06,.97,.38),'fig/y6b.jpg',3.6); c(s,34,(.1,.17,.92,.34),'fig/y5c.jpg',3.6)
E
python3 -I z.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y8a.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y8b.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y10d.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y10f.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y6b.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y5c.jpg"
}
```

```
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR'];p=T+'/build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r('largest subclassdependent','largest subclass-dependent')
r("'AP up/down ratios were higher in L3 IT_3, 5, and 12 and lower","'up/down ratios were higher in L3 IT_3, 5, and 12 and lower")
r('using a twoway ANOVA','using a two-way ANOVA')
r('reduced spikefrequency adaptation','reduced spike-frequency adaptation')
r("Reproduced when L5/6 NP exceeds both L2/3 IT and L5 IT by Dunn q < 0.05 in vertical extent and in number of branches. Figure S5C draws NP against L2/3 IT and L5 IT brackets for extent, and brackets for branches whose ends were hard to read; partially reproduced when the medians are ordered so but a pair is not significant.",
"Reproduced when L5/6 NP exceeds L2/3 IT and L5 IT in vertical extent and L5 IT in number of branches, each by Dunn q < 0.05, and has a higher median number of branches than L2/3 IT. In Figure S5C the branch number of L5/6 NP is starred against L4 IT and L5 IT, not against L2/3 IT, so that pair is judged on the medians. Partially reproduced when the medians are ordered so but a starred pair is not significant.")
r("The 52 features are those of the dendrite table.'","The paper does not list its 52 features; the code tests every column of the dendrite feature table.'")
open(p,'w').write(s)
h=T+'/head.txt';t=open(h).read()
t=t.replace("""# finds""","")
a="# How \"data\" is set."
assert a in t
t=t.replace(a,"""# Stars in figures. Where a figure gives only stars, p is recorded as a bound with the cut-offs of
# the plotting package the code uses (statannotations; 0.05, 0.01, 0.001, 0.0001). The paper does
# not define its stars.
#
"""+a)
open(h,'w').write(t)
E
python3 $TMPDIR/build.py; python tools/claims_check.py claims/dalley-2026.yaml paper/10.1016-j.celrep.2026.118269.txt | grep -v "VALUE NOT"; python tools/claims_check.py claims/dalley-2026.yaml paper/10.1016-j.celrep.2026.118269.txt | grep -c "VALUE NOT"; grep -nw "—\|rather" claims/dalley-2026.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/dalley-2026.yaml'));ids=[c['id'] for c in d['claims']]
assert len(ids)==len(set(ids))
print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
print([c['id'] for c in d['claims'] for v in [c.get('criterion','')+c['statement']+c['source']] if ': ' in v or '—' in v])
E
git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/dalley-2026.yaml`: 96 claims, and every quote passes the checker. It still exits non-zero because 47 p-values are printed only in figures, so the extracted text lacks them. I confirmed all 47 on the rendered pages: most are printed numbers, a few are bounds read from significance stars.

**Text read**
- I read the version of record (Cell Reports 45, 118269) with full Methods and Figures S1 to S12. Figures 2 to 7 and the main supplementary panels were read as rendered pages.
- I also read the paper's GitHub code at commit `a80766e`. I did not open its data tables or stored notebook outputs.
- From DANDI I saw only the title, description and archive summary. The summary lists 163 files from 59 subjects, against 1504 neurons in the paper; the file header says so.

**Claims**

| | Count |
|---|---|
| Claims | 96 |
| With quotes | 96 |
| With statistics | 37 (81 values) |
| With expected values | 29 |
| With criteria | 96 |
| Testable on the recordings plus cell-type labels (`with_labels`) | 48 |
| Also needing morphology, expression or other species (`with_inputs`) | 16 |
| On other archives' data (`elsewhere`) | 32 |

**Details the paper leaves open, with the readings named**
- **"Combined" spike and passive features:** the long-square value, or the mean across stimuli.
- **Resting potential:** the first-minute sweep, or the mean sweep baseline.
- **Membrane time constant:** not defined anywhere. The standard fit from IPFX, the paper's feature-extraction package, is used and stated as such.
- **Classifier split:** stratified by type, or by type and recording paradigm.
- **ANOVA for Figure S3:** type II or type III; the code is not in the repository.
- **Lobe and acute/culture percentages:** which cells form the denominator.
- **3- to 4-fold rheobase:** means or medians, pooled or per subclass.
- **K⁺ currents:** the time at which each current is read.
- **Spike-frequency accommodation in L5/6 NP:** adaptation index, or ISI adaptation ratio.
- **No measure given:** a few descriptive claims (the L3 gradient, L6 IT Car3 shape, NP accommodation test) use a measure I chose, marked as mine.

**Where the paper disagrees with itself or its code**
- **L5 ET input resistance:** the text says human and macaque exceed mouse; Figure 7E shows the opposite.
- **L6 classifier accuracy:** 86% in the text, 0.895 in the legend. The figure's matrix gives 0.895.
- **Figure 4G:** values are printed as r, but the legend calls them R².
- **Figure 7F, p = 0.31:** the species term in the legend, the interaction in the panel.
- **L4 IT_3:** said to be excluded, but it appears in the electrophysiology matrix.
- **Code against Methods:** the cross-species FDR scope and the d′ minimum cell count differ. The Methods are followed and the code is a variant.

**Missing**
- **Tables S1 to S3** were not supplied. Table S2 would settle the exact test behind "no morphological differences across covariates" and give the exact values for starred pairs. I judged no claim to depend on them entirely, so I went ahead.
- **Code not in the repository:** feature extraction, nucleated-patch analysis, the KCND2/KCND3 regressions and the imputation.

## End of run

67 turns, 8 minutes, $4.42 at API prices, result: success.
