# vered-2026 · claims · run 51945347596

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 paper/*.txt | tail -c 26500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +56800 paper/*.txt | tr '\n' '|' | sed 's/||*/|/g'; echo; cd "$TMPDIR" && mkdir -p sup && cd sup && unzip -qo "$OLDPWD"/paper/*.docx && ls -la word/media; python3 -I -c "
import re;d=open('word/document.xml',encoding='utf8').read();print(set(re.findall(r'https?://[^\"<]*github[^\"<]*',d)))"; grep -o 'https[^"]*github[^"]*' word/_rels/*.rels
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/vered-2026.yaml 2>/dev/null; grep -rl "ds007526\|mds.70348" --include=* . 2>/dev/null | grep -v '^./.git/' | head; for q in "EEG-basedPD-Subtyping" "EEG-Preprocessing-Toolkit" "EEG-based-PD-Subtyping"; do echo "== $q"; curl -sS -m 30 "https://api.github.com/search/repositories?q=$q" | head -c 1500; done; curl -sS -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13518290/fullTextXML" | grep -o '[^"]*github[^"<]*' | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/code" && cd "$TMPDIR/code" || exit
timeout 50 git clone -q --depth 1 https://github.com/DanielVered/EEG-based-PD-Subtyping.git a &
timeout 50 git clone -q --depth 1 https://github.com/RonMon1994/EEG-Preprocessing-Toolkit.git b &
wait
for r in a b; do echo "== $r"; [ -d $r ] && git -C $r remote -v | head -1 && git -C $r log -1 --format='%H %cd' && git -C $r ls-files | head -120 && git -C $r ls-files -z | (cd $r; xargs -0 wc -c | tail -80); done
```

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/sup" && unzip -qo paper/*.docx -d "$TMPDIR/sup" && ls -la "$TMPDIR/sup/word/media"
```

```
== a
origin	https://github.com/DanielVered/EEG-based-PD-Subtyping.git (fetch)
e8c6780629c56360123ce0f0dc44e7af41780667 Sun May 3 10:06:14 2026 +0300
.gitattributes
ClusteringUtilz.py
EEG Data/EEGFeatures.csv
EEG Data/EEGFeaturesParameters.txt
EEGLABIO.py
FeatureExtraction.py
LICENSE
Models/DBSCAN_clusters.csv
Models/GMM_clusters.csv
Models/Kmeans_clusters.csv
Models/UMAP_DBSCAN.pkl
Models/UMAP_GMM.pkl
Models/UMAP_KMeans.pkl
README.md
Resting State - Classic - DBSCAN.ipynb
Resting State - Classic - GMM.ipynb
Resting State - Classic - KMeans.ipynb
[... 49 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; cat README.md requirements.txt "EEG Data/EEGFeaturesParameters.txt" EEGLABIO.py; head -1 "EEG Data/EEGFeatures.csv" | head -c 1500; echo; head -1 Models/Kmeans_clusters.csv
python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*.ipynb')):
    print('#####',f)
    for c in json.load(open(f))['cells']: print('--',c['cell_type']);print(''.join(c['source']))
E
```

```
<persisted-output>
Output too large (37.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e865cc1-8d22-4421-a64c-8f5e1c343c49/tool-results/bumnc2jbg.txt

Preview (first 2KB):
# EEG-based PD Subtyping

This repository implements a **data-driven EEG-based clustering framework** for identifying
**robust neurophysiological subtypes of Parkinson’s disease (PD)** across **resting-state and active walking conditions**.

The project accompanies the manuscript:

> **EEG-Based Clustering Reveals Robust Neurophysiological Subtypes in Parkinson’s Disease**  
> Daniel Vered et al.

---

## Scientific motivation

Clinical subtyping of Parkinson’s disease is typically based on behavioral rating scales
(e.g., MDS-UPDRS), which are subjective, unstable over time, and weakly linked to underlying
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; head -c 29000 ClusteringUtilz.py
```

```
import os
import mne
import scipy
import random
import joblib
import numpy as np
import pandas as pd
from tqdm import tqdm
import seaborn as sns
import umap.umap_ as umap
import matplotlib.pyplot as plt
from itertools import combinations

from sklearn.impute import SimpleImputer
from sklearn.mixture import GaussianMixture
from sklearn.model_selection import train_test_split, KFold, LeaveOneOut, BaseCrossValidator
from sklearn.base import clone
from sklearn.metrics import (
    calinski_harabasz_score, 
    davies_bouldin_score, 
[... 639 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; tail -c +29001 ClusteringUtilz.py
```

```
lower = np.concatenate([vals - se, [vals[0] - se[0]]])
                upper = np.concatenate([vals + se, [vals[0] + se[0]]])
                ax.fill_between(angles, lower, upper, alpha=0.15)
        
        ax.legend(loc="upper left", bbox_to_anchor=(1.05, 1.05), title="Cluster")
        ax.set_theta_offset(spin)
        ax.set_theta_direction(-1)
        ax.set_title(title, pad=16, fontsize=14, loc='center')
        plt.show()

    @staticmethod
    def plot_multiple_features(features: pd.DataFrame, clusters: pd.DataFrame, raw_feature_names: list[str], disp_feature_names: list[str] = None, 
                    xlabel: str = 'Feature Name', ylabel: str = 'Value', cluster_name: str = 'K-Means', title: str = 'Feature Values', 
                    plot_type: str = 'line', ylim = None, group_col: str = 'clusterID'):
        """
        A general function to plot inter-group differences of several features, between behavioral conditions.
        :param features: a dataframe with the feature values for each subject.
        :param clusters: a dataframe with the cluster assignment for each subject.
        :param raw_feature_names: a list of feature names corresponding to colums in features.
        :param disp_feature_names: a list of feature names for display in the figure, corresponding to raw_feature_names.
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; grep -n "def \|^class " FeatureExtraction.py; head -c 27000 FeatureExtraction.py
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/b"; cat README.md src/main.m src/process_files.m src/remove_chans.m src/perform_ica.m src/flag_and_remove_artifacts.m
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e865cc1-8d22-4421-a64c-8f5e1c343c49/tool-results/bapkn2f2v.txt

Preview (first 2KB):
21:class FEUtilz:
61:    def build_feature_df(electrodes: list[str], feature_name: str, feature_category: str, values) -> pd.DataFrame:
78:    def average_epochs(epochs_data: np.ndarray) -> np.ndarray:
87:    def slice_epochs_2d(epochs_data: np.ndarray, sampling_rate: int, start_time: int, end_time: int, time_offset: int, electrodes_map: list[str] = None
124:    def slice_epochs_3d(epochs_data: np.ndarray, sampling_rate: int, start_time: int, end_time: int, time_offset: int, electrodes_map: list[str] = None
161:    def electrode_name_translate(electrode_names: list[str], electrodes_map: list) -> list[int]:
182:    def baseline_correct(epochs_data: np.ndarray, sampling_rate: int, time_offset: int) -> np.ndarray:
196:    def convert_electrode_names(electrodes_map: list[str]):
206:    def normalize(feature_table: pd.DataFrame):
219:    def store_table(table: pd.DataFrame, file_name: str, results_dir: str = RES_DIR):
231:    def get_feature_matrix(feature_table: pd.DataFrame, normalize: bool = False, agg_regions: bool = False
281:    def is_healthy(feature_table: pd.DataFrame):
289:    def store_params_per_category(obj, category: str, params: dict):
302:    def get_regions(feature_table: pd.DataFrame):
310:class ERPAnalysis:
311:    def __init__(self, sampling_rate: int, time_windows: dict[str: tuple[int]], electrodes: dict[str, list[str]], components_signs: dict[str: bool]
[... 8 more lines not kept]
```

```
# EEG-Preprocessing-Toolkit

## Overview
This repository is dedicated to a comprehensive suite of MATLAB scripts designed for the advanced preprocessing and analysis of EEG data using the EEGLAB software. It was developed through a collaborative effort with key contributions from Dr. Inbal Maidan and Dr. Zoya Katzir, leveraging their expertise to enhance the functionality and application scope of EEG analysis in both clinical and research settings.

The primary aim of this project is to provide researchers and clinicians with robust tools for cleaning, artifact removal, and epoch extraction specifically tailored for EEG datasets. By focusing on the needs associated with different experimental conditions, such as GO and NOGO tasks, the pipeline ensures that users can efficiently prepare data for detailed neuroscientific analysis and interpretation.

Key aspects of this collaboration involve integrating cutting-edge algorithms for signal processing with practical implementations that address common challenges in EEG data management. The scripts are structured to guide users from the initial stages of raw data handling to more complex procedures such as Independent Component Analysis (ICA) and Event-Related Potential (ERP) extraction. This approach not only facilitates a deeper understanding of the underlying neural mechanisms but also enhances the reliability and accuracy of the results obtained from EEG studies.

In partnering with Dr. Maidan and Dr. Katzir, the project taps into a wealth of knowledge and experience in neuroscience, ensuring that the tools developed are both scientifically rigorous and highly applicable in real-world scenarios. The collaboration aims to push the boundaries of what can be achieved with EEG data, driving forward innovations that could influence a wide range of applications from basic research to clinical diagnostics.

## Features
This repository provides a structured and comprehensive set of tools designed to optimize EEG data preproce
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; sed -n '75,400p' README.md | head -120; echo ======; cat "EEG Data/EEGFeaturesParameters.txt"; echo =====; cat EEGLABIO.py; head -1 "EEG Data/EEGFeatures.csv" | head -c 800; echo; head -1 Models/Kmeans_clusters.csv
```

```
- Relative power in canonical bands including Theta (4-8Hz), Alpha (8-13Hz), Beta (13-30Hz) and Gamma (30-40Hz).

### Aperiodic features
- Power spectrum parameterization using [**FOOOF**](https://doi.org/10.1038/s41593-020-00744-x)

### Temporal complexity
- **Permutation Entropy (PermEn)**
- **Lempel–Ziv Complexity (LZC)**

All features were:
- Z-score standardized across participants and channels
- Mean-imputed for missing values

---

---

## Dimensionality reduction

Three approaches were evaluated:
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*.ipynb'),key=lambda f:'KMeans' not in f):
    print('#####',f)
    for c in json.load(open(f))['cells']: print('--',c['cell_type']);print(''.join(c['source']))
E
```

```
##### Resting State - Classic - KMeans.ipynb
-- markdown
# Resting State - Classical Features - KMeans Clustering
-- markdown
## 0. Imports & Constants
-- markdown
### Libraries
-- code
import os
import sys
import joblib
import warnings
import numpy as np
import pandas as pd
import seaborn as sns
from tqdm import tqdm
import matplotlib.pyplot as plt


from sklearn.preprocessing import StandardScaler
[... 970 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; grep -n "def \|^class " FeatureExtraction.py | tail -45; sed -n '1,20p;61,86p;206,310p' FeatureExtraction.py
```

```
182:    def baseline_correct(epochs_data: np.ndarray, sampling_rate: int, time_offset: int) -> np.ndarray:
196:    def convert_electrode_names(electrodes_map: list[str]):
206:    def normalize(feature_table: pd.DataFrame):
219:    def store_table(table: pd.DataFrame, file_name: str, results_dir: str = RES_DIR):
231:    def get_feature_matrix(feature_table: pd.DataFrame, normalize: bool = False, agg_regions: bool = False
281:    def is_healthy(feature_table: pd.DataFrame):
289:    def store_params_per_category(obj, category: str, params: dict):
302:    def get_regions(feature_table: pd.DataFrame):
310:class ERPAnalysis:
311:    def __init__(self, sampling_rate: int, time_windows: dict[str: tuple[int]], electrodes: dict[str, list[str]], components_signs: dict[str: bool]
350:    def get_peak_features(self, epochs_data: np.ndarray, electrodes: list[str], is_max: bool
377:    def calc_single_peak(self, epoch_data: np.ndarray, is_max: bool, time_offset: int, component: str) -> np.ndarray:
415:    def get_area_features(self, epochs_data: np.ndarray, electrodes: list[str], feature_category: str
447:    def calc_single_area(self, epoch_data: np.ndarray, time_offset: int, is_max: bool = True, is_diff_wave: bool = False) -> np.ndarray:
478:    def calc_electrodes_difference_wave(epochs_data: np.ndarray, first_electrode: int, second_electrode: int
494:    def get_cond_diff_wave_features(self, subject_data_cache: dict[str: np.ndarray], electrodes_map: dict[str: list[str]]):
555:    def get_ERP_features(self, epochs_data: np.ndarray, electrodes_map: list[str], component: str) -> pd.DataFrame:
593:class ComplexityAnalysis:
594:    def __init__(self, kmax: int, embedding_dim: int, tau: int, normalize: bool = True, calc_std: bool = True, electrodes: list[str] = []):
619:    def _calc_HFD(self, epoch):
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; python3 -I - <<'E'
import re
s=open('FeatureExtraction.py').read().split('\n')
idx=[i for i,l in enumerate(s) if re.match('class ',l)]+[len(s)]
for a,b in zip(idx,idx[1:]):
    t='\n'.join(s[a:b])
    if re.search('fooof|FOOOF|lziv|LZ|perm_entropy|welch|psd',t) and 'class ERP' not in t: print('@@',a,b,len(t)); print(t[:27000])
E
```

```
<persisted-output>
Output too large (33.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e865cc1-8d22-4421-a64c-8f5e1c343c49/tool-results/bx88extsj.txt

Preview (first 2KB):
@@ 592 672 4959
class ComplexityAnalysis:
    def __init__(self, kmax: int, embedding_dim: int, tau: int, normalize: bool = True, calc_std: bool = True, electrodes: list[str] = []):
        """
        Initializing an ComplexityAnalysis object with necessary parameters for computations. Notice that a sampling rate of 250Hz is assumed.
        :param kmax: an integer representing kmax hyperparameter for Higuchi's Fractal Dimension calculation.
        :param embedding_dim: an integer representing the embedding dimension used for Permutation Entropy calculation.
        :param tau: an integer representing the time scale in samples for Permutation Entropy calculation.
        :param normalize: if True, normalizes Lempel-Ziv Complexity values, Default is True.
        :param calc_std: specify whether to calculate the standard deviation (STD) of complexity features, or otherwise only the mean.
        Default is True.
        :param electrodes: the electrode names from which to calculate temporal complexity features.
        """
        # General Parameteres
        self.electrodes = electrodes
        self.calc_std = calc_std
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; sed -n '21,60p;626,672p;673,832p' FeatureExtraction.py
```

```
class FEUtilz:
    
    ELECTRODE_NAME_CONVERSION_MAP = {
        "E1": "F10", "E2": "AF4", "E3": "F2", "E4": "FCz"
        , "E5": "Fp2", "E6": "Fz", "E7": "FC1", "E8": "AFz"
        , "E9": "F1", "E10": "Fp1", "E11": "AF3", "E12": "F3"
        , "E13": "F5", "E14": "FC5", "E15": "FC3", "E16": "C1"
        , "E17": "F9", "E18": "F7", "E19": "FT7", "E20": "C3"
        , "E21": "CP1", "E22": "C5", "E23": "T9", "E24": "T7"
        , "E25": "TP7", "E26": "CP5", "E27": "P5", "E28": "P3"
        , "E29": "TP9", "E30": "P7", "E31": "P1", "E32": "P9"
        , "E33": "PO3", "E34": "Pz", "E35": "O1", "E36": "POz"
        , "E37": "Oz", "E38": "PO4", "E39": "O2", "E40": "P2"
        , "E41": "CP2", "E42": "P4", "E43": "P10", "E44": "P8"
        , "E45": "P6", "E46": "CP6", "E47": "TP10", "E48": "TP8"
        , "E49": "C6", "E50": "C4", "E51": "C2", "E52": "T8"
        , "E53": "FC4", "E54": "FC2", "E55": "T10", "E56": "FT8"
        , "E57": "FC6", "E58": "F8", "E59": "F6", "E60": "F4"
        , "E61": "EOG1", "E62": "EOG2", "E63": "EOG3", "E64": "EOG4"
    }
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; sed -n '1078,1260p' FeatureExtraction.py; which libreoffice inkscape soffice convert unoconv
```

```
Exit code 1
class RestingStateFeatureExtractor(FeatureExtractor):
    def __init__(self, complexity_analyzer: ComplexityAnalysis, frequency_analyzer: FrequencyAnalysis, eeglab_io: EEGLABIO
                 , results_dir: str = RES_DIR):
        """
        Initializing a FeatureExtractor for the analysis of Resting State potentials.
        :param complexity_analyzer: an ComplexityAnalysis object, used to calculate temporal complexity features.
        :param frequency_analyzer: an FrequencyAnalysis object, used to calculate FOOOF features.
        :param eeglab_io: an EEGLABIO object for I\O handling.
        :parma results_dir: a path to the results directory, in which to store the table.
        """
        super().__init__(eeglab_io, results_dir)
        self.complexity_analyzer = complexity_analyzer
        self.frequency_analyzer = frequency_analyzer
        
        assert self.complexity_analyzer.electrodes == self.frequency_analyzer.electrodes
        self.electrodes = self.complexity_analyzer.electrodes
        
        self.sampling_rate = self.frequency_analyzer.sampling_rate
        
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "openneuro\|OPENNEURO" claims/*.yaml | head; ls -t claims | head -3; sed -n '1,60p' claims/alasfour-2024.yaml; sed -n '215,373p' docs/protocol.md | head -c 9000
```

```
claims/dimakopoulos-2022.yaml
claims/holtze-2022.yaml
claims/jackson-2019.yaml
claims/lu-2019.yaml
claims/richardson-2018.yaml
claims/rose-2025.yaml
zynudheen-2026.yaml
zhuang-2025.yaml
zhong-2026.yaml
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/a"; cat requirements.txt; tail -25 README.md
python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*.ipynb')):
    for c in json.load(open(f))['cells']:
        if c['cell_type']=='code' and ''.join(c['source']).strip() in("PD_data.shape","feature_table['FeatureName'].unique()"): print(f,c['outputs'][0]['data']['text/plain'] if c['outputs'] else 'no output')
E
python3 -c "
import numpy as np
from math import *
try:
    from scipy import stats
except ImportError: stats=None; print('no scipy')
def chi(t):
    t=np.array(t,float);e=t.sum(1,keepdims=True)*t.sum(0)/t.sum();c=((t-e)**2/e).sum();d=(t.shape[0]-1)*(t.shape[1]-1);n=t.sum()
    p=stats.chi2.sf(c,d) if stats else exp(-c/2)*(1+c/2) if d==4 else exp(-c/2) if d==2 else erfc(sqrt(c/2))
    return round(c,3),d,round(p,4),round(sqrt(c/n/min(t.shape[0]-1,t.shape[1]-1)),3)
print('km gen',chi([[27,8,6],[30,4,6],[16,13,6]]))
print('km sex',chi([[26,15],[25,15],[21,14]]))
print('gmm gen',chi([[29,10,8],[26,4,6],[18,11,4]]))
print('db gen',chi([[49,22,12],[21,1,4]]), 'with noise',chi([[49,22,12],[21,1,4],[3,2,2]]))
print('t1 sex',chi([[14,16],[72,44]]))
def F(m,s,n):
    m,s,n=map(np.array,(m,s,n));g=(m*n).sum()/n.sum();b=(n*(m-g)**2).sum()/(len(m)-1);w=((n-1)*s**2).sum()/(n.sum()-len(m));f=b/w
    return round(f,2), round(float(stats.f.sf(f,len(m)-1,n.sum()-len(m))),4) if stats else ''
N=[41,40,35]
for k,m,s in [('age',[66.31,67.67,64.14],[9.13,9.14,9.87]),('moca',[24.62,24.7,26.36],[3.02,3.53,2.39]),('ctt1',[69.96,76.8,49.39],[37.11,42.62,18.07]),('ctt2',[115.27,138.36,92.98],[47.79,66.89,33.74]),('s7',[11.16,11.58,15.41],[6.22,7.28,9.29]),('u3',[26.33,26.45,20.94],[13.72,12.29,10.59])]: print(k,F(m,s,N))
M=[30,116]
for k,m,s in [('age',[60.82,65.97],[7.47,9.5]),('moca',[27.44,25.17],[1.96,3.12]),('ctt1',[45.61,65.93],[14.2,36.51]),('ctt2',[84.84,116.14],[29.66,54.5]),('s7',[13.67,12.61],[5.86,7.76])]: print('T1',k,F(m,s,M))
"
```

```
Exit code 1
antropy==0.1.6
EntropyHub==2.0
joblib==1.3.2
matplotlib==3.9.2
mne==1.10.2
numpy==2.2.5
pandas==2.2.3
scikit-learn==1.6.1
scipy==1.14.1
seaborn==0.13.2
tqdm==4.67.1
umap==0.1.1The optimal solution revealed **three robust PD subtypes**:

- **PD-0** – intermediate neurophysiological profile
- **PD-1** – pronounced EEG slowing and reduced signal complexity
- **PD-2** – preserved alpha activity, higher complexity, and better cognition

### Key findings

[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/word/media/image7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import re
s=open('tools/claims_check.py').read()
print(re.findall(r'SAME = \{.*?\}',s,re.S))
E
grep -c . papers/match/openneuro-ds007526.yaml; cat papers/match/openneuro-ds007526.yaml | head -40; grep -n "ds007526" -A12 targets/openneuro.json | head -40; grep -l "openneuro" claims/holtze-2022.yaml && grep -n "^dataset\|^schema\|^paper\|^checks" claims/holtze-2022.yaml claims/zhuang-2025.yaml claims/zhong-2026.yaml
```

```
['SAME = {"−": "-", "–": "-", "—": "-", "‐": "-", "‑": "-", "‘": "\'", "’": "\'", "“": \'"\', "”": \'"\',\n        "\xa0": " ", "\u2009": " ", "\u202f": " "}']
17
# Whether each paper OpenNeuro:ds007526 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds007526
date: '2026-12-26'
papers:
- doi: 10.1002/mds.70348
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OpenNeuro:ds007526 and no other dataset.
3194:   "id": "ds007526",
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
from math import *
def chi(t):
    r=[sum(x) for x in t];c=[sum(x) for x in zip(*t)];n=sum(r)
    s=sum((t[i][j]-r[i]*c[j]/n)**2/(r[i]*c[j]/n) for i in range(len(r)) for j in range(len(c)))
    d=(len(r)-1)*(len(c)-1);p={1:erfc(sqrt(s/2)),2:exp(-s/2),4:exp(-s/2)*(1+s/2)}[d]
    return round(s,3),d,round(p,4),round(sqrt(s/n/min(len(r)-1,len(c)-1)),3)
print('km gen',chi([[27,8,6],[30,4,6],[16,13,6]]),'LRRK2 vs rest',chi([[8,33],[4,36],[13,22]]))
print('km sex',chi([[26,15],[25,15],[21,14]]))
print('gmm gen',chi([[29,10,8],[26,4,6],[18,11,4]]))
print('db gen',chi([[49,22,12],[21,1,4]]), chi([[49,22,12],[21,1,4],[3,2,2]]))
print('t1 sex',chi([[14,16],[72,44]]))
def F(m,s,n):
    N=sum(n);g=sum(a*b for a,b in zip(m,n))/N;b=sum(k*(a-g)**2 for a,k in zip(m,n))/(len(m)-1);d=N-len(m);w=sum((k-1)*x*x for x,k in zip(s,n))/d;f=b/w
    return round(f,2),(round((1+2*f/d)**(-d/2),4) if len(m)==3 else 't=%.2f'%sqrt(f))
N=[41,40,35]
for k,m,s in [('age',[66.31,67.67,64.14],[9.13,9.14,9.87]),('moca',[24.62,24.7,26.36],[3.02,3.53,2.39]),('ctt1',[69.96,76.8,49.39],[37.11,42.62,18.07]),('ctt2',[115.27,138.36,92.98],[47.79,66.89,33.74]),('s7',[11.16,11.58,15.41],[6.22,7.28,9.29]),('u3',[26.33,26.45,20.94],[13.72,12.29,10.59]),('dur',[67.46,56.47,50.77],[47.53,50.41,42.12])]: print(k,F(m,s,N))
for k,m,s in [('age',[60.82,65.97],[7.47,9.5]),('moca',[27.44,25.17],[1.96,3.12]),('ctt1',[45.61,65.93],[14.2,36.51]),('ctt2',[84.84,116.14],[29.66,54.5]),('s7',[13.67,12.61],[5.86,7.76])]: print('T1',k,F(m,s,[30,116]))
"; sed -n '1,60p' claims/zhong-2026.yaml | head -50
```

```
km gen (9.221, 4, 0.0558, 0.199) LRRK2 vs rest (8.29, 2, 0.0158, 0.267)
km sex (0.098, 2, 0.952, 0.029)
gmm gen (5.166, 4, 0.2707, 0.149)
db gen (6.285, 2, 0.0432, 0.24) (7.679, 4, 0.1041, 0.182)
t1 sex (2.336, 1, 0.1264, 0.126)
age (1.34, 0.2661)
moca (3.83, 0.0246)
ctt1 (6.17, 0.0029)
ctt2 (7.15, 0.0012)
s7 (3.48, 0.0343)
u3 (2.38, 0.0972)
dur (1.25, 0.2892)
T1 age (7.59, 't=2.75')
T1 moca (14.37, 't=3.79')
T1 ctt1 (8.91, 't=2.98')
T1 ctt2 (9.16, 't=3.03')
T1 s7 (0.49, 't=0.70')
# Claims for Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunking in Working Memory",
# eLife, doi:10.7554/elife.109538, tested on DANDI:000207.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/vered-2026.yaml <<'EOF'
# Claims for Vered et al. (2026), "Electroencephalography-Based Clustering Reveals Robust
# Neurophysiological Subtypes in Parkinson's Disease", Movement Disorders,
# doi:10.1002/mds.70348, tested on OPENNEURO:ds007526.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read. The version of record as open access JATS from Europe PMC (PMC13518290), in
# paper/10.1002-mds.70348.txt: abstract, Introduction, Methods, Results, Table 1, figure
# legends, Discussion and the text of the supplement (MDS-41-2107-s001.docx: Supplementary
# Clustering analysis, Tables S1 to S11, figure legends). No PDF was supplied, so the main
# figures (1 to 4) were not seen. Of the supplementary figures only Figure S7 was viewed. The
# plotted values of the others are not known here, and the meaning of the asterisks in Figures
# 4 and S8 is known only from their legends.
#
# Code read. Two repositories the paper links, neither cited at a commit.
# - github.com/DanielVered/EEG-based-PD-Subtyping at e8c6780629c56360123ce0f0dc44e7af41780667.
#   Read in full: README.md, EEGLABIO.py, ClusteringUtilz.py, requirements.txt, the parameter
#   file "EEG Data/EEGFeaturesParameters.txt" and the source cells of the three clustering
#   notebooks. FeatureExtraction.py was read except its classes for event-related and epoched
#   data. The repository also holds the paper's per-electrode feature table
#   ("EEG Data/EEGFeatures.csv"), its cluster assignments (Models/*_clusters.csv, columns
#   Subject and clusterID) and its fitted pipelines (Models/UMAP_*.pkl). Only the header lines of
#   two CSV files were read, no values, and no notebook results were read. No notebook or script
#   there runs the clinical, robustness or feature-importance analyses; only their functions
#   are given.
# - github.com/RonMon1994/EEG-Preprocessing-Toolkit at
#   ce581702def5bb04ca8b92b9622dcd1f44989690 (MATLAB, EEGLAB). Read: README.md, main.m,
#   process_files.m, remove_chans.m, perform_ica.m, flag_and_remove_artifacts.m. Its later
#   steps (GO and NOGO epochs, ERPs) belong to another task.
#
# Data the paper used. 116 patients with Parkinson's disease (PD) and 30 healthy controls (HC),
# from Tel Aviv Sourasky Medical Center. PD patients aged 40 to 90, Hoehn and Yahr 2 or less,
# MoCA 21 or higher, tested ON medication. EEG from 64 scalp electrodes in two conditions, 4 min
# seated rest with eyes open and 4 min walking on a treadmill. Clinical variables: age, sex,
# disease duration, age at onset, MDS-UPDRS total and part III, TD and PIGD scores, LEDD, MoCA,
# Color Trails Test parts 1 and 2 (CTT1, CTT2), number of serial-7 subtractions while walking,
# over-ground gait speed (single and dual task), and genetic status (73 idiopathic, 25 LRRK2,
# 18 GBA1). The paper cites version 1.0.0 of the dataset (openneuro.ds007526.v1.0.0). All claims
# are on the data the paper describes recording.
#
# Method fixed by the paper and its code, cited by the criteria as M1 to M7.
# M1 Preprocessing. Methods: 0.5 to 40 Hz bandpass, channel rejection, average reference, ICA,
#    artifact correction, in EEGLAB. The toolkit fixes the rest: pop_eegfiltnew 0.5 to 40 Hz;
#    pop_clean_rawdata with ChannelCriterion 0.8 and LineNoiseCriterion 4, all other criteria
#    off; average reference leaving out EOG1 to EOG4, E61 to E64 and VREF; extended runica with
#    stop 1e-10 and rng(42); ICLabel components removed at probability 0.8 or more for muscle,
#    heart, line noise and channel noise and 0.5 or more for eye; then EOG1 to EOG4 and E61 to
#    E64 dropped. Rejected channels are not interpolated. If the deposited files are already
#    preprocessed, these steps are not repeated.
# M2 Features, seven per electrode and condition, on the whole recording as one segment.
#    Relative power in theta (4 to 8 Hz), alpha (8 to 13), beta (13 to 30) and gamma (30 to 40);
#    the aperiodic exponent (FOOOF); LZC; PermEn (Methods, Feature Engineering; README). From the
#    code: 250 Hz sampling, scipy Welch with 1000-sample segments, frequencies strictly between
#    4 and 40 Hz, relative power as the trapezoid integral over the band divided by that over
#    4 to 40 Hz, specparam with aperiodic mode fixed, peak width limits 1 to 12 Hz, minimum peak
#    height 0 and no limit on peaks; LZC on the signal binarised at its mean, normalised; PermEn
#    with embedding dimension 3 and delay 1. The Methods say PermEn came from Antropy and LZC
#    from EntropyHub; the code does the opposite (EntropyHub PermEn, last element of its
#    normalised output; antropy lziv_complexity). The PermEn of 1.01 in Table S9 is above the
#    ceiling of 1 of an entropy normalised by its maximum, so the scale of Table S9 is taken to
#    be the code's. The two PermEn functions differ only by a constant factor, which the
#    z-scoring removes. The Methods name no LZC function or normalisation in EntropyHub, so the
#    code's LZC is used, and an EntropyHub LZC, if there is one, is a variant.
# M3 Matrix. Each feature z-scored, electrodes averaged in the 13 regions of Table S1, missing
#    values replaced by the mean (Methods, Feature Engineering). From the code: the first z-score
#    is over all electrodes, conditions and participants, HC included; then region means; then
#    PD patients only; then mean imputation and a second z-score per column over patients. Both
#    conditions enter together, so the matrix is 7 features by 2 conditions by 13 regions, 182
#    columns.
# M4 Final models (Table S4). K-Means, K 3, on UMAP with 3 components and 5 neighbours. GMM, 3
#    components, tied covariance, reg_covar 2.98e-7, kmeans initialisation, on UMAP with 3
#    components and 5 neighbours. DBSCAN, eps 1.07, min_samples 20, on UMAP with 6 components
#    and 18 neighbours. From the code: random_state 42 for UMAP, K-Means and GMM; n_init 3 for
#    GMM; Euclidean distance for DBSCAN; all else at library defaults. requirements.txt lists
#    "umap 0.1.1", which is not the package the code imports (umap-learn, as umap.umap_), so the
#    UMAP version is open. As UMAP results change with version and seed, the outcome is that of
#    seed 42 with a pinned version, and its spread over other seeds is shown.
# M5 Cluster names. PD-0, PD-1 and PD-2 are labels the algorithm gave, and the paper gives no
#    rule to find them again in a new fit. Two readings: (a) the one-to-one matching of new to
#    published clusters with the smallest summed squared difference of the six cluster means of
#    Table S9 (S10 for GMM, S11 for DBSCAN), each scaled by the mean of the published cluster
#    SDs; (b) the matching with the largest overlap with the assignments in Models/*_clusters.csv,
#    where subject identifiers allow it. Both are run. If they differ, (a) is adopted.
# M6 Statistics (Methods, Statistical Testing; ClusteringUtilz.py, StatsUtilz). One-way ANOVA
#    for numerical variables, participants with a missing value left out of that test; Tukey HSD
#    after a significant ANOVA; chi-squared without continuity correction for categorical ones;
#    alpha 0.05; Benjamini-Hochberg within each family. Families: demographic (age, sex); motor
#    (MDS-UPDRS total, part III, single-task and dual-task gait speed, TD, PIGD); cognitive
#    (MoCA, CTT1, CTT2, serial-7 subtractions); genetic; disease characteristics (age at onset,
#    disease duration, LEDD). Eta squared and Cramer's V are the effect sizes. Tests between
#    clusters are on PD patients only. The p-values printed for clusters are corrected ones
#    (Table S6 gives both).
# M7 Assignments. The main result of each cluster claim uses clusters recomputed from the
#    dataset's EEG with M1 to M5. The published assignments (Models/*_clusters.csv) are shown as
#    a variant, to tell a difference in the clustering from one in the clinical or EEG data.
#
# Tolerances. The SD printed beside resampled scores (Table S5, ARI) is the spread of the score
# and is used as the tolerance. The SD beside clinical and EEG means (Tables 1, S6, S9) describes
# the participants, not the uncertainty of the mean, so 10% of the value is used there.
#
# Inconsistencies in the paper, for the author. The genetic difference is called significant at
# P = 0.055. Tables S7 and S8 are captioned mean and standard error, but the values are of the
# size of the SDs of Table S6. Table S5 prints the same CH spread (22.33) for K-Means and DBSCAN.
# The README describes PD-0 as "intermediate", where the paper puts it at one extreme.
schema_version: 2
paper: doi:10.1002/mds.70348
claims:
- id: table1-pd-older
  statement: The PD group is older than the control group (65.97 against 60.82 years).
  source: Results, Participants' Characteristics; Table 1
  quote: the PD group was older than the HC group, demonstrated lower cognitive performance as
    measured by the MOCA, CTT1, and CTT2, and had lower gait speed
  statistics:
  - test: one-way ANOVA
    p: 0.006
    n: 116 PD and 30 HC
  expected:
  - quantity: mean age, PD
    value: 65.97
    tolerance: 6.6
    unit: years
  - quantity: mean age, HC
    value: 60.82
    tolerance: 6.08
    unit: years
  criterion: >-
    One-way ANOVA of age between PD and HC (M6; the Methods name this test for numerical group
    differences). Whether Table 1 prints raw or FDR-corrected p-values is open; both are
    computed. Reproduced when PD are older with p < 0.05 under either and both means are within
    tolerance; partially reproduced when only the test holds.
- id: table1-pd-lower-cognition
  statement: The PD group performs worse than controls on MoCA, CTT1 and CTT2.
  source: Results, Participants' Characteristics; Table 1
  quote: demonstrated lower cognitive performance as measured by the MOCA, CTT1, and CTT2
  statistics:
  - about: MoCA, PD against HC
    test: one-way ANOVA
    p: 0.002
    n: 116 PD and 30 HC
  - about: CTT1, PD against HC
    test: one-way ANOVA
    p: 0.006
    n: 116 PD and 30 HC
  - about: CTT2, PD against HC
    test: one-way ANOVA
    p: 0.006
    n: 116 PD and 30 HC
  expected:
  - quantity: mean MoCA, PD
    value: 25.17
    tolerance: 2.52
  - quantity: mean MoCA, HC
    value: 27.44
    tolerance: 2.74
  - quantity: mean CTT1, PD
    value: 65.93
    tolerance: 6.59
    unit: s
  - quantity: mean CTT1, HC
    value: 45.61
    tolerance: 4.56
    unit: s
  - quantity: mean CTT2, PD
    value: 116.14
    tolerance: 11.61
    unit: s
  - quantity: mean CTT2, HC
    value: 84.84
    tolerance: 8.48
    unit: s
  criterion: >-
    One-way ANOVA per measure between PD and HC (M6), with raw and FDR-corrected p-values, as
    the paper does not say which Table 1 prints. Reproduced when PD have the lower MoCA and the
    longer CTT1 and CTT2 times, each with p < 0.05 under either, and the means are within
    tolerance; partially reproduced when the three tests hold but a mean is outside, or when
    one or two of the tests hold. The serial-7 count, which Table 1 gives as not different
    (P = 0.510), is reported beside them.
- id: table1-pd-slower-gait
  statement: The PD group walks more slowly than controls, in single-task (1.05 against 1.25
    m/s) and dual-task walking (0.88 against 1.15 m/s).
  source: Results, Participants' Characteristics; Table 1
  quote: the PD group was older than the HC group ... and had lower gait speed
  statistics:
  - about: single-task gait speed, PD against HC
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    n: 116 PD and 30 HC
  - about: dual-task gait speed, PD against HC
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    n: 116 PD and 30 HC
  expected:
  - quantity: mean single-task gait speed, PD
    value: 1.05
    tolerance: 0.105
    unit: m/s
  - quantity: mean single-task gait speed, HC
    value: 1.25
    tolerance: 0.125
    unit: m/s
  - quantity: mean dual-task gait speed, PD
    value: 0.88
    tolerance: 0.088
    unit: m/s
  - quantity: mean dual-task gait speed, HC
    value: 1.15
    tolerance: 0.115
    unit: m/s
  criterion: >-
    One-way ANOVA per condition between PD and HC (M6), raw and FDR-corrected. Reproduced when
    PD are slower in both conditions with p < 0.05 and the means are within tolerance; partially
    reproduced when the tests hold but a mean is outside, or one condition only holds.
- id: table1-pd-higher-updrs
  statement: The PD group has higher MDS-UPDRS scores than controls, in total (40.16 against
    3.14) and in part III (24.7 against 1.33).
  source: Results, Participants' Characteristics; Table 1
  quote: As expected, they had higher MDS-UPDRS scores compared with the HC
  statistics:
  - about: MDS-UPDRS total, PD against HC
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    n: 116 PD and 30 HC
  - about: MDS-UPDRS part III, PD against HC
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    n: 116 PD and 30 HC
  expected:
  - quantity: mean MDS-UPDRS total, PD
    value: 40.16
    tolerance: 4.02
  - quantity: mean MDS-UPDRS total, HC
    value: 3.14
    tolerance: 0.314
  - quantity: mean MDS-UPDRS part III, PD
    value: 24.7
    tolerance: 2.47
  - quantity: mean MDS-UPDRS part III, HC
    value: 1.33
    tolerance: 0.133
  criterion: >-
    One-way ANOVA per score between PD and HC (M6), raw and FDR-corrected. Reproduced when both
    scores are higher in PD with p < 0.05 and the means are within tolerance; partially
    reproduced when the tests hold but a mean is outside.
- id: umap-best-reduction
  statement: For all three clustering algorithms, UMAP gives better clustering scores than PCA
    or no dimensionality reduction.
  source: Results, Clustering Performance; Supplement, Clustering Analysis, paragraph after Table S3
  quote: In all clustering algorithms, UMAP reduction provided better results compared with PCA or
    vanilla
  criterion: >-
    On the matrix of M3, the nine pipelines of the supplement (K-Means, GMM, DBSCAN by vanilla,
    PCA, UMAP) are tuned over the grids of Tables S2 and S3 by leave-one-out resampling with a
    randomised search (100 draws, code). The score is the silhouette for K-Means and DBSCAN,
    fitted and scored on the same 115 patients in the reduced space, and for GMM the
    log-likelihood of the left-out patient (Supplement, Clustering Analysis). For vanilla and
    PCA DBSCAN the grid of Table S3 does not suit the scale of the space, so the code's eps
    ranges are used (Euclidean, 10 to 16 and 11 to 20), as are the code's rules for a valid
    DBSCAN solution (2 to 4 clusters of 10 or more, at most 20% noise). The code scores GMM by
    the default log-likelihood in tuning, as the supplement says. Reproduced when the best UMAP
    pipeline has the higher mean score than the best PCA and vanilla pipelines for all three
    algorithms; partially reproduced when it does for two. Scores taken in spaces of different
    dimension are not on one scale; this is the paper's comparison and is judged as it stands.
- id: kmeans-three-clusters
  statement: For K-Means a three-cluster solution performs best, with 41, 40 and 35 patients.
  source: Results, Clustering Performance; Table S4
  quote: "For K-Means and GMM, a three-cluster solution yielded the best performance (K-Means: n 0 =
    41 , n 1 = 40 , n 2 = 35"
  expected:
  - quantity: patients in PD-0, K-Means
    value: 41
    tolerance: 4.1
  - quantity: patients in PD-1, K-Means
    value: 40
    tolerance: 4
  - quantity: patients in PD-2, K-Means
    value: 35
    tolerance: 3.5
  criterion: >-
    K-Means on UMAP is tuned for K 2 and K 3 (the only values searched, Table S3) by
    leave-one-out silhouette as in the supplement, over UMAP components 3 to 21 in steps of 3
    and neighbours 5 to 20 in steps of 5 (Table S2). The final model of M4 is then fitted to
    all patients. Reproduced when the best K 3 pipeline has a higher mean silhouette than the
    best K 2 pipeline and the three cluster sizes, matched by M5, are within tolerance;
    partially reproduced when one of the two holds.
- id: gmm-three-clusters
  statement: For GMM a three-cluster solution performs best, with 47, 36 and 33 patients.
  source: Results, Clustering Performance; Table S4
  quote: "For K-Means and GMM, a three-cluster solution yielded the best performance ... GMM: n 0 = 47
    , n 1 = 36 , n 2 = 33"
  expected:
  - quantity: patients in PD-0, GMM
    value: 47
    tolerance: 4.7
  - quantity: patients in PD-1, GMM
    value: 36
    tolerance: 3.6
  - quantity: patients in PD-2, GMM
    value: 33
    tolerance: 3.3
  criterion: >-
    GMM on UMAP is tuned for 2 and 3 components over the grids of Tables S2 and S3 by the
    log-likelihood of the left-out patient (Supplement, Clustering Analysis). The final model of
    M4 is then fitted to all patients. Reproduced when the best 3-component pipeline has the
    higher mean log-likelihood and the three sizes, matched by M5, are within tolerance;
    partially reproduced when one of the two holds. The code chooses the number of components by
    leave-one-out BIC, which is shown as a variant.
- id: dbscan-two-clusters
  statement: DBSCAN gives two clusters, of 83 and 26 patients, with seven patients labelled as
    noise.
  source: Results, Clustering Performance; Table S4
  quote: whereas DBSCAN converged to two clusters ( n 0 = 83 , n 1 = 26 ) with seven subjects
    classified as noise
  expected:
  - quantity: patients in PD-0, DBSCAN
    value: 83
    tolerance: 8.3
  - quantity: patients in PD-1, DBSCAN
    value: 26
    tolerance: 2.6
  - quantity: patients labelled noise, DBSCAN
    value: 7
    tolerance: 0.7
  criterion: >-
    The final DBSCAN model of M4 is fitted to all patients. Reproduced when it gives two
    clusters and the two sizes and the noise count are within tolerance; partially reproduced
    when it gives two clusters of other sizes.
- id: table-s5-kmeans-best-validity
  statement: K-Means gives the best separation of the three final models, with the highest
    Silhouette (0.45) and Calinski-Harabasz (153.8) scores and the lowest Davies-Bouldin index
    (0.77).
  source: Results, Clustering Performance; Table S5
  quote: Among the models, K-Means achieved the strongest overall separation, with superior
    Silhouette and CH scores and a lower DBI
  expected:
  - quantity: Silhouette, K-Means
    value: 0.45
    tolerance: 0.03
  - quantity: Calinski-Harabasz index, K-Means
    value: 153.8
    tolerance: 22.33
  - quantity: Davies-Bouldin index, K-Means
    value: 0.77
    tolerance: 0.09
  - quantity: Silhouette, GMM
    value: 0.42
    tolerance: 0.03
  - quantity: Calinski-Harabasz index, GMM
    value: 133.57
    tolerance: 26.35
  - quantity: Davies-Bouldin index, GMM
    value: 0.80
    tolerance: 0.07
  - quantity: Silhouette, DBSCAN
    value: 0.40
    tolerance: 0.02
  - quantity: Calinski-Harabasz index, DBSCAN
    value: 82.95
    tolerance: 22.33
  - quantity: Davies-Bouldin index, DBSCAN
    value: 0.87
    tolerance: 0.04
  criterion: >-
    Each final model of M4 is refitted on every leave-one-out subsample and the three indices
    are computed on the same patients in the UMAP space of that fit, DBSCAN noise points left
    out, then averaged over the 116 subsamples (Table S5 caption; ClusterEval.get_intrinsic_metrics).
    Tolerances are the printed SDs. Reproduced when K-Means is best on all three indices and its
    own three values are within tolerance; partially reproduced when only the ranking holds. The
    values of GMM and DBSCAN are reported against theirs.
- id: kmeans-most-stable
  statement: Under leave-one-out resampling K-Means is the most stable model (ARI 0.77), followed
    by DBSCAN (0.72) and GMM (0.57).
  source: Results, Clustering Robustness
  quote: Within-model robustness was highest for K-Means ( ARI = 0.77 ± 0.15 ), followed by DBSCAN (
    ARI = 0.72 ± 0.23 ) and GMM ( ARI = 0.57 ± 0.17
  expected:
  - quantity: within-model ARI, K-Means
    value: 0.77
    tolerance: 0.15
  - quantity: within-model ARI, DBSCAN
    value: 0.72
    tolerance: 0.23
  - quantity: within-model ARI, GMM
    value: 0.57
    tolerance: 0.17
  criterion: >-
    For each leave-one-out subsample and each of 50 trials (5800 trials), two copies of the final
    model (M4) are fitted with two different random seeds and their assignments compared by ARI
    (Supplement, Clustering Analysis, last paragraph; ClusterEval.test_stability). DBSCAN noise
    counts as a label of its own, as in the code. The mean over trials is the value, and the
    tolerances are the printed SDs. Reproduced when K-Means has the highest mean ARI, the order
    K-Means, DBSCAN, GMM holds and the three values are within tolerance; partially reproduced
    when K-Means is highest but the order of the others or a value fails.
- id: model-agreement
  statement: K-Means and GMM agree most in their patient assignments (ARI 0.69), while agreement
    is weaker between GMM and DBSCAN (0.38) and between K-Means and DBSCAN (0.37).
  source: Results, Clustering Robustness; Figure S1
  quote: Agreement was highest between K-Means and GMM ( ARI = 0.69 ± 0.15 ), whereas agreement was
    weaker between GMM and DBSCAN ( ARI = 0.38 ± 0.12 ) and between K-Means and DBSCAN ( ARI = 0.37
    ± 0.1
  expected:
  - quantity: ARI between K-Means and GMM
    value: 0.69
    tolerance: 0.15
  - quantity: ARI between GMM and DBSCAN
    value: 0.38
    tolerance: 0.12
  - quantity: ARI between K-Means and DBSCAN
    value: 0.37
    tolerance: 0.1
  criterion: >-
    For each leave-one-out subsample and each of 50 trials, the three final models (M4) are
    fitted with one shared random seed, new in every trial, and compared pairwise by ARI, DBSCAN
    noise as a label of its own (Supplement, Clustering Analysis, last paragraph;
    ClusterEval.test_agreement). Tolerances are the printed SDs. Reproduced when the K-Means and
    GMM pair has the highest mean ARI and the three values are within tolerance; partially
    reproduced when only the ranking holds.
- id: clusters-same-age-sex
  statement: The K-Means clusters do not differ in age or sex distribution.
  source: Results, Clinical Profiles, paragraph 1; Table S6
  quote: No significant differences were observed between clusters in age ... sex distribution
  statistics:
  - about: age
    test: one-way ANOVA
    statistic: F = 1.34
    p: 0.532
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: sex
    test: chi-squared test
    statistic: chi2 = 0.1
    p: 0.952
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    A claim of absence, judged on the paper's tests (M6) at corrected p < 0.05, on the K-Means
    clusters (M4, M7), with age and sex as the demographic family. Reproduced when neither is
    significant; not reproduced when either is. Eta squared and Cramer's V are given.
- id: clusters-same-disease-characteristics
  statement: The K-Means clusters do not differ in disease duration, age at onset or LEDD.
  source: Results, Clinical Profiles, paragraph 1; Table S6
  quote: No significant differences were observed between clusters in ... disease duration ... and age
    at onset ... No significant differences were found in LEDD
  statistics:
  - about: disease duration
    test: one-way ANOVA
    statistic: F = 1.25
    p: 0.325
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: age at onset
    test: one-way ANOVA
    statistic: F = 1.14
    p: 0.325
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: LEDD
    test: one-way ANOVA
    statistic: F = 1.37
    p: 0.325
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    A claim of absence, judged on one-way ANOVAs at FDR-corrected p < 0.05 with the three
    measures as one family (M6), on the K-Means clusters (M4, M7). Reproduced when none is
    significant; not reproduced when any is. Eta squared is given.
- id: clusters-same-motor-severity
  statement: The K-Means clusters do not differ in motor severity, measured by MDS-UPDRS total and
    part III, tremor-dominance (TD) and postural instability and gait difficulty (PIGD) scores.
  source: Results, Clinical Profiles, paragraph 1; Table S6; Figure 1
  quote: No significant differences were found in LEDD ... MDS-UPDRS-Total ... MDS-UPDRS-III ... In
    addition, both TD ... and PIGD ... were comparable between clusters
  statistics:
  - about: MDS-UPDRS total
    test: one-way ANOVA
    statistic: F = 2.15
    p: 0.364
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: MDS-UPDRS part III
    test: one-way ANOVA
    statistic: F = 2.32
    p: 0.364
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: TD score
    test: one-way ANOVA
    statistic: F = 0.09
    p: 0.915
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: PIGD score
    test: one-way ANOVA
    statistic: F = 0.26
    p: 0.915
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    A claim of absence, judged on one-way ANOVAs at FDR-corrected p < 0.05 in the motor family
    of six measures (M6), on the K-Means clusters (M4, M7). TD and PIGD scores follow the
    framework the paper cites (its reference 37) if the dataset gives items and not scores.
    Reproduced when none of the four is significant; not reproduced when any is. If a family
    member is missing from the data, the correction is over those present, and the raw p-values
    are shown.
- id: clusters-same-gait-speed
  statement: The K-Means clusters do not differ in gait speed, in single-task or dual-task walking.
  source: Results, Clinical Profiles, paragraph 1; Table S6
  quote: No significant differences were found in ... gait speed in both single ... and dual task ...
    conditions
  statistics:
  - about: single-task gait speed
    test: one-way ANOVA
    statistic: F = 0.13
    p: 0.915
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  - about: dual-task gait speed
    test: one-way ANOVA
    statistic: F = 0.23
    p: 0.915
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    A claim of absence, judged on one-way ANOVAs at FDR-corrected p < 0.05 in the motor family
    (M6), on the K-Means clusters (M4, M7). Reproduced when neither is significant; not
    reproduced when either is. Eta squared is given.
- id: clusters-differ-moca
  statement: MoCA scores differ between the K-Means clusters (24.62, 24.7 and 26.36 in PD-0, PD-1
    and PD-2).
  source: Results, Clinical Profiles, paragraph 2; Table S6; Figure 1
  quote: cognitive measures across different domains differed between the clusters. Differences were
    observed in MoCA
  statistics:
  - test: one-way ANOVA
    statistic: F = 3.62
    p: 0.04
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  expected:
  - quantity: mean MoCA, PD-0
    value: 24.62
    tolerance: 2.46
  - quantity: mean MoCA, PD-1
    value: 24.7
    tolerance: 2.47
  - quantity: mean MoCA, PD-2
    value: 26.36
    tolerance: 2.64
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    One-way ANOVA on the K-Means clusters (M4, M7), FDR-corrected in the cognitive family (M6).
    Reproduced when corrected p < 0.05 and the means are within tolerance; partially reproduced
    when the test holds but a mean is outside. The Tukey pairs are reported; Table S6 marks PD-0
    against PD-2.
- id: clusters-differ-ctt1
  statement: CTT1 times differ between the K-Means clusters (69.96, 76.8 and 49.39 s in PD-0, PD-1
    and PD-2).
  source: Results, Clinical Profiles, paragraph 2; Table S6; Figure 1
  quote: "Differences were observed in MoCA ... CTT Part 1 and 2 (CTT1: F = 5.86 ; P = 0.008"
  statistics:
  - test: one-way ANOVA
    statistic: F = 5.86
    p: 0.008
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  expected:
  - quantity: mean CTT1, PD-0
    value: 69.96
    tolerance: 7.0
    unit: s
  - quantity: mean CTT1, PD-1
    value: 76.8
    tolerance: 7.68
    unit: s
  - quantity: mean CTT1, PD-2
    value: 49.39
    tolerance: 4.94
    unit: s
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    One-way ANOVA on the K-Means clusters (M4, M7), FDR-corrected in the cognitive family (M6).
    Reproduced when corrected p < 0.05 and the means are within tolerance; partially reproduced
    when the test holds but a mean is outside. The Tukey pairs are reported; Table S6 marks PD-2
    against both others.
- id: clusters-differ-ctt2
  statement: CTT2 times differ between the K-Means clusters (115.27, 138.36 and 92.98 s in PD-0,
    PD-1 and PD-2).
  source: Results, Clinical Profiles, paragraph 2; Table S6; Figure 1
  quote: "Differences were observed in MoCA ... CTT2: F = 6.94 ; P = 0.006"
  statistics:
  - test: one-way ANOVA
    statistic: F = 6.94
    p: 0.006
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  expected:
  - quantity: mean CTT2, PD-0
    value: 115.27
    tolerance: 11.53
    unit: s
  - quantity: mean CTT2, PD-1
    value: 138.36
    tolerance: 13.84
    unit: s
  - quantity: mean CTT2, PD-2
    value: 92.98
    tolerance: 9.3
    unit: s
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    One-way ANOVA on the K-Means clusters (M4, M7), FDR-corrected in the cognitive family (M6).
    Reproduced when corrected p < 0.05 and the means are within tolerance; partially reproduced
    when the test holds but a mean is outside. The Tukey pairs are reported; Table S6 marks PD-1
    against PD-2 only.
- id: clusters-differ-serial7
  statement: The number of serial-7 subtractions during walking differs between the K-Means
    clusters (11.16, 11.58 and 15.41 in PD-0, PD-1 and PD-2).
  source: Results, Clinical Profiles, paragraph 2; Table S6; Figure 1
  quote: Differences were observed in MoCA ... and in the number of serial-7 subtractions during
    walking ( F = 3.32 ; P = 0.04
  statistics:
  - test: one-way ANOVA
    statistic: F = 3.32
    p: 0.04
    corrected: Benjamini-Hochberg FDR
    n: 41, 40 and 35 patients
  expected:
  - quantity: mean serial-7 subtractions, PD-0
    value: 11.16
    tolerance: 1.12
  - quantity: mean serial-7 subtractions, PD-1
    value: 11.58
    tolerance: 1.16
  - quantity: mean serial-7 subtractions, PD-2
    value: 15.41
    tolerance: 1.54
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    One-way ANOVA on the K-Means clusters (M4, M7), FDR-corrected in the cognitive family (M6).
    Reproduced when corrected p < 0.05 and the means are within tolerance; partially reproduced
    when the test holds but a mean is outside. The Tukey pairs are reported; Table S6 marks none.
- id: pd2-best-cognition
  statement: Cluster PD-2 performs better than the other two clusters on all four cognitive
    measures (MoCA, CTT1, CTT2, serial-7 subtractions).
  source: Results, Clinical Profiles, paragraph 2; Table S6; Figure 1
  quote: Cluster PD-2 exhibited better cognitive performance across all measures compared with the
    other clusters
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Cluster means of each measure on the K-Means clusters (M4, M5, M7). Better is a higher MoCA
    and serial-7 count and a shorter CTT1 and CTT2 time. The paper gives no test for the
    statement as a whole, and its Tukey marks in Table S6 cover only some pairs, so it is judged
    on the means. Reproduced when PD-2 has the best mean on all four measures; partially
    reproduced when it does on three. Tukey pairs are reported.
- id: pd0-pd1-same-cognition-distinct-eeg
  statement: Clusters PD-0 and PD-1 have similar cognitive performance but clearly different EEG
    profiles.
  source: Discussion, Clinical and Genetic Correlates of Neurophysiological Subtypes, paragraph 1;
    Tables S6 and S9
  quote: despite their similar cognitive profiles, PD-0 and PD-1 exhibited distinct
    electrophysiological patterns
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    On the K-Means clusters (M4, M5, M7), Tukey HSD (M6) between PD-0 and PD-1 for the four
    cognitive measures, and for the seven EEG features averaged over all electrodes (Methods,
    Neurophysiological Profile) in each condition. Table S6 marks no cognitive measure as
    different between the two. The first half is a claim of absence and holds when no cognitive
    pair has p < 0.05. How many EEG features must differ is not stated. The readings are (a) all
    seven features differ in at least one condition; (b) the features the Discussion names for
    the contrast (theta, alpha and beta power, complexity and exponent) differ at rest.
    Reproduced when the first half holds and either reading does; not reproduced when a
    cognitive pair differs.
- id: genetic-composition-differs
  statement: Genetic composition (idiopathic, LRRK2, GBA1) differs between the K-Means clusters
    (chi-squared 9.22, P = 0.055), which the paper calls significant.
  source: Results, Clinical Profiles, paragraph 2; Table S6
  quote: Genetic composition differed significantly across clusters (χ 2 = 9.22, P = 0.055
  statistics:
  - test: chi-squared test
    statistic: chi2 = 9.22, V = 0.2
    p: 0.055
    corrected: Benjamini-Hochberg FDR (one test in its family)
    n: 73 idiopathic, 25 LRRK2 and 18 GBA1 patients
  expected:
  - quantity: chi-squared, genetic status by cluster
    value: 9.22
    tolerance: 0.92
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Chi-squared test on the 3 by 3 table of cluster by genetic status (M6), on the K-Means
    clusters (M4, M7). The counts of Table S6 give the printed 9.22 with 4 degrees of freedom.
    The paper's own p-value is above its threshold of 0.05, so what counts as differing is open.
    The readings are (a) p at or below the printed 0.055; (b) p < 0.05. Reproduced when (a)
    holds; the notes say whether (b) does. Partially reproduced when p is above 0.055 but the
    statistic is within tolerance.
- id: lrrk2-highest-in-pd2
  statement: The proportion of LRRK2 mutation carriers is highest in PD-2, intermediate in PD-0
    and lowest in PD-1 (37.1%, 19.5% and 10%).
  source: Results, Clinical Profiles, paragraph 2; Table S6
  quote: with the highest proportion of LRRK2 mutation carriers observed in PD-2, intermediate
    representation in PD-0, and the lowest in PD-1
  expected:
  - quantity: LRRK2 carriers in PD-2
    value: 37.1
    tolerance: 3.71
    unit: "%"
  - quantity: LRRK2 carriers in PD-0
    value: 19.5
    tolerance: 1.95
    unit: "%"
  - quantity: LRRK2 carriers in PD-1
    value: 10
    tolerance: 1
    unit: "%"
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    LRRK2 carriers over all patients of each K-Means cluster (M4, M5, M7). The paper reports no
    test for this order. Reproduced when the order PD-2, PD-0, PD-1 holds and the three
    percentages are within tolerance; partially reproduced when PD-2 is highest but the order of
    the others or a percentage fails.
- id: gba1-comparable
  statement: The proportion of GBA1 mutation carriers is similar across the K-Means clusters (six
    in each; 14.6%, 15% and 17.1%).
  source: Results, Clinical Profiles, paragraph 2; Table S6
  quote: The proportion of GBA1 mutation carriers was comparable across clusters
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    A claim of absence for which the paper prints no test. Its test for categorical variables is
    the chi-squared test at alpha 0.05 (M6), applied here to GBA1 carriers against all other
    patients by K-Means cluster (M4, M7). Reproduced when p is 0.05 or more; not reproduced when
    it is below. The three percentages are given.
- id: relative-power-differs
  statement: Relative power in theta, alpha, beta and gamma differs between the K-Means clusters,
    at rest and during walking (P < 0.001).
  source: Results, Neurophysiological Profiles, paragraph 1; Figure S4
  quote: Spectral power distributions differed significantly between clusters across all relative
    canonical frequency bands under both behavioral conditions ( P < 0.001
  statistics:
  - test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Benjamini-Hochberg FDR, per condition
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Relative band power (M2) averaged over all electrodes per participant (Methods,
    Neurophysiological Profile), one-way ANOVA per band and condition, FDR-corrected within
    each condition (Methods, Statistical Testing). Whether controls are a fourth group is not
    said. The readings are (a) the three K-Means clusters; (b) the three clusters and HC.
    Which features share a correction family is not said either; the seven EEG features of a
    condition are taken as one, with the four bands alone as the other reading. Reproduced when
    all eight tests have corrected p < 0.001 under one reading; partially reproduced when all
    have p < 0.05. The clusters were formed from these features, so the test is not independent
    of them; it is judged as the paper made it.
- id: fig2a-pd1-slowing
  statement: At rest, cluster PD-1 shows spectral slowing, with higher theta and lower alpha and
    beta power than the other clusters and controls.
  source: Results, Neurophysiological Profiles, paragraph 1; Figures 2A and 3A
  quote: Cluster PD-1 showed pronounced spectral slowing, characterized by elevated theta and reduced
    alpha and beta power compared with the other clusters and HC
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Power per band at rest, averaged over all electrodes per participant, then the mean of PD-0,
    PD-1, PD-2 and HC (M2, M4, M5). The sentence says "absolute frequency bands" (Figure 2A, a
    power spectral density) but also cites Figure 3A, which is relative power, so the readings
    are (a) absolute power, the integral of the density over the band; (b) relative power. No
    test is reported for the direction, so it is judged on the means, with Tukey pairs shown.
    Reproduced when, under one reading, PD-1 has the highest theta and the lowest alpha and beta
    of the four groups; partially reproduced when two of the three hold. The same paragraph also
    gives PD-0 low alpha against the other clusters, so PD-1 and PD-0 cannot both be lowest in
    alpha; if PD-1 is below PD-2 and HC only, this is said and counts as partial.
- id: fig2a-pd2-alpha
  statement: At rest, cluster PD-2 has low theta and high alpha power.
  source: Results, Neurophysiological Profiles, paragraph 1; Figures 2A and 3A
  quote: Cluster PD-2 displayed low theta and high alpha power
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Group means of band power at rest under the same two readings, absolute and relative, as
    fig2a-pd1-slowing. The comparison is "compared with the other clusters and HC" (end of the
    sentence). As PD-0 is also said to have low theta, low theta is read as below PD-1 and HC.
    Reproduced when, under one reading, PD-2 has the highest alpha of the four groups and a theta
    below PD-1 and HC; partially reproduced when one of the two holds. Tukey pairs are shown.
- id: fig2a-pd0-beta-gamma
  statement: At rest, cluster PD-0 has low theta and alpha but higher beta and gamma power than the
    other clusters and controls.
  source: Results, Neurophysiological Profiles, paragraph 1; Figures 2A and 3A
  quote: Cluster PD-0 demonstrated low theta and alpha but elevated beta and gamma power, compared
    with the other clusters and HC
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Group means of band power at rest under the same two readings, absolute and relative, as
    fig2a-pd1-slowing. As PD-2 is also said to have low theta and PD-1 reduced alpha, low theta
    is read as below PD-1 and HC, and low alpha as below PD-2 and HC. Reproduced when, under one
    reading, PD-0 has the highest beta and gamma of the four groups and both low values hold;
    partially reproduced when beta and gamma hold but a low value does not. Tukey pairs are
    shown.
- id: fig2b-walking-relative-beta
  statement: During walking, relative beta power is higher than in controls in PD-0 and PD-2 and
    lower in PD-1.
  source: Results, Neurophysiological Profiles, paragraph 1; Figures 2B and 3B
  quote: both PD-0 and PD-2 exhibited higher beta power compared with HC, whereas PD-1 showed lower
    beta power
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Relative beta power during walking (M2), averaged over all electrodes per participant, then
    the mean of each cluster and HC (M4, M5). No pairwise test is reported, so it is judged on
    the means, with Tukey pairs shown. PD-1 is read as lower than HC, the comparison of the
    sentence. Reproduced when PD-0 and PD-2 are above HC and PD-1 is below; partially reproduced
    when two of the three hold.
- id: fig2b-walking-absolute-same
  statement: During walking the clusters differ only in relative power, not in absolute power.
  source: Results, Neurophysiological Profiles, paragraph 1; Figure 2B
  quote: During walking, differences were observed only in relative power
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    A claim of absence for which the paper prints no test. Its test for numerical variables is
    the one-way ANOVA with FDR at 0.05 within a condition (M6), applied here to absolute power in
    the four bands during walking (integral of the Welch density, all-electrode mean per
    participant). Whether power is taken on a linear or logarithmic scale is open; linear is the
    main result, as the code computes linear power, and logarithmic is shown. The three clusters
    are the main groups, with HC as a fourth group shown. Reproduced when no band has corrected
    p < 0.05; not reproduced when any does.
- id: fig3-power-shifts-global
  statement: The spectral differences between clusters are global shifts in power, with similar
    scalp distributions in all clusters.
  source: Results, Neurophysiological Profiles, paragraph 1; Figure 3
  quote: these effects reflected global power shifts ... with broadly similar scalp distributions
    across clusters
  depends_on:
  - kmeans-three-clusters
  - relative-power-differs
  criterion: >-
    The paper judged this by "topographical inspection" and names no measure or test, so how to
    judge it is open. Two readings of the sentence, both on cluster means of relative power per
    band and condition: (a) a global shift means that the clusters with the highest and the
    lowest whole-scalp mean are also highest and lowest in most of the 13 regions of Table S1
    (7 or more); (b) similar distributions means that the electrode maps of each pair of
    clusters are positively correlated. "Most" and "positively" are the reader's wording of
    "global" and "broadly similar", not the paper's thresholds, and the outcome rests on that
    assumption. Reproduced when both hold for all four bands in both conditions; partially
    reproduced when both hold for more than half of the eight combinations.
- id: exponent-differs
  statement: The aperiodic exponent differs between the K-Means clusters at rest and during walking
    (P < 0.001).
  source: Results, Neurophysiological Profiles, paragraph 2; Table S9
  quote: Analysis of the aperiodic exponent revealed significant differences between the clusters
    across conditions ( P < 0.001
  statistics:
  - test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Benjamini-Hochberg FDR, per condition
  expected:
  - quantity: mean exponent at rest, PD-0
    value: 0.84
    tolerance: 0.084
  - quantity: mean exponent at rest, PD-1
    value: 1.64
    tolerance: 0.164
  - quantity: mean exponent at rest, PD-2
    value: 1.28
    tolerance: 0.128
  - quantity: mean exponent, walking, PD-0
    value: 0.37
    tolerance: 0.037
  - quantity: mean exponent, walking, PD-1
    value: 1.05
    tolerance: 0.105
  - quantity: mean exponent, walking, PD-2
    value: 0.57
    tolerance: 0.057
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Exponent (M2) averaged over all electrodes per participant, one-way ANOVA per condition with
    FDR correction, under the readings of groups and family named in relative-power-differs.
    Reproduced when both conditions have corrected p < 0.001 under one reading and the six means
    are within tolerance; partially reproduced when both have p < 0.05 but a mean is outside or
    p is not below 0.001.
- id: exponent-pd0-below-hc
  statement: In both conditions the aperiodic exponent is lower than in controls in PD-0, and
    higher or comparable in PD-1 and PD-2.
  source: Results, Neurophysiological Profiles, paragraph 2; Table S9
  quote: In both conditions, Cluster PD-0 exhibited lower aperiodic exponent values relative to HC,
    whereas Clusters PD-1 and PD-2 showed higher or comparable values
  expected:
  - quantity: mean exponent at rest, HC
    value: 1.20
    tolerance: 0.12
  - quantity: mean exponent, walking, HC
    value: 0.73
    tolerance: 0.073
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    All-electrode mean exponent per participant (M2), compared between the clusters (M4, M5) and
    HC with Tukey HSD after a one-way ANOVA on the four groups (M6), per condition. The paper
    does not say how comparable is judged; it is read as not significantly lower than HC by that
    test. Reproduced when in both conditions the PD-0 mean is below HC and neither PD-1 nor PD-2
    is significantly below HC, with the two HC means within tolerance; partially reproduced when
    this holds in one condition, or in both with an HC mean outside. Whether PD-0 is
    significantly below HC is reported.
- id: complexity-differs
  statement: Lempel-Ziv complexity (LZC) and permutation entropy (PermEn) differ between the
    K-Means clusters in both conditions (P < 0.001).
  source: Results, Neurophysiological Profiles, paragraph 3; Table S9
  quote: Both LZC and PermEn revealed significant group effects across behavioral conditions ( P <
    0.001
  statistics:
  - test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Benjamini-Hochberg FDR, per condition
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    LZC and PermEn (M2) averaged over all electrodes per participant, one-way ANOVA per measure
    and condition with FDR correction, under the readings of groups and family named in
    relative-power-differs. Reproduced when all four tests have corrected p < 0.001 under one
    reading; partially reproduced when all have p < 0.05.
- id: complexity-order
  statement: PD-1 has the lowest temporal complexity, PD-0 the highest and PD-2 intermediate
    values, for LZC and PermEn, at rest and during walking.
  source: Results, Neurophysiological Profiles, paragraph 3; Table S9
  quote: Cluster PD-1 consistently exhibited the lowest complexity values, Cluster PD-0 the highest,
    and Cluster PD-2 intermediate. This relative ordering was observed across conditions
  expected:
  - quantity: mean LZC at rest, PD-0
    value: 0.44
    tolerance: 0.044
  - quantity: mean LZC at rest, PD-1
    value: 0.36
    tolerance: 0.036
  - quantity: mean LZC at rest, PD-2
    value: 0.41
    tolerance: 0.041
  - quantity: mean PermEn at rest, PD-0
    value: 0.97
    tolerance: 0.097
  - quantity: mean PermEn at rest, PD-1
    value: 0.91
    tolerance: 0.091
  - quantity: mean PermEn at rest, PD-2
    value: 0.92
    tolerance: 0.092
  - quantity: mean LZC, walking, PD-0
    value: 0.49
    tolerance: 0.049
  - quantity: mean LZC, walking, PD-1
    value: 0.40
    tolerance: 0.04
  - quantity: mean LZC, walking, PD-2
    value: 0.48
    tolerance: 0.048
  - quantity: mean PermEn, walking, PD-0
    value: 1.01
    tolerance: 0.101
  - quantity: mean PermEn, walking, PD-1
    value: 0.98
    tolerance: 0.098
  - quantity: mean PermEn, walking, PD-2
    value: 1.00
    tolerance: 0.1
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Cluster means of the all-electrode LZC and PermEn per participant (M2, M4, M5), on the
    code's scale. Reproduced when the order PD-1, PD-2, PD-0 from low to high holds for both
    measures in both conditions and the twelve means are within tolerance; partially reproduced
    when the order holds in three of the four cases, or in all with a mean outside. A tolerance
    of 10% is wider than the differences in PermEn between clusters, so the order carries the
    claim. Reading (a) of M5 uses these means to name the clusters, so the order is also shown
    under reading (b).
- id: complexity-effect-smaller-walking
  statement: The differences in temporal complexity between clusters are slightly smaller during
    walking than at rest.
  source: Results, Neurophysiological Profiles, paragraph 3
  quote: This relative ordering was observed across conditions, with slightly attenuated effect sizes
    during walking
  depends_on:
  - complexity-differs
  criterion: >-
    Eta squared, the effect size the code computes for an ANOVA (StatsUtilz.anova), for LZC and
    PermEn in each condition, under the group readings of relative-power-differs. The paper
    prints no values and does not bound "slightly", so only the direction is judged. Reproduced
    when eta squared is lower during walking than at rest for both measures under one reading;
    partially reproduced when it is for one measure.
- id: figs7-aperiodic-complexity-global
  statement: The cluster differences in aperiodic exponent, LZC and PermEn are global, not tied to
    distinct scalp distributions.
  source: Results, Neurophysiological Profiles, paragraphs 2 and 3; Figure S7
  quote: Topographical maps indicated that these differences reflected global shifts in the spectral
    slope ... Topographical patterns indicated that these effects reflected global variations in
    signal complexity
  depends_on:
  - exponent-differs
  - complexity-differs
  criterion: >-
    As in fig3-power-shifts-global, the paper judged this by looking at the maps and names no
    measure, so the same two readings are used, on the same assumption, for the exponent, LZC and
    PermEn. Reproduced when both hold for the three measures in both conditions; partially
    reproduced when both hold for more than half of the six combinations.
- id: importance-higher-sitting
  statement: Features from the sitting condition matter more to cluster separation than those from
    walking (mean silhouette drop 0.036 against 0.02 after permutation).
  source: Results, Feature Importance; Figure 4
  quote: Permutation analysis revealed higher overall feature importance during the sitting condition,
    reflected by a greater mean separation drop ( ΔSilhouette = 0.036 ± 0.014
  expected:
  - quantity: mean silhouette drop, sitting
    value: 0.036
    tolerance: 0.014
  - quantity: mean silhouette drop, walking
    value: 0.02
    tolerance: 0.016
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    From FeatureImportance.calc_feature_importance. In each trial the K-Means pipeline (M4) is
    fitted with a new seed drawn from a generator seeded with 42; then, for each of the seven
    features in each condition, its 13 region columns are permuted across patients, each column
    on its own, the permuted data are passed through the fitted pipeline without refitting, and
    the drop is the silhouette of the original data minus that of the permuted data, each in the
    UMAP space. The value of a condition is the mean over its seven features and all trials. The
    number of trials is given nowhere; 100 is used as a standard choice, and the standard error
    over trials is shown. Tolerances are the printed spreads; what they are taken over is not
    said. Reproduced when the sitting mean is above the walking mean and both are within
    tolerance; partially reproduced when only the order holds.
- id: importance-stability-similar
  statement: Permuting sitting or walking features leaves the cluster assignments about equally
    stable (ARI 0.86 against 0.88).
  source: Results, Feature Importance; Figure S8
  quote: but similar stability ( ARI = 0.86 ± 0.05 ) (Fig. S8 ) compared with walking ( ΔSilhouette =
    0.02 ± 0.016 ; ARI = 0.88 ± 0.05
  expected:
  - quantity: mean ARI after permutation, sitting
    value: 0.86
    tolerance: 0.05
  - quantity: mean ARI after permutation, walking
    value: 0.88
    tolerance: 0.05
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    The permutation analysis of importance-higher-sitting, with the ARI between the assignments
    of the original and permuted data (same function), averaged over features and trials.
    Similar is not tied to a test in the text. Figure S8 carries asterisks whose comparison and
    test are not named. It is read as a difference between the two means no larger than the
    printed spread of 0.05. Reproduced when both means are within tolerance and differ by 0.05
    or less; partially reproduced when they differ by 0.05 or less but one is outside.
- id: importance-order-sitting
  statement: For sitting, relative theta, alpha and beta power matter most to the separation, then
    signal complexity and gamma power, and the aperiodic exponent least.
  source: Results, Feature Importance; Figure 4
  quote: During sitting, the greatest importance was observed for relative band power in the theta,
    alpha, and beta bands, followed by signal-complexity measures and gamma power, whereas the
    aperiodic exponent contributed least to the separation
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Mean silhouette drop per feature for sitting, from the permutation analysis of
    importance-higher-sitting. The order within the first group (theta, alpha, beta) and within
    the second (LZC, PermEn, gamma) is not fixed by the sentence. Reproduced when theta, alpha
    and beta take the three highest places and the exponent the lowest; partially reproduced when
    one of the two holds.
- id: importance-order-walking
  statement: For walking, beta power has the largest effect on the separation, followed by theta
    and alpha.
  source: Results, Feature Importance; Figure 4
  quote: During walking, overall importance values were reduced and the ordering shifted, with beta
    band power showing the largest effect, followed by theta and alpha
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    Mean silhouette drop per feature for walking, from the permutation analysis of
    importance-higher-sitting. "Followed by theta and alpha" may be read as (a) theta second and
    alpha third; (b) the two in the next two places in either order. Reproduced when beta is
    first and either reading holds; partially reproduced when beta is first only.
- id: importance-same-across-regions
  statement: Feature importance is even across cortical regions, with no systematic regional
    differences (SD of the silhouette drop below 0.001).
  source: Results, Feature Importance
  quote: Across both conditions, feature-importance values were consistent across cortical regions,
    showing no systematic regional differences ( SD ΔSilhouette < 0.001
  depends_on:
  - kmeans-three-clusters
  criterion: >-
    The permutation analysis of importance-higher-sitting with the columns also split by region
    (split_regions in calc_feature_importance), so that one column is permuted at a time. What
    the SD is taken over is not said. The readings are (a) the SD over the 13 regions of the
    drop averaged over features, conditions and trials; (b) the same within each condition; (c)
    the SD over regions for each feature and condition, averaged. Reproduced when the SD is
    below 0.001 under one reading; not reproduced when it is not under any. The number of trials
    (100, a standard choice) adds noise to the SD, so its value with twice as many is shown.
- id: gmm-clinical-profile
  statement: The GMM clusters repeat the clinical picture of the K-Means clusters, differing in the
    four cognitive measures and not in demographic, motor or disease measures; their genetic
    composition does not differ (P = 0.271).
  source: Table S7; Figure S2
  inferred: Read from the p-values of Table S7; the text only points to the table for the complete
    GMM results.
  statistics:
  - about: MoCA
    test: one-way ANOVA
    p: 0.019
    corrected: Benjamini-Hochberg FDR
    n: 47, 36 and 33 patients
  - about: CTT1
    test: one-way ANOVA
    p: 0.01
    corrected: Benjamini-Hochberg FDR
    n: 47, 36 and 33 patients
  - about: CTT2
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Benjamini-Hochberg FDR
    n: 47, 36 and 33 patients
  - about: serial-7 subtractions during walking
    test: one-way ANOVA
    p: 0.042
    corrected: Benjamini-Hochberg FDR
    n: 47, 36 and 33 patients
  - about: genetic status
    test: chi-squared test
    p: 0.271
    corrected: Benjamini-Hochberg FDR
    n: 47, 36 and 33 patients
  depends_on:
  - gmm-three-clusters
  criterion: >-
    The tests and families of M6 on the GMM clusters (M4, M7). Reproduced when the four cognitive
    measures have corrected p < 0.05 and no demographic, motor, disease or genetic measure does;
    partially reproduced when at least two cognitive measures do and none of the others.
- id: dbscan-clinical-profile
  statement: The two DBSCAN clusters differ in MoCA, CTT1, CTT2, MDS-UPDRS part III and genetic
    composition, but not in serial-7 subtractions.
  source: Table S8; Figure S3
  inferred: Read from the p-values of Table S8; the text only points to the table for the complete
    DBSCAN results.
  statistics:
  - about: MoCA
    test: one-way ANOVA
    p: 0.029
    corrected: Benjamini-Hochberg FDR
    n: 83 and 26 patients
  - about: CTT1
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Benjamini-Hochberg FDR
    n: 83 and 26 patients
  - about: CTT2
    test: one-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Benjamini-Hochberg FDR
    n: 83 and 26 patients
  - about: serial-7 subtractions during walking
    test: one-way ANOVA
    p: 0.085
    corrected: Benjamini-Hochberg FDR
    n: 83 and 26 patients
  - about: MDS-UPDRS part III
    test: one-way ANOVA
    p: 0.036
    corrected: Benjamini-Hochberg FDR
    n: 83 and 26 patients
  - about: genetic status
    test: chi-squared test
    p: 0.043
    corrected: Benjamini-Hochberg FDR
    n: 83 and 26 patients
  depends_on:
  - dbscan-two-clusters
  criterion: >-
    The tests and families of M6 on the two DBSCAN clusters, noise patients left out (Table S8,
    note, "Significant differences are only considered between PD-0 & PD-1"; its counts give the
    printed genetic p-value without the noise group). Reproduced when MoCA, CTT1, CTT2, part III
    and genetic status have corrected p < 0.05 and the serial-7 count does not; partially
    reproduced when the three cognitive tests hold but another part fails.
- id: gmm-neurophysiology
  statement: The GMM clusters show the same ordering of aperiodic exponent and LZC as the K-Means
    clusters, with PD-0 having the flattest spectrum and highest LZC and PD-1 the steepest
    spectrum and lowest LZC, in both conditions.
  source: Table S10; Figure S5
  inferred: Read from the means of Table S10; the text only points to the table and figure.
  depends_on:
  - gmm-three-clusters
  criterion: >-
    Cluster means of the all-electrode exponent and LZC per participant (M2) on the GMM clusters
    (M4, M5 with Table S10). No test is reported. Reproduced when, in both conditions, the
    exponent is lowest in PD-0 and highest in PD-1, and LZC is highest in PD-0 and lowest in PD-1;
    partially reproduced when this holds in one condition. PermEn, tied between PD-1 and PD-2 at
    rest in the table (0.91), is reported only.
- id: dbscan-neurophysiology
  statement: Of the two DBSCAN clusters, PD-1 has a steeper aperiodic exponent and lower LZC and
    PermEn than PD-0, in both conditions.
  source: Table S11; Figure S6
  inferred: Read from the means of Table S11; the text only points to the table and figure.
  depends_on:
  - dbscan-two-clusters
  criterion: >-
    Means of the all-electrode exponent, LZC and PermEn per participant (M2) on the two DBSCAN
    clusters (M4), noise left out. PD-0 is the larger cluster (83 against 26), which names the
    clusters without using these features. No test is reported. Reproduced when the six
    differences (three measures, two conditions) have the stated direction; partially reproduced
    when four or five do.
EOF
python tools/claims_check.py claims/vered-2026.yaml paper/10.1002-mds.70348.txt
grep -n "—\|–" claims/vered-2026.yaml; grep -niw rather claims/vered-2026.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/vered-2026.yaml'))['claims'];ids=[c['id'] for c in d]
print(len(d),len(set(ids)),*[(k,sum(k in c for c in d)) for k in('quote','inferred','statistics','expected','criterion')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. One header statement rests on my memory of the two PermEn libraries, so I'm checking it against their source.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/lib/eh" "$TMPDIR/lib/an" && cd "$TMPDIR/lib" || exit
timeout 50 pip download -q --no-deps --no-binary :none: EntropyHub==2.0 -d eh 2>&1 | tail -2 &
timeout 50 pip download -q --no-deps antropy==0.1.6 -d an 2>&1 | tail -2 &
wait; ls eh an
for d in eh an; do (cd $d; for f in *.whl *.zip; do [ -f "$f" ] && unzip -qo "$f"; done; for f in *.tar.gz; do [ -f "$f" ] && tar xzf "$f"; done); done
f=$(find eh -name '_PermEn.py' | head -1); grep -n "Norm\|Logx\|return" "$f"; grep -rln "def LZC\|Lempel\|LempelZiv" eh --include=*.py
g=$(find an -name entropy.py | head -1); awk '/^def perm_entropy/{p=1} /^def spectral/{p=0} p' "$g" | tail -30
sed -n '/^def lziv/,/^def /p' "$g" | grep -n "normalize\|base\|log"
```

```
an:
antropy-0.1.6.tar.gz

eh:
EntropyHub-2.0-py3-none-any.whl
7:def PermEn(Sig, m=2, tau=1, Logx=2, Norm=False, Typex='none', tpx=-1):
39:        :Logx:  - Logarithm base, a positive scalar (enter 0 for natural log) 
40:        :Norm:  - Normalisation of ``Pnorm`` value, a boolean:
43:              * Note: Normalised permutation entropy is undefined for ``m`` = 1.
44:              ** Note: When ``Typex = 'uniquant'`` and ``Norm = True``, normalisation is calculated w.r.t. ``log(tpx^m)`` **
116:    if Logx == 0:
117:        Logx = np.exp(1)
122:    assert isinstance(Logx,(int,float)) and Logx>0, "Logx:     must be a positive value"
123:    assert isinstance(Norm,bool), "Norm:     must be boolean - False or True"
169:            Norm = 3            
263:        Perm[k] = -np.sum(Ppi*(np.log(Ppi)/np.log(Logx)))
265:        if Norm == 3:
266:            Pnorm[k] = Perm[k]/(np.log(tpx**(k+1))/np.log(Logx))
268:        elif Norm and k>0:
269:            Pnorm[k] = Perm[k]/(np.log(np.math.factorial(k+1))/np.log(Logx))
[... 49 more lines not kept]
```

**Agent**

The PermEn point holds. EntropyHub 2.0 also turns out to have no Lempel-Ziv function, so the paper's software attribution is swapped. I'll put that in the file.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/vered-2026.yaml';s=open(p).read()
a=s.index("#    ceiling of 1 of an entropy"); b=s.index("# M3 Matrix.")
s=s[:a]+"""#    ceiling of 1 of an entropy normalised by its maximum, so the scale of Table S9 is taken to
#    be the code's. In the source of the versions the code lists (EntropyHub 2.0, antropy 0.1.6),
#    EntropyHub's normalised output is the entropy in bits over the dimension minus 1, so the two
#    PermEn functions differ only by a constant factor, which the z-scoring removes, and
#    EntropyHub has no Lempel-Ziv function. The Methods are therefore read as having the two
#    names swapped, and the code is followed.
"""+s[b:]
open(p,'w').write(s)
E
sed -n 62,90p claims/vered-2026.yaml
python tools/claims_check.py claims/vered-2026.yaml paper/10.1002-mds.70348.txt; grep -niw rather claims/vered-2026.yaml; git status --short claims paper tools docs
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/vered-2026.yaml` is written with 46 claims, and the quote checker finds 0 problems. I did not commit anything.

## Text and code read
- **Paper:** the version of record (open access, PMC13518290), including Methods, Table 1 and the figure legends. The supplement text was included, with the clustering methods and Tables S1 to S11.
- **Figures:** no PDF was supplied, so I did not see main Figures 1 to 4. Of the supplementary figures I viewed only S7.
- **Code:** both linked repositories, `EEG-based-PD-Subtyping` at `e8c6780` and `EEG-Preprocessing-Toolkit` at `ce58170`. The paper names no commit for either.
- **Data:** the first repository also holds the paper's feature table and cluster assignments. I read only the header lines of two of those files, no values.

## Counts

| | Claims |
|---|---|
| Total | 46 |
| With a quote | 42 |
| Marked `inferred` (GMM and DBSCAN tables S7, S8, S10, S11) | 4 |
| With statistics | 18 |
| With expected values | 21 |
| With a criterion | 46 |

## Details the paper leaves open
- **Cluster names:** there is no rule for finding PD-0, PD-1 and PD-2 again in a new fit. The readings are matching to the published cluster means, or to the published assignments.
- **UMAP:** the version is open, because the requirements file lists the wrong package. The code's seed 42 is the main result, with the spread over other seeds shown.
- **EEG group tests:** the paper does not say whether controls are a fourth group, or which features share a correction. Both readings are named for each.
- **Resting power profiles:** the text says absolute power but also cites a relative-power figure. Both are named.
- **Walking, absolute power:** no test is given. Linear power is the main result, with logarithmic shown.
- **"Global" scalp shifts:** the authors judged this by eye. I named two readings, and their thresholds are my assumption, marked as such.
- **Feature importance:** the number of trials is not given, so 100 is used as a standard choice. Three readings cover the regional SD, and two cover the walking order.
- **PD-0 against PD-1:** how many EEG features must differ is not stated. Two readings are named.
- **Table 1:** the paper does not say whether its p-values are raw or corrected. Both are computed.

## Problems in the paper
- The genetic difference is called significant at P = 0.055. Both readings are named: at or below the printed value, or below 0.05.
- The Methods appear to swap the software for the two complexity measures: EntropyHub 2.0, the version the code lists, has no Lempel-Ziv function. I followed the code.
- PD-0 and PD-1 are both described as low in alpha compared with the other clusters, so the two statements cannot both hold strictly.

## Missing
- The linked code has no script that runs the clinical, robustness or feature-importance analyses, only their functions.
- The text and legends do not name the tests behind the asterisks in Figures 4 and S8, so those are not recorded as statistics.

## End of run

32 turns, 7 minutes, $2.55 at API prices, result: success.
