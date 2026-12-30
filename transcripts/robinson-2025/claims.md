# robinson-2025 · claims · run 52534477809

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
ls -la paper claims tools | head -80; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json | head -c 20000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} /^## .*([Aa]uthor|[Vv]erifier)/{p=0} p' docs/protocol.md | head -c 28000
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +57001 paper/*.txt; cat papers/datasets/robinson-2025.yaml; git ls-files | grep -i -E 'robinson-2025|ds005087'
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text is complete and the supplement is a PDF. Next I'll read that and look for the paper's code on OSF.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; python -c "import fitz" ; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; cat $TMPDIR/supp.txt; cat transcripts/match/openneuro-ds005087/paper-match-report.md papers/match/openneuro-ds005087.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sSL -m 60 "https://api.osf.io/v2/nodes/9us3y/files/osfstorage/" | head -c 6000; echo; curl -sSL -m 60 "https://api.osf.io/v2/nodes/9us3y/" | head -c 3000; curl -sSL -m 60 "https://api.osf.io/v2/nodes/9us3y/children/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent**

OSF lists only a preprint PDF and a `stimuli` folder at the top level. I'll check what is in that folder, and read the supplement PDF.

**Agent calls Bash**

```bash
curl -sSL -m 60 "https://api.osf.io/v2/nodes/9us3y/files/osfstorage/673695c58f79c185cfd4eb92/?page%5Bsize%5D=100" | python -I -c "
import json,sys
d=json.load(sys.stdin)
print(d['links'].get('meta'))
for f in d['data']: print(f['attributes']['kind'],f['attributes']['materialized_path'],f['attributes']['size'])"
python -c "import pypdf" || (python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q pypdf 2>&1 | tail -2)
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-sciadv.adq0889.supp-sciadv.adq0889_sm.pdf",
 "pages": "1-20"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && ./v/bin/pip install -q pymupdf 2>&1 | grep -v notice; cat > ext.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); out=open(sys.argv[2],'w')
for i,p in enumerate(d):
    out.write(p.get_text()+"\n"); p.get_pixmap(dpi=110).save(f"{sys.argv[3]}/s{i+1:02d}.png")
E
mkdir -p img; ./v/bin/python -I ext.py $OLDPWD/paper/*.pdf supp.txt img; ls img; wc supp.txt; cat supp.txt
```

**Agent calls Bash**

```bash
curl -sSL -m 60 "https://api.osf.io/v2/nodes/9us3y/wikis/" | head -c 1500; echo; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11691691/fullTextXML" -o $TMPDIR/p.xml; ls -la $TMPDIR/p.xml; grep -o '<graphic[^>]*' $TMPDIR/p.xml; grep -oiE '.{60}(github|zenodo|osf\.io).{60}' $TMPDIR/p.xml
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent**

The OSF project holds stimuli and a preprint, with no code visible. I'll read the wiki and the preprint (in parallel) and look at the supplement figures.

**Agent calls Bash**

```bash
curl -sSL -m 40 "https://api.osf.io/v2/wikis/9aynw/content/"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p pre preimg && curl -sSL -m 55 https://osf.io/download/x5w2n/ -o pre/pre.pdf && ls -la pre && ./v/bin/python -I -W ignore ext.py pre/pre.pdf pre.txt preimg && ls preimg | wc -l && grep -niE 'github|code|osf|null interval|ttest|commonality|delay|jackknif|bold|normali' pre.txt | head -70
```

**Agent calls Bash**

```bash
cd $TMPDIR && ./v/bin/python -I -W ignore -c "
import fitz
d=fitz.open('$PWD/../..[removed: a home directory path]' if 0 else 'paper/10.1126-sciadv.adq0889.supp-sciadv.adq0889_sm.pdf')
for i,p in enumerate(d): print(i+1,[l for l in p.get_text().splitlines() if l.startswith(('Figure S','Table'))])"
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent**

The OSF page linked by the paper leads to the analysis code on GitHub.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && timeout 55 git clone -q --depth 1 --filter=blob:limit=300k https://github.com/amandakrobinson/hemifield-eeg.git . ; git log -1 --format='%H %ad'; git ls-files | grep -v '\.png$' | head -150; wc -l $(git ls-files | grep -E '\.(m|R|r|py|sh|pbs|md)$')
```

```
bf4b5d6c71af2fc26306ce53baacc595896ba971 Fri Apr 19 13:24:36 2024 +1000
.gitignore
behavioural_experiments/concept_similarity/.DS_Store
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_16h17.30.869.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_16h34.31.268.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_16h59.47.802.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_17h25.24.522.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_17h44.57.368.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_20h49.08.39.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_22h25.49.295.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_22h53.04.859.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-30_23h26.18.414.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_09h06.26.910.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_09h27.20.72.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_12h10.54.965.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_12h24.27.615.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_13h10.10.236.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_13h38.13.115.csv
behavioural_experiments/concept_similarity/data/hemiraptor-triplets_PARTICIPANT_SESSION_2022-05-31_15h13.31.919.csv
behavioura
[... 150 more lines not kept]
```

**Agent**

This repository holds the full pipeline. Its `results/*.mat` files are derived from the dataset, so I will leave those unopened and read only the code.

**Agent calls Bash**

```bash
cd $TMPDIR/code/code; cat run_preprocessing.m run_decoding.m tabulate_onsets_peaks.m; sed -n 1,108p bayesfactor_R_wrapper.m
```

```
function run_preprocessing(partid)

    % preprocess hemifield eeg data:
    % interpolate bad channels
    % average rereference
    % high pass 0.1hz
    % low pass 100hz
    % epoch -200 to 800ms for each image
    % perform CSD/laplacian transformation on data
    % convert data to cosmomvpa format
    
    %% eeglab
    if isempty(which('eeglab'))
        addpath('~/Dropbox (Personal)/MATLAB/eeglab2021.1')
    end
    eeglab
    
    %% cosmomvpa
    if isempty(which('cosmo_wtf'))
         addpath('~/Dropbox/MATLAB/CoSMoMVPA/mvpa')
[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/code; cat stats_decoding_peripheral.m; diff run_decoding.m run_half_decoding.m; cat make_neural_rdms.m
```

```
function stats_decoding_peripheral()

% ----- run stats on decoding performance: peripheral conditions -------
% all condtions versus chance (one-tailed v 0.5)
% contra-ipsi or LVF/RVF for each hemisphere (two-tailed v 0)
% also RH-LH for contra/ipsi (two-tailed v 0)

if isempty(which('cosmo_wtf'))
    addpath('~/CoSMoMVPA/mvpa')
end

%% stack results
fprintf('Loading data\n')

% get files
fileList = dir('results/sub-*_decoding.mat');
nofiles = dir('results/sub-*_half_decoding.mat'); % don't include split half decoding files
filenames = {fileList.name};
idx = ismember(filenames,{nofiles.name});
files = filenames(~idx);
[... 561 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/code; cat stats_rsa_across.m stats_rsa_within.m plot_Fig5_hemirsa_peripheral.m
```

```
function stats_rsa_across()

% assess similarity of representations in the left and right hemispheres
% use decoding performed on two halves of the data to make 2x RDMs
% correlate RDM from hemisphere 1 (half 1) to hemisphere 2 (half 2) and vice versa
% (do on separate halves to avoid inflation of correlation due to
% correlated decoding performance from noise)
% use spearman correlation
% take mean of two correlations LHh1:RHh2 and LHh2:RHh1

if isempty(which('cosmo_wtf'))
    addpath('~/CoSMoMVPA/mvpa')
end

%% stack results
fprintf('Loading data\n')
files = dir('results/sub-*_half_decoding.mat');
res_cell={};
cc = clock();mm='';
for f=1:length(files)
[... 507 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/code; cat run_behavioural_analysis.m stats_neuralbehaviouralcorr.m; sed -n 60,219p plot_Fig8_neuralbehaviouralcorr.m
```

```
%% analyse data from online similarity experiments using triplet task

% read and re-map stimuli
% reorders stimuli so images then words, in same object order

fprintf('re-map\n')
stimfns = dir('stimuli/*.png');
stimnames = {stimfns.name};
stims={};
stimorder = {'fish','bird','face','boats','tree','tools'};
wordorder = {'lowercase','uppercase'};
nimstims = 24;
for s=1:length(stimfns)
    name = stimfns(s).name;
    namespl = strsplit(name,{'_','.'});
    
    if ~contains(name,'stim')
        stimtype = stimnames(contains(stimnames,'stim0')&contains(stimnames,name(1:4)));
        stimparts = strsplit(stimtype{1},{'/','_'});
        
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/code; cat plot_withinVacross.m plot_Fig4_interference.m; grep -nE "corr|fisher|atanh|%%" plot_Fig7_behaviour_peripheral.m; cat run_ch_searchlight_multiclass.m; diff stats_decoding_peripheral.m stats_decoding_peripheral_perobject.m | head -150
```

```
function plot_withinVacross()

%% plot common/shared information across hemispheres compared to reliability within each hemisphere
% correlations in information (RSA) for same hemisphere (split-half) versus
% correlations in information between the left and right hemispheres

%% load results
load('results/stats_within.mat','stats','timevect');

%% set variables
conds = 'Peripheral';
vfs = {'LVF' 'RVF'};

% plot details
xlims = [-100 800];
yplotlim = [-.04 0.2];

%% plot within vs across hemisphere correlations
% initialise figure
fig=figure(1);clf;
[... 628 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; git ls-remote --heads origin; grep -rilE "commonal|regress|fitlm|permut" code | head; grep -rnE "steiger|fisher|atanh|corr\(" code | head -20; grep -nE "stream|sequence|random|nrep|condition|stim[CLR]|italic|repeat" runexperiment_hemiraptor.py | head -120; sed -n 1,90p code/plot_Fig7_behaviour_peripheral.m
```

```
bf4b5d6c71af2fc26306ce53baacc595896ba971	refs/heads/main
code/stats_rsa_across.m
code/run_preprocessing.m
code/stats_rsa_within.m:64:                    bytp(t1) = corr(x1(:,t1),x2(:,t1),'type','Spearman');
code/stats_rsa_within.m:86:                    acr(t1,h) = corr(x1(:,t1),x2(:,t1),'type','Spearman');
code/plot_Fig8_neuralbehaviouralcorr.m:1:function plot_Fig8_neuralbehaviouralcorr()
code/stats_neuralbehaviouralcorr.m:1:function stats_neuralbehaviouralcorr()
code/stats_neuralbehaviouralcorr.m:94:                r1 = corr(x1,mods,'type','Spearman');
code/stats_neuralbehaviouralcorr.m:95:                r2 = corr(x2,mods,'type','Spearman');
code/stats_rsa_across.m:71:                r(:,:,h) = corr(x1,x2,'type','spearman'); % rows x cols is LH x RH
10:import random,sys,json,requests,os,itertools
19:debug_onesequence = 1
48:nsequence = 1 if debug_onesequence else 12
50:random.seed(subjectnr)
60:trigger_sequencestart = 3
69:# conditions: central, (L, R), LR
71:# Center condition: 4 repeats per stream
73:for i in range(nsequence):
74:    stream = []
77:        while not x or stream and len(set(stream[-4:]).intersection(set(x[:4]))):
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
from math import *
n=630
def z(r): return atanh(r)
def tests(r1,r2,r12):
    d=z(r1)-z(r2)
    ind=d/sqrt(2/(n-3))
    rm2=(r1*r1+r2*r2)/2; f=min(1,(1-r12)/(2*(1-rm2))); h=(1-f*rm2)/(1-rm2)
    meng=d*sqrt((n-3)/(2*(1-r12)*h))
    def stg(a,b):
        psi=r12*(1-a*a-b*b)-.5*a*b*(1-a*a-b*b-r12*r12)
        return psi/((1-a*a)*(1-b*b))
    s1=d*sqrt(n-3)/sqrt(2-2*stg(r1,r2)); rb=(r1+r2)/2; s2=d*sqrt(n-3)/sqrt(2-2*stg(rb,rb))
    return dict(independent=ind,meng=meng,dunn_clark=s1,steiger=s2)
print(tests(.811,.279,.612)); print(tests(.301,.593,.612))
E
grep -nE "^Figure [0-9]|Figure [0-9]\." pre.txt | head -40; ./v/bin/python -I -W ignore -c "
import fitz
d=fitz.open('pre/pre.pdf')
import re
for i,p in enumerate(d):
    t=p.get_text(); print(i+1,len(p.get_images()),re.findall(r'Figure \d+\.? [A-Z][a-z]+ [a-z]+',t)[:3])"
```

```
{'independent': 14.932233154211287, 'meng': 20.236972274293905, 'dunn_clark': 22.31417952482397, 'steiger': 20.977339137933537}
{'independent': -6.580616388888056, 'meng': -9.591497738834748, 'dunn_clark': -9.822902454501575, 'steiger': -9.687906471575587}
119:Figure 1. Experimental design. 
153:Figure 2. Peripheral stimulus representations in the left and right hemispheres (single-
189:Figure 3. Peripheral stimulus representations in the left and right hemispheres (dual-
264:Figure 4. Decoding accuracy for peripheral stimuli when presented alone (single) or with 
310:Figure 5. Shared structure of representations across the hemispheres.  
336:Figure 6, collapsed across the left and right hemispheres to assess information within the 
348:Figure 6. Consistency of information within versus across hemispheres. 
391:Figure 7. Behavioural similarity tasks and results. 
426:Figure 8. Neural-behaviour correlations for image and concept tasks. 
1 0 []
2 0 []
3 0 []
4 0 []
5 1 ['Figure 1. Experimental design']
6 1 ['Figure 2. Peripheral stimulus']
7 0 []
8 1 ['Figure 3. Peripheral stimulus']
9 0 []
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 270,345p pre.txt; grep -n "main\|sites" /dev/null; ./v/bin/python -I -W ignore -c "
import fitz
d=fitz.open('paper/10.1126-sciadv.adq0889.supp-sciadv.adq0889_sm.pdf')
print(len(d))"
```

Result: not kept, because it reads the paper's text.

**Agent**

The printed z values match Steiger's test with pooled r (20.98 and -9.69 from the rounded r values, against 20.96 and -9.68). Next, the figures and the sequence design.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 88,175p code/runexperiment_hemiraptor.py; for i in 5 8; do curl -sSL -m 25 -o f$i.jpg "https://europepmc.org/articles/PMC11691691/bin/sciadv.adq0889-f$i.jpg"; done; file f5.jpg f8.jpg
./v/bin/pip install -q pillow 2>&1 | grep -v notice; ./v/bin/python -I - <<'E'
from PIL import Image
def m(fs,o):
    ims=[Image.open(f) for f in fs]; w=sum(i.width for i in ims); h=max(i.height for i in ims)
    c=Image.new('RGB',(w,h),'white'); x=0
    for i in ims: c.paste(i,(x,0)); x+=i.width
    c.save(o)
p='preimg/s%02d.png'; s='img/s%02d.png'
m([p%6,p%8],'A.png'); m([p%10,p%14],'B.png'); m([p%12,p%18],'C.png'); m([s%9,s%12],'D.png'); m([s%13,s%15],'E.png'); m([s%16,s%5],'F.png'); m([s%17,s%8],'G.png'); m([s%6,s%4],'H.png')
E
ls *.png; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/A.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/B.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/C.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/D.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/E.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/F.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/G.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/H.png"
}
```

Result: no output.

**Agent**

I have what I need: the Methods, supplement, code and figures. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/robinson-2025.yaml <<'EOF'
# Claims for Robinson, Grootswagers, Shatek, Behrmann & Carlson (2025), "Dynamics of visual object coding
# within and across the hemispheres: Objects in the periphery", Science Advances 11, eadq0889.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods, as served by PubMed Central (PMC11691691), and
# its supplement (PDF: Supplementary Text, Figs. S1 to S14, Table S1). The supplement is a PDF only, so
# claims that rest on it alone carry `inferred` and name the passage. The images of the main figures are
# not under paper/. Figures 2 to 6 and 8 were seen in the preprint PDF on the paper's OSF page (9us3y),
# which differs from the final paper in Figure 5D and has no Figure 8C, so the final 5D and 8C are known
# from their legends and the Results only.
#
# Code read: https://github.com/amandakrobinson/hemifield-eeg, commit
# bf4b5d6c71af2fc26306ce53baacc595896ba971 (2024-04-19), reached from the wiki of OSF 9us3y, which the data
# statement links. It holds the presentation script (runexperiment_hemiraptor.py), preprocessing, decoding,
# split-half decoding, statistics, RSA and plotting code in MATLAB, the behavioral triplet data and derived
# results. The files under results/ come from the dataset and were NOT opened. The code predates the
# published revision. It has nothing for the delay analysis of the final Figure 5D, for the commonality
# analysis of Figure 8C, for the larger and frontal clusters of Figures S3 to S5, or for the comparison of
# behavioral correlations. No data file of OpenNeuro ds005087 was looked at.
#
# THE DATA THE PAPER USED
# EEG: 20 adults (15 female, median age 22; 17 right-handed, 1 left-handed, 2 ambidextrous), 64 electrodes
# (international 10-20, BrainProducts ActiChamp), 1000 Hz, referenced to Cz. 36 stimuli: 24 object images
# (4 each of fish, bird, face, boat, tree, tool) and 12 word labels (the 6 names, lower and upper case).
# Stimuli shown for 100 ms with a 100 ms gap (5 Hz), at 3.24 degrees eccentricity, 192 trials a sequence.
# Three sequence types, interleaved: central (not analyzed in the paper), single peripheral (24 sequences,
# one stimulus left or right) and dual peripheral (12 sequences, one stimulus on each side). Each hemifield
# and condition has 48 repeats of each image and 96 of each word (the words were meant to be half italic,
# but the italics were not applied). The task was to detect a red dot. Variables needed per trial: the
# condition, the left and right stimulus, the sequence and its order, and the onset.
# In the code the condition is 1 central, 2 single peripheral, 3 dual peripheral; stimuli are 0 to 7 fish
# and bird, 8 to 11 face, 12 to 23 boats, tree and tools, 24 to 47 words, where odd codes from 25 are the
# "italic" twins of the code before; -1 is no stimulus.
# Behavior: two online triplet odd-one-out experiments with other participants (21 image task, 21 concept
# task, 400 trials each). The data statement puts them at OSF 9us3y. On 2026-12-29 its file storage listed
# only the 24 image stimuli and the preprint. The triplet data are in the linked GitHub repository, under
# behavioural_experiments/.
#
# METHODS SHARED BY THE CRITERIA (cited below as M1 to M7)
# M1 Preprocessing (Methods, EEG recording and preprocessing; run_preprocessing.m). Electrodes beyond 5 SD
#   of kurtosis interpolated, common average reference, Hamming windowed sinc FIR high-pass 0.1 Hz and
#   low-pass 100 Hz, no downsampling, epochs -100 to 800 ms, then a current source density (Laplacian)
#   transform. From the code: normalized kurtosis over the 63 recorded channels, Cz restored when
#   re-referencing, the two filters applied in turn with EEGLAB defaults. Neither text nor code applies a
#   baseline correction or rejects trials, so neither is done. Not fixed anywhere: the spline order and
#   smoothing constant of the CSD transform (the code loads a saved montage that is not in the repository).
#   The CSD toolbox defaults (order 4, lambda 1e-5) are the standard choice.
# M2 Decoding (Methods, Neural decoding; run_decoding.m). Per participant, condition, stimulus hemifield,
#   electrode cluster and 1 ms time point, a linear discriminant classifier (cosmo_classify_lda, defaults)
#   on the 6 electrodes of the cluster (left O1, PO3, PO7, P3, P5, P7; right O2, PO4, PO8, P4, P6, P8), for
#   each of the 630 pairs of stimuli. 12-fold cross-validation with independent sequences per fold; the
#   fold is the code's sequencenumber (12 values), which in the single peripheral condition joins the two
#   sequences with the same stimulus order and mirrored sides. Accuracy is the proportion correct over all
#   folds, averaged over the 630 pairs, then over participants. Chance is 0.5.
#   Word trials: the Methods and the code differ. (a) Methods, the main result: 48 of the 96 repeats of
#   each word are drawn at random and only these are analyzed. (b) Code, a variant: all 96 are kept, the
#   training set of each fold is balanced by random subsampling, the test set is not. The Methods do not
#   say whether the draw is spread evenly over folds; training sets are balanced as in the code either way.
# M3 Bayes factors (Methods, Statistical testing; bayesfactor_R_wrapper.m, stats_decoding_peripheral.m).
#   R BayesFactor ttestBF per time point over the 20 participants, scale 0.707, with a null interval, taking
#   the Bayes factor (BF) of the effect sizes outside the interval against the point null (the code's
#   returnindex 2). For decoding against chance the alternative is above chance, and the code uses
#   mu = 0.5 and nullInterval = c(-Inf, 0.5). For differences and correlations it uses mu = 0 and
#   nullInterval = c(-0.5, 0.5). The Methods give the interval as -0.5 to 0.5 without separating the two
#   uses but state the directional alternative, which the code implements; the symmetric interval for
#   decoding is shown as a variant. BF > 3 is evidence for the alternative, BF < 1/3 for the null.
# M4 Onset and peak (Table 1 legend; Methods, Statistical testing; stats_decoding_peripheral.m). Onset is
#   the first of 10 consecutive time points with BF > 10. Peak is the time of the highest group mean
#   accuracy in the epoch. Intervals come from the 190 leave-two-participants-out subsamples; the paper
#   calls them 95% intervals, the code takes the 5th and 95th percentiles.
# M5 Effects in a time course. The paper gives two rules and does not say which backs its statements that
#   one time course is above another. (a) Sustained: at least 10 consecutive time points with BF > 10, its
#   rule for when an effect starts. (b) Pointwise: BF > 3 at single time points, its rule for evidence. For
#   a claimed difference both are computed on time points after stimulus onset, in the claimed direction.
#   (a) is the better supported for a time course, as the figures show scattered points with BF > 10 where
#   the text reports no reliable effect (Figure 6, ipsilateral). For a claim of absence (a) is the test,
#   and the number of time points with BF > 3 and with BF > 10 is given.
# M6 Split-half RDMs (Methods, Representational similarity analyses; run_half_decoding.m,
#   stats_rsa_across.m). Two RDMs (630 pairwise accuracies) per participant, condition, hemifield, cluster
#   and time point, from odd and from even sequences, with sixfold cross-validation. Across hemispheres,
#   the left RDM of one half is correlated (Spearman) with the right RDM of the other half, and the two
#   values are averaged. Matrices are arranged as contralateral by ipsilateral time and averaged over the
#   two hemifields. In the single peripheral condition the grouping of 12 sequences per half into six folds
#   is open. (a) Halves are odd and even sequence numbers, each fold holding the two mirrored sequences;
#   this gives six folds as the Methods say. (b) As in the code, halves are alternate sequences in order of
#   presentation (streamnumber) and folds are the sequence numbers present in a half, which can be more
#   than six. Both are run. In the dual peripheral condition the code's version gives six folds.
# M7 Behavioral RDMs (Methods, Behavioral similarity task; run_behavioural_analysis.m). Per task, over all
#   trials and participants, the dissimilarity of a pair is the mean over trials in which both appeared of
#   1 when either was the odd one out and 0 when neither was.
#
# TOLERANCES. Onset and peak times: the farther bound of the paper's jackknife interval, or 10% of the value
# when that is larger, because several intervals are 0 to 2 ms wide and come from subsamples of one
# analysis, so they do not cover the random draw of word trials. Peak accuracies: 10% of the distance from
# the 50% chance level, because 10% of the accuracy itself would include chance. All others: 10%.
#
# Slips in the paper that bear on the tests. The Results count 18 nonface objects, the supplement and code
# 20 (24 images less 4 faces). The supplement describes the 24 objects of Figure S10 as without faces, but
# 24 includes them. Its larger clusters are called 12 electrodes and list 13.
#
# Not made into claims: target detection (Figure S1), for which the paper states no finding.
schema_version: 2
paper: doi:10.1126/sciadv.adq0889
claims:
- id: fig2a-single-left-hemisphere
  statement: With single peripheral stimuli, decoding over the left hemisphere is higher and starts earlier
    for contralateral (right visual field, RVF) than for ipsilateral (left visual field, LVF) stimuli.
  source: Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2;
    Figure 2A; Table 1
  quote: In the left hemisphere, right visual field (RVF) stimuli showed higher decoding and earlier onset (peak =
    53.39%, onset = 79 ms) than left visual field (LVF) stimuli (peak = 51.68%, onset = 96 ms)
  statistics:
  - about: onset, left hemisphere, RVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 77, high: 81, unit: ms}
    n: 20 participants, 190 subsamples
  - about: onset, left hemisphere, LVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 91, high: 104, unit: ms}
    n: 20 participants, 190 subsamples
  expected:
  - {quantity: peak decoding accuracy left hemisphere RVF, value: 53.39, tolerance: 0.34, unit: '%'}
  - {quantity: peak decoding accuracy left hemisphere LVF, value: 51.68, tolerance: 0.17, unit: '%'}
  - {quantity: onset left hemisphere RVF, value: 79, tolerance: 7.9, unit: ms}
  - {quantity: onset left hemisphere LVF, value: 96, tolerance: 9.6, unit: ms}
  criterion: Preprocessing, decoding, Bayes factors, onset and peak as in M1 to M4 (header). Reproduced when the
    peak is higher and the onset earlier for RVF than LVF and all four values are within tolerance.
    Partially reproduced when both orders hold but a value is outside tolerance, or only one order holds.
    The Bayes factors of the RVF minus LVF difference (nonzero, M3), shown in the bottom plot of the
    figure, are reported.
- id: fig2b-single-right-hemisphere
  statement: With single peripheral stimuli, decoding over the right hemisphere is higher and starts earlier for
    contralateral (LVF) than for ipsilateral (RVF) stimuli.
  source: Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2;
    Figure 2B; Table 1
  quote: in the right hemisphere, the contralateral (LVF) stimuli showed higher decoding and earlier onsets (peak =
    54.98%, onset = 78 ms) than RVF stimuli (peak = 52.53%, onset = 91 ms)
  statistics:
  - about: onset, right hemisphere, LVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 77, high: 79, unit: ms}
    n: 20 participants, 190 subsamples
  - about: onset, right hemisphere, RVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 90, high: 104, unit: ms}
    n: 20 participants, 190 subsamples
  expected:
  - {quantity: peak decoding accuracy right hemisphere LVF, value: 54.98, tolerance: 0.5, unit: '%'}
  - {quantity: peak decoding accuracy right hemisphere RVF, value: 52.53, tolerance: 0.25, unit: '%'}
  - {quantity: onset right hemisphere LVF, value: 78, tolerance: 7.8, unit: ms}
  - {quantity: onset right hemisphere RVF, value: 91, tolerance: 13, unit: ms}
  criterion: Preprocessing, decoding, Bayes factors, onset and peak as in M1 to M4 (header). Reproduced when the
    peak is higher and the onset earlier for LVF than RVF and all four values are within tolerance.
    Partially reproduced when both orders hold but a value is outside tolerance, or only one order holds.
    The Bayes factors of the LVF minus RVF difference (nonzero, M3) are reported.
- id: table1-single-peak-times
  statement: With single peripheral stimuli, decoding of each hemifield's stimuli peaks earlier in the
    contralateral than in the ipsilateral hemisphere.
  source: Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2;
    Table 1, single peripheral, time of peak decoding
  quote: comparison of peak times for each hemifield revealed earlier peak decoding for the contralateral
    hemisphere than the ipsilateral hemisphere
  statistics:
  - about: peak time, LVF, left hemisphere (ipsilateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 244, high: 262, unit: ms}
    n: 20 participants, 190 subsamples
  - about: peak time, LVF, right hemisphere (contralateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 129, high: 243, unit: ms}
    n: 20 participants, 190 subsamples
  - about: peak time, RVF, left hemisphere (contralateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 152, high: 201, unit: ms}
    n: 20 participants, 190 subsamples
  - about: peak time, RVF, right hemisphere (ipsilateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 241, high: 241, unit: ms}
    n: 20 participants, 190 subsamples
  expected:
  - {quantity: peak time LVF right hemisphere (contralateral), value: 214, tolerance: 85, unit: ms}
  - {quantity: peak time LVF left hemisphere (ipsilateral), value: 244, tolerance: 24.4, unit: ms}
  - {quantity: peak time RVF left hemisphere (contralateral), value: 152, tolerance: 49, unit: ms}
  - {quantity: peak time RVF right hemisphere (ipsilateral), value: 241, tolerance: 24.1, unit: ms}
  criterion: Decoding and peak as in M1, M2 and M4 (header). For each hemifield the peak time is compared between
    the two hemispheres. Reproduced when the contralateral peak is earlier for both hemifields and the four
    values are within tolerance. Partially reproduced when the order holds for both but a value is
    outside tolerance, or the order holds for one hemifield only.
- id: fig2c-single-right-stronger-contra
  statement: With single peripheral stimuli, contralateral stimuli are decoded better over the right hemisphere
    than over the left.
  source: Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2;
    Figure 2C
  quote: Representations in the right hemisphere were stronger than those in the left hemisphere for both
    contralateral and ipsilateral stimuli
  criterion: As in stats_decoding_peripheral.m, per participant and time point the accuracy of the right cluster for
    LVF stimuli minus that of the left cluster for RVF stimuli, with the Bayes factor for a nonzero
    difference (M1 to M3, header). Reproduced when the difference is positive and reliable under
    the rules of M5, both of which are run.
- id: fig2c-single-right-stronger-ipsi
  statement: With single peripheral stimuli, ipsilateral stimuli are decoded better over the right hemisphere than
    over the left.
  source: Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2;
    Figure 2C
  quote: Representations in the right hemisphere were stronger than those in the left hemisphere for both
    contralateral and ipsilateral stimuli
  criterion: As in stats_decoding_peripheral.m, per participant and time point the accuracy of the right cluster for
    RVF stimuli minus that of the left cluster for LVF stimuli, with the Bayes factor for a nonzero
    difference (M1 to M3, header). Reproduced when the difference is positive and reliable under
    the rules of M5, both of which are run. The legend of Figure 2 names this result for contralateral
    stimuli only, which is noted with the outcome.
- id: figs6-nonface-objects-right-stronger
  statement: The right hemisphere advantage is not driven by faces, as nonface objects analyzed alone are also
    decoded better over the right hemisphere.
  source: Results, Neural dynamics of stimulus representations (Single peripheral condition), paragraph 2;
    Supplementary Text, Image decoding according by object class; Figure S6
  quote: this right-hemispheric dominance was not driven by the faces in the stimulus set; the 18 nonface objects
    also produced stronger right hemisphere representations when analyzed separately
  criterion: Single peripheral condition, decoding as in M1 and M2 (header), averaged over the pairs in which both
    stimuli are nonface objects. The Results say 18 objects; the supplement says 20, and
    stats_decoding_peripheral_perobject.m takes the 20 images that are not faces, which is used. The
    supplement states the result as numerically higher accuracy over the right hemisphere, so it is judged
    on the group mean, by peak accuracy, the paper's measure of strength in Table 1. Reproduced when the
    right cluster has the higher peak for both contralateral and ipsilateral stimuli; partially reproduced
    when for contralateral stimuli only. The Bayes factors of the right minus left difference (M3) are
    reported.
- id: figs7s8-faces-words-right-numerically-stronger
  statement: For faces alone and for words alone, decoding is numerically stronger over the right than the left
    hemisphere, but not reliably so.
  source: Discussion, paragraph 5; Figures S7 and S8
  quote: For faces and words separately, decoding was also numerically stronger in the right hemisphere than the
    left hemisphere, but this was not statistically reliable
  criterion: Single peripheral condition, decoding as in M1 and M2 (header), averaged over pairs of the 4 faces, and
    over pairs of the 12 words (stats_decoding_peripheral_perobject.m). The test is the Bayes factor of
    the right minus left difference (M3), for contralateral and for ipsilateral stimuli. The absence is
    judged by the sustained rule of M5. Reproduced when no such difference is sustained for faces or for
    words and the peak group mean accuracy for contralateral stimuli is higher over the right cluster for
    both; partially reproduced when no difference is sustained but the numerical order fails for one
    class. Not reproduced when a sustained difference is found. The peaks for ipsilateral stimuli are
    reported.
- id: fig3a-dual-left-hemisphere
  statement: With two simultaneous stimuli, decoding over the left hemisphere is higher and starts earlier for
    contralateral (RVF) than for ipsilateral (LVF) stimuli.
  source: Results, Neural dynamics of stimulus representations (Dual peripheral condition); Figure 3A; Table 1
  quote: In the left hemisphere, the RVF stimuli showed higher decoding and earlier onset (peak = 53.13%, onset = 69
    ms) than LVF stimuli (peak = 50.93%, onset = 99 ms)
  statistics:
  - about: onset, left hemisphere, RVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 68, high: 78, unit: ms}
    n: 20 participants, 190 subsamples
  - about: onset, left hemisphere, LVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 97, high: 105, unit: ms}
    n: 20 participants, 190 subsamples
  expected:
  - {quantity: peak decoding accuracy left hemisphere RVF, value: 53.13, tolerance: 0.31, unit: '%'}
  - {quantity: peak decoding accuracy left hemisphere LVF, value: 50.93, tolerance: 0.09, unit: '%'}
  - {quantity: onset left hemisphere RVF, value: 69, tolerance: 9, unit: ms}
  - {quantity: onset left hemisphere LVF, value: 99, tolerance: 9.9, unit: ms}
  criterion: Decoding of the stimulus on one side whatever is shown on the other, in dual peripheral sequences, with
    M1 to M4 (header). Reproduced when the peak is higher and the onset earlier for RVF than LVF and
    all four values are within tolerance. Partially reproduced when both orders hold but a value is outside
    tolerance, or only one order holds. The Bayes factors of the difference (M3) are reported.
- id: fig3b-dual-right-hemisphere
  statement: With two simultaneous stimuli, decoding over the right hemisphere is higher and starts earlier for
    contralateral (LVF) than for ipsilateral (RVF) stimuli.
  source: Results, Neural dynamics of stimulus representations (Dual peripheral condition); Figure 3B; Table 1
  quote: in the right hemisphere, the contralateral (LVF) stimuli showed higher decoding and earlier onsets (peak =
    54.49%, onset = 78 ms) than RVF stimuli (peak = 51.27%, onset = 85 ms)
  statistics:
  - about: onset, right hemisphere, LVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 76, high: 82, unit: ms}
    n: 20 participants, 190 subsamples
  - about: onset, right hemisphere, RVF
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 79, high: 87, unit: ms}
    n: 20 participants, 190 subsamples
  expected:
  - {quantity: peak decoding accuracy right hemisphere LVF, value: 54.49, tolerance: 0.45, unit: '%'}
  - {quantity: peak decoding accuracy right hemisphere RVF, value: 51.27, tolerance: 0.13, unit: '%'}
  - {quantity: onset right hemisphere LVF, value: 78, tolerance: 7.8, unit: ms}
  - {quantity: onset right hemisphere RVF, value: 85, tolerance: 8.5, unit: ms}
  criterion: Decoding of the stimulus on one side whatever is shown on the other, in dual peripheral sequences, with
    M1 to M4 (header). Reproduced when the peak is higher and the onset earlier for LVF than RVF and
    all four values are within tolerance. Partially reproduced when both orders hold but a value is outside
    tolerance, or only one order holds. The Bayes factors of the difference (M3) are reported.
- id: table1-dual-peak-times
  statement: With two simultaneous stimuli, decoding peaks earlier for contralateral than for ipsilateral stimuli.
  source: Figure 3 legend; Table 1, dual peripheral, time of peak decoding
  quote: Representations for the contralateral stimuli were stronger, with earlier peaks and onsets than for
    ipsilateral stimuli
  statistics:
  - about: peak time, LVF, left hemisphere (ipsilateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 111, high: 254, unit: ms}
    n: 20 participants, 190 subsamples
  - about: peak time, LVF, right hemisphere (contralateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 114, high: 215, unit: ms}
    n: 20 participants, 190 subsamples
  - about: peak time, RVF, left hemisphere (contralateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 202, high: 204, unit: ms}
    n: 20 participants, 190 subsamples
  - about: peak time, RVF, right hemisphere (ipsilateral)
    test: jackknife interval, leave two participants out
    ci: {level: 0.95, low: 244, high: 257, unit: ms}
    n: 20 participants, 190 subsamples
  expected:
  - {quantity: peak time LVF right hemisphere (contralateral), value: 115, tolerance: 100, unit: ms}
  - {quantity: peak time LVF left hemisphere (ipsilateral), value: 254, tolerance: 143, unit: ms}
  - {quantity: peak time RVF left hemisphere (contralateral), value: 202, tolerance: 20.2, unit: ms}
  - {quantity: peak time RVF right hemisphere (ipsilateral), value: 245, tolerance: 24.5, unit: ms}
  criterion: Decoding and peak as in M1, M2 and M4 (header), in dual peripheral sequences. The contralateral peak is
    compared with the ipsilateral one within each hemisphere (as the figure draws them) and within each
    hemifield (as the Results do for single stimuli); in Table 1 the order holds both ways. The two wide
    tolerances come from one-sided jackknife intervals (114 to 215 and 111 to 254 ms), so on the side where
    the interval ends at the value, the limit is 10% of the value. Reproduced when the contralateral
    peak is earlier in all of these comparisons and the four values are within tolerance. Partially
    reproduced when the order holds in all but a value is outside, or holds in only some.
- id: fig3c-dual-right-stronger-contra
  statement: With two simultaneous stimuli, contralateral stimuli are reliably decoded better over the right than
    the left hemisphere.
  source: Results, Neural dynamics of stimulus representations (Dual peripheral condition); Figure 3C
  quote: Right hemisphere superiority was reliable for contralateral but not ipsilateral representations
  criterion: As in stats_decoding_peripheral.m, per participant and time point the accuracy of the right cluster for
    LVF stimuli minus that of the left cluster for RVF stimuli in dual peripheral sequences, with the
    Bayes factor for a nonzero difference (M1 to M3, header). Reproduced when the difference is positive
    and reliable under the rules of M5, both of which are run.
- id: fig3c-dual-right-not-stronger-ipsi
  statement: With two simultaneous stimuli, decoding of ipsilateral stimuli is not reliably better over the right
    than the left hemisphere.
  source: Results, Neural dynamics of stimulus representations (Dual peripheral condition); Figure 3C
  quote: Right hemisphere superiority was reliable for contralateral but not ipsilateral representations
  criterion: A claim of absence. The test is the Bayes factor for a nonzero difference between the right cluster for
    RVF stimuli and the left cluster for LVF stimuli in dual peripheral sequences (M1 to M3, header;
    stats_decoding_peripheral.m), judged by the sustained rule of M5. Reproduced when there is no run of
    10 consecutive time points after stimulus onset with BF > 10 and a positive difference; not reproduced
    when there is one. The largest mean difference and the counts of points with BF > 3 and BF > 10 are
    given.
- id: table1-onsets-contra-before-ipsi
  statement: In both conditions and hemispheres, contralateral decoding begins before 80 ms and ipsilateral
    decoding tends to begin after 90 ms, so a second stimulus does not change the start of processing.
  source: Results, Comparison of single and dual peripheral presentation, paragraph 1; Table 1
  quote: contralateral decoding beginning before 80 ms and ipsilateral decoding tending to begin after 90 ms,
    regardless of which hemisphere or condition was being assessed
  depends_on:
  - fig2a-single-left-hemisphere
  - fig2b-single-right-hemisphere
  - fig3a-dual-left-hemisphere
  - fig3b-dual-right-hemisphere
  criterion: The eight onsets of Table 1, computed as in M4 (header). In the paper all four contralateral onsets are
    under 80 ms, and three of the four ipsilateral onsets are over 90 ms (the fourth is 85 ms), which fixes
    what "tending to" means. Reproduced when all four contralateral onsets are before 80 ms and at least
    three ipsilateral onsets are after 90 ms. Partially reproduced when that fails but in each
    hemisphere and condition the contralateral onset is the earlier.
- id: fig4-dual-weaker-contra
  statement: Decoding of contralateral stimuli is stronger when a stimulus is shown alone than when a second
    stimulus is shown in the other visual field.
  source: Results, Comparison of single and dual peripheral presentation, paragraph 2; Figure 4
  quote: For both contralateral and ipsilateral combinations, stimulus representations were more robust for the
    single peripheral than the dual peripheral condition
  criterion: As in plot_Fig4_interference.m, per participant the contralateral accuracy is the mean of left cluster
    with RVF stimuli and right cluster with LVF stimuli; the single minus dual difference is tested
    for a nonzero value at each time point (M1 to M3, header). Reproduced when the difference is positive
    and reliable under the rules of M5, both of which are run.
- id: fig4-dual-weaker-ipsi
  statement: Decoding of ipsilateral stimuli is stronger when a stimulus is shown alone than when a second stimulus
    is shown in the other visual field.
  source: Results, Comparison of single and dual peripheral presentation, paragraph 2; Figure 4
  quote: For both contralateral and ipsilateral combinations, stimulus representations were more robust for the
    single peripheral than the dual peripheral condition
  criterion: As in plot_Fig4_interference.m, per participant the ipsilateral accuracy is the mean of left cluster with
    LVF stimuli and right cluster with RVF stimuli; the single minus dual difference is tested for a
    nonzero value at each time point (M1 to M3, header). Reproduced when the difference is positive
    and reliable under the rules of M5, both of which are run.
- id: fig4-interference-after-150ms
  statement: The loss of information with a second stimulus appears only after the initial stages of processing,
    later than 150 ms, in both the contralateral and the ipsilateral hemisphere.
  source: Discussion, paragraph 3; Figure 4
  quote: there was a reduction in information in the dual relative to single peripheral condition in both the
    contralateral and ipsilateral hemispheres but only after initial stages of processing (later than 150 ms)
  depends_on:
  - fig4-dual-weaker-contra
  - fig4-dual-weaker-ipsi
  criterion: The onset of the single minus dual difference by the paper's onset rule (first of 10 consecutive time
    points with BF > 10, M4 in the header), which plot_Fig4_interference.m applies to this difference.
    Reproduced when the onset is later than 150 ms for both contralateral and ipsilateral stimuli;
    partially reproduced when for one of them, the other having an earlier onset or none. Not
    reproduced otherwise. Any single time points before 150 ms with BF > 3 are listed.
- id: fig4-interference-more-robust-ipsi
  statement: The difference in decoding between single and dual presentation is more robust in the ipsilateral than
    the contralateral hemisphere.
  source: Discussion, paragraph 3; Figure 4
  quote: the difference in decoding between the single and dual image conditions was more robust in the ipsilateral
    hemisphere
  depends_on:
  - fig4-dual-weaker-contra
  - fig4-dual-weaker-ipsi
  criterion: The paper gives no measure or test of robustness. The readings its Bayes factor plots allow are (a) more
    time points after stimulus onset with a positive single minus dual difference at BF > 10, the level
    at which the figure colors the points; (b) the same at BF > 3, the paper's level of evidence; (c) a
    longer sustained run of BF > 10. Under each, ipsilateral is compared with contralateral. Reproduced
    when ipsilateral is larger under the readings, all of which are run; the largest Bayes factor
    and mean difference of each are reported.
- id: figs9-interference-each-hemisphere
  statement: The advantage of single over dual presentation holds in each hemisphere separately, for both
    contralateral and ipsilateral stimuli.
  source: Figure S9 legend; Supplementary Text, Comparison of single and dual-peripheral presentation per hemisphere
  inferred: Stated in the legend of Figure S9, in the supplement PDF (information was stronger in the
    single-peripheral than the dual-peripheral condition for both contralateral and ipsilateral stimuli
    and in both hemispheres). The main text does not state it.
  criterion: The single minus dual difference in accuracy for each cluster and hemifield (four differences), each
    tested for a nonzero value as in Figure 4 (M1 to M3, header). Reproduced when all four are positive
    and reliable under the rules of M5, both of which are run; partially reproduced when two or three are.
- id: fig5b-shared-representations
  statement: Representational structure is shared between the contralateral and ipsilateral hemispheres, mainly
    between 100 and 300 ms after stimulus onset.
  source: Results, Representational similarity analyses (Comparison across hemispheres), paragraph 2; Figure 5B
  quote: We found evidence for shared representations across the contralateral and ipsilateral hemispheres,
    particularly between 100 and 300 ms after stimulus onset
  criterion: Contralateral by ipsilateral time matrices of split-half Spearman correlations as in M6 (header), tested
    against zero at each pair of times with BF > 3 (Figure 5B legend; stats_rsa_across.m). "Particularly"
    is read as a higher density, so the share of time pairs with a positive mean and BF > 3 is compared
    between pairs with both times in 100 to 300 ms and all other pairs in the epoch. Reproduced when, in
    the single peripheral condition, reliable positive pairs exist and their share is higher inside the
    window. The same figures are given for the dual peripheral condition.
- id: fig5b-single-more-reliable-than-dual
  statement: Correlations between the hemispheres are more reliable with one stimulus than with two.
  source: Results, Representational similarity analyses (Comparison across hemispheres), paragraph 2; Figure 5B
  quote: These correlations were more reliable for the single peripheral condition than the dual peripheral
    condition
  criterion: Correlation matrices as in M6 (header). The paper reports no test between the conditions; its count of
    reliable time pairs is that of Figure 5C, pairs with a positive mean and BF > 3, both times in 0
    to 500 ms (plot_Fig5_hemirsa_peripheral.m). Reproduced when the count is higher in the single than in
    the dual peripheral condition.
- id: fig5b-highest-correlations-contra-earlier
  statement: The highest correlations between the hemispheres occur when the contralateral time is earlier than the
    ipsilateral time.
  source: Figure 5B legend
  quote: The highest correlations were observed for contralateral to ipsilateral delays in the peripheral conditions
    (i.e., below diagonal correlations)
  criterion: Group mean correlation matrices as in M6 (header), for single and dual peripheral conditions. How many
    correlations count as the highest is not said for Figure 5B. The readings are (a) the single highest
    mean correlation; (b) the top 1% of mean correlations with both times in 0 to 500 ms, the paper's
    own definition in Figure S11, with most of them at ipsilateral later than contralateral. Reproduced
    when the highest correlations lie at contralateral-earlier delays in both conditions; partially
    reproduced when in the single peripheral condition only. Both readings are run.
- id: fig5c-contra-times-earlier
  statement: Time points with reliable correlations between the hemispheres are earlier for the contralateral than
    for the ipsilateral hemisphere.
  source: Results, Representational similarity analyses (Comparison across hemispheres), paragraph 3; Figure 5C
  quote: As expected, times were earlier for the contralateral than ipsilateral hemisphere
  criterion: All pairs of times with a positive mean correlation and BF > 3, both times in 0 to 500 ms
    (plot_Fig5_hemirsa_peripheral.m; M6, header), give one distribution of contralateral and one of
    ipsilateral times. The paper compares them by eye. The readings are (a) the median contralateral
    time is earlier than the median ipsilateral time; (b) the peak of the histogram, in the code's 5 ms
    bins, is earlier. Reproduced when contralateral is earlier in both the single and the dual peripheral
    condition; partially reproduced when in the single condition only. Both readings are run.
- id: fig5d-single-delay-asymmetry
  statement: With single stimuli, correlations between the hemispheres are reliably higher when the contralateral
    hemisphere leads than when the ipsilateral leads by the same delay, for delays of 14 to 38 ms.
  source: Results, Representational similarity analyses (Comparison across hemispheres), paragraph 3; Figure 5D
  quote: In the single peripheral condition, the mean correlation was reliably higher for positive “contralateral
    earlier” than negative “ipsilateral earlier” offsets between 14 and 38 ms (BFs > 10)
  expected:
  - {quantity: shortest delay with BF > 10, value: 14, tolerance: 1.4, unit: ms}
  - {quantity: longest delay with BF > 10, value: 38, tolerance: 3.8, unit: ms}
  criterion: Per participant, from the contralateral by ipsilateral matrix (M6, header), the mean correlation along
    each off-center diagonal for delays of -100 to 100 ms, positive when ipsilateral is later (Results).
    For each delay of 1 to 100 ms the positive minus negative value is tested for a nonzero mean over
    participants (M3; the linked code has no script for this panel, and its two-sided setting for
    differences is used). "Between 0 and 500 ms" can mean (a) both times lie in 0 to 500 ms; (b) the
    contralateral time lies in 0 to 500 ms and the ipsilateral time follows from the delay. Both are run.
    Reproduced when positive delays are higher with BF > 10 over a run of delays whose ends are within
    tolerance. Partially reproduced when BF > 10 in that direction at some delays from 14 to 38 ms
    but the ends differ. Not reproduced when at none.
- id: fig5d-dual-no-asymmetry
  statement: With two simultaneous stimuli there is no reliable difference between contralateral-earlier and
    ipsilateral-earlier correlations.
  source: Results, Representational similarity analyses (Comparison across hemispheres), paragraph 3; Figure 5D
  quote: The dual peripheral condition did not show a reliable asymmetry
  criterion: A claim of absence, tested as for the single peripheral condition (fig5d-single-delay-asymmetry), on dual
    peripheral sequences. The threshold is the one the paper applies to this analysis, BF > 10. Reproduced
    when no delay from 1 to 100 ms has a higher correlation for contralateral-earlier than
    ipsilateral-earlier with BF > 10; not reproduced when any does. The number of delays with BF > 3
    and the largest difference are given.
- id: figs10-objects-only-asymmetry
  statement: The asymmetry in favor of contralateral-earlier delays, present with single and absent with dual
    stimuli, is also found when only the 24 object images are analyzed.
  source: Results, Representational similarity analyses (Comparison across hemispheres), paragraph 3; Figure S10
  quote: The same pattern of results is observed when the analyses are restricted to the 24 object stimuli
  depends_on:
  - fig5d-single-delay-asymmetry
  - fig5d-dual-no-asymmetry
  criterion: The analysis of fig5d-single-delay-asymmetry, with RDMs cut to the 276 pairs among the 24 images. The
    supplement calls these images without words or faces, but only 20 images are not faces; the count of
    24, given in the Results and the figure legend, is used, and the 20 nonface images are a second
    reading. Reproduced when contralateral-earlier delays are higher with BF > 10 at one or more delays
    in the single peripheral condition and at none in the dual. Partially reproduced when the first
    holds and the second does not.
- id: figs11-asymmetry-each-hemifield
  statement: For left and for right visual field stimuli taken separately, most of the highest correlations between
    the hemispheres occur with the contralateral hemisphere leading.
  source: Figure S11 legend
  inferred: Stated in the legend of Figure S11, in the supplement PDF (most top correlations occurred with a delay
    from contralateral to ipsilateral hemispheres). The main text does not state it by visual field.
  criterion: Single peripheral condition, correlation matrices as in M6 (header) kept separate for LVF and RVF
    stimuli. The top 1% of group mean correlations with both times in 0 to 500 ms are taken (Figure S11
    legend). Reproduced when, for each hemifield, more than half of them have an ipsilateral time later
    than the contralateral time; partially reproduced when for one hemifield only.
- id: fig6-contra-within-above-across
  statement: The contralateral hemisphere holds information that is not shared, as its split-half consistency is
    higher than the correlation across hemispheres.
  source: Results, Consistency within and across hemispheres; Figure 6
  quote: there were higher correlations within the contralateral hemisphere than the shared (“across”) hemisphere
    correlations
  criterion: Single peripheral condition, as in stats_rsa_within.m. Per participant and time point, within-hemisphere
    consistency is the Spearman correlation of the odd and even RDMs of one cluster, and across-hemisphere
    consistency that of the left RDM of one half with the right RDM of the other at the same time,
    averaged over both pairings (M6, header); each is averaged over the two hemifields. The within
    contralateral minus across difference is tested for a nonzero value (M3). Reproduced when it is
    positive and reliable under the rules of M5, both of which are run.
- id: fig6-ipsi-within-equals-across
  statement: The ipsilateral hemisphere shows no unique information, as its split-half consistency does not differ
    reliably from the correlation across hemispheres.
  source: Results, Consistency within and across hemispheres; Figure 6
  quote: no reliable differences between the ipsilateral consistency and the shared information
  criterion: A claim of absence. Measures as in fig6-contra-within-above-across, for the ipsilateral hemisphere. The
    test is the Bayes factor for a nonzero within ipsilateral minus across difference
    (stats_rsa_within.m), judged by the sustained rule of M5 (header). Reproduced when there is no run of
    10 consecutive time points after stimulus onset with BF > 10; not reproduced when there is one.
    The largest mean difference and the counts of points with BF > 3, BF > 10 and BF < 1/3 are given.
- id: figs12-consistency-each-hemifield
  statement: For left and for right visual field stimuli separately, the contralateral hemisphere has consistency
    above the across-hemisphere correlation and the ipsilateral hemisphere does not.
  source: Figure S12 legend; Supplementary Text, Consistency of information within and across hemispheres
  inferred: Stated in the legend of Figure S12 and the Supplementary Text, in the supplement PDF. The main text gives
    only the result collapsed over hemifields.
  depends_on:
  - fig6-contra-within-above-across
  - fig6-ipsi-within-equals-across
  criterion: The analysis of Figure 6 without averaging over hemifields. For each hemifield the within contralateral
    minus across and within ipsilateral minus across differences are tested for a nonzero value (M3,
    header). The first is judged under both rules of M5, the second, an absence, by the sustained rule.
    Reproduced when both hold for both hemifields; partially reproduced when both hold for one, or the
    contralateral result holds for both and the absence fails.
- id: fig7-image-model-correlations
  statement: A model separating images from words correlates with dissimilarity judgments in the image task (0.81) and,
    less, in the concept task (0.28).
  source: Results, Behavioral relevance of neural representations, paragraph 2; Table S1
  quote: The image model correlated with behavioral judgments in the image task ( r = 0.81, P < 0.001) and the
    concept task ( r = 0.28, P < 0.001)
  statistics:
  - {about: image model with image task, test: Spearman correlation, statistic: r = 0.81, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  - {about: image model with concept task, test: Spearman correlation, statistic: r = 0.28, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  expected:
  - {quantity: Spearman r image model and image task, value: 0.81, tolerance: 0.081}
  - {quantity: Spearman r image model and concept task, value: 0.28, tolerance: 0.028}
  data: elsewhere
  where: OSF 9us3y, as the paper gives it; the triplet data are in the repository its wiki links, GitHub
    amandakrobinson/hemifield-eeg at commit bf4b5d6c71af2fc26306ce53baacc595896ba971, behavioural_experiments/
  criterion: Behavioral RDMs as in M7 (header). The image model is 0 for pairs of two images or two words and 1 for an
    image with a word (Figure 7B; plot_Fig7_behaviour_peripheral.m). Spearman correlation over the 630
    unique pairs. Reproduced when both values are within tolerance with p < 0.001.
- id: fig7-concept-model-correlations
  statement: A model of the six object categories, regardless of image or word, correlates with judgments in the image
    task (0.30) and, more, in the concept task (0.59).
  source: Results, Behavioral relevance of neural representations, paragraph 2; Table S1
  quote: also correlated with behavior on the image task ( r = 0.30, P < 0.001) and the concept task ( r = 0.59, P <
    0.001)
  statistics:
  - {about: concept model with image task, test: Spearman correlation, statistic: r = 0.30, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  - {about: concept model with concept task, test: Spearman correlation, statistic: r = 0.59, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  expected:
  - {quantity: Spearman r concept model and image task, value: 0.30, tolerance: 0.03}
  - {quantity: Spearman r concept model and concept task, value: 0.59, tolerance: 0.059}
  data: elsewhere
  where: OSF 9us3y, as the paper gives it; the triplet data are in the repository its wiki links, GitHub
    amandakrobinson/hemifield-eeg at commit bf4b5d6c71af2fc26306ce53baacc595896ba971, behavioural_experiments/
  criterion: Behavioral RDMs as in M7 (header). The concept model is 0 for pairs of the same category (four images and
    two words each) and 1 otherwise (Figure 7B; plot_Fig7_behaviour_peripheral.m). Spearman correlation
    over the 630 unique pairs. Reproduced when both values are within tolerance with p < 0.001.
- id: fig7-tasks-correlated
  statement: Dissimilarities from the image task and the concept task are correlated with each other (0.61).
  source: Results, Behavioral relevance of neural representations, paragraph 2; Table S1
  quote: The two behavioral RDMs were significantly correlated ( r = 0.61, P < 0.001
  statistics:
  - {test: Spearman correlation, statistic: r = 0.61, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  expected: {quantity: Spearman r image task and concept task, value: 0.61, tolerance: 0.061}
  data: elsewhere
  where: OSF 9us3y, as the paper gives it; the triplet data are in the repository its wiki links, GitHub
    amandakrobinson/hemifield-eeg at commit bf4b5d6c71af2fc26306ce53baacc595896ba971, behavioural_experiments/
- id: fig7-task-model-asymmetry
  statement: The image model fits the image task better than the concept task, and the concept model fits the concept
    task better than the image task.
  source: Results, Behavioral relevance of neural representations, paragraph 2; Figure 7, C and D
  quote: the image model had a higher correlation with the image similarity task than the concept similarity task ( z
    = 20.96, P < 0.001), and the concept model had a lower correlation with behavior on the image task than
    the concept task ( z = −9.68, P < 0.001)
  statistics:
  - {about: image model with image task against concept task, statistic: z = 20.96, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  - {about: concept model with image task against concept task, statistic: z = -9.68, p: 0.001, p_relation: '<', n: 630 stimulus pairs}
  expected:
  - {quantity: z image model, value: 20.96, tolerance: 2.1}
  - {quantity: z concept model, value: -9.68, tolerance: 0.97}
  data: elsewhere
  where: OSF 9us3y, as the paper gives it; the triplet data are in the repository its wiki links, GitHub
    amandakrobinson/hemifield-eeg at commit bf4b5d6c71af2fc26306ce53baacc595896ba971, behavioural_experiments/
  depends_on:
  - fig7-image-model-correlations
  - fig7-concept-model-correlations
  - fig7-tasks-correlated
  criterion: The paper does not name the test and the code does not hold it. The two correlations share the model and
    the 630 pairs, so the readings are tests for dependent correlations. (a) Steiger's Z with the
    pooled correlation, which from the rounded values of Table S1 gives 20.98 and -9.69, the closest to
    those printed; (b) the test of Meng, Rosenthal and Rubin (20.24 and -9.59); (c) Dunn and Clark's Z
    without pooling (22.31 and -9.82). A Fisher test for independent correlations gives 14.93 and -6.58 and
    cannot be the one used. Reproduced when both z values are within tolerance under one reading.
    Partially reproduced when both differences have the stated sign with p < 0.001 but a value is
    outside. The multidimensional scaling of Figure 7D is an illustration of the same asymmetry and is not
    judged.
- id: fig8b-contra-reflects-behavior
  statement: Neural dissimilarities in the contralateral hemisphere correlate above zero with behavioral
    dissimilarities from both the image and the concept task.
  source: Results, Behavioral relevance of neural representations, paragraph 3; Figure 8B
  quote: We found that the behavior reflected neural representations in the contralateral hemisphere (as indexed by
    above-zero correlations)
  data: with_inputs
  criterion: Single peripheral condition. Neural RDMs from M6 and behavioral RDMs from M7 (header). As in
    stats_neuralbehaviouralcorr.m, per participant, hemifield, cluster and time point, the Spearman
    correlation of each half's RDM with each task RDM, averaged over the halves, then over the two
    contralateral combinations, tested for a nonzero value (M3). Reproduced when the correlation is
    positive and reliable for both tasks under the rules of M5, both of which are run; partially reproduced
    when for one task. RDMs from the full 12-fold decoding (M2), which the Methods' wording also allows,
    are shown as a variant.
- id: fig8b-contra-image-above-concept
  statement: In the contralateral hemisphere the neural-behavior correlation is higher for the image task than for the
    concept task.
  source: Results, Behavioral relevance of neural representations, paragraph 3; Figure 8B
  quote: the neural-behavior correlation was higher for the image task than the concept task
  data: with_inputs
  depends_on:
  - fig8b-contra-reflects-behavior
  criterion: Correlations as in fig8b-contra-reflects-behavior. The image minus concept difference per participant
    and time point is tested for a nonzero value (M3, header). The linked code computes this
    difference for the plot but hands the undifferenced correlations of both tasks to the Bayes factor
    (stats_neuralbehaviouralcorr.m, moddiff.bf), which does not test the difference; the test the paper
    describes is the main result and the code's is shown as a variant. Reproduced when the difference is
    positive and reliable under the rules of M5, both of which are run.
- id: fig8b-ipsi-tasks-similar
  statement: In the ipsilateral hemisphere the neural-behavior correlation is similar for the image and the concept
    task.
  source: Results, Behavioral relevance of neural representations, paragraph 3; Figure 8B
  quote: In contrast, the neural-behavior relationship was similar for the image and concept tasks in the ipsilateral
    hemisphere
  data: with_inputs
  criterion: A claim of absence. Correlations as in fig8b-contra-reflects-behavior, averaged over the two ipsilateral
    combinations. The test is the Bayes factor for a nonzero image minus concept difference (M3, header),
    judged by the sustained rule of M5. Reproduced when there is no run of 10 consecutive time points
    after stimulus onset with BF > 10; not reproduced when there is one. The largest mean difference
    and the counts of points with BF > 3, BF > 10 and BF < 1/3 are given. The linked code's Bayes factor
    for this panel is of the undifferenced correlations (see fig8b-contra-image-above-concept) and is shown
    as a variant that does not decide the outcome.
- id: fig8b-ipsi-concept-more-reliable
  statement: In the ipsilateral hemisphere the correlation with behavior is statistically better supported for the
    concept task than for the image task.
  source: Results, Behavioral relevance of neural representations, paragraph 3; Figure 8B
  quote: the neural-behavior relationship was similar for the image and concept tasks in the ipsilateral hemisphere,
    with greater statistical validity for the concept task
  data: with_inputs
  criterion: Ipsilateral correlations as in fig8b-ipsi-tasks-similar, each task tested for a nonzero value (M3,
    header). "Greater statistical validity" is not defined. The readings the figure's Bayes factors allow
    are (a) more time points after stimulus onset with a positive correlation and BF > 3 for the
    concept task; (b) the same at BF > 10, the level at which the figure colors the points. Both are run.
    Reproduced when the concept task has more such time points.
- id: figs13-image-above-concept-each-hemisphere
  statement: The larger correlation with the image task than the concept task for contralateral stimuli holds in the
    left and the right hemisphere, and the gap is smaller for ipsilateral stimuli.
  source: Supplementary Text, Behavioural relevance of neural representations; Figure S13
  inferred: Stated in the Supplementary Text, in the supplement PDF. The main text gives only the result collapsed
    over hemispheres.
  data: with_inputs
  depends_on:
  - fig8b-contra-image-above-concept
  criterion: Correlations as in fig8b-contra-reflects-behavior, without averaging over clusters. For each cluster the
    image minus concept difference for contralateral stimuli is tested for a nonzero value (M3, header)
    under both rules of M5. That the gap is reduced for ipsilateral stimuli is stated without a test
    and is judged on the peak group mean difference, contralateral against ipsilateral. Reproduced
    when both parts hold in both hemispheres; partially reproduced when in one, or when only the first
    part holds.
- id: figs13-image-task-right-advantage
  statement: Neural-behavior correlations are stronger in the right than the left hemisphere for the image task, with
    no left hemisphere advantage for the concept task.
  source: Discussion, paragraph 5; Figure S13
  quote: the hemispheric neural-behavioral analyses showed stronger correlations for the image task in the right
    hemisphere, but there was no left advantage for the concept task
  data: with_inputs
  criterion: Correlations as in fig8b-contra-reflects-behavior. As in stats_neuralbehaviouralcorr.m (rldiff), right
    minus left hemisphere per participant, separately for contralateral and ipsilateral stimuli and for
    each task, tested for a nonzero value (M3, header). The sentence does not say which stimuli it means.
    The readings are (a) contralateral stimuli; (b) contralateral and ipsilateral stimuli both.
    Reproduced when the image task difference is positive and reliable under the rules of M5 and the
    concept task has no sustained run with BF > 10 in favor of the left hemisphere; partially reproduced
    when only the second part holds, with a numerically higher image task peak on the right. Both readings
    are run.
- id: fig8c-image-unique-both
  statement: The image task explains unique variance in the neural data of both the contralateral and the ipsilateral
    hemisphere.
  source: Results, Behavioral relevance of neural representations, paragraph 4; Figure 8C
  quote: In both the contralateral and ipsilateral hemispheres, there was robust unique variance associated with the
    image model
  statistics:
  - about: time points where the commonality estimate exceeds all permutations
    test: permutation test, 1000 permutations of the neural RDMs
    p: 0.001
    p_relation: "<"
  data: with_inputs
  criterion: Commonality analysis from the Results, as the linked code has none. At each time point the neural RDM is
    regressed on the image task and concept task RDMs together and on each alone; the unique variance of
    the image task is R2 of both less R2 of the concept task alone, that of the concept task is R2 of both
    less R2 of the image task alone, and the common variance is the sum of the two single R2 less R2 of
    both. A time point is significant when its estimate exceeds all 1000 estimates from permuted neural
    RDMs (P < 0.001). Open are the unit of the regression, (a) the group mean contralateral or ipsilateral
    RDM or (b) each participant's RDM with the estimates averaged; and the permutation, (i) of
    the stimulus labels of the RDM or (ii) of its 630 cells. The combinations are run, on RDMs from the
    12-fold decoding (M2, header) in the single peripheral condition. No minimum number of
    significant time points is given; the result is read as present when there are at least 10
    consecutive ones, the paper's own rule for a sustained effect, and the count is reported. Reproduced
    when it is present in both hemispheres; partially reproduced when in one.
- id: fig8c-concept-unique-contra-only
  statement: The concept task explains a small but reliable amount of unique variance in the contralateral hemisphere
    and none in the ipsilateral hemisphere.
  source: Results, Behavioral relevance of neural representations, paragraph 4; Figure 8C
  quote: The concept model was minimally but reliably reflected in the contralateral, but not ipsilateral, neural
    signal
  statistics:
  - about: time points where the commonality estimate exceeds all permutations
    test: permutation test, 1000 permutations of the neural RDMs
    p: 0.001
    p_relation: "<"
  data: with_inputs
  depends_on:
  - fig8c-image-unique-both
  criterion: Unique variance of the concept task by the analysis and readings of fig8c-image-unique-both. As the effect
    is called minimal, a run of time points is not asked for. Contralateral, present when any time point
    after stimulus onset exceeds all permutations. Ipsilateral, a claim of absence, holds when none does,
    the paper's own marking in the figure. Reproduced when both hold; partially reproduced when the
    contralateral result holds and ipsilateral has fewer significant time points but not none. The
    number expected by chance at P < 0.001 over the time points tested (about 0.8 of 800) is stated with
    the counts.
- id: fig8c-common-variance-both
  statement: Variance common to the image and concept tasks is present in the neural data of both hemispheres.
  source: Results, Behavioral relevance of neural representations, paragraph 4; Figure 8C
  quote: Variance common to both models was notable in both hemispheres
  statistics:
  - about: time points where the commonality estimate exceeds all permutations
    test: permutation test, 1000 permutations of the neural RDMs
    p: 0.001
    p_relation: "<"
  data: with_inputs
  depends_on:
  - fig8c-image-unique-both
  criterion: Common variance by the analysis and readings of fig8c-image-unique-both, present in a hemisphere when at
    least 10 consecutive time points after stimulus onset exceed all permutations. Reproduced when present
    in both hemispheres; partially reproduced when in one.
- id: fig8c-common-share-larger-ipsi
  statement: Common variance makes up a much larger proportion of the explained variance in the ipsilateral than in
    the contralateral hemisphere.
  source: Results, Behavioral relevance of neural representations, paragraph 4; Figure 8C
  quote: the common variance accounted for a much larger proportion of the total variance in the ipsilateral
    hemisphere than the contralateral hemisphere
  data: with_inputs
  depends_on:
  - fig8c-common-variance-both
  criterion: The proportion is common variance over R2 of the model with both tasks (the total of the two unique parts
    and the common part), by the analysis and readings of fig8c-image-unique-both. The time points it is
    taken over are not given. The readings are (a) sums over all time points after stimulus onset; (b)
    sums over the time points where the common variance is significant in that hemisphere. The paper gives
    no number for "much larger" and no test. Reproduced when the proportion is higher in the ipsilateral
    hemisphere under the readings, all of which are run; the two proportions are reported.
- id: figs2-searchlight-contralateral
  statement: Across the scalp, decoding is highest over the hemisphere contralateral to the stimulus.
  source: Discussion, paragraph 4; Supplementary Text, Information topographies; Figure S2
  quote: The sensor searchlight analyses depict clear contralateral sources of information, with weaker ipsilateral
    clusters at later time points
  criterion: As in run_ch_searchlight_multiclass.m, for each electrode with its nearest neighbors (4 channels) and
    time point, a linear discriminant classifier over all 36 stimuli with sixfold cross-validation over
    sequences and balanced partitions, per condition and hemifield, averaged over participants. The maps
    of Figure S2 are at 0, 90, 180 and 270 ms; 0 ms precedes any response and is not judged. The
    supplement's statement is that LVF stimuli have the highest accuracy over the right hemisphere and RVF
    stimuli over the left. Reproduced when, in all 12 maps (two conditions, two hemifields, 90, 180 and
    270 ms), the electrode with the highest group mean accuracy is on the contralateral side;
    partially reproduced when in at least the four maps at 180 ms, where the figure's contrast is
    strongest.
- id: figs3s4-larger-clusters
  statement: The pattern of decoding across conditions does not depend on the electrodes chosen, as larger clusters
    that reach more anterior electrodes give the same results.
  source: Methods, Neural decoding, paragraph 2; Supplementary Text, Decoding using different clusters; Figures S3 and
    S4
  quote: The trend in decoding across conditions did not appear dependent on the specific electrodes chosen
  criterion: Decoding as in M1 to M4 (header) with the larger clusters, for single and dual peripheral conditions. The
    supplement calls them 12 electrodes but lists 13 (left O1, PO3, PO7, P3, P5, P7, CP3, CP5, TP7, TP9,
    C3, C5, T7, and right equivalents); the list is used. The trend is contralateral dominance. Reproduced
    when, in each hemisphere and condition, the peak is higher and the onset earlier for contralateral
    than ipsilateral stimuli; partially reproduced when the peak order holds in all four but an onset
    order fails.
- id: figs5-frontal-minimal-decoding
  statement: Frontal electrodes give minimal decoding above chance, and later than posterior electrodes, so the
    results are unlikely to come from stimulus-specific eye movements.
  source: Supplementary Text, Decoding using different clusters, paragraph 2; Figure S5
  inferred: Stated in the Supplementary Text, in the supplement PDF. The main text does not report it.
  depends_on:
  - fig2a-single-left-hemisphere
  - fig2b-single-right-hemisphere
  criterion: Decoding as in M1 to M3 (header) with the left (AF7, F5, F7, FC5, FT7, FT9) and right (AF8, F6, F8, FC6,
    FT8, FT10) frontal clusters. The supplement does not name the condition; the readings are (a) single
    peripheral, as in Figure S3; (b) dual peripheral. "Minimal" is not defined and is judged by the
    paper's sustained rule (M5). Reproduced when no frontal cluster and hemifield has 10 consecutive time
    points with BF > 10 against chance, and the first time point after stimulus onset with BF > 10, if
    any, is later than the posterior onset for the same hemisphere and hemifield. Partially reproduced when
    a sustained run exists but starts later than the posterior onset and has a lower peak accuracy.
- id: figs14-right-handers-same
  statement: The same decoding results are found when only the 17 right-handed participants are analyzed.
  source: Methods, Participants; Supplementary Text, Right-handers only; Figure S14
  quote: The same trend in results was seen if only right-handed individuals were analyzed
  criterion: Decoding as in M1 to M4 (header) averaged over the right-handed participants (N = 17), which needs each
    participant's handedness. The trends are those of Figures 2 and 3. Reproduced when, in each hemisphere
    and condition, contralateral stimuli have the higher peak, and contralateral decoding peaks higher
    over the right than the left hemisphere in both conditions; partially reproduced when only the first
    part holds. Onsets are reported.
EOF
P=paper/10.1126-sciadv.adq0889.txt; python tools/claims_check.py claims/robinson-2025.yaml $P
grep -nE '—|–|[Rr]ather' claims/robinson-2025.yaml
python - <<'E'
import yaml,collections
c=yaml.safe_load(open('claims/robinson-2025.yaml'))['claims']
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')},collections.Counter(x.get('data','dataset') for x in c))
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
print([x['id'] for x in c if 'criterion' not in x])
E
git status --short; ls $TMPDIR/code/results | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/robinson-2025.yaml`. The quote and schema check against the main text passes with 0 problems.

**Text read**
- I read the version of record in full (PMC11691691), including the Methods, plus the supplement PDF (text, Figs. S1 to S14, Table S1).
- **Figures:** images of the main figures were not supplied. I viewed Figures 2 to 6 and 8 in the preprint on the paper's OSF page. The final Figures 5D and 8C are known only from their legends and the Results.
- **Code:** I read GitHub `amandakrobinson/hemifield-eeg` at commit `bf4b5d6`, which the OSF wiki links. I did not open its `results/` files, because they derive from the dataset. I did not look at the dataset itself.

**Claims: 47**

| Item | Count |
|---|---|
| With a quote | 42 |
| Marked `inferred` | 5 (stated only in the supplement PDF) |
| With statistics | 13 |
| With expected values | 11 |
| With a criterion | 46 (the other rests on one expected value) |
| Testable on the EEG alone | 33 |
| Need EEG plus the behavioral data | 10 |
| Behavioral data only | 4 |

**Details the paper leaves open, and the readings named**
- **Single against sustained effects:** 10 consecutive time points with Bayes factor (BF) > 10, or single points with BF > 3. Claims of absence use the sustained rule.
- **Split-half folds, single condition:** halves by sequence number, or by order of presentation as in the code.
- **Delay analysis (Fig. 5D):** both times within 0 to 500 ms, or only the contralateral time.
- **"Highest" and "earlier" correlations (Fig. 5B, 5C):** the maximum or the top 1%; the median or the histogram peak.
- **"More robust" and "greater statistical validity":** counts of time points at BF > 3 or BF > 10; for "more robust", also the longest sustained run.
- **Test behind the behavioral z values:** Steiger, Meng, or Dunn and Clark. Steiger with pooled r fits the printed values best (20.98 and -9.69, against 20.96 and -9.68).
- **Commonality analysis (Fig. 8C):** group or per-participant RDMs (dissimilarity matrices), and permuting stimulus labels or cells. The time points for the common share are also open.
- **Smaller points:**
  - whether Fig. S10 uses 24 or 20 images
  - the condition shown in Fig. S5
  - which stimuli the right-hemisphere advantage refers to
  - the Laplacian settings, where the toolbox defaults are used

**Where the paper and code disagree**
- **Word trials:** the Methods analyze a random 48 of 96 repeats, while the code keeps all 96 and balances only the training sets. The Methods are the main result.
- **Image against concept task (Fig. 8B):** the code appears to pass the undifferenced correlations to the Bayes factor, so it would not test the difference. The test described in the paper is the main result, and the code's is a variant.
- **Bayes factor interval for decoding:** the Methods give a symmetric interval, the code a one-sided one. I followed the code, because the Methods state an above-chance alternative.

**Missing from the paper's materials**
- The paper says the behavioral data are on OSF, but its file storage lists only the image stimuli and the preprint. The data are in the GitHub repository.
- There is no code for the final Fig. 5D, Fig. 8C, Figs. S3 to S5 or the z tests.
- The right-handers claim needs each participant's handedness.

**For the second reader:** tolerances depart from the plain 10% rule in two places, with reasons in the header.
- **Peak accuracies** use 10% of the distance from chance.
- **Onset and peak times** use the larger of 10% and the paper's jackknife bound.

## End of run

36 turns, 8 minutes, $2.58 at API prices, result: success.
