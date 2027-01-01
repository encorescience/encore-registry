# karimi-rouzbahani-2025 · claims · run 53115604131

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; ls -la paper claims; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 375
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper schemas; wc paper/*.txt; ls claims | grep -v '^\.' | head -50; cat schemas/claims.schema.json; grep -rl ds004100 --include=*.yaml --include=*.md --include=*.json . | head
```

**Agent calls Bash**

```bash
sed -n 50,400p tools/claims_check.py | head -c 20000
```

```
for text in texts:
        frags = fragments if " " in text else [f.replace(" ", "") for f in fragments]
        pos = 0
        for f in frags:
            i = text.find(f, pos)
            if i < 0:
                break
            pos = i + len(f)
        else:
            return True
    return False


def printed_forms(v: float) -> set[str]:
    """Ways a paper prints a number: 0.002, .002, 2 × 10-5, 2e-5, 0.00002, 10-10."""
    out = {f"{v:g}", f"{v:g}".lstrip("0") if abs(v) < 1 else f"{v:g}"}
    if 0 < abs(v) < 1:
        m, e = f"{v:.3e}".split("e")
        m, e = f"{float(m):g}", str(int(e))
        out |= {f"{m}×10{e}", f"{m} × 10{e}", f"{m} x 10{e}", f"{m}x10{e}", f"{m}e{e}"}
[... 43 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00454.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/karimi-rouzbahani-2025.yaml papers/match/openneuro-ds004100.yaml; which pdftotext pdftoppm; pdftotext -layout paper/*.pdf - | head -400
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-netn_a_00454.supp-netn-9-2-798-s001.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR" && git clone https://github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity code 2>&1 | tail -3; cd code && git log --oneline | head; git rev-parse HEAD; git ls-files | head -100; wc -l $(git ls-files | grep -E '\.(m|py|md|yaml)$' | head -80)
```

```
Cloning into 'code'...
0ffc3fb Initial_upload
0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e
Pap_Classification_of_channels_usampling_per_epoch_sel.m
Pap_Classification_of_channels_usampling_plotting_ANOVA.m
Pap_Classification_of_channels_usampling_pooled_trials_epchs.m
Pap_Measures_SOZ_NON_plotting.m
Pap_Measures_across_contacts_and_time_comparison_plotting.m
Pap_Measures_across_time_comparison_plotting.m
Pap_Measures_cross_time_correlation.m
Pap_Measures_cross_time_correlation_SOZ_NON.m
Pap_Measures_plotting.m
Pap_method_visulisation.m
   415 Pap_Classification_of_channels_usampling_per_epoch_sel.m
   239 Pap_Classification_of_channels_usampling_plotting_ANOVA.m
   424 Pap_Classification_of_channels_usampling_pooled_trials_epchs.m
   230 Pap_Measures_SOZ_NON_plotting.m
   203 Pap_Measures_across_contacts_and_time_comparison_plotting.m
   226 Pap_Measures_across_time_comparison_plotting.m
   243 Pap_Measures_cross_time_correlation.m
[... 5 more lines not kept]
```

**Agent**

The code repository is small (10 MATLAB scripts, one commit, 0ffc3fb). I am reading it now, and looking for a way to read the supplement PDF, since poppler is not installed.

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat Pap_Measures_SOZ_NON_plotting.m Pap_Measures_plotting.m
```

```
% This code classifies resected and non-resected contacts within each patient
clc
clear all
close all
addpath(genpath('bayesFactor-master'))

%% Featrues
% all
% without corr, te, gpfit and ccm
connectivities={'cce','di',...
    'dtf','dcoh','pdcoh',...
    'sgc','gd','psi','lmfit',...
    'anm','cds','reci',...
    'igci'};

net_feats={'_InStrgth','_OutStrgth','_SrcPassTim','_ClustCoef','_Eccent','_NodBtw'};
net_feats_detailed={'in strength','out strength','source passage time','clustering coefficient','eccentricity','node betweenness'};
ppr_ordrd_connectivities={'ANM','IGCI','CDS','RECI','CCE','DI',...    
                          'GD','PSI','DTF','DCOH','PDCOH','SGC',...
                          'LMFIT'};
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat Pap_Classification_of_channels_usampling_pooled_trials_epchs.m
```

```
clc
clear all;
close all;
%% Classification: Within ictal or interictal
ictal_or_inter='interictal';
all_patients=[1:39 41:56]; % patient indices

addpath(genpath('F:\RESEARCH\Hamid\Matlab\Tools\dkbsl-matlab_smote-41e4193'))

p=0;
for Patient=all_patients % patient indices
    if strcmp(ictal_or_inter,'interictal')
        if Patient==2
            trials=2;
        else
            trials=1:2;
        end
    else
        if (Patient==2 || Patient==6 || Patient==27)
            trials=1;
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat Pap_Measures_cross_time_correlation_SOZ_NON.m Pap_Measures_cross_time_correlation.m
```

```
% This code classifies resected and non-resected contacts within each patient
clc
clear all
close all
addpath(genpath('bayesFactor-master'))

%% Featrues
% without corr, te, gpfit and ccm
connectivities={'cce','di',...
    'dtf','dcoh','pdcoh',...
    'sgc','gd','psi','lmfit',...
    'anm','cds','reci',...
    'igci'};

net_feats={'_InStrgth','_OutStrgth','_SrcPassTim','_ClustCoef','_Eccent','_NodBtw'};

ff=0;
for i=1:length(connectivities)
    for j=1:length(net_feats)
        ff=ff+1;
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat Pap_Classification_of_channels_usampling_plotting_ANOVA.m; cat Pap_Measures_across_time_comparison_plotting.m
```

```
%% BF Anova 4 factors
clc;
clear all;
close all;
addpath(genpath('bayesFactor-master'))
participants_info=tdfread(['F:\RESEARCH\Hamid\Multicentre dataset\ds004100\participants.tsv']);
subjects_analysed=[1:25 27:40 42:45 47:58]; % already remove 41 becuase "data" does not exist

ictal_or_inter='ictal';
t=0;
if strcmp(ictal_or_inter,'ictal')
    load(['Connectiv_classif_oversamp_pooled_Seizure.mat']);
elseif strcmp(ictal_or_inter,'interictal')
    load(['Connectiv_classif_oversamp_pooled_Interictal.mat']);
end

t=t+1;
ff=1; % 1= all feaures included
iter_equalis=1;
iter_rand=1;
[... 445 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in ['fitz','pypdf','PyPDF2','pdfminer','pdfplumber','pypdfium2']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,e)
"; which mutool qpdf gs uv pip convert
```

```
Exit code 1
fitz No module named 'fitz'
pypdf No module named 'pypdf'
PyPDF2 No module named 'PyPDF2'
pdfminer No module named 'pdfminer'
pdfplumber No module named 'pdfplumber'
pypdfium2 No module named 'pypdfium2'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && cat Pap_Measures_across_contacts_and_time_comparison_plotting.m; cat Pap_Classification_of_channels_usampling_per_epoch_sel.m
```

```
% This code classifies resected and non-resected contacts within each patient
clc
clear all
close all
addpath(genpath('bayesFactor-master'))

%% Featrues
% without corr, te, gpfit and ccm
connectivities={'cce','di',...
    'dtf','dcoh','pdcoh',...
    'sgc','gd','psi','lmfit',...
    'anm','cds','reci',...
    'igci'};

ppr_ordrd_connectivities={'ANM','IGCI','CDS','RECI','CCE','DI',...
    'GD','PSI','DTF','DCOH','PDCOH','SGC',...
    'LMFIT'};

ppr_ordrds=[10 13 11 12 1 2 7 8 3 4 5 6 9];

[... 599 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && grep -vE '^\s*$' Pap_method_visulisation.m | head -450
```

```
% This code extracts features from the interictal and ictal recordings
% and saves the extracted features in new files
% Some features are extracted using external functions which should be
% available in paths accissible to Matlab
% INPUTS: epoched and cleaned data from C1_ds4100_ictal_interictal_epoching
% OUTPUTS: features data to be used by C3_Separating_target_non_target_contacts_all_feats
%% Feature extraction
clc
clear all;
close all;
% adding eeglab toolbox
addpath(genpath('F:\Toolbox\eeglab2021.1'))
ictal_or_inter='interictal'; % 'ictal' or 'interictal'
Patient=23
if Patient==1
    Patient_initials='060';
    modality='seeg';
    ictal_trials=[1:3];
    inter_ictal_trials=[1:2];
elseif Patient==2
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
R= cd "$TMPDIR" && mkdir -p pdflib supp && pip install -q --target pdflib pypdfium2 pillow 2>&1 | tail -3; cat > r.py <<'E'
import sys; sys.path.insert(0,sys.argv[3])
import pypdfium2 as p
d=p.PdfDocument(sys.argv[1]); print(len(d))
for i,pg in enumerate(d):
    print('=== PAGE',i+1); print(pg.get_textpage().get_text_range())
    pg.render(scale=2).to_pil().save(f"{sys.argv[2]}/p{i+1:02d}.png")
E
python3 -I r.py "$R"/paper/*.pdf supp pdflib; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is readable. I will look at its figure pages, and the rest of the visualisation script, which holds the channel sampling and epoch code.

**Agent calls Bash**

```bash
cd "$TMPDIR/code" && grep -vE '^\s*$' Pap_method_visulisation.m | tail -n +440; cd "$TMPDIR" && ls -la supp
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p08.png"
}
```

```
end
gap=2;
for ch=1:size(signal_tmp,1)
    y=signal_tmp(ch,span);
    x=mean(y);
    if channels_soz_inds(ch)==1
        plot([1:length(y)]+gap*Fs,(y-x)+ch*scaling,'color',[0.9 0.3 0.3],'linewidth',2);
    elseif channels_gray_inds(ch)==0
        plot([1:length(y)]+gap*Fs,(y-x)+ch*scaling,'color',[0.3 0.3 0.9],'linewidth',2);
    else
        plot([1:length(y)]+gap*Fs,(y-x)+ch*scaling,'color',[0.3 0.3 0.3],'linewidth',2);
    end
    h=text(Fs/2.5,ch*scaling,channels_id{ch});
    if channels_soz_inds(ch)==1
        h.Color=[0.9 0.3 0.3];
    elseif channels_gray_inds(ch)==0
        h.Color=[0.3 0.3 0.9];
    else
        h.Color=[0.3 0.3 0.3];
    end
[... 158 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p12.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/p09.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd "$TMPDIR" && git clone -q --depth 1 https://github.com/DynamicsAndNeuralSystems/pyspi pyspi; git clone -q --depth 1 https://github.com/klabhub/bayesFactor bf; git clone -q --depth 1 https://github.com/brainlife/BCT bct 2>&1|tail -1
for d in pyspi bf bct; do echo $d $(git -C $d rev-parse HEAD); done
cd pyspi; ls pyspi pyspi/statistics; grep -n "normalise\|zscore\|detrend" pyspi/data.py pyspi/calculator.py | head -40; cat pyspi/statistics/causal.py | head -230; grep -nE "^\.|^  [A-Z]|^    -|fs|fmin|fmax|kernel|estim|method" pyspi/config.yaml | head -330
```

**Agent calls Bash**

```bash
cd "$TMPDIR"; grep -n "scale" bf/+bf/ttest2.m bf/+bf/ttest.m | head -20; for f in strengths_dir mean_first_passage_time charpath clustering_coef_wd betweenness_wei distance_wei weight_conversion; do p=$(find bct -name $f.m | head -1); echo "=== $p"; grep -vE '^\s*$' "$p" | head -75; done
```

```
pyspi 23d2e9f07a1851b710a525f68d8c21c2857ec312
bf 8253c13ed86b9b7e3c974633c82d95391e994581
bct 049f05bbf564cfd66cf4d942f7695c3d081b13d8
pyspi:
__init__.py
__main__.py
_compat.py
_logging.py
_parallel.py
base.py
calculator.py
configs
data
data.py
lib
quality.py
statistics
utils.py

pyspi/statistics:
[... 283 more lines not kept]
```

```
bf/+bf/ttest2.m:16:% scale - Scale of the Cauchy prior on the effect size  [sqrt(2)/2]
bf/+bf/ttest2.m:47:p.addParameter('scale',sqrt(2)/2);
bf/+bf/ttest2.m:71:[bf10,pValue] = bf.ttest('T',T,'N',N,'scale',p.Results.scale,'tail',p.Results.tail);
bf/+bf/ttest.m:17:% scale - Scale of the Cauchy prior on the effect size  [sqrt(2)/2]
bf/+bf/ttest.m:59:p.addParameter('scale',sqrt(2)/2);
bf/+bf/ttest.m:99:% scale numerator = (1+T.^2/(N-1)).^(-N/2);
bf/+bf/ttest.m:101:% Here we use the scale  (Checked against Morey's R package and
bf/+bf/ttest.m:103:r = p.Results.scale;
=== bct/BCT/2019_03_03_BCT/strengths_dir.m
function [is,os,str] = strengths_dir(CIJ)
%STRENGTHS_DIR      In-strength and out-strength
%
%   [is,os,str] = strengths_dir(CIJ);
%
%   Node strength is the sum of weights of links connected to the node. The
%   instrength is the sum of inward link weights and the outstrength is the
%   sum of outward link weights.
%
%   Input:      CIJ,    directed weighted connection matrix
%
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
grep -liE "openneuro|atlas" claims/*.yaml | head -60 | tr '\n' ' '; grep -lE "Harvard-Oxford|atlas" claims/*.yaml | xargs grep -n "with_inputs" | head; grep -n -i "atlas" docs/*.md | head
```

```
claims/aerts-2018.yaml claims/alatorre-cruz-2022.yaml claims/aminoff-2015.yaml claims/anjum-2024.yaml claims/arbabi-2023.yaml claims/arsenault-2019.yaml claims/atanas-2023.yaml claims/bai-2025.yaml claims/bakalar-2023.yaml claims/bakker-2025.yaml claims/bech-2026.yaml claims/berg-2020.yaml claims/bezmaternykh-2021.yaml claims/bierlich-2024.yaml claims/bjerke-2021.yaml claims/boran-2019.yaml claims/brands-2024.yaml claims/brennan-2016.yaml claims/bressan-2026.yaml claims/brezovec-2022.yaml claims/broadway-2018.yaml claims/brys-2023.yaml claims/bursley-2016.yaml claims/campbell-2023.yaml claims/capurro-2026.yaml claims/cavanagh-2018.yaml claims/cavanagh-2019.yaml claims/cavanagh-2021.yaml claims/celotto-2020.yaml claims/cera-2014.yaml claims/chan-2024.yaml claims/ciaramelli-2021.yaml claims/costabile-2023.yaml claims/curic-2024.yaml claims/davatolhagh-2025.yaml claims/dimakopoulos-2022.yaml claims/domhof-2021.yaml claims/duncan-2009.yaml claims/dvali-2025.yaml claims/eichert-2020.yaml claims/emmorey-2025.yaml claims/fedele-2020.yaml claims/feierstein-2006.yaml claims/feng-2021.yaml claims/freedberg-2020.yaml claims/gao-2016.yaml claims/garcia-2025.yaml claims/gaston-2023.yaml claims/gherman-2018.yaml claims/glassburn-2026.yaml claims/grandjean-2019.yaml claims/gregory-2021.yaml claims/grootswagers-2024.yaml claims/guo-2017.yaml claims/gurunandan-2020.yaml claims/hammer-2015.yaml claims/hassall-2022.yaml claims/holtze-2021.yaml claims/holtze-2022.yaml claims/horiuchi-2020.yaml claims/arbabi-2023.yaml:39:# data: with_inputs and claims on transcriptomes alone are data: elsewhere. The Scala et al. mouse
claims/arbabi-2023.yaml:226:  data: with_inputs
claims/arbabi-2023.yaml:251:  data: with_inputs
claims/arbabi-2023.yaml:397:  data: with_inputs
claims/arbabi-2023.yaml:444:  data: with_inputs
claims/arbabi-2023.yaml:619:  data: with_inputs
claims/arbabi-2023.yaml:681:  data: with_inputs
claims/arbabi-2023.yaml:707:  data: with_inputs
claims/arbabi-2023.yaml:746:  data: wit
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/pyspi"; git fetch -q --tags --depth 1; git tag | tr '\n' ' '; git log -1 --format=%cd; grep -rniE "transpos|orientation|source.*target|row.*column" CHANGELOG* docs/*hang* 2>/dev/null | head -40; T=$(git tag | grep -E '^v?(1\.0|0\.4)' | head -1); echo T=$T; git show $T:pyspi/config.yaml | grep -nE "^\.|^  [A-Z]|^    (labels|configs)|^    +- |fs|fmin|fmax|kernel|estim|method|statistic" | grep -nE -A14 "AdditiveNoise|ConditionalDist|RegressionErr|InformationGeo|CausalEntropy|CausallyCond|DirectedInfo|GroupDelay|PhaseSlope|DirectedTransfer|DirectedCoh|PartialDirected|SpectralGranger|LinearModel" | head -260
```

**Agent calls Bash**

```bash
cd "$TMPDIR/pyspi"; for t in $(git tag); do echo "$t $(git log -1 --format=%cd --date=short $t)"; done; T=$(git tag | grep -E '^v?(1\.0|0\.4)' | head -1); git show $T:pyspi/statistics/spectral.py | sed -n 1,420p; git show $T:pyspi/data.py | grep -n normalise
```

```
pynats-v0.1 v0.0-alpha v0.1.0 v0.2.0 v0.3 v0.4 v0.4.1 v0.4.2 v1.0.0 v1.0.1 v1.0.2 v1.0.3 v1.1.0 v1.1.1 v2.0.0 v2.0.1 v2.0.2 v3.0.0 v3.0.0rc1 v3.0.0rc2 v3.0.0rc3 v3.0.1 Tue Dec 29 18:47:18 2026 +1100
CHANGELOG.md:64:  - **`FeatureMutualInfo`** (4): `fmi_acf1_w-50_gaussian`, `fmi_sd_w-50_gaussian`, `fmi_acf1_w-25_gaussian` and `fmi_sd_w-25_gaussian`, the mutual information from a feature of the source in a sliding window of 50 or 25 samples (its lag-1 autocorrelation or its standard deviation) to the target's next value (Nguyen, McMullin, Lizier & Fulcher 2025).
CHANGELOG.md:75:  - **`TimeLaggedMutualInfo` over a range of lags** (2): `tlmi_peak_L-10_kraskov_NN-4_DCE-AUTO`, the largest mutual information from the source to the target over lags of 1 to 10 samples, and `tlmi_lag_L-10_kraskov_NN-4`, the lag at which it is largest, a `timing` (Vastano & Swinney 1988).
CHANGELOG.md:136:- Results tables written by 2.x (pickle) do not load; the directed spectral SPIs are transposed; many estimator values change (see [Changed](#changed) and "Further value changes").
CHANGELOG.md:246:**Orientation and sign.**
CHANGELOG.md:248:- **Directed spectral SPIs were transposed.**
CHANGELOG.md:250:  pyspi's convention is **row = source, column = target**, and all directed SPIs now follow it.
CHANGELOG.md:251:  **Results computed with 2.x for these SPIs need transposing.**
CHANGELOG.md:253:- **`ccm_*` was transposed.**
CHANGELOG.md:255:- **`dcorrx_*`, `mgcx_*` and `coint_aeg_*` are transposed relative to 2.x**: the lagged distance measures follow the published definition with the source on the row, and `coint_aeg_*` regresses the column on the row (as `lmfit_*` does).
CHANGELOG.md:273:  It summed `H(Y^i)/i` minus the causal entropy, which measures the target's self-predictability: with an independent source it returned 0.007 at target autocorrelation 0 and 1.53 at 0.95.
CHANGELOG.md:278:  KSG standardises each coordinate, as JIDT does, and breaks ties deterministically: in each series wit
[... 211 more lines not kept]
```

```
pynats-v0.1 2022-09-13
v0.0-alpha 2021-02-10
v0.1.0 2021-12-17
v0.2.0 2022-02-21
v0.3 2022-05-12
v0.4 2023-01-10
v0.4.1 2024-02-09
v0.4.2 2024-02-14
v1.0.0 2024-03-15
v1.0.1 2024-03-16
v1.0.2 2024-04-11
v1.0.3 2024-04-22
v1.1.0 2024-05-21
v1.1.1 2024-08-27
v2.0.0 2025-04-13
v2.0.1 2025-04-18
v2.0.2 2026-10-13
v3.0.0 2026-11-30
v3.0.0rc1 2026-11-23
v3.0.0rc2 2026-11-24
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/pyspi"; sed -n 244,262p CHANGELOG.md; sed -n 314,322p CHANGELOG.md; grep -n "group delay\|\`gd_\|phase_slope\|\`psi_" CHANGELOG.md | head -12; git show v1.1.1:pyspi/statistics/infotheory.py | grep -nE "class CausalEntropy|class DirectedInfo" -A32 | head -90; git show v1.1.1:pyspi/statistics/misc.py | grep -n "class LinearModel" -A40; grep -nE "class .*Yang|InformationGeo" -A25 <(git show v1.1.1:pyspi/statistics/causal.py) | head -40
```

```
- `pyspi/lib/ids/LICENSE.txt` was not shipped, despite MIT requiring it, and `LICENSE.txt` had been altered by a global find-and-replace ("technological *statistics*"); both are fixed.

**Orientation and sign.**

- **Directed spectral SPIs were transposed.**
  `SpectralGrangerCausality` (both methods), `DirectedCoherence`, `PartialDirectedCoherence`, `GeneralizedPartialDirectedCoherence`, `DirectedTransferFunction` and `DirectDirectedTransferFunction` reported `A[i, j]` as the influence *of j on i*, the opposite of every other directed SPI.
  pyspi's convention is **row = source, column = target**, and all directed SPIs now follow it.
  **Results computed with 2.x for these SPIs need transposing.**
  Undirected spectral SPIs are unaffected.
- **`ccm_*` was transposed.**
  pyEDM's `a:b` column is `a`'s shadow manifold predicting `b`, which is evidence that `b` drives `a`; it is now stored at `A[b, a]`.
- **`dcorrx_*`, `mgcx_*` and `coint_aeg_*` are transposed relative to 2.x**: the lagged distance measures follow the published definition with the source on the row, and `coint_aeg_*` regresses the column on the row (as `lmfit_*` does).
- **Cointegration `aeg` was forced to be symmetric.**
  The cache wrote each value to both `(i, j)` and `(j, i)`, so the reported value depended on process order; `aeg` is now `directed`.
- **Wavelet phase-slope index lost its direction.**
  pyspi filled the upper triangle of the backend's lower-triangular result without negating it, so `psi[i, j] == psi[j, i]`.
  The fill now happens per frequency, before the band statistic, so `mean` is antisymmetric.
  `fmin=0` also asked for an unbounded period; `fmin` is now resolved against the data-supported floor, and the cycle count is capped so the wavelet fits the signal.
- **Antisymmetric SPIs reported themselves as not signed.**
  Every SPI that reads a factorisation that did not converge now warns, naming the ordered pairs (for nonparametric `sgc`, the number of pairs), and the Calculator 
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
T=paper/10.1162-netn_a_00454.txt; grep -nE "higher in strength in|first passage time" $T | cut -c1-160 | head; python3 - <<'E'
ones=3;t2=6;t3=18;t4=6;t5=55-33
print(ones+2*t2+3*t3+4*t4+5*t5, t5)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/karimi-rouzbahani-2025.yaml <<'E'
# Claims for Karimi-Rouzbahani & McGonigal (2025), "Directionality of neural activity in and out of
# the seizure onset zone in focal epilepsy", Network Neuroscience, doi:10.1162/netn_a_00454, tested
# on OpenNeuro ds004100 (the paper cites version 1.1.3).
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md. Nothing of the dataset's files was looked at.
#
# TEXT READ. The full text as served by PubMed Central (PMC12226147, JATS flattened): main text,
# Methods, legends. The supplement (PDF: Table S1, Text S1, Figures S1 to S5), read in full, with the
# Bayes factors (BF) and medians printed in Figures S1 to S5 read from the page images. The PDF of the
# main article was not supplied, so the numbers printed inside Figures 3 to 6 (each BF, each r and P of
# Figure 4, the median AUCs of Figure 6A) were not read. Claims on those figures rest on the text.
#
# CODE READ. github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity, commit
# 0ffc3fb5fc4d6cbc449b42e7ab4c3b57104fdc1e: ten MATLAB scripts (Pap_*.m) for plotting, statistics and
# classification, and Pap_method_visulisation.m, which repeats the preprocessing for one patient. It
# does NOT hold the scripts that ran PySpi, drew the channels or computed the node metrics. To see what
# the named toolboxes do, their public code was read: PySpi (github.com/DynamicsAndNeuralSystems/pyspi,
# tags v0.4 and v1.1.1, and CHANGELOG.md at 23d2e9f), the Brain Connectivity Toolbox (BCT, copy at
# github.com/brainlife/BCT 049f05b) and bayesFactor (github.com/klabhub/bayesFactor 8253c13).
#
# DATA THE PAPER USED. 57 patients with ECoG (grid/strip) or SEEG, then resection or ablation; two left
# out (one without interictal, one without ictal recordings), so 55 (Table 1: Engel I 35, Engel II-IV
# 20; SEEG 35, ECoG 20). Two interictal recordings per patient and 1 to 5 ictal ones (110 and 204 in the
# Methods). The code runs 109 and 203 over its 55 patients: HUP064 has interictal run 2 only, and HUP158
# (one ictal run, no interictal) is left out. Seizure onset zone (SOZ) contacts are those whose
# status_description in the channels table contains "soz" (Pap_method_visulisation.m); surgical
# outcome, target, lesion status and implant come from participants.tsv (the ANOVA script).
#
# SHARED METHOD, cited in the criteria as M1 to M7.
# M1 Signals. Bad channels, as marked in the dataset, dropped. Resampled to 256 Hz and a 60 Hz notch
#   applied (Methods, Preprocessing); the code's filter is a 55 to 65 Hz bandstop after resampling.
#   No re-referencing is described, so signals are used as stored.
# M2 Contacts. At most 30 per patient: all SOZ contacts, the rest drawn at random from non-SOZ contacts
#   in grey matter and at least 10 mm from other contacts; drawn 10 times, and a patient's result is the
#   average of the 10 (Methods, Preprocessing). The code goes through contacts in file order and keeps
#   a non-SOZ contact when it is 10 mm or more from every contact kept so far. Grey matter in the code
#   is a contact whose MNI coordinate gets a label without "White" from atlas 3 of the mni2atlas
#   tool; unlabelled contacts are excluded.
# M3 Epochs. Three 2 s epochs per recording. Interictal: 0-2, 59-61 and 118-120 s of a 2 min window
#   (the code takes the first 2 min of the file). Ictal: the first 2 s from seizure onset, the last 2 s
#   before its end, and 2 s halfway (Methods, Calculation of Directed Connectivity Measures).
# M4 Connectivity. PySpi's 13 directed measures, on the full 0-128 Hz band and averaged over it for the
#   spectral ones: ANM, IGCI, CDS, RECI, CCE, DI (information theory), GD, PSI, DTF, DCOH, PDCOH, SGC
#   (frequency domain), LMFIT (time domain). Text S1 fixes CCE and DI to a Gaussian estimator and a
#   history of 10 (the PySpi releases read default to 5), SGC to the nonparametric method, LMFIT to
#   ridge regression. PySpi z-scores each series by default. Before the network step the code takes the
#   absolute value of CCE, GD and PSI, replaces IGCI, LMFIT, CDS and RECI by 1/|value|, leaves the
#   other six as they are, and sets undefined values to 0 (Pap_method_visulisation.m).
# M5 Node metrics, from BCT (Methods, Node Metrics), one value per contact: in strength (sum of inward
#   weights), out strength (sum of outward weights), first passage time, clustering coefficient,
#   eccentricity (longest shortest path), betweenness centrality.
# M6 Patient values. Within each recording and epoch, the absolute metric is rescaled over the
#   patient's contacts to 0-1 (minus minimum, over range), then averaged over SOZ and over non-SOZ
#   contacts, over the 3 epochs and over recordings: one SOZ and one non-SOZ value per patient
#   (Pap_Measures_plotting.m; the Methods do not mention the rescaling).
# M7 Test. Bayes factor t test with a JZS prior (Methods, Statistical Analysis). The code calls
#   bf.ttest2, a two-sample (unpaired) test, default Cauchy scale sqrt(2)/2, on the 55 SOZ and 55
#   non-SOZ values. BF > 10 is evidence for a difference, BF < 1/10 for none, between is
#   insufficient. The direction is the sign of the difference of the group means.
#   The Methods do not say paired or unpaired, so the code is followed and a paired test is a variant.
#
# OPEN DETAILS, fixed by neither paper nor code, cited in the criteria as O1 to O6. The readings named
# are all to be run where a criterion cites them.
# O1 Direction of the spectral matrices. The Methods define in strength by inward links. PySpi before
#   3.0, the releases that existed when the paper was written, returned DTF, DCOH, PDCOH and SGC with
#   entry (i,j) as the influence of j on i, the transpose of its other directed measures (its
#   CHANGELOG, "Directed spectral SPIs were transposed"). BCT reads (i,j) as i to j. The paper does
#   not give the PySpi version or say the matrices were transposed; its Figure 1 legend says columns are
#   sources and rows destinations. Readings: (a) in and out strength true to the Methods' definition,
#   each measure oriented by what its entries mean; (b) PySpi's pre-3.0 output passed to BCT unchanged,
#   so that in and out are exchanged for DTF, DCOH, PDCOH and SGC. Reading (a) is the main one.
# O2 Path-based metrics need lengths, not weights. Readings: (a) lengths are 1/weight of the matrix of
#   M4, as BCT documents; (b) the matrix of M4 is passed as the length matrix unchanged.
#   Concerns eccentricity and betweenness.
# O3 First passage time is a pairwise matrix in BCT; the paper does not say how it becomes one value
#   per contact. Readings: (a) mean over destinations of the time from the contact (the code's label is
#   "source passage time"); (b) mean over starting contacts of the time to reach it.
# O4 The contact cap when SOZ contacts number 30 or more. Readings: (a) all SOZ contacts are kept and no
#   limit applies to them, with too few or no non-SOZ contacts left making the patient missing; (b) a
#   random 30 of all eligible contacts.
# O5 The PySpi release. Use one that existed when the paper was written (before 3.0) and name it; later
#   releases changed several estimators.
# O6 Paper internal: 125 frequency bins are quoted, while a 2 s epoch at 256 Hz gives more. The bins
#   follow from the epoch and cannot be set apart; no reading is needed.
# Bands for "partially reproduced" are this file's, as the paper has none.
#
# OUTSIDE DATA. M2 needs a brain atlas to name the tissue at each contact, unless the dataset itself
# carries a tissue label. The atlas only labels contacts the dataset holds and adds no measurement, so
# every claim is marked with_labels.
#
# SLIPS IN THE PAPER. (1) "Switching of Activity Direction", paragraph 1, and the Discussion,
# paragraph 2, describe ictal out strength as higher in non-SOZ; the Results and Figure S1 show the
# opposite. (2) The ictal half of Figure S4 prints the region panel twice, so the ictal BF for
# pathology is not shown.
schema_version: 2
paper: doi:10.1162/netn_a_00454
claims:
- id: fig3a-sink-five-measures
  statement: In the interictal period in strength is higher in SOZ than in non-SOZ contacts for five of
    the 13 directed connectivity measures (ANM, DI, DTF, DCOH and PDCOH), which supports the "sink SOZ"
    hypothesis.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 1; Figure 3A
  quote: there was evidence (BF > 10) for higher in strength in SOZ than non-SOZ areas for five
    connectivity measures (ANM [additive noise model], DI [directed information], DTF, DCOH, and PDCOH
    [partial DCOH])
  data: with_labels
  criterion: Interictal in strength per patient and group by M1 to M6, tested per measure by M7. The
    prediction is BF > 10 with the SOZ mean higher for ANM, DI, DTF, DCOH and PDCOH. Reproduced when
    all five hold, partially reproduced when three or four do, not reproduced below three. Run under
    both readings of O1, which bears on DTF, DCOH and PDCOH, and both of O4. The paired test is a
    variant. The BF of all 13 measures are shown.
- id: fig3a-cds-opposite
  statement: In the interictal period CDS is the only measure with evidence for the opposite, a higher in
    strength in non-SOZ than in SOZ contacts.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 1; Figure 3A
  quote: there was evidence (BF > 10) for higher in strength in non-SOZ than SOZ areas only for the
    conditional distribution similarity fit (CDS) connectivity measure
  data: with_labels
  criterion: The same values and test as fig3a-sink-five-measures (M1 to M7). Reproduced when CDS has
    BF > 10 with the non-SOZ mean higher and no other measure does; partially reproduced when CDS does
    and so does another measure; not reproduced when CDS does not. Run under both readings of O1 and
    O4. The sign for CDS depends on the code's 1/|value| conversion (M4), so the result without that
    conversion is shown as a variant.
- id: fig3a-seven-insufficient
  statement: For the other seven measures (IGCI, RECI, CCE, GD, PSI, SGC and LMFIT) there is insufficient
    evidence either way for a difference in interictal in strength.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 1; Figure 3A
  quote: There was insufficient evidence (0.1 < BF < 10) either way for the rest of the connectivity
    measures. In the ictal period
  data: with_labels
  criterion: A claim of absence, judged on the paper's test (M7) on the values of M1 to M6, under
    reading (a) of O1 and of O4. Reproduced when none of the seven has BF > 10; not reproduced when any
    does. Whether each BF is also above 0.1, as the paper says, is reported, with the size of each
    difference. Readings (b) and the paired test are variants.
- id: fig3b-source-anm-sgc
  statement: In the ictal period out strength is higher in SOZ than in non-SOZ contacts for two measures,
    ANM and SGC, which supports the "source SOZ" hypothesis.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 1; Figure 3B
  quote: In the ictal period, there was evidence (BF > 10) for higher out strength in SOZ than non-SOZ
    areas for ANM and spectral Granger causality (SGC) connectivity measures, respectively
  data: with_labels
  criterion: Ictal out strength per patient and group by M1 to M6, tested per measure by M7. Reproduced
    when ANM and SGC both have BF > 10 with the SOZ mean higher; partially reproduced when one does;
    not reproduced when neither does. Run under both readings of O1, which bears on SGC, and both of
    O4. The paired test is a variant.
- id: fig3b-eleven-insufficient
  statement: For the other 11 measures there is insufficient evidence either way for a difference in
    ictal out strength, so none speaks against the "source SOZ" hypothesis.
  source: Discussion, paragraph 2; Results, Strength of Neural Activity Flow In and Out of the SOZ,
    paragraph 1; Figure 3B
  quote: In the ictal period, two connectivity measures showed evidence for the “source SOZ” hypothesis,
    no connectivity measures showed evidence against it, and the other 11 connectivity measures did not
    show any evidence either way
  data: with_labels
  criterion: A claim of absence, judged on the paper's test (M7) on the values of M1 to M6, under
    reading (a) of O1 and of O4. Reproduced when none of the 11 measures other than ANM and SGC has
    BF > 10; not reproduced when any does. Whether each BF is also above 0.1 is reported, with the size
    of each difference. Readings (b) and the paired test are variants.
- id: fig3-anm-supports-both
  statement: ANM is the only one of the 13 measures that supports both the interictal sink and the ictal
    source hypothesis.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 4; Discussion,
    paragraph 8; Figure 3
  quote: Amongst the 13 connectivity measures evaluated, the ANM measure supported both hypotheses
  data: with_labels
  depends_on:
  - fig3a-sink-five-measures
  - fig3b-source-anm-sgc
  criterion: From the tests of Figure 3 (M1 to M7), a measure supports both when it has BF > 10 with SOZ
    higher for interictal in strength and for ictal out strength. Reproduced when ANM does and no other
    measure does; partially reproduced when ANM and another do; not reproduced when ANM does not. Run
    under both readings of O1 and O4.
- id: figs1-engel-groups-similar
  statement: Seizure-free (Engel I) and non-seizure-free (Engel II-IV) patients, analysed apart, show
    similar patterns of interictal in strength and ictal out strength.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 1; Supporting
    Information Figure S1
  quote: Separate analyses of seizure-free (Engel I) and non-seizure-free (Engel II–IV) patients showed
    similar patterns of results
  data: with_labels
  criterion: The analysis of Figure 3 (M1 to M7) within each outcome group. The paper gives no measure of
    "similar". Two readings. (a) Same direction - for the eight effects with evidence in the whole
    sample (interictal in strength for ANM, CDS, DI, DTF, DCOH and PDCOH, ictal out strength for ANM
    and SGC) the SOZ minus non-SOZ difference has the same sign in both groups. (b) No contradiction -
    no measure has BF > 10 in one direction in one group and BF > 10 in the other direction in the
    other. Reproduced when both hold, partially reproduced when one does. Figure S1 itself
    shows that evidence does not match measure for measure. Engel I has BF > 10 for interictal ANM, CDS
    and DI (DTF and PDCOH 9.84, DCOH 5.59) and ictal ANM and SGC; Engel II-IV for interictal CDS, DI,
    DTF, DCOH and PDCOH (ANM 4.33) and ictal SGC (ANM 0.32). Main reading (a) of O1 and O4, with
    (b) shown.
- id: figs2-in-strength-stable
  statement: The pattern of interictal in strength is similar in the early, mid and late 2 s epochs.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 2; Supporting
    Information Figure S2A
  quote: The patterns of in strength were relatively similar across the three interictal windows (cf.,
    Figure 3A )
  data: with_labels
  criterion: The analysis of fig3a-sink-five-measures for each epoch of M3 alone (no average over
    epochs). In Figure S2A the same six measures have BF > 10 in every epoch, ANM, DI, DTF, DCOH and
    PDCOH with SOZ higher and CDS with non-SOZ higher, and no other measure does. Reproduced when at
    least five of these six have BF > 10 in the stated direction in all three epochs; partially
    reproduced when all six keep the stated direction in all three epochs without that evidence. Run
    under both readings of O1 and O4.
- id: figs2-out-strength-stable
  statement: The pattern of ictal out strength is similar in the early, mid and late 2 s epochs and
    resembles the average over epochs.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 2; Supporting
    Information Figure S2B
  quote: The patterns of out strength were also similar across the three ictal windows and resembled the
    time-averaged results (cf., Figure 3B )
  data: with_labels
  criterion: The analysis of fig3b-source-anm-sgc for each epoch of M3 alone. In Figure S2B SGC has
    BF > 100 with SOZ higher in every epoch, and no other measure reaches 10 in any (ANM 0.98, 3.94 and
    3.91, with SOZ higher). Reproduced when SGC has BF > 10 with SOZ higher in all three epochs and ANM
    has the SOZ mean higher in all three; partially reproduced when the directions hold for both but
    SGC has BF > 10 in only one or two epochs. Run under both readings of O1, which bears on SGC, and
    of O4.
- id: figs3-interictal-out-strength
  statement: Interictal out strength, tested as the non-hypothesised opposite, is higher in non-SOZ than
    in SOZ contacts for CDS only, and higher in SOZ for ANM and SGC.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 3; Supporting
    Information Figure S3, top
  quote: In the interictal period, there was evidence (BF > 10) for higher out strength in non-SOZ than
    SOZ areas for the CDS connectivity measure only. However, there was evidence (BF > 10) for higher
    out strength in SOZ than non-SOZ areas for ANM and SGC, respectively
  data: with_labels
  criterion: Interictal out strength by M1 to M6, tested by M7. Figure S3 prints BF > 100 for ANM, 40.57
    for CDS and 63.34 for SGC, and below 10 for the rest. Reproduced when CDS has BF > 10 with non-SOZ
    higher, ANM and SGC have BF > 10 with SOZ higher, and no other measure has BF > 10 with non-SOZ
    higher; partially reproduced when two of the three named effects hold. Run under both readings of O1
    and O4.
- id: figs3-ictal-in-strength
  statement: Ictal in strength, tested as the non-hypothesised opposite, is higher in non-SOZ than in SOZ
    contacts for CDS only, and higher in SOZ for ANM.
  source: Results, Strength of Neural Activity Flow In and Out of the SOZ, paragraph 3; Supporting
    Information Figure S3, bottom
  quote: In the ictal period, there was evidence (BF > 10) for higher in strength in non-SOZ than SOZ
    areas for the CDS only, but also evidence (BF > 10) for higher in strength in SOZ than non-SOZ
    areas
  data: with_labels
  criterion: Ictal in strength by M1 to M6, tested by M7. The sentence does not name the measure with SOZ
    higher; Figure S3 shows it is ANM (BF > 100), with CDS at 45.28 and every other measure below 10.
    Reproduced when CDS has BF > 10 with non-SOZ higher, ANM has BF > 10 with SOZ higher, and no other
    measure has BF > 10 with non-SOZ higher; partially reproduced when one of the two named effects
    holds. Run under both readings of O1 and O4.
- id: fig4a-cross-patient-correlation
  statement: Across patients, the SOZ minus non-SOZ difference in interictal in strength correlates
    positively with the same difference in ictal out strength for 8 of the 13 measures, five of them at
    p < 0.01; for the other five the correlation is negative and not significant.
  source: Results, Switching of Activity Direction From the Interictal to Ictal Period, paragraph 1;
    Figure 4A
  quote: Majority (8 of 13) of connectivity measures showed positive correlations between the direction of
    effects across the interictal and ictal periods over patients, with five reaching significance at p
    < 0.01 ( Pearson correlation) ... The correlations were nonsignificantly negative for the rest of
    the five connectivity measures
  statistics:
  - about: each of the five measures with a significant positive correlation
    test: Pearson correlation
    p: 0.01
    p_relation: "<"
    n: 55 patients
  data: with_labels
  expected:
  - quantity: measures with a positive correlation, of 13
    value: 8
    tolerance: 0.8
    unit: measures
  - quantity: measures with a positive correlation at p < 0.01, of 13
    value: 5
    tolerance: 0.5
    unit: measures
  criterion: Per patient, SOZ minus non-SOZ of the values of M6, interictal in strength against ictal out
    strength; Pearson correlation over patients for each measure (Pap_Measures_cross_time_correlation.m,
    last section, which uses the rescaled values and patients with both), uncorrected. Reproduced when
    both counts match and no negative correlation has p < 0.01. Partially reproduced when a majority
    (7 or more) is positive, at least one positive correlation has p < 0.01, and no negative one does.
    Which measures are in each group is printed only in Figure 4A, which was not read. Run under both
    readings of O1 and O4.
- id: fig4b-within-patient-correlation
  statement: Across the SOZ contacts within a patient, interictal in strength correlates positively with
    ictal out strength for nine of the 13 measures, so contacts that receive more between seizures send
    more during them.
  source: Results, Switching of Activity Direction From the Interictal to Ictal Period, paragraph 2;
    Figure 4B, top
  quote: The level of correlation between interictal in strength and ictal out strength across SOZ
    contacts, within each individual patient ( Figure 4B , top panel), looked like the cross-patient
    analysis (cf., Figure 4A ) and showed positive correlations for nine of the connectivity measures
    while the rest showed negative correlations
  data: with_labels
  expected:
    quantity: measures with a positive correlation across SOZ contacts, of 13
    value: 9
    tolerance: 0.9
    unit: measures
  criterion: For each SOZ contact, the absolute metric averaged over epochs and recordings, without the
    0-1 rescaling of M6; per patient and measure, the Pearson r over SOZ contacts of interictal in
    strength with ictal out strength (Pap_Measures_across_contacts_and_time_comparison_plotting.m, with
    SOZ_or_NON = 1). The code plots one r per patient as a box plot and the paper does not say how the
    sign for a measure is read from them. Readings are the sign of (a) the median r over patients, which
    the box plot shows, and (b) the mean r. Reproduced when nine measures are positive under either;
    partially reproduced when 7, 8, 10 or more are. Also run under both readings of O1 and O4. The code
    sets no minimum number of SOZ contacts, and two contacts give r of 1 or -1; a minimum of three is
    shown as a variant.
- id: fig4b-negative-frequency-domain
  statement: The four measures with negative within-patient correlations are all frequency-domain
    measures, and their correlations are not significant.
  source: Results, Switching of Activity Direction From the Interictal to Ictal Period, paragraph 2;
    Figure 4B, top
  quote: the four measures with nonsignificant negative correlations, which were all frequency-domain
    measures, captured a different transition
  data: with_labels
  depends_on:
  - fig4b-within-patient-correlation
  criterion: From the correlations of fig4b-within-patient-correlation. Reproduced when every measure
    with a negative correlation is one of GD, PSI, DTF, DCOH, PDCOH and SGC and there are four;
    partially reproduced when all are in that list but the number differs (at least one). The test
    behind "nonsignificant" is named in neither the paper nor the code, so it does not decide the
    outcome; the number of patients with p < 0.01 per measure, and a BF t test of r against zero, are
    shown. Run under the readings of fig4b-within-patient-correlation.
- id: fig5a-first-passage-time
  statement: In the interictal period first passage time is higher in SOZ than in non-SOZ contacts for
    five measures (ANM, DI, DTF, DCOH and PDCOH), with no measure showing the opposite.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraphs 2 and 4; Figure 5A
  quote: In the interictal period, there was evidence (BF > 10) for higher first passage time in SOZ than
    non-SOZ for five (ANM, DI, DTF, DCOH, and PDCOH) ... the relative consistency and non-opposing
    results across connectivity measures in terms of first passage time in the interictal data
  data: with_labels
  criterion: Interictal first passage time by M1 to M6, tested by M7. Reproduced when all five named
    measures have BF > 10 with SOZ higher and none of the 13 has BF > 10 with non-SOZ higher; partially
    reproduced when three or four of the five do and none is opposite. Run under both readings of O1
    (the transpose changes the random walk for DTF, DCOH and PDCOH), O3 and O4.
- id: fig5a-eccentricity
  statement: In the interictal period eccentricity is higher in SOZ than in non-SOZ contacts for five
    measures (ANM, RECI, DI, SGC and LMFIT), so the SOZ sits apart from the rest of the network.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraphs 2 and 4; Figure 5A
  quote: higher eccentricity for five (ANM, RECI [regression error-based causal inference], DI, SGC, and
    LMFIT [linear model fit]) connectivity measures ... a higher eccentricity in SOZ than non-SOZ
    contacts suggests that the SOZ was positioned distantly from the rest of the network
  data: with_labels
  criterion: Interictal eccentricity (BCT's charpath on the shortest-path matrix, the longest path from
    the contact) by M1 to M6, tested by M7. Reproduced when all five named measures have BF > 10 with
    SOZ higher; partially reproduced when three or four do. Any measure with BF > 10 the other way is
    reported. Run under both readings of O1, O2 and O4.
- id: fig5a-clustering-coefficient
  statement: In the interictal period the clustering coefficient gives mixed results, higher in SOZ than
    in non-SOZ for ANM, DI and DCOH and lower for CDS.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraph 2; Figure 5A
  quote: There was evidence (BF > 10) for higher clustering coefficient in SOZ than non-SOZ for three
    connectivity measures (ANM, DI, and DCOH) but also evidence (BF > 10) for lower clustering
    coefficient in SOZ than non-SOZ for CDS
  data: with_labels
  criterion: Interictal clustering coefficient, in BCT's form for weighted directed networks, by M1 to
    M6, tested by M7. The measure is the same for a matrix and its transpose, so O1 does not bear on it,
    and the 0-1 rescaling of M6 removes the effect of scaling the weights. Reproduced when ANM, DI and
    DCOH have BF > 10 with SOZ higher and CDS has BF > 10 with SOZ lower; partially reproduced when CDS
    and at least one of the three do, or all three do without CDS. Run under both readings of O4.
- id: fig5a-betweenness
  statement: In the interictal period betweenness centrality gives mixed results, higher in SOZ than in
    non-SOZ for ANM, RECI and LMFIT and lower for CDS.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraph 2; Figure 5A
  quote: There was evidence (BF > 10) for higher betweenness centrality in SOZ than non-SOZ for three
    connectivity measures (ANM, RECI, and LMFIT) but also evidence (BF > 10) for lower betweenness
    centrality in SOZ than non-SOZ for CDS
  data: with_labels
  criterion: Interictal betweenness centrality (BCT, weighted) by M1 to M6, tested by M7. Reproduced when
    ANM, RECI and LMFIT have BF > 10 with SOZ higher and CDS has BF > 10 with SOZ lower; partially
    reproduced when CDS and at least one of the three do, or all three do without CDS. Run under both
    readings of O2 and O4; O1 does not bear on it, as shortest paths through a contact are the same in
    the transpose.
- id: fig5b-eccentricity
  statement: In the ictal period eccentricity is higher in SOZ than in non-SOZ contacts for five measures
    (ANM, RECI, PSI, SGC and LMFIT), much as in the interictal period.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraph 3; Figure 5B
  quote: There was evidence (BF > 10) for higher eccentricity in SOZ than non-SOZ for five connectivity
    measures (ANM, RECI, PSI [phase slope index], SGC, and LMFIT) similar to the interictal period
  data: with_labels
  criterion: As fig5a-eccentricity, on the ictal recordings. Reproduced when all five named measures have
    BF > 10 with SOZ higher; partially reproduced when three or four do. Run under both readings of O1,
    O2 and O4.
- id: fig5b-betweenness
  statement: In the ictal period betweenness centrality is higher in SOZ than in non-SOZ contacts for
    RECI, DCOH and SGC and lower for IGCI.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraph 3; Figure 5B
  quote: There was evidence (BF > 10) for higher betweenness centrality in SOZ than non-SOZ for three
    connectivity measures (RECI, DCOH, and SGC) but also evidence (BF > 10) for lower betweenness
    centrality in SOZ than non-SOZ for information-geometric causal inference (IGCI)
  data: with_labels
  criterion: As fig5a-betweenness, on the ictal recordings. Reproduced when RECI, DCOH and SGC have
    BF > 10 with SOZ higher and IGCI has BF > 10 with SOZ lower; partially reproduced when IGCI and at
    least one of the three do, or all three do without IGCI. Run under both readings of O2 and O4.
- id: fig5b-passage-clustering-inconsistent
  statement: In the ictal period first passage time and clustering coefficient are less consistent, with
    two measures higher for SOZ and one higher for non-SOZ.
  source: Results, Separation of the SOZ From the Rest of the Network, paragraph 3; Figure 5B
  quote: In the ictal period, results were less consistent across measures in terms of first passage time
    and clustering coefficient , with two connectivity measures higher for SOZ and one higher for
    non-SOZ
  data: with_labels
  criterion: Ictal first passage time and clustering coefficient by M1 to M6, tested by M7, counting
    measures with BF > 10 in each direction. The measures are named only in Figure 5B, which was not
    read. The counts can be read as (a) two and one for each metric, or (b) two and one over the two
    metrics together. Reproduced when the counts match under either; partially reproduced when, for at
    least one metric, measures with BF > 10 exist in both directions. Run under both readings of O1, O3
    and O4.
- id: fig6a-interictal-above-chance
  statement: A random forest on the six node metrics of the 13 measures tells SOZ from non-SOZ contacts
    above chance from interictal data, at the group level.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A
  quote: There was evidence (BF > 10) for above-chance (i.e., AUC > 0.5) localisation of the SOZ in both
    interictal and ictal periods at the group level
  data: with_labels
  criterion: Within each patient, the 78 absolute metrics of M5 per contact, with the contacts of all
    interictal recordings and epochs pooled as observations
    (Pap_Classification_of_channels_usampling_pooled_trials_epchs.m) and z-scored. Random forest of 50
    trees, 10-fold cross-validation, the smaller class repeated to equal size in the training folds only,
    training and test folds z-scored apart (Methods, Multivariate Pattern Classification); AUC averaged
    over folds and repeats, one value per patient. The Methods give 1,000 repeats and 1,000 label
    shuffles for chance; fewer may be run, as the number sets precision only, and it is to be stated.
    Reproduced when a BF t test of the patients' AUCs against their chance AUCs has BF > 10 with the
    true mean higher. Open in the paper is the form of that test. Readings are (a) two-sample against each
    patient's mean shuffled AUC, the form of the code's commented-out line, and (b) the same paired. The
    code differs from the Methods in using 5 folds and 10 repeats (a variant). It computes the AUC from
    predicted classes, where the Methods say only AUC; readings are (c) predicted classes and (d) the
    forest's class scores. Pooling puts one contact's epochs in both training and test folds; folds split
    by contact are shown as a variant, as is the Methods' per-recording run. Also under O1 to O4.
- id: fig6a-ictal-above-chance
  statement: The same classifier tells SOZ from non-SOZ contacts above chance from ictal data, at the
    group level.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A
  quote: There was evidence (BF > 10) for above-chance (i.e., AUC > 0.5) localisation of the SOZ in both
    interictal and ictal periods at the group level
  data: with_labels
  criterion: As fig6a-interictal-above-chance, on the ictal recordings, with the same readings and
    variants. Reproduced when BF > 10 with the true mean AUC above the chance mean.
- id: fig6a-patient-range
  statement: Localisation varies widely between patients, from around the chance level of 0.5 to above
    0.9.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A
  quote: At the individual patient level, the performance varied across patients from around chance level
    of 0.5 to above 0.9
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  - fig6a-ictal-above-chance
  expected:
  - quantity: lowest patient AUC
    value: 0.5
    tolerance: 0.05
  criterion: From the patients' AUCs of the two claims above. Reproduced when the lowest AUC is at or
    below 0.55 ("around" 0.5, at 10%; lower values also count, as Figure S4 shows patients near 0.4) and
    the highest is above 0.9. The range can be read as (a) over interictal and ictal values together or
    (b) in each period. Partially reproduced when only one end holds. The code drops outliers
    (rmoutliers) before plotting; the range is given with and without them.
- id: fig6a-interictal-as-good-as-ictal
  statement: Interictal activity gives as much localisation power as ictal activity.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Figure 6A
  quote: These results also showed that interictal activity could also provide as much localisation power
    as the ictal activity, which is dominantly used in clinical practice
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  - fig6a-ictal-above-chance
  criterion: The paper reports no test of interictal against ictal AUC, so what "as much" rests on is
    open. Readings are (a) both periods are above chance with BF > 10, which is the evidence the
    paragraph gives; (b) the BF t test of the Methods, comparing the patients' interictal and
    ictal AUCs, does not reach 10 with ictal higher; (c) the interictal median AUC is no more than 10%
    below the ictal one. Reproduced when all three hold, partially reproduced when (a) holds and one of
    the others fails, not reproduced when (a) fails. The two medians and their difference are given.
- id: figs4-no-demographic-effects
  statement: There is insufficient evidence for an effect of surgical outcome, region of resection or
    pathology on localisation performance, in interictal or ictal data; Figure S4 shows the same for
    recording modality.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 1; Supporting Information Figure
    S4
  quote: There was insufficient evidence (0.1 < BF < 10) for any effects of these demographic variables
    (surgery outcome [Engel I/Engel II–IV], region of resection [FRT/TPRMTL], pathology
    [lesional/nonlesional] on the localisation performance in either interictal or ictal data
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  - fig6a-ictal-above-chance
  criterion: A claim of absence, judged on the paper's test, a BF ANOVA of patient AUC on outcome, region
    (frontal, temporal, mesiotemporal), pathology and modality, each effect being the BF of the full
    model over the model without that factor (Pap_Classification_of_channels_usampling_plotting_ANOVA.m).
    Patients with insular, frontoparietal, parietal and mesiofrontal targets are left out (Methods,
    Statistical Analysis), and the one without a lesion status. Reproduced when no effect has BF > 10 in
    either period; not reproduced when any does. Whether each BF is above 0.1 is reported. Figure S4
    prints interictal 0.24 (outcome), 0.24 (region), 0.25 (pathology), 0.21 (modality) and ictal 0.21,
    1.85, not shown, 0.22. The AUC is that of the main analysis, averaged over folds and repeats; the
    code keeps one repeat and its last fold only, a variant.
- id: figs5-epochs-above-chance
  statement: Trained and tested within single recordings and epochs, classifiers localise the SOZ above
    chance in every interictal and ictal recording and epoch, with median AUCs of 0.67 to 0.80.
  source: Supporting Information Figure S5 and its legend; Results, Localisation of SOZ Using Network
    Metrics, paragraph 2
  inferred: The legend of Figure S5, in the supplement PDF, says all classification results were above
    chance (BF > 10). The medians are printed in its panels; no sentence of the main text states
    either.
  data: with_labels
  expected:
  - quantity: median AUC, interictal recording 1, early epoch
    value: 0.69
    tolerance: 0.069
  - quantity: median AUC, interictal recording 1, mid epoch
    value: 0.76
    tolerance: 0.076
  - quantity: median AUC, interictal recording 1, late epoch
    value: 0.71
    tolerance: 0.071
  - quantity: median AUC, interictal recording 2, early epoch
    value: 0.69
    tolerance: 0.069
  - quantity: median AUC, interictal recording 2, mid epoch
    value: 0.69
    tolerance: 0.069
  - quantity: median AUC, interictal recording 2, late epoch
    value: 0.67
    tolerance: 0.067
  - quantity: median AUC, ictal recording 1, early epoch
    value: 0.77
    tolerance: 0.077
  - quantity: median AUC, ictal recording 1, mid epoch
    value: 0.72
    tolerance: 0.072
  - quantity: median AUC, ictal recording 1, late epoch
    value: 0.72
    tolerance: 0.072
  - quantity: median AUC, ictal recording 2, early epoch
    value: 0.77
    tolerance: 0.077
  - quantity: median AUC, ictal recording 2, mid epoch
    value: 0.78
    tolerance: 0.078
  - quantity: median AUC, ictal recording 2, late epoch
    value: 0.71
    tolerance: 0.071
  - quantity: median AUC, ictal recording 3, early epoch
    value: 0.80
    tolerance: 0.08
  - quantity: median AUC, ictal recording 3, mid epoch
    value: 0.78
    tolerance: 0.078
  - quantity: median AUC, ictal recording 3, late epoch
    value: 0.76
    tolerance: 0.076
  - quantity: median AUC, ictal recording 4, early epoch
    value: 0.80
    tolerance: 0.08
  - quantity: median AUC, ictal recording 4, mid epoch
    value: 0.72
    tolerance: 0.072
  - quantity: median AUC, ictal recording 4, late epoch
    value: 0.72
    tolerance: 0.072
  - quantity: median AUC, ictal recording 5, early epoch
    value: 0.75
    tolerance: 0.075
  - quantity: median AUC, ictal recording 5, mid epoch
    value: 0.73
    tolerance: 0.073
  - quantity: median AUC, ictal recording 5, late epoch
    value: 0.74
    tolerance: 0.074
  criterion: The classifier of fig6a-interictal-above-chance on the contacts of one recording and epoch
    at a time (Pap_Classification_of_channels_usampling_per_epoch_sel.m). Medians are over patients with
    that recording after the code's outlier removal (MATLAB rmoutliers, more than three scaled median
    absolute deviations from the median); folds without both classes have no AUC and are skipped. The
    test is that of fig6a-interictal-above-chance. Reproduced when all 21 sets have BF > 10 against
    chance with the true mean higher and at least 17 medians are within tolerance; partially reproduced
    when at least 17 sets have BF > 10 but fewer medians match. Same readings as
    fig6a-interictal-above-chance; the code's 5 folds and 10 repeats are shown as a variant.
- id: figs5-interictal-epochs-equal
  statement: Localisation performance does not differ between the early, mid and late interictal epochs.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 2; Supporting Information Figure
    S5A
  quote: there was no evidence for difference between performances across interictal epochs (BF < 10;
    Supporting Information Figure S5A )
  data: with_labels
  depends_on:
  - figs5-epochs-above-chance
  criterion: A claim of absence, judged on a BF t test of patient AUCs between each pair of epochs within
    each interictal recording (six comparisons). Reproduced when none has BF > 10; not reproduced when
    any does. Figure S5A prints 5.1 (early-mid), 3.4 (mid-late) and 0.23 (early-late) for recording 1,
    and 0.41, 0.23 and 0.21 for recording 2. Neither the paper nor the code says whether this test is
    paired; the two-sample form, which the code uses for every other BF t test, decides, and the
    paired form is shown as a variant.
- id: figs5-ictal-early-higher
  statement: In several ictal recordings localisation is better in the early epoch, at seizure onset, than
    in the mid and late epochs.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 2; Supporting Information Figure
    S5B
  quote: the localisation performance was higher in early than mid and late epochs of several ictal
    recordings (BF > 10; Supporting Information Figure S5B )
  data: with_labels
  depends_on:
  - figs5-epochs-above-chance
  criterion: BF t tests of patient AUCs between epochs within each of the five ictal recordings. Figure
    S5B prints, for early-mid and early-late, 9.7 and 10.1 (recording 1), 0.23 and 8.2 (2), 2.0 and 4.4
    (3), 12.5 and 15.3 (4), 1.2 and 1.3 (5), so BF > 10 with early higher occurs in recordings 1 and 4.
    Reproduced when at least two recordings have BF > 10 with the early mean higher than mid or late,
    and none has BF > 10 with early lower; partially reproduced when one recording does. The form of the
    test is open. Readings are (a) two-sample, as the code's other BF t tests, and (b) paired over
    patients with that recording.
- id: fig6-separate-windows-better
  statement: Localisation is better when classifiers are trained and tested separately for each time
    window than on all windows together.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 4; Figure 6A against Supporting
    Information Figure S5
  quote: We also observed that localisation was improved when done separately for each time window and was
    higher in early than later epochs of the ictal data
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  - fig6a-ictal-above-chance
  - figs5-epochs-above-chance
  criterion: The paper reports no test, and the medians of Figure 6A were not read. The comparison is of
    the group median AUC of the pooled analysis with those of the single recordings and epochs. Readings
    are (a) the mean of the single-window medians exceeds the pooled median, in each period; (b) every
    single-window median exceeds it. Reproduced when both hold in both periods, partially reproduced
    when (a) holds in at least one. A BF t test of each patient's mean single-window AUC against the
    pooled AUC is shown.
- id: fig6b-eccentricity-highest
  statement: In the interictal period eccentricity contributes more to localisation than first passage
    time and clustering coefficient, and has the highest median contribution of the six node metrics,
    above in strength and out strength.
  source: Results, Localisation of SOZ Using Network Metrics, paragraphs 3 and 4; Figure 6B
  quote: there was evidence (BF > 10) for higher contribution of eccentricity than first passage time and
    clustering coefficient ... The median contributions of other node metrics varied in the range between
    the medians of betweenness centrality and eccentricity ... had even higher localisation power than
    in strength and out strength
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  criterion: Contribution is the forest's out-of-bag permuted predictor importance (MATLAB
    OOBPermutedPredictorDeltaError), averaged over folds, per patient and feature. Each node metric's
    values are concatenated over the 13 measures and all patients (Methods, Statistical Analysis),
    outliers dropped by the code's rmoutliers, and pairs of metrics compared with the two-sample BF t
    test the code uses. Reproduced when eccentricity has BF > 10 and a higher mean against first
    passage time and against clustering coefficient, and the highest median of the six; partially
    reproduced when one of these two parts holds. The Methods say class labels were permuted for each
    feature and that contribution is inversely proportional to performance drop, which the named option
    does not do; the option, which both Methods and code name, is followed, higher meaning more
    contribution. The code keeps only the last repeat; the average over repeats is used and the last is
    a variant. Run under both readings of O1 to O4.
- id: fig6b-betweenness-lowest
  statement: In the interictal period betweenness centrality contributes less than each of the other five
    node metrics.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 3; Figure 6B
  quote: lower contribution from betweenness centrality than the other five node metrics
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  criterion: Contributions and test as in fig6b-eccentricity-highest. Reproduced when betweenness
    centrality has BF > 10 and a lower mean against all five other metrics; partially reproduced when it
    has the lowest median and BF > 10 against at least three. Run under both readings of O1 to O4.
- id: fig6b-measures-di-anm
  statement: In the interictal period DI and ANM contribute more to localisation, and SGC less, than
    several other connectivity measures.
  source: Results, Localisation of SOZ Using Network Metrics, paragraphs 3 and 4; Figure 6B
  quote: There was evidence (BF > 10) for higher contributions of DI and ANM and lower contribution of SGC
    than several other node metrics ... the connectivity metrics of DI and ANM provided the highest
    localisation power
  data: with_labels
  depends_on:
  - fig6a-interictal-above-chance
  criterion: Contributions as in fig6b-eccentricity-highest, each measure's values concatenated over its
    six node metrics and all patients, and pairs of measures compared with the same test. The sentence
    says "node metrics" where connectivity measures are meant. "Several" is read as three or more; the
    pairs are marked only in Figure 6B, which was not read. Reproduced when DI and ANM each have BF > 10
    with a higher mean against three or more measures, they have the two highest medians, and SGC has
    BF > 10 with a lower mean against three or more; partially reproduced when two of these three parts
    hold. Run under both readings of O1 to O4.
- id: fig6c-metrics-ictal
  statement: In the ictal period eccentricity has the highest and betweenness centrality the lowest
    contribution of the six node metrics, as in the interictal period.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 3; Figure 6C
  quote: node eccentricity and betweenness centrality showed the highest and lowest contributions amongst
    other node metrics
  data: with_labels
  depends_on:
  - fig6a-ictal-above-chance
  criterion: As fig6b-eccentricity-highest, on the ictal recordings. The sentence gives no BF, so it is
    judged on the order of the medians, the summary the paper uses for Figure 6B. Reproduced when
    eccentricity has the highest median and betweenness centrality the lowest; partially reproduced when
    one holds. The BF of every pair are shown. Run under both readings of O1 to O4.
- id: fig6c-measures-ictal
  statement: In the ictal period DI and ANM contribute more to localisation than the other connectivity
    measures.
  source: Results, Localisation of SOZ Using Network Metrics, paragraph 3; Figure 6C
  quote: There was also evidence (BF > 10) for higher contribution of DI and ANM than other connectivity
    measures
  data: with_labels
  depends_on:
  - fig6a-ictal-above-chance
  criterion: As fig6b-measures-di-anm, on the ictal recordings. "Other connectivity measures" can be read
    as (a) all 11 others or (b) several, three or more, as in the interictal sentence. Reproduced when
    DI and ANM have the two highest medians and each has BF > 10 with a higher mean against the others
    under either reading; partially reproduced when this holds for one of DI and ANM. Run under both
    readings of O1 to O4.
E
python tools/claims_check.py claims/karimi-rouzbahani-2025.yaml paper/10.1162-netn_a_00454.txt
grep -nE "—|–|rather" claims/karimi-rouzbahani-2025.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/karimi-rouzbahani-2025.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')]);i=[c['id'] for c in d];print(len(set(i)),[x for c in d for x in c.get('depends_on',[]) if x not in i])"; git status --short 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/karimi-rouzbahani-2025.yaml';s=open(p).read()
a="""Text S1 fixes CCE and DI to a Gaussian estimator and a
#   history of 10 (the PySpi releases read default to 5), SGC to the nonparametric method, LMFIT to
#   ridge regression."""
b="""Text S1 gives CCE and DI a "Gaussian kernel" and a
#   history of 10 (the PySpi releases read default to 5), SGC the nonparametric method, LMFIT ridge
#   regression. "Gaussian kernel" is read as PySpi's "gaussian" estimator; its "kernel" estimator is a
#   variant."""
assert a in s
open(p,'w').write(s.replace(a,b))
E
python tools/claims_check.py claims/karimi-rouzbahani-2025.yaml paper/10.1162-netn_a_00454.txt; sed -n 50,64p claims/karimi-rouzbahani-2025.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/karimi-rouzbahani-2025.yaml` with 35 claims. The checker finds every quote and reports 0 problems. Nothing is committed.

## Text read
- **Paper:** full text from PubMed Central (PMC12226147), including Methods and legends.
- **Supplement:** all of it (Table S1, Text S1, Figures S1 to S5). I read the numbers printed in the figures from page images.
- **Authors' code:** commit 0ffc3fb. It covers plotting, statistics and classification. The scripts that ran PySpi, drew the contacts and computed the node metrics are not in the repository.
- **Toolboxes:** I also read the public code of PySpi, the Brain Connectivity Toolbox and bayesFactor to see what they do by default.

## Claims

| | Count |
|---|---|
| With a quote | 34 |
| With an `inferred` note (Figure S5 medians, stated only in the supplement) | 1 |
| With a criterion | 35 |
| With expected values | 4 |
| With statistics | 1 |

Only the Figure 4A Pearson correlations have a `statistics` entry. The paper's other tests are Bayes factors, which the schema has no field for, so those are in the criteria.

## Details the paper leaves open
- **Direction of the spectral matrices (the most important):** PySpi releases before 3.0 returned DTF, DCOH, PDCOH and SGC transposed, and the paper does not say whether this was corrected. The readings are in and out strength as the Methods define them, or exchanged for those four measures.
- **Path lengths:** either 1/weight, or the matrix used unchanged.
- **First passage time per contact:** averaged over destinations or over starting contacts.
- **Patients with 30 or more SOZ contacts:** keep all of them, or a random 30.
- **Classifier:** the test against chance is paired or two-sample, and the AUC comes from predicted classes or class scores.
- **Ictal epoch comparisons (Figure S5B):** paired or two-sample.
- **Single claims:**
  - Figure 4B: sign of the median or of the mean r.
  - Figure 5B: how the counts are read.
  - Figure 6A: what "as much" localisation power and the range across patients refer to.
  - Separate-window gain: how it is compared with the pooled result.
  - Figure 6C: whether "other measures" means all or several.
  - Figure S1: what "similar" means.
- **Also named in the file:** the PySpi release is not given. The code's 0-1 rescaling and unpaired test are followed because the Methods are silent. Its 5 folds and 10 repeats contradict the Methods (10 and 1,000), so they are variants.

The cut-offs for "partially reproduced" are mine, as the paper gives none.

## Missing
- **Main article PDF:** it was not supplied, so these were not read:
  - the Bayes factors in Figures 3, 5 and 6
  - the r and P values in Figure 4
  - the median AUCs in Figure 6A
  - which measures make up the Figure 4A and ictal first-passage and clustering counts
- **Figure S4:** it prints the ictal region panel twice, so the ictal Bayes factor for pathology is not shown anywhere.

## For the second reader
Every claim is marked `with_labels`, because choosing grey-matter contacts needs a brain atlas unless the dataset carries tissue labels. Please check that choice.

## End of run

37 turns, 5 minutes, $2.60 at API prices, result: success.
