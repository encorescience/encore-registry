# spisak-2020 · claims · run 52908480977

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt; cat schemas/claims.schema.json; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers 2>/dev/null | head -20; cat papers/datasets/spisak-2020.yaml; ls questions | grep spisak; sed -n 1,420p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 421,860p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 861,1304p paper/*.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 861,1000p paper/*.txt | tail -n +8 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 861,1304p paper/*.txt | tail -n +8 | tail -c +28001 | head -c 14000; cd paper; for i in 1 2; do pdftotext -layout *MOESM${i}_ESM.pdf $TMPDIR/s$i.txt; wc $TMPDIR/s$i.txt; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "Quantitative sensory\|quantitative sensory\|^## \|cross-validat\|permutation" paper/*.txt | cut -c1-140; python3 -c "import fitz" ; python3 -c "import pypdf"; which mutool pdftotext gs qpdf; which uv pip; python --version; ls papers/match | grep -i spisak; cat papers/match/*spisak* | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## Measures/{n++} /^## Predictive model training/{p=1} /^## Visualization of the pred/{p=0} p' paper/*.txt; echo ======; awk '/Quantitative|QST/ && NR>1080' paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text and Methods are read. Next: the supplement PDFs, the paper's code, and the dataset's description.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p tools && python -m venv tools/v && tools/v/bin/pip -q install pymupdf 2>&1 | tail -2; R= cat > tools/x.py <<'E'
import sys,fitz
d=fitz.open(sys.argv[1]); print("PAGES",len(d))
for i,p in enumerate(d): print(f"\n=== {i+1}\n",p.get_text())
E
for i in 1 2; do tools/v/bin/python -I tools/x.py $R/paper/*MOESM${i}_ESM.pdf > s$i.txt; wc s$i.txt; done; head -c 24000 s1.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/spisakt/RPN-signature rpn 2>&1 | tail -3; cd rpn && git log -3 --format='%H %ad %s' && git ls-files | grep -v -i '\.nii\|\.png' | head -150; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds002608\"){latestSnapshot{tag description{Name Authors DatasetDOI ReferencesAndLinks} readme}}}"}' | head -c 4000
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent**

The dataset is Study 1 (Bochum), the training sample, re-uploaded from ds001900. Continuing with the rest of the supplement and the code. I'm leaving the repository's data files unopened.

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +23500 s1.txt | head -c 29000
```

```
omponent between HPT and CPT and another between HPT and MPT.
The current analysis is unable to decide between the above options.
Solution:
unsupervised dimension reduction analysis (Step 3).
6.3
Step 3. Principal Component Analysis
We perform a Principal Component Analysis (PCA) and investigate the contribution (“loadings”)
of each modality to the principal components of the data in order to determine, which interpretation
from above fits the data better. Significance of contributions will be investigated by a permutations
test.
Possible outcomes and interpretations:
• If we find a principal component that holds significant contributions from all three variables,
it can be considered as an evidence for a common shared component.
• If, to all of the principal components, there is at least one modality that does not have a
significant contribution, then there is, most probably, no component that is shared across all
three modalities, or the variance explained by this component is too small to be captured by
PCA.
Below we perform a PCA on the original (unpermuted) data and plot the contribution-matrix
(loadings).
[19]: scaler = RobustScaler()
[... 631 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +52500 s1.txt; cd rpn; git ls-files | grep -v -i 'framewise\|timeseries\|\.idea\|data/atlas' | tail -n +12 | cut -c1-120 | head -150; git log --format='%H %ad %s' --until=2020-02-01 | head -12
```

```
we import the required python modules and load the data (composite pain sensitivity,
RPN-score, regional timeseries).
[7]: # import neccessary modules and load all data
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns; sns.set()
sns.set(style="ticks")
import warnings
warnings.filterwarnings('ignore')
from sklearn.preprocessing import StandardScaler
from sklearn.externals import joblib
from tqdm import tqdm as tqdm_base
# just a hack for a tqdm progress bar issue in python 2 notebooks
# https://github.com/tqdm/tqdm/issues/375
def tqdm(*args, **kwargs):
if hasattr(tqdm_base, '_instances'):
for instance in list(tqdm_base._instances):
1

[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; cat PAINTeR/model.py PAINTeR/connectivity.py PAINTeR/qst.py PAINTeR/global_vars.py PAINTeR/utils.py
```

```
<persisted-output>
Output too large (47.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e418bdad-295d-4cc2-848c-9cd92d2d5d81/tool-results/bqcn97kik.txt

Preview (first 2KB):
import numpy as np
from scipy import stats
import statsmodels.api as sm
from sklearn.linear_model import ElasticNet
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn import preprocessing
from sklearn.pipeline import Pipeline
from sklearn.model_selection import LeaveOneOut
from sklearn.metrics import mean_squared_error, mean_absolute_error, median_absolute_error, r2_score, explained_variance_score
from sklearn.model_selection import GridSearchCV
from sklearn.model_selection import cross_val_predict
from sklearn.model_selection import cross_validate

import PAINTeR.plot as plot

def train(X, y, model, p_grid, nested=False, model_averaging=True, ):
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; C=e000e38214479527674c23ed43be8b067bee8023; git ls-tree -r --name-only $C | grep '\.py$\|\.ipynb$\|\.R$\|\.sh$\|README\|index.md'; git diff --stat $C HEAD -- PAINTeR pipeline scripts | cat; git show $C:PAINTeR/model.py | sed -n 45,330p
```

```
PAINTeR/__init__.py
PAINTeR/connectivity.py
PAINTeR/global_vars.py
PAINTeR/misc.py
PAINTeR/model.py
PAINTeR/plot.py
PAINTeR/qst.py
PAINTeR/utils.py
README.md
__init__.py
index.md
pipeline/pipeline_PAINTeR.py
pipeline/rpn-signature.py
scripts/bootstrap_learning.py
scripts/chord_diag.R
scripts/model_diag.py
scripts/predict.py
scripts/process_connectivity.py
scripts/process_tables.py
scripts/roi_plot.R
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; C=e000e38214479527674c23ed43be8b067bee8023; for f in connectivity qst global_vars utils misc; do echo "##### $f"; git show $C:PAINTeR/$f.py; done | head -c 29000
```

```
##### connectivity
import pandas as pd
import numpy as np
from PAINTeR import global_vars
from PAINTeR import model
from PAINTeR import plot
from sklearn.preprocessing import StandardScaler
from nilearn.connectome import ConnectivityMeasure
from sklearn.externals import joblib



def calculate_connectivity(table=global_vars._RES_BOCHUM_TABLE_,
                           fd_files=global_vars.bochum_fd_files,
                           ts_files=global_vars.bochum_ts_files,
                           atlas_file=global_vars._ATLAS_FILE_,
                           thres_mean_FD=0.15,
                           scrubbing=True,
                           scrub_threshold=0.15,
                           thres_perc_scrub=30,
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; C=e000e38214479527674c23ed43be8b067bee8023; for f in scripts/run_all.sh scripts/process_tables.py scripts/process_connectivity.py scripts/train_model.py scripts/train_model_single.py scripts/model_diag.py scripts/predict.py scripts/bootstrap_learning.py scripts/trace_back_model.py; do echo "##### $f"; git show $C:$f; done | cut -c1-300 | head -c 29500
```

```
##### scripts/run_all.sh
scripts/process_tables.py;
scripts/process_connectivity.py;
scripts/train_model.py;
scripts/predict.py;

scripts/model_diag.py;
scripts/trace_back_model.py


##### scripts/process_tables.py
#!/usr/bin/env python
import pandas as pd
import numpy as np
from PAINTeR import global_vars
from PAINTeR import misc
from PAINTeR import qst


# load tables
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; C=e000e38214479527674c23ed43be8b067bee8023; git show $C:PAINTeR/utils.py; git show $C:PAINTeR/misc.py | head -80; echo "#### PIPE"; git show $C:pipeline/pipeline_PAINTeR.py | head -c 19000
```

```
import numpy as np

def load_surface_obj(file):

    vertices = []
    faces = []
    try:
        f = open(file)
        for line in f:
            if line[:2] == "v ":
                index1 = line.find(" ") + 1
                index2 = line.find(" ", index1 + 1)
                index3 = line.find(" ", index2 + 1)

                vertex = (float(line[index1:index2]), float(line[index2:index3]), float(line[index3:-1]))
                vertex = (round(vertex[0], 2), round(vertex[1], 2), round(vertex[2], 2))
                vertices.append(vertex)

            elif line[0] == "f":
                face = []
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; C=e000e38214479527674c23ed43be8b067bee8023; git show $C:pipeline/rpn-signature.py | head -c 16000; for d in ds001900 ds002609 ds002610; do curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "{\"query\":\"{dataset(id:\\\"$d\\\"){latestSnapshot{tag description{Name} readme}}}\"}" | head -c 900; echo; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; C=e000e38214479527674c23ed43be8b067bee8023; for f in scripts/predict.py scripts/bootstrap_learning.py scripts/trace_back_model.py; do echo "##### $f"; git show $C:$f; done; for d in ds002605 ds002606 ds002607 ds002611 ds002612 ds002613; do curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d "{\"query\":\"{dataset(id:\\\"$d\\\"){latestSnapshot{description{Name}}}}\"}" | head -c 130; echo; done; git grep -n "ds00" $C -- '*.md' '*.py'
```

**Agent calls Bash**

```bash
cd $TMPDIR/rpn; git clone -q https://github.com/spisakt/PUMI ../pumi; cd ../pumi; git log --until=2019-12-31 -1 --format='%H %ad'; C=$(git log --until=2019-12-31 -1 --format=%H); git show $C:FuncProc.py 2>/dev/null | grep -n "def FuncProc_despike_afni" ; git ls-tree -r --name-only $C | grep '\.py$' | head -60
```

Result: the fetched text is not kept.

```
bea29696aa90e5581f08919e1a2cd9f569284984 Wed Dec 18 15:54:40 2019 +0100
194:def FuncProc_despike_afni(stdrefvol="mid",SinkTag="func_preproc", wf_name="func_preproc_dspk_afni", fwhm=0, carpet_plot=""):
AnatProc.py
FuncProc.py
__init__.py
anat_preproc/Anat2MNI.py
anat_preproc/Better.py
anat_preproc/Faster.py
anat_preproc/Func2Anat.py
anat_preproc/__init__.py
connectivity/NetworkBuilder.py
connectivity/SlidingWinNetworkBuilder.py
connectivity/TimeseriesExtractor.py
connectivity/__init__.py
func_preproc/Compcor.py
func_preproc/DataCensorer.py
func_preproc/FieldMapper.py
func_preproc/IcaAroma.py
func_preproc/MedianAngleCorr.py
func_preproc/MotionCorrecter.py
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > tools/r.py <<'E'
import sys,pymupdf
d=pymupdf.open(sys.argv[1])
for p in sys.argv[3:]:
    d[int(p)-1].get_pixmap(dpi=110).save(f"{sys.argv[2]}/p{p}.png")
E
tools/v/bin/python -I tools/r.py paper/*MOESM1_ESM.pdf . 13 37 39; head -60 s2.txt; grep -n -i "nested\|double dip\|circular\|optimis\|learning curve\|learning-curve" s2.txt | head -40; ls paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/pumi; C=bea29696aa90e5581f08919e1a2cd9f569284984; git show $C:FuncProc.py | sed -n 194,330p; echo "#### COMPCOR"; git show $C:func_preproc/Compcor.py | grep -v '^ *#' | sed -n 1,260p | cut -c1-170
```

```
def FuncProc_despike_afni(stdrefvol="mid",SinkTag="func_preproc", wf_name="func_preproc_dspk_afni", fwhm=0, carpet_plot=""):
    """
        Performs processing of functional (resting-state) images:

        Images should be already reoriented, e.g. with fsl fslreorient2std (see scripts/ex_pipeline.py)

        Workflow inputs:
            :param func: The functional image file.
            :param SinkDir: where to write important ouputs
            :param SinkTag: The output directory in which the returned images (see workflow outputs) could be found.

        Workflow outputs:
            :param



            :return: anatproc_workflow


        Tamas Spisak
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pumi; C=bea29696aa90e5581f08919e1a2cd9f569284984; echo "### TS"; git show $C:connectivity/TimeseriesExtractor.py | cut -c1-170 | head -420; echo "### MOCO"; git show $C:func_preproc/MotionCorrecter.py | grep -n -i "fd\|power\|jenk\|friston\|cost\|ref" | head -50; echo "### NUIS"; git show $C:func_preproc/NuissanceCorr.py | head -120 | cut -c1-150
```

```
### TS
def mist_modules(mist_directory, resolution="122"):
    # possible values for resolution: s7,s12,s20,s36,s64,s122,sROI,sATOM
    import pandas as pd

    resolution='s'+resolution
    mist_hierarchy_filename = mist_directory + '/' + 'Hierarchy/MIST_PARCEL_ORDER_ROI.csv'
    mist_hierarchy = pd.read_csv(mist_hierarchy_filename, sep=",")
    mist_hierarchy_res = mist_hierarchy[(resolution)]
    mist_hierarchy_res = mist_hierarchy_res.drop_duplicates()

    modul_indices = mist_hierarchy.loc[mist_hierarchy_res.index.values, ['s7', resolution]].sort_values(by=resolution)['s7']
    mist_s7_filename = mist_directory + '/' + 'Parcel_Information/MIST_7.csv'
    mist_s7 = pd.read_csv(mist_s7_filename, sep=";")

    labels = mist_s7.loc[modul_indices-1, ['roi', 'label']].reset_index()

    return labels['label'].values.tolist()


[... 492 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p37.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p39.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 1215,1218p paper/*.txt; cd $TMPDIR; tools/v/bin/pip -q download --no-deps mlxtend==0.17.0 -d mlx 2>&1 | grep -v notice; cd mlx && unzip -q -o *.whl && sed -n '/def permutation_test/,$p' mlxtend/evaluate/permutation.py | tail -75; cd ../pumi; git show bea29696aa90e5581f08919e1a2cd9f569284984:func_preproc/TemporalFiltering.py | grep -n -i "3dtp\|bandpass\|detrend\|despike" | head; cd ../rpn; git show e000e38214479527674c23ed43be8b067bee8023:PAINTeR/global_vars.py | grep -v 'timeseries/\|displacement/' | head -60; ls ~/work/encore-registry/encore-registry/claims | wc -l; grep -ln "^  data: with_inputs" ~/work/encore-registry/encore-registry/claims/*.yaml | head -3; grep -h -A2 "where:" ~/work/encore-registry/encore-registry/claims/*.yaml | head -12
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/tools/gen.py <<'E'
import sys
def tab(rows, n):
    out=[]
    for name,r2,p in rows:
        out.append(f"  - about: {name} against the predicted score\n    test: permutation-based linear model\n    statistic: R2 = {r2}\n    p: {p}\n    n: {n}")
    return "\n".join(out)
S1=[("median FD","0.014","0.506"),("maximum FD","0.004","0.705"),("percentage of scrubbed volumes","0.008","0.613"),("age","0.010","0.572"),("sex","0.000","0.943"),("BMI","0.012","0.511"),("days since the first day of the last menses","0.26","0.107"),("alcohol consumption","0.027","0.343"),("education","0.012","0.537"),("pain catastrophising (PCS)","0.000","0.958"),("self-reported pain sensitivity (PSQ)","0.011","0.551"),("depression (ADS-K)","0.002","0.789"),("state anxiety (STAI)","0.002","0.789"),("CDT","0.002","0.791"),("WDT","0.002","0.786"),("T50","0.039","0.255"),("GABA","0.048","0.205"),("glutamate/glutamine (GLX)","0.089","0.081"),("trait anxiety (STAI, Supplementary Table 3)","0.000","1.000")]
S2=[("median FD","0.026","0.339"),("maximum FD","0.030","0.304"),("percentage of scrubbed volumes","0.021","0.388"),("systolic blood pressure, MRI day","0.034","0.289"),("diastolic blood pressure, MRI day","0.026","0.352"),("MRI to QST delay","0.099","0.058"),("age","0.001","0.840"),("sex","0.081","0.089"),("BMI","0.010","0.555"),("days since the first day of the last menses","0.11","0.173"),("alcohol consumption","0.000","0.913"),("education","0.038","0.252"),("pain catastrophising (PCS)","0.062","0.136"),("self-reported pain sensitivity (PSQ)","0.017","0.437"),("depression (ADS-K)","0.021","0.390"),("sleep quality (PSQI)","0.008","0.600"),("state anxiety (STAI)","0.021","0.390"),("stress (PSQ20)","0.003","0.730"),("CDT","0.014","0.487"),("WDT","0.000","0.957"),("MDT","0.041","0.230"),("trait anxiety (STAI, Supplementary Table 3)","0.001","0.876"),("systolic blood pressure, QST day (Supplementary Table 3)","0.010","0.547"),("diastolic blood pressure, QST day (Supplementary Table 3)","0.002","0.816")]
S3=[("median FD","0.006","0.745"),("maximum FD","0.025","0.517"),("percentage of scrubbed volumes","0.057","0.324"),("systolic blood pressure, MRI day","0.000","0.943"),("diastolic blood pressure, MRI day","0.000","0.951"),("MRI to QST delay","0.001","0.880"),("age","0.080","0.240"),("sex","0.010","0.677"),("BMI","0.000","0.955"),("days since the first day of the last menses","0.33","0.078"),("pain catastrophising (PCS)","0.012","0.657"),("self-reported pain sensitivity (PSQ)","0.005","0.773"),("depression (ADS-K)","0.094","0.216"),("sleep quality (PSQI)","0.029","0.547"),("state anxiety (STAI)","0.094","0.216"),("stress (PSQ20)","0.127","0.134"),("CDT","0.019","0.579"),("WDT","0.055","0.334"),("MDT","0.027","0.502"),("trait anxiety (STAI, Supplementary Table 3)","0.040","0.412"),("systolic blood pressure, QST day (Supplementary Table 3)","0.013","0.723"),("diastolic blood pressure, QST day (Supplementary Table 3)","0.110","0.291")]
t=open(sys.argv[1]).read()
t=t.replace("@@S1@@",tab(S1,"Study 1, 35 participants after exclusions")).replace("@@S2@@",tab(S2,"Study 2, 37 participants after exclusions")).replace("@@S3@@",tab(S3,"Study 3, 19 participants after exclusions"))
W2="OpenNeuro ds002609 (raw images, titled RPN-signature_Study2 there); processed regional time series\n    and behavioural table in GitHub spisakt/RPN-signature at commit e000e38"
W3="GitHub spisakt/RPN-signature at commit e000e38 (processed regional time series and behavioural\n    table of the Szeged sample); no public raw images were found for Study 3"
t=t.replace("@@W2@@",W2).replace("@@W3@@",W3).replace("@@W23@@","Study 2 in OpenNeuro ds002609; Studies 2 and 3 as processed regional time series and\n    behavioural tables in GitHub spisakt/RPN-signature at commit e000e38")
open(sys.argv[2],"w").write(t)
E
cat > $TMPDIR/tools/t.yaml <<'E'
# Claims for Spisak et al. (2020), Nature Communications, "Pain-free resting-state functional brain
# connectivity predicts individual pain sensitivity", doi:10.1038/s41467-019-13785-z.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC6954277, JATS flattened), main text,
# tables and Methods, and the Supplementary Information PDF (Supplementary Tables 1 to 4, Figures 1 to
# 15, Notes 1 and 2). The Peer Review File was only skimmed and is not used. The Source Data file and
# the PDF of the main article were not supplied, so the main figures were read through their legends and
# the text. Quotes are from the main text. Values found only in the supplement are marked so.
#
# The dataset was not looked at. Its archive title ("RPN-signature_Study1") and readme say it is the
# paper's Study 1, used for model training and internal validation, uploaded again from ds001900, the
# accession the paper gives.
#
# Data the paper used
#   Study 1 (Bochum, training sample): 39 healthy volunteers, 35 after exclusions, the sample of the
#   paper's reference 8 (Zunhammer et al. 2016); age 26.1 +/- 3.9, 37% female. Philips Achieva X 3 T,
#   32 channels. T1 MPRAGE at 1 mm. Resting-state GE EPI, eyes open, TR 2500 ms, TE 35 ms, 40 slices of
#   3 mm with 0.3 mm gap, 3 x 3 mm in plane, 200 volumes, 5 dummy scans, 8 min 37 s. QST on the same
#   day, after the MRI: heat, cold and mechanical pain thresholds (HPT, CPT, MPT), cold and warmth
#   detection thresholds (CDT, WDT). Also age, sex, height, weight, day of menses, alcohol, education,
#   PSQ, PCS, STAI, ADS-K, T50 from tonic heat stimuli the day before, and MR spectroscopy GABA and
#   glutamate/glutamine (GLX).
#   Study 2 (Essen, external validation): 48 recruited, 37 analysed, Siemens Skyra 3 T.
#   Study 3 (Szeged, external validation): 29 recruited, 19 analysed, GE MR750w 3 T.
#   Studies 2 and 3 are not in this dataset; claims on them are `elsewhere`, and claims on the three
#   studies pooled are `with_inputs`.
#
# Code read
#   https://github.com/spisakt/RPN-signature at commit e000e38214479527674c23ed43be8b067bee8023
#   (2020-01-18, the last before later multi-centre work): PAINTeR/*.py (score, exclusions, scrubbing,
#   connectivity, model), scripts/*.py (training, prediction, permutation tests, confounders, bootstrap,
#   learning curve), pipeline/*.py (preprocessing). The repository also holds the authors' processed
#   data, behavioural tables, features and fitted model. File names were seen; none was opened.
#   https://github.com/spisakt/PUMI at commit bea29696aa90e5581f08919e1a2cd9f569284984 (2019-12-18), the
#   preprocessing library. The paper pins no commit of either.
#
# Methods shared by the claims (each criterion names the claims it builds on)
#   Preprocessing (Methods, fMRI preprocessing): FSL bet and fast on the T1; ANTs registration to the
#   1 mm MNI152 brain; boundary-based registration of the EPI to the T1 (FSL flirt); work in native
#   functional space without resampling; FSL mcflirt; AFNI despike; one general linear model with 6
#   anatomical CompCor components (eroded white matter plus ventricles), the 24 Friston motion
#   parameters and the linear trend; AFNI bandpass 0.008 to 0.08 Hz; then frames with FD (Power) above
#   0.15 mm dropped. The PUMI code takes 5 CompCor components (num_components=5) where the Methods say
#   6; the Methods are followed and 5 is a variant. No slice-timing correction or smoothing is in the
#   Methods or run by the code (fwhm=0). mcflirt refers to the middle volume, only the offending frame
#   is dropped and not its neighbours, and the first frame has FD 0 (code). The Methods do not give the
#   bet parameters; pipeline_PAINTeR.py uses 0.4 and gradient -0.1, with a comment to adjust them.
#   Table 4 lists 5 dummy scans; neither text nor code says they are in the files or drops volumes, so
#   none is dropped.
#   Exclusions (Methods): mean FD above 0.15 mm, or more than 30% of frames scrubbed, or HPT, CPT or MPT
#   beyond the normative 95% range in at least two of three. The code's limits are CPT 0 to 27.21 degC,
#   HPT 36.33 to 49.88 degC, MPT 2.48 to 6.35 (natural log of mN).
#   Connectivity (Methods, Functional connectivity analysis): mean time series of the 122 MIST parcels,
#   taken to native space and masked with the individual grey matter, plus the mean grey-matter signal;
#   123 by 123 partial correlations with nilearn; the 7503 values above the diagonal are the features.
#   The code z-scores each scrubbed series and calls ConnectivityMeasure(kind='partial correlation',
#   vectorize=True, discard_diagonal=True) with its default covariance estimator (Ledoit-Wolf).
#   Pain-sensitivity score (Methods, Calculation of pain sensitivity): mean of the z-scores of -HPT, CPT
#   and -MPT, z-scored on Study 1 for all studies. The Methods do not say whether the Study 1 mean and
#   SD are over all its participants or the 35 kept. qst.py and process_tables.py use the whole table,
#   before exclusions, with the population SD (ddof 0); this is followed and the 35 kept is a variant.
#   Permutation p-values (Methods, mlxtend): scripts/model_diag.py calls mlxtend permutation_test with
#   method 'approximate', 10000 rounds, seed 0. That function pools the observed and predicted values
#   and shuffles them together. It is the paper's test; shuffling the pairing only is a variant.
#
# Inconsistencies inside the paper, for the author
#   Motion exclusions in Study 3 are 7 in the Methods and 8 in Supplementary Table 2; 8 gives the 19
#   analysed. External explained variance is 18% and 17% in the Results and "18-19%" in the Discussion.
#   Supplementary Table 1 prints ">0.0001" for the Study 1 p-values where the Results print "<". In
#   Table 1 the depression and state-anxiety columns are identical in every study, so one may be a copy
#   of the other. The code lists 41 Study 1 time-series files against 39 recruited; Supplementary Table 2
#   says that cases with incidental findings are not shown.
schema_version: 2
paper: doi:10.1038/s41467-019-13785-z
claims:
- id: study1-motion-exclusions
  statement: In Study 1, 4 of the 39 participants are excluded for head motion and none for extreme
    pain thresholds, which leaves 35 with low motion (mean FD 0.08 mm, 7.1% of frames scrubbed).
  source: Methods, fMRI preprocessing, paragraph 4; Supplementary Tables 1 and 2
  quote: Participants were excluded from further analysis if the mean FD exceeded 0.15 mm, or when more
    then 30% of frames were scrubbed. This resulted in exclusion of 4, 8 and 7 participants in Samples
    1, 2 and 3, respectively
  expected:
  - quantity: Study 1 participants excluded for motion
    value: 4
    tolerance: 0.4
    unit: participants
  - quantity: mean over the participants kept of mean FD
    value: 0.08
    tolerance: 0.008
    unit: mm
  - quantity: mean over the participants kept of the percentage of frames scrubbed
    value: 7.1
    tolerance: 0.71
    unit: '%'
  criterion: FD by Power's method from the mcflirt parameters (Methods, fMRI preprocessing), 0 for the
    first frame (connectivity.py). A participant is excluded when mean FD exceeds 0.15 mm or more than
    30% of frames have FD above 0.15 mm. The pain-threshold screen of the Methods (Calculation of pain
    sensitivity), with the limits in connectivity.py, should exclude nobody. Reproduced when 4 are
    excluded for motion and both means are within tolerance; partially reproduced when only the count or
    only the means agree. The tolerance is 10%, as the SDs in Supplementary Table 1 (0.02 mm and 7.4%)
    describe the spread between people and not the uncertainty of the means. If the dataset holds a
    number of participants other than 39, the count is given with that number.
- id: study1-pain-sensitivity-range
  statement: The composite pain-sensitivity score of the 35 Study 1 participants ranges from -1.45 to
    1.52, with a robust range (5th to 95th percentile) of 2.57.
  source: Results, Functional connectivity-based prediction and multicentre validation, paragraph 4
  quote: In Study 1, QST-based pain sensitivity values ranged from −1.45 to 1.52 with a robust range
    (range between the 5th and 95th percentiles) of 2.57 (arbitrary units).
  depends_on:
  - study1-motion-exclusions
  expected:
  - quantity: lowest score
    value: -1.45
    tolerance: 0.145
    unit: a.u.
  - quantity: highest score
    value: 1.52
    tolerance: 0.152
    unit: a.u.
  - quantity: robust range, 95th minus 5th percentile
    value: 2.57
    tolerance: 0.257
    unit: a.u.
  criterion: Score as in the Methods, Calculation of pain sensitivity (mean of the z-scores of -HPT, CPT
    and -MPT; HPT and CPT the mean of the last five of six measurements, MPT the log-transformed
    geometric mean, natural log in qst.py), for the 35 participants kept. The Methods leave open which
    Study 1 participants give the mean and SD. The readings are (a) all with thresholds, before
    exclusions, with ddof 0, as process_tables.py does; (b) the 35 kept. Reproduced when all three
    values are within tolerance under one reading. The percentile interpolation is not given and the
    usual linear one is a standard choice.
- id: fig2b-internal-validation
  statement: In Study 1, resting-state connectivity predicts the pain sensitivity of left-out
    participants, with MSE 0.32, 39% explained variance and a correlation of 0.63 between predicted and
    observed scores.
  source: Figure 2b; Results, Functional connectivity-based prediction and multicentre validation,
    paragraph 5; Supplementary Table 1
  quote: In the internal validation (i.e. performance on left-out participant data) the model predicted
    pain sensitivity with a mean squared error of MSE 1 = 0.32 (p MSE,1 < 0.0001, Explained variance
    Expl. Var. 1 = 39%, Pearson’s r 1 = 0.63, p r,1 < 0.0001
  statistics:
  - about: mean squared error
    test: permutation test (mlxtend)
    statistic: MSE = 0.32
    p: 0.0001
    p_relation: "<"
    n: 35 participants
  - about: correlation of predicted and observed scores
    test: permutation test of Pearson's r (mlxtend)
    statistic: r = 0.63
    p: 0.0001
    p_relation: "<"
    n: 35 participants
  - about: correlation of predicted and observed scores, parametric (Supplementary Table 1)
    test: Pearson correlation
    statistic: r = 0.63
    p: 0.00006
    n: 35 participants
  depends_on:
  - study1-motion-exclusions
  - study1-pain-sensitivity-range
  - study1-optimal-hyperparameters
  expected:
  - quantity: mean squared error of the left-out predictions
    value: 0.316
    tolerance: 0.032
    unit: a.u. squared
  - quantity: explained variance
    value: 39.2
    tolerance: 3.9
    unit: '%'
  - quantity: Pearson's r of predicted and observed scores
    value: 0.63
    tolerance: 0.063
  - quantity: mean absolute error (Supplementary Table 1)
    value: 0.271
    tolerance: 0.027
    unit: a.u.
  criterion: Preprocessing, features and score as in the header. Pipeline as in the Methods (Predictive
    model training and validation) and model.py, RobustScaler, SelectKBest(f_regression), ElasticNet
    with max_iter 100000. The hyperparameters are those chosen by the leave-one-out grid search over all
    35 participants; the pipeline with those values is then refitted in a leave-one-out loop to predict
    each left-out participant (scripts/predict.py, evaluate_crossval_prediction). So scaling and feature
    selection are inside the loop, while the choice of hyperparameters is not. The Methods call the grid
    search itself the internal validation, which agrees with the code. A nested search, which model.py
    offers and train_model.py switches off, is shown as a variant. Explained variance has two readings,
    (a) 1 - MSE / mean squared deviation of the observed scores from their mean, as model.py prints
    first; (b) scikit-learn's explained_variance_score, which it also prints. p-values from the mlxtend
    test of the header, with -MSE, -MAE and r as statistics. Reproduced when MSE, explained variance and
    r are within tolerance and the permutation p-values of MSE and r are below 0.05; partially
    reproduced when both p-values are below 0.05 with r positive but a value is out of tolerance; not
    reproduced otherwise. MAE is reported beside them.
- id: study1-optimal-hyperparameters
  statement: The leave-one-out grid search in Study 1 selects K = 25 features, an L1/L2 ratio of 0.999
    and alpha = 0.005.
  source: Methods, Predictive model training and validation, paragraph 2
  quote: Optimal hyperparameters were found to be K = 25, L 1 /L 2 -ratio = 0.999 and alpha = 0.005.
  depends_on:
  - study1-motion-exclusions
  - study1-pain-sensitivity-range
  expected:
  - quantity: number of pre-selected features K
    value: 25
    tolerance: 2.5
    unit: features
  - quantity: L1/L2 ratio
    value: 0.999
    tolerance: 0
  - quantity: alpha
    value: 0.005
    tolerance: 0
  criterion: GridSearchCV with LeaveOneOut and negative mean squared error on the 35 participants
    (Methods; model.py). Grid of the Methods, K from 10 to 200 in steps of 5, L1/L2 ratio 0.1, 0.5, 0.7,
    0.9, 0.95, 0.99, 0.999, alpha 0.001, 0.005, 0.01, 0.05, 0.1, 0.5. The code's default is a shorter
    grid (K of 20, 25, 30, 35, 40, 45, 50, 60, 70 or 80, ratio 0.999 only), described there as for fast
    recalculation, and is a variant. The ratio and alpha are points of a grid, so their tolerance is 0.
    Reproduced when all three are selected; partially reproduced when the ratio is 0.99 or more and
    either K or alpha is the paper's. The cross-validated MSE at the paper's values is reported beside
    the best.
- id: fig2a-learning-curve
  statement: The learning curve in Study 1 suggests that the sample was large enough to reduce
    overfitting substantially and to generalise acceptably.
  source: Figure 2a; Results, Functional connectivity-based prediction and multicentre validation,
    paragraph 5
  quote: The learning-curve ( a ) suggests that the size of the training sample (Study 1) was sufficient
    to substantially reduce overfitting and improve generalisation.
  depends_on:
  - study1-optimal-hyperparameters
  criterion: The Methods do not describe the curve; the code does (model.py learning_curve and
    model_diag.py). For sample sizes 20, 22, 24, 26, 28, 30, 32, 34 and 35, ten random draws without
    replacement; in each, leave-one-out cross-validation of the pipeline at the selected
    hyperparameters; the median over folds of the training and of the test squared error, then the
    median over draws. The paper sets no threshold for "sufficient", so only the direction is judged.
    Reproduced when, at 35 participants against 20, the test error is lower and the gap between test and
    training error is smaller; partially reproduced when one of the two holds. The random draws have no
    seed in the code; any fixed seed is a standard choice.
- id: rpn-21-connections
  statement: The model fitted to Study 1 (the RPN-signature) is sparse, keeping 21 non-zero connections
    of 7503.
  source: Results, The predictive resting-state network of the pain sensitivity, paragraph 2; Table 2
  quote: The RPN-signature model, trained in Study 1, retained 21 non-zero links out of the total number
    of 7503 functional connections.
  depends_on:
  - study1-optimal-hyperparameters
  expected:
  - quantity: connections with a non-zero coefficient
    value: 21
    tolerance: 2.1
    unit: connections
  - quantity: connectivity features per participant
    value: 7503
    tolerance: 0
    unit: features
  criterion: Pipeline fitted to all 35 participants with the hyperparameters the paper reports, K = 25,
    ratio 0.999, alpha 0.005 (Results, paragraph 5; model.py). Non-zero elastic-net coefficients are
    counted, as in trace_back_model.py. The feature count follows from 122 regions and the mean
    grey-matter signal and must be exact. If the grid search of this analysis selects other values, the
    count under those is shown as a variant.
- id: rpn-four-strongest-connections
  statement: The four strongest predictive connections are posterior putamen with parietal operculum/
    posterior superior temporal gyrus, frontal pole with cerebellar lobule V, and right anterior crus II
    with lateral precentral gyrus, all positive, and supplementary motor cortex with posterior
    cerebellar lobule VI, negative.
  source: Results, The predictive resting-state network of the pain sensitivity, paragraph 3; Table 2;
    Supplementary Table 4
  quote: 'The most important positive predictive connections are found between: (i) the posterior putamen
    (pPut) and a region including parts of the parietal operculum and the posterior superior temporal
    gyrus (PO/pSTG); (ii) the frontal poles (FP) and the cerebellar lobule V; and (iii) the right
    anterior crus II of the cerebellum and the lateral precentral gyrus (lPrCG, primary motor cortex).
    The only negative predictor among the top four connections was a connection between the supplementary
    motor cortex and the posterior part of cerebellar lobule VI.'
  statistics:
  - about: PO/pSTG (119) with pPut (25), weight 0.270 (Supplementary Table 4)
    test: bootstrap, conditional on feature selection
    p: 0.0001
    p_relation: "<"
    corrected: none
    ci:
      level: 0.95
      low: 0.06
      high: 0.38
  - about: FP (75) with cerebellar lobule V (48), weight 0.245 (Supplementary Table 4)
    test: bootstrap, conditional on feature selection
    p: 0.0001
    p_relation: "<"
    corrected: none
    ci:
      level: 0.95
      low: 0.06
      high: 0.37
  - about: pCVI (9) with SMC (28), weight -0.200 (Supplementary Table 4)
    test: bootstrap, conditional on feature selection
    p: 0.001
    corrected: none
    ci:
      level: 0.95
      low: -0.37
      high: -0.02
  - about: R aCrus2 (62) with lPrCG (93), weight 0.150 (Supplementary Table 4)
    test: bootstrap, conditional on feature selection
    p: 0.0001
    corrected: none
    ci:
      level: 0.95
      low: 0.02
      high: 0.3
  depends_on:
  - rpn-21-connections
  expected:
  - quantity: weight of PO/pSTG (119) with pPut (25)
    value: 0.27
    tolerance: 0.11
  - quantity: weight of FP (75) with cerebellar lobule V (48)
    value: 0.245
    tolerance: 0.125
  - quantity: weight of pCVI (9) with SMC (28)
    value: -0.2
    tolerance: 0.17
  - quantity: weight of R aCrus2 (62) with lPrCG (93)
    value: 0.15
    tolerance: 0.13
  criterion: Coefficients of the model of rpn-21-connections, on the robust-scaled features. Regions by
    their original MIST 122 index (Table 2). Reproduced when these four pairs are the four largest
    absolute weights, with the signs given and the weights within tolerance; partially reproduced when
    all four have a non-zero weight of the right sign but are not the top four or are out of tolerance;
    not reproduced when any is absent or of the other sign. The tolerance is the distance from the
    weight to the nearer bound of the paper's 95% bootstrap interval (Supplementary Table 4).
- id: rpn-four-strongest-half-of-variance
  statement: The four strongest connections explain almost half of the variance in the predicted
    pain-sensitivity score.
  source: Results, The predictive resting-state network of the pain sensitivity, paragraph 3
  quote: Almost half of the variance in the predicted pain sensitivity score is explained by the four
    strongest connections.
  depends_on:
  - rpn-four-strongest-connections
  expected:
    quantity: share explained by the four strongest connections
    value: 0.5
    tolerance: 0.05
  criterion: Neither the Methods nor the code says how the share is computed. The readings are (a) R2 of
    a linear regression of the predicted score of the 35 Study 1 participants on their values of the
    four connections; (b) the squared correlation of the full predicted score with the partial score,
    the sum of the four weighted scaled connections; (c) the four absolute weights over the sum of all
    absolute weights, which is 0.49 from the weights in Table 2. In (a) and (b) the score is that of the
    model fitted to all 35, as left-out predictions come from models with other connections. "Almost
    half" is read as 0.5 with 10%. Reproduced when one reading is within tolerance; all are shown.
- id: rpn-global-signal
  statement: The global grey-matter signal contributes to the predicted score, through a negative weight
    on its connection with the left inferior parietal lobule.
  source: Results, The predictive resting-state network of the pain sensitivity, paragraph 3; Table 2;
    Supplementary Table 4
  quote: Several other interregional connections and, additionally, the global grey-matter signal was
    also found contribute to the predicted pain sensitivity.
  statistics:
  - about: L IPL (114) with mean grey matter, weight -0.086 (Supplementary Table 4)
    test: bootstrap, conditional on feature selection
    p: 0.009
    corrected: none
    ci:
      level: 0.95
      low: -0.2
      high: -0.004
  depends_on:
  - rpn-21-connections
  expected:
    quantity: weight of L IPL (114) with the mean grey-matter signal
    value: -0.086
    tolerance: 0.082
  criterion: Coefficient of this feature in the model of rpn-21-connections. Reproduced when it is
    negative and within tolerance, the distance to the nearer bound of the paper's 95% bootstrap interval;
    partially reproduced when another connection of the mean grey-matter signal has a non-zero weight;
    not reproduced when none has.
- id: supp-table4-bootstrap-weights
  statement: In a bootstrap conditional on feature selection, 16 of the 21 connections, those with the
    largest absolute weights, have an uncorrected p below 0.05, and the five weakest have not.
  source: Supplementary Table 4; Methods, Predictive model training and validation, paragraph 3
  inferred: Counted from the p column of Supplementary Table 4; no sentence states the number.
  depends_on:
  - rpn-21-connections
  expected:
    quantity: connections with bootstrap p below 0.05
    value: 16
    tolerance: 1.6
    unit: connections
  criterion: Methods, 10000 samples of 35 participants with replacement, connectivity and score resampled
    together, the model with the optimal hyperparameters fitted to each. As in bootstrap_learning.py,
    the features are fixed to the 25 of the original fit, and scaling and elastic net are refitted. The
    p-value of a connection is 1 minus the share of its non-zero bootstrap weights with the sign of the
    original weight, one-sided and uncorrected. The interval is the 2.5th to 97.5th percentile of the
    non-zero weights. The code sets no seed; any fixed seed is a standard choice.
- id: rpn-links-per-node
  statement: The predictive network is sparse, with 1.2 links per predictive node on average.
  source: Discussion, paragraph on the sparsity of the predictive network ("The identified predictive
    connectivity network is relatively sparse")
  quote: The identified predictive connectivity network is relatively sparse (a predictive node has on
    average 1.2 links)
  depends_on:
  - rpn-21-connections
  expected:
    quantity: mean number of predictive links per node with at least one
    value: 1.2
    tolerance: 0.12
    unit: links
  criterion: In the model of rpn-21-connections, twice the number of non-zero connections over the number
    of distinct nodes they touch, the mean grey-matter signal included. The paper does not say whether
    that signal counts as a node; leaving it out is a second reading. Reproduced when one is within
    tolerance.
- id: fig3-key-nodes
  statement: The nodes of the RPN-signature include regions commonly associated with pain (PO/SII,
    posterior putamen, SI, dlPFC, habenula, pgACC and anterior insula), while the posterior insula is
    not represented.
  source: Discussion, paragraph on the key nodes ("The key nodes of the RPN-signature"); Figure 3; Table 2
  quote: The key nodes of the RPN-signature, such as the PO/SII, pPut, SI, dlPFC, habenula (Hb), pgACC and
    aIns (Fig. 3 ), have commonly been associated with pain ... However, other brain areas often
    associated with nociception and pain, such as the posterior insula, are not directly represented in
    the predictive pattern
  depends_on:
  - rpn-21-connections
  criterion: Nodes with a non-zero connection in the model of rpn-21-connections, by MIST 122 index. From
    Table 2, PO/pSTG is 119, pPut 25, SI the postcentral regions 102 and 116, habenula 36, pgACC 115 and
    anterior insula 12. The paper does not say which node is the dlPFC; the readings are its middle
    frontal regions, (a) R aMFG 58 or (b) L vMFG 105. Reproduced when all seven regions have a
    connection (either index for SI and for dlPFC) and no parcel whose MIST label names the posterior
    insula has one; partially reproduced for four to six of the seven; not reproduced below four. That
    these regions are associated with pain comes from the literature and is not tested.
- id: table1-study1-no-confounds
  statement: In Study 1 the predicted pain-sensitivity score is not significantly associated with any
    imaging, demographic, psychological, detection-threshold, T50 or MR spectroscopy variable.
  source: Table 1, Study 1 rows; Supplementary Table 3; Results, Potential confounds and specificity to
    pain sensitivity, paragraph 2
  quote: The pain sensitivity score predicted by the RPN-signature was not significantly associated with
    any of the confounder variables ( p > 0.05 for all variables).
  statistics:
@@S1@@
  depends_on:
  - fig2b-internal-validation
  criterion: A claim of absence, judged on the paper's test. The left-out predictions of
    fig2b-internal-validation (Methods, Confounder analysis) against each variable of Table 1 and
    Supplementary Table 3, one at a time, in a permutation-based linear model, uncorrected, at p < 0.05.
    Reproduced when no variable is significant and not reproduced when any is; R2 is given for each. The
    number of permutations is not stated for this test and 10000, as elsewhere in the code, is a
    standard choice. model_diag.py computes the parametric p of the same regression (scipy linregress)
    in place of a permutation p; this is a variant. Education enters as the ordered code and sex as 0 or
    1, as in the code. Day of menses covers the women with a value. GABA and GLX are the means over
    pain-processing regions of reference 8 (Glx_mean and GABA_mean in the code). Mean FD, named in the
    Methods but not in the table, is reported beside them. A variable the dataset lacks is listed as not
    tested.
- id: table1-study1-largest-effects
  statement: In Study 1 the largest, though not significant, associations of the predicted score are with
    the day of the menstrual cycle (R2 = 0.26) and with glutamate/glutamine levels in pain-processing
    regions (R2 = 0.09).
  source: Results, Potential confounds and specificity to pain sensitivity, paragraph 2; Table 1
  quote: 'Effect size was, however, considerable for ... number of days from the first day of menses
    (Study 1: R 2 = 0.26, p = 0.11 ... and with Glutamate/Glutamine levels in pain-processing regions
    (measured by MR spectroscopy in Study 1: R 2 = 0.09, p = 0.08).'
  statistics:
  - about: days since the first day of the last menses
    test: permutation-based linear model
    statistic: R2 = 0.26
    p: 0.107
    n: women of Study 1 with a recorded day; number not stated
  - about: glutamate/glutamine (GLX)
    test: permutation-based linear model
    statistic: R2 = 0.089
    p: 0.081
    n: Study 1, 35 participants after exclusions
  depends_on:
  - table1-study1-no-confounds
  expected:
  - quantity: R2 of the predicted score with days since the first day of the last menses
    value: 0.26
    tolerance: 0.026
  - quantity: R2 of the predicted score with GLX
    value: 0.089
    tolerance: 0.0089
  criterion: R2 of the regressions of table1-study1-no-confounds. Reproduced when both are within
    tolerance; partially reproduced when one is, or when both are 0.09 or more, the paper's bound for a
    medium effect (Table 1, legend). The paper does not say whether women using hormonal contraceptives
    are included; the readings are (a) all women with a day recorded; (b) only those not using
    contraceptives.
- id: fig2c-external-validation-study2
  statement: The model trained on Study 1 predicts pain sensitivity in the independent Study 2, with MSE
    0.54, 18% explained variance and r = 0.43.
  source: Figure 2c; Results, Functional connectivity-based prediction and multicentre validation,
    paragraph 7; Supplementary Table 1
  quote: External validation (Fig. 2c, d ) revealed a considerable generalisability of the predictive
    model ... the mean squared prediction error was MSE 2 = 0.54 and MSE 3 = 0.17 , respectively (p MSE,2
    = 0.02, p MSE,3 = 0.03, Expl. Var . 2 = 18%, Expl. Var . 3 = 17%, Pearson’s r 2 = 0.43 and r 3 =
    0.47, p r,2 = 0.004 and p r,3 = 0.02 ).
  statistics:
  - about: mean squared error
    test: permutation test (mlxtend)
    statistic: MSE = 0.54
    p: 0.02
    n: 37 participants
  - about: correlation of predicted and observed scores
    test: permutation test of Pearson's r (mlxtend)
    statistic: r = 0.43
    p: 0.004
    n: 37 participants
  - about: mean absolute error (Supplementary Table 1)
    test: permutation test (mlxtend)
    statistic: MAE = 0.553
    p: 0.039
    n: 37 participants
  - about: correlation of predicted and observed scores, parametric (Supplementary Table 1)
    test: Pearson correlation
    statistic: r = 0.43
    p: 0.008
    n: 37 participants
  data: elsewhere
  where: @@W2@@
  depends_on:
  - rpn-21-connections
  expected:
  - quantity: mean squared error
    value: 0.536
    tolerance: 0.054
    unit: a.u. squared
  - quantity: explained variance
    value: 18.1
    tolerance: 1.8
    unit: '%'
  - quantity: Pearson's r of predicted and observed scores
    value: 0.43
    tolerance: 0.043
  - quantity: mean absolute error (Supplementary Table 1)
    value: 0.553
    tolerance: 0.055
    unit: a.u.
  criterion: The Study 1 model, scaling included, applied unchanged to the connectivity of the 37 Study 2
    participants kept, against scores z-scored on Study 1 (Methods). The Methods do not define explained
    variance and the code prints two forms. The readings are (a) 1 - MSE / mean squared deviation of the
    observed scores from the Study 1 mean, as model.py prints first; (b) scikit-learn's
    explained_variance_score; (c) as (a) from the Study 2 mean. p-values from the mlxtend test of the
    header. Reproduced when MSE, r and explained variance under one reading are within tolerance and the
    p-values of MSE and r are below 0.05; partially reproduced when both p-values are below 0.05 with r
    positive but a value is out of tolerance.
- id: fig2d-external-validation-study3
  statement: The model trained on Study 1 predicts pain sensitivity in the independent Study 3, with MSE
    0.17, 17% explained variance and r = 0.47.
  source: Figure 2d; Results, Functional connectivity-based prediction and multicentre validation,
    paragraph 7; Supplementary Table 1
  quote: External validation (Fig. 2c, d ) revealed a considerable generalisability of the predictive
    model ... MSE 3 = 0.17 , respectively (p MSE,2 = 0.02, p MSE,3 = 0.03, Expl. Var . 2 = 18%, Expl. Var
    . 3 = 17%, Pearson’s r 2 = 0.43 and r 3 = 0.47, p r,2 = 0.004 and p r,3 = 0.02 ).
  statistics:
  - about: mean squared error
    test: permutation test (mlxtend)
    statistic: MSE = 0.17
    p: 0.03
    n: 19 participants
  - about: correlation of predicted and observed scores
    test: permutation test of Pearson's r (mlxtend)
    statistic: r = 0.47
    p: 0.02
    n: 19 participants
  - about: mean absolute error (Supplementary Table 1)
    test: permutation test (mlxtend)
    statistic: MAE = 0.248
    p: 0.025
    n: 19 participants
  - about: correlation of predicted and observed scores, parametric (Supplementary Table 1)
    test: Pearson correlation
    statistic: r = 0.47
    p: 0.04
    n: 19 participants
  data: elsewhere
  where: @@W3@@
  depends_on:
  - rpn-21-connections
  expected:
  - quantity: mean squared error
    value: 0.173
    tolerance: 0.017
    unit: a.u. squared
  - quantity: explained variance
    value: 17.0
    tolerance: 1.7
    unit: '%'
  - quantity: Pearson's r of predicted and observed scores
    value: 0.47
    tolerance: 0.047
  - quantity: mean absolute error (Supplementary Table 1)
    value: 0.248
    tolerance: 0.025
    unit: a.u.
  criterion: As fig2c-external-validation-study2, on the 19 Study 3 participants kept. The code subtracts
    the Study 3 mean from the observed scores before computing the errors and their p-values (predict.py
    and model_diag.py), which the paper does not mention. The readings are (a) observed scores as the
    Methods define them; (b) observed scores centred on the Study 3 mean, as in the code. They cannot
    change r. Each is combined with the readings of explained variance of fig2c-external-validation-
    study2. Same rule for the outcome; the notes say whether a match needs the centring.
- id: studies23-pain-sensitivity-range
  statement: Pain-sensitivity scores range from -1.82 to 1.57 in Study 2 and from -1.2 to 0.55 in Study 3,
    with robust ranges of 2.3 and 1.43.
  source: Results, Functional connectivity-based prediction and multicentre validation, paragraph 7
  quote: QST-based pain sensitivity values ranged from −1.82 to 1.57 and from −1.2 to 0.55, with a robust
    range of 2.3 and 1.43, respectively.
  data: elsewhere
  where: @@W23@@
  expected:
  - quantity: Study 2 lowest score
    value: -1.82
    tolerance: 0.182
    unit: a.u.
  - quantity: Study 2 highest score
    value: 1.57
    tolerance: 0.157
    unit: a.u.
  - quantity: Study 2 robust range
    value: 2.3
    tolerance: 0.23
    unit: a.u.
  - quantity: Study 3 lowest score
    value: -1.2
    tolerance: 0.12
    unit: a.u.
  - quantity: Study 3 highest score
    value: 0.55
    tolerance: 0.055
    unit: a.u.
  - quantity: Study 3 robust range
    value: 1.43
    tolerance: 0.143
    unit: a.u.
- id: table1-study2-no-confounds
  statement: In Study 2 the predicted score is not significantly associated with any confounder variable.
  source: Table 1, Study 2 rows; Supplementary Table 3; Results, Potential confounds and specificity to
    pain sensitivity, paragraph 2
  quote: The pain sensitivity score predicted by the RPN-signature was not significantly associated with
    any of the confounder variables ( p > 0.05 for all variables).
  statistics:
@@S2@@
  data: elsewhere
  where: @@W2@@
  depends_on:
  - fig2c-external-validation-study2
  criterion: A claim of absence. Test and rule of table1-study1-no-confounds, on the scores the Study 1
    model predicts for Study 2.
- id: table1-study3-no-confounds
  statement: In Study 3 the predicted score is not significantly associated with any confounder variable.
  source: Table 1, Study 3 rows; Supplementary Table 3; Results, Potential confounds and specificity to
    pain sensitivity, paragraph 2
  quote: The pain sensitivity score predicted by the RPN-signature was not significantly associated with
    any of the confounder variables ( p > 0.05 for all variables).
  statistics:
@@S3@@
  data: elsewhere
  where: @@W3@@
  depends_on:
  - fig2d-external-validation-study3
  criterion: A claim of absence. Test and rule of table1-study1-no-confounds, on the scores the Study 1
    model predicts for Study 3.
- id: table1-studies23-largest-effects
  statement: In the external samples the predicted score has considerable, though not significant,
    associations with sex and the MRI to QST delay in Study 2, and with the day of the menstrual cycle in
    Studies 2 and 3.
  source: Results, Potential confounds and specificity to pain sensitivity, paragraph 2; Table 1
  quote: 'Effect size was, however, considerable for sex (Study 2: R 2 = 0.08, p = 0.09), number of days
    from the first day of menses (Study 1: R 2 = 0.26, p = 0.11, Study 2: R 2 = 0.11, p = 0.17, Study 3:
    R 2 = 0.33, p = 0.08), time difference between the MRI and QST measurements (Study 2: R 2 = 0.1, p =
    0.06)'
  statistics:
  - about: sex, Study 2
    test: permutation-based linear model
    statistic: R2 = 0.081
    p: 0.089
  - about: days since the first day of the last menses, Study 2
    test: permutation-based linear model
    statistic: R2 = 0.11
    p: 0.173
  - about: days since the first day of the last menses, Study 3
    test: permutation-based linear model
    statistic: R2 = 0.33
    p: 0.078
  - about: MRI to QST delay, Study 2
    test: permutation-based linear model
    statistic: R2 = 0.099
    p: 0.058
  data: elsewhere
  where: @@W23@@
  depends_on:
  - table1-study2-no-confounds
  - table1-study3-no-confounds
  expected:
  - quantity: R2 with sex, Study 2
    value: 0.081
    tolerance: 0.0081
  - quantity: R2 with days since the first day of the last menses, Study 2
    value: 0.11
    tolerance: 0.011
  - quantity: R2 with days since the first day of the last menses, Study 3
    value: 0.33
    tolerance: 0.033
  - quantity: R2 with the MRI to QST delay, Study 2
    value: 0.099
    tolerance: 0.0099
- id: suppfig6-threshold-correlations
  statement: Over the three studies, the pain thresholds are moderately consistent with each other
    (McDonald's omega 0.62), with significant correlations of HPT with CPT (-0.51) and of HPT with MPT
    (0.19) but not of CPT with MPT.
  source: Supplementary Note 1, Question Q1, Steps 1 and 2; Supplementary Figures 6 and 7; Discussion,
    paragraph on the single pain thresholds ("As HPT, CPT and MPT are mediated")
  quote: The observed moderate internal consistency and the specific correlation structure across the
    distinct pain thresholds have experiment-specific and neurobiological interpretations
  statistics:
  - about: HPT with CPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = -0.51
    p: 0.0001
    p_relation: "<"
  - about: HPT with MPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.19
    p: 0.0336
  - about: CPT with MPT, not significant
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = -0.067
    p: 0.2651
  - about: mean absolute correlation of the three pairs
    test: permutation test (mlxtend)
    statistic: mean absolute r = 0.255
    p: 0.0001
    p_relation: "<"
  data: with_inputs
  expected:
  - quantity: r of HPT with CPT
    value: -0.506
    tolerance: 0.051
  - quantity: r of HPT with MPT
    value: 0.193
    tolerance: 0.019
  - quantity: McDonald's omega, total
    value: 0.62
    tolerance: 0.062
  - quantity: mean absolute r of the three pairs
    value: 0.255
    tolerance: 0.026
  criterion: As in Supplementary Note 1, participants kept after exclusions in the three studies pooled
    (91, less any with a missing value). Pearson correlations of HPT, CPT and log MPT, with one-sided
    mlxtend permutation tests in the direction coded there, 10000 rounds, seed 0; omega total from
    omega() of the R package psych with its defaults. Reproduced when the HPT with CPT and HPT with MPT
    correlations have p < 0.05, CPT with MPT does not, and the values are within tolerance; partially
    reproduced when the pattern of significance holds and a value is out of tolerance. Studies 2 and 3
    come from outside the dataset (see the claims on them for where). Study 1 alone is a variant.
- id: suppfig8-shared-component
  statement: A component shared by all three pain modalities shapes the pain thresholds; the mechanical
    threshold loads significantly on the first principal component, which the thermal thresholds drive.
  source: Supplementary Note 1, Question Q1, Step 3; Supplementary Figure 8; Discussion, paragraph on the
    single pain thresholds ("As HPT, CPT and MPT are mediated")
  quote: Further, our Supplementary Note 1 corroborated previous results 38 showing that a shared component
    of pain processing does shape pain thresholds in all three investigated pain modalities.
  statistics:
  - about: loading of MPT on the first principal component
    test: permutation test, one-sided, 10000 permutations of MPT
    statistic: loading = 0.221
    p: 0.049
  data: with_inputs
  depends_on:
  - suppfig6-threshold-correlations
  expected:
  - quantity: absolute loading of HPT on the first component
    value: 0.745
    tolerance: 0.075
  - quantity: absolute loading of CPT on the first component
    value: 0.424
    tolerance: 0.042
  - quantity: absolute loading of MPT on the first component
    value: 0.221
    tolerance: 0.022
  criterion: As in Supplementary Note 1, the pooled sample of suppfig6-threshold-correlations; -HPT, CPT
    and -MPT scaled with RobustScaler; principal component analysis with 3 components; loadings are the
    component vectors times the root of the explained variance. MPT is permuted 10000 times and p is the
    share of permuted loadings above the observed one. Reproduced when p < 0.05 and the loadings are
    within tolerance; partially reproduced when p < 0.05 only. The paper's p is at the threshold (0.049,
    and 0.05 in the printed run of 1000), so the p is given to three decimals. The first component is
    given the sign that makes the HPT loading positive, as the sign of a component is arbitrary.
- id: suppfig10-composite-captures-shared-component
  statement: The composite pain-sensitivity score captures the shared component; it correlates with the
    first principal component of the thresholds (0.93) and with each of the three thresholds.
  source: Supplementary Note 1, Question Q2; Supplementary Figures 9 and 10; Discussion, paragraph on the
    single pain thresholds ("As HPT, CPT and MPT are mediated")
  quote: We found that this modality-independent component is captured by both the RPN-score and the
    composite pain sensitivity score used as prediction target.
  statistics:
  - about: composite score with the first principal component
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.93
    p: 0.0001
    p_relation: "<"
  - about: composite score with HPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = -0.78
    p: 0.0001
    p_relation: "<"
  - about: composite score with CPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.71
    p: 0.0001
    p_relation: "<"
  - about: composite score with MPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = -0.64
    p: 0.0001
    p_relation: "<"
  data: with_inputs
  depends_on:
  - suppfig8-shared-component
  expected:
  - quantity: r of the composite score with the first component
    value: 0.926
    tolerance: 0.093
  - quantity: r of the composite score with HPT
    value: -0.78
    tolerance: 0.078
  - quantity: r of the composite score with CPT
    value: 0.706
    tolerance: 0.071
  - quantity: r of the composite score with MPT
    value: -0.64
    tolerance: 0.064
  criterion: Pooled sample and first component of suppfig8-shared-component; one-sided mlxtend permutation
    tests, 10000 rounds, seed 0 (Supplementary Note 1). Reproduced when all four have p < 0.05 and are
    within tolerance; partially reproduced when all four have p < 0.05 with the signs given.
- id: suppfig11-12-prediction-by-modality
  statement: The predicted score is robust to which pain thresholds make up the composite; over the three
    studies it correlates with each two-modality composite (0.40 to 0.46) and with each single threshold
    (HPT -0.44, CPT 0.36, MPT -0.24).
  source: Supplementary Note 1, Question Q3; Supplementary Figures 11 and 12; Discussion, paragraph on the
    single pain thresholds ("As HPT, CPT and MPT are mediated")
  quote: As expected from these results, the RPN-score was found to be relatively robust to the choice of
    pain threshold measures to construct the composite score and was significantly associated to the
    single thresholds.
  statistics:
  - about: predicted score with the composite of HPT and CPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.46
    p: 0.0001
    p_relation: "<"
  - about: predicted score with the composite of HPT and MPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.43
    p: 0.0001
    p_relation: "<"
  - about: predicted score with the composite of CPT and MPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.40
    p: 0.0001
    p_relation: "<"
  - about: predicted score with HPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = -0.44
    p: 0.0001
    p_relation: "<"
  - about: predicted score with CPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = 0.36
    p: 0.0005
  - about: predicted score with MPT
    test: permutation test of Pearson's r (mlxtend), one-sided
    statistic: r = -0.24
    p: 0.0129
  data: with_inputs
  depends_on:
  - fig2b-internal-validation
  - fig2c-external-validation-study2
  - fig2d-external-validation-study3
  expected:
  - quantity: r with the composite of HPT and CPT
    value: 0.458
    tolerance: 0.046
  - quantity: r with the composite of HPT and MPT
    value: 0.429
    tolerance: 0.043
  - quantity: r with the composite of CPT and MPT
    value: 0.4
    tolerance: 0.04
  - quantity: r with HPT
    value: -0.436
    tolerance: 0.044
  - quantity: r with CPT
    value: 0.356
    tolerance: 0.036
  - quantity: r with MPT
    value: -0.24
    tolerance: 0.024
  criterion: Pooled participants kept after exclusions (Supplementary Note 1), with left-out predictions
    for Study 1 (predict.py writes them to the table the note loads) and external predictions for Studies
    2 and 3. Two-modality composites are the mean of two z-scores with the Study 1 means and SDs printed
    in the note (HPT 44.21297 and 2.799718, CPT 14.35385 and 7.595601, log MPT 3.617695 and 0.801178).
    One-sided mlxtend permutation tests, 10000 rounds, seed 0. Reproduced when all six have p < 0.05 and
    are within tolerance; partially reproduced when all six have p < 0.05 with the signs given.
- id: suppfig13-no-modality-bias
  statement: The predicted score shows no bias against any pain modality; its correlation with each single
    threshold is no weaker than expected from its correlation with the composite score.
  source: Supplementary Note 1, Question Q4; Supplementary Figure 13; Discussion, paragraph on the single
    pain thresholds ("As HPT, CPT and MPT are mediated")
  quote: Finally, the RPN-score does not introduce bias toward/against any of involved sensory modalities
  statistics:
  - about: HPT
    test: one-sided test against simulated scores
    p: 0.873
  - about: CPT
    test: one-sided test against simulated scores
    p: 0.583
  - about: MPT
    test: one-sided test against simulated scores
    p: 0.166
  data: with_inputs
  depends_on:
  - suppfig11-12-prediction-by-modality
  criterion: A claim of absence, judged on the test of Supplementary Note 1. 1000 simulated scores (seed
    1), each the composite score plus orthogonalised Gaussian noise so that its correlation with the
    composite equals that of the predicted score (0.48 in the paper), give a null distribution of
    correlations with each threshold. The p-value is the share of simulated correlations weaker than the
    observed one. Reproduced when p is 0.05 or more for all three; not reproduced when any is below.
- id: suppfig14-robust-to-noise
  statement: Prediction tolerates noise added to all regional signals better than the same amount of noise
    added to the final prediction.
  source: Supplementary Note 2, Step 1; Supplementary Figure 14; Results, Potential confounds and
    specificity to pain sensitivity, last paragraph
  quote: Supplementary Note 2 suggests that the RPN-signature displays a remarkable robustness to potential
    parcellation-related issues (e.g. susceptibility artefacts, drop-out effects, noise or suboptimal
    parcellation).
  data: with_inputs
  depends_on:
  - rpn-21-connections
  - fig2c-external-validation-study2
  - fig2d-external-validation-study3
  criterion: As in Supplementary Note 2, the model fitted to Study 1 is applied to all three studies
    pooled (Study 1 predictions are here not left-out). Gaussian noise with the mean and SD of each
    variable, times a weight, is added at 10 weights from 0 to 4, 100 times each (seed 0); the reference
    adds noise of the same weight, with the mean and SD of the predictions, to the predictions. The
    correlation with the observed composite score is averaged at each weight. The text says the noise is
    added to the regional time series, while the code printed in the note adds it to the connectivity
    features. The readings are (a) time series; (b) features. Reproduced when, under one reading, the
    mean correlation is above the reference at all nine non-zero weights; partially reproduced for five
    to eight. The note gives no test for "significantly better".
- id: suppfig15-robust-to-dropout
  statement: Prediction survives the loss of regions; the average correlation stays significant with up to
    19 of 21 dropped at random, and falls steadily as more are dropped.
  source: Supplementary Note 2, Step 2; Supplementary Figure 15; Results, Potential confounds and
    specificity to pain sensitivity, last paragraph
  quote: Supplementary Note 2 suggests that the RPN-signature displays a remarkable robustness to potential
    parcellation-related issues (e.g. susceptibility artefacts, drop-out effects, noise or suboptimal
    parcellation).
  data: with_inputs
  depends_on:
  - suppfig14-robust-to-noise
  expected:
    quantity: largest number dropped with a mean correlation above 0.206
    value: 19
    tolerance: 1.9
  criterion: As in Supplementary Note 2, model and pooled sample of suppfig14-robust-to-noise. For 0 to 21
    dropped, 50 random draws each (seed 0), and the mean correlation of predicted and observed scores
    against 0.206, the r the note gives for p = 0.05. The text speaks of regions with their time course
    set to zero, while the code printed in the note sets to zero the values of randomly chosen predictive
    connections, of which there are 21. The readings are (a) regions; (b) connections, as in the code.
    Reproduced when, under one reading, the mean stays above 0.206 for every number up to one within
    tolerance of 19 and is lower at 19 dropped than at none.
E
python3 $TMPDIR/tools/gen.py $TMPDIR/tools/t.yaml claims/spisak-2020.yaml
python tools/claims_check.py claims/spisak-2020.yaml paper/10.1038-s41467-019-13785-z.txt; echo ----; python tools/claims_check.py claims/spisak-2020.yaml paper/*.txt $TMPDIR/s1.txt
grep -n -i "rather\|—" claims/spisak-2020.yaml; git status --short
python3 - <<'E'
import yaml;d=yaml.safe_load(open('claims/spisak-2020.yaml'));c=d['claims'];ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
for x in c:
  for k in x.get('depends_on',[]):assert k in ids,k
  print(x['id'],x.get('data','dataset'))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts .idea | head; git check-ignore -v scripts; python3 - <<'E'
p='claims/spisak-2020.yaml';s=open(p).read()
old="""  - quantity: Study 3 robust range
    value: 1.43
    tolerance: 0.143
    unit: a.u.
"""
new=old+"""  criterion: Scores of the 37 and 19 participants kept, z-scored on the Study 1 mean and SD (Methods,
    Calculation of pain sensitivity). The Methods take the mechanical threshold over five ascending and
    five descending runs, while process_tables.py leaves out the first pair and uses the other four, and
    sets negative cold readings to -0.1 degC. The Methods are followed and the code's choice is a
    variant. The Study 1 mean and SD have the two readings of study1-pain-sensitivity-range. Reproduced
    when all six values are within tolerance under one reading; partially reproduced when the three
    values of one study are.
"""
assert s.count(old)==1
s=s.replace(old,new)
open(p,'w').write(s)
E
python tools/claims_check.py claims/spisak-2020.yaml paper/*.txt $TMPDIR/s1.txt; sed -n 95,130p claims/spisak-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/spisak-2020.yaml` with 27 claims, and every quote was found in the paper text. I did not look at the dataset's data.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC6954277), including Methods and tables.
- **Supplement:** the Supplementary Information PDF (Tables 1–4, Figures 1–15, Notes 1 and 2). I only skimmed the peer review file and did not use it.
- **Code:** `spisakt/RPN-signature` at e000e38 and `spisakt/PUMI` at bea2969. The paper names no commit for either. The first repository also holds the authors' processed data, which I left unopened.
- **Dataset:** the archive title and readme say ds002608 is the paper's Study 1, the training sample.

**Claims**

| | Count |
|---|---|
| Claims | 27 |
| With quotes (all from the main text) | 26 |
| Inferred (counted from Supplementary Table 4) | 1 |
| With statistics | 15 |
| With a criterion | 27 |
| Testable on Study 1 alone | 14 |
| On Studies 2 and 3, held elsewhere | 6 |
| On the three studies pooled | 7 |

**Quote checker**
- **Main text only (the command you gave):** no quote or schema problems, but it exits non-zero. It lists 18 statistical values that are printed only in the supplement PDF.
- **With the extracted supplement text added:** 0 problems.

**Details left open, with the readings named**
- **Score scaling:** the mean and SD come from all Study 1 participants (as the code does) or from the 35 kept.
- **Explained variance:** the code prints two forms. For Studies 2 and 3 there is also a choice of which study's mean to use as baseline.
- **Study 3 error:** observed scores are used as the Methods define them, or centred on the Study 3 mean. The code centres them, and the paper does not mention it.
- **"Almost half of the variance":** joint R², squared correlation of the partial score, or share of absolute weights. The last gives 0.49 from Table 2.
- **Links per node:** the global signal counts as a node or does not.
- **dlPFC node:** parcel 58 or parcel 105.
- **Day of menses:** all women with a recorded day, or only those not using contraceptives.
- **Noise and drop-out tests:** applied to time series or regions (the text), or to connectivity features (the code).

**Choices worth checking**
- **Internal validation:** the hyperparameters were chosen on all 35 participants, so this is not nested cross-validation. The criterion follows that, with a nested search as a variant.
- **Permutation test:** the mlxtend function shuffles observed and predicted values together. The criterion keeps this as the paper's test, with paired shuffling as a variant.
- **Methods against code:** where they differ (6 or 5 CompCor components, hyperparameter grid, confounder p-values, pinprick runs used), the Methods are followed and the code's choice is a variant.

**Missing or inconsistent in the paper**
- The main article PDF and the Source Data file were not supplied, so I read the main figures from their legends and text. No claim was dropped for this.
- I found no public raw images for Study 3. Study 2 is on OpenNeuro as ds002609.
- The paper cites ds001900, which no longer exists; ds002608 replaces it.
- In Table 1, the depression and state-anxiety columns are identical in all three studies, so one may be a copying error. This and smaller inconsistencies are noted in the file's opening comment.

## End of run

31 turns, 6 minutes, $2.83 at API prices, result: success.
