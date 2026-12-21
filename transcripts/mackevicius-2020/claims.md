# mackevicius-2020 · claims · run 48175476056

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls; ls paper claims tools; wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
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
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 482 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
cd  wc -c paper/*.txt; cat paper/am-4.data-description.txt | head -80; cat papers/datasets/mackevicius-2020.yaml; head -50 tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-020-18732-x.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-020-18732-x.txt",
 "offset": 113,
 "limit": 230
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text, Methods and supplement (MOESM1, MOESM4) are present. Checking how other CRCNS-based claims files treated code posted alongside the data.

**Agent calls Bash**

```bash
cd  grep -l "crcns" claims/*.yaml | head; grep -n -i "code" claims/okubo-2015.yaml | head -20; grep -rn -i "alongside\|code.*dataset's files\|code in the dataset" docs/protocol.md docs/archives.md | head
```

```
claims/asari-2009.yaml
claims/brinke-2017.yaml
claims/bruno-2017.yaml
claims/deweese-2004.yaml
claims/eyherabide-2008.yaml
claims/farrell-2020.yaml
claims/fujisawa-2008.yaml
claims/gao-2018.yaml
claims/goncalves-2013.yaml
claims/grosmark-2016.yaml
5:# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
10:# Supplementary Information is the model code (read, below) and Supplementary Videos 1 and 2
16:# Code. The paper's Supplementary Information holds HVCModelCode (MATLAB, by E. Mackevicius,
17:# 2015-07-18), supplied as paper/10.1038-nature15741.code.m. It reproduces Fig. 5a-d and
20:# (bout-onset). Its comment points to github.com/emackev/HVCModelCode
22:# and no commit is pinned. The code agrees with the Methods' parameters. It settles what the
28:# peaks; the code's comments say its fixed values came from that test, so the code's values are
29:# used. No analysis code for the recordings is linked; every data method below is from the Methods
53:# code, not the recordings, and are marked elsewhere.
164:  criterion: Tolerances for the ages are the reported IQRs. Stages coded 1 to 4 (subsong to
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "crcns" claims/*.yaml | grep -i "code" | head -15; sed -n 1,60p claims/okubo-2015.yaml
```

```
claims/grosmark-2016.yaml:14:# analysis code ("Spike and LFP data are available at CRCNS.org"); none was read.
claims/guo-2017.yaml:17:# Code read: none. The paper links no analysis code. It names the data deposit "CRCNS.ORG in the NWB
claims/henry-2022.yaml:16:# Code: the paper links none. Data and code availability names only the CRCNS deposit, and says
claims/johnson-2017.yaml:20:# code is deposited with the data at CRCNS (http://crcns.org). By the data descriptor it is the
claims/johnson-2019.yaml:15:# Code. The paper's Data Availability says its custom MATLAB code is deposited at CRCNS with the
claims/kim-2020.yaml:12:# CRCNS data set (doi 10.6080/K07H1GSS). The data set's description says it holds a "codes" folder
claims/moaddab-2021.yaml:19:# Code. The paper says its "MATLAB code will be uploaded to http://crcns.org/", which puts it inside
claims/moaddab-2021.yaml:1453:  - Open, not settled. The paper's MATLAB code was not read (said to be deposited on CRCNS with the data), so the open readings named in the file (z-score over three or four trial types, tuning-curve bins from the Methods or the Results, single-trial normalization, sign inversion in Figure 5E, outcome epoch start for clustering) stay open; an author who finds the code in the data set should follow it where it settles one.
claims/robotka-2023.yaml:2:# "Sparse ensemble neural code for a complete vocal repertoire", tested on CRCNS aa-5.
claims/sadeghi-2019.yaml:18:# Code: the paper links only the CRCNS deposit (doi:10.6080/K03X84V3), which holds MATLAB code
claims/sadeghi-2019.yaml:978:  - Open. The paper's MATLAB code is in the CRCNS deposit and was read neither by the writer nor here, since it is among the data set's files; it may settle readings (1) to (7) and the SNR, SI, CDI and correlogram normalizations, whose equations the text lost. The author should read it and follow it as protocol step 2 says.
# Claims for Okubo, Mackevicius, Payne, Lynch & Fee (2015), "Growth and splitting of neural
#
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sSL -m 60 -o code.zip "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-18732-x/MediaObjects/41467_2020_18732_MOESM5_ESM.zip"; ls -la code.zip; file code.zip; unzip -l code.zip 2>&1 | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; unzip -oq code.zip -x "__MACOSX/*" -d code; cd code/*; find . -name "*.m" -o -iname "readme*" | sort; cat README* 2>/dev/null | head -60; sha256sum $TMPDIR/code.zip
```

```
./NIf to HVC Model/AlternatingDifferentiation_nifHVC.m
./NIf to HVC Model/HVCIter.m
./NIf to HVC Model/NIf_mainScript_outputAltDiff.m
./NIf to HVC Model/NIf_runModel_noTSNE.m
./NIf to HVC Model/dYdt.m
./NIf to HVC Model/findLatency.m
./NIf to HVC Model/nifToHVC_process.m
./NIf to HVC Model/plotAlternating.m
./NIf to HVC Model/plotHVCnet.m
./NIf to HVC Model/plotSubsong.m
./NIf to HVC Model/sortByAct.m
./NIf to HVC Model/sortbyCorr.m
./NIf to HVC Model/switchState.m
./NIf to HVC Model/tSneNIf.m
./NIf to HVC Model/wUpdate.m
./README.rtf
./Rhythmic HVC Stimulation/HVCIter.m
./Rhythmic HVC Stimulation/hvc_RhythmicStim.m
./Rhythmic HVC Stimulation/sortByAct.m
./Sporadic HVC Simulations/HVCIter.m
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/NIf Paper - code to publish - Sept2020/Vanilla NIf Model"; cat NIf_mainScript_diffNumber.m; echo ======; cat test_clust_ids.m; echo =====; cat NIf_mainScript.m | head -80
```

```
% Michael Happ 3/13/2019
%
% This script runs the NIf model 
%
% It also outputs a set of figures, which are useful for observing the
% network's behavior. Finally, it saves a file 'customOutput.mat' that can
% be used to generate figures from the paper using the 'genFigure' scripts.
%%%%%%%%%%

close all; clear

% no adapt - working seeds: 24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 11 12 13 14
% 15 16 17 18 19 20 21 23 25
% no adapt - failing seeds: 22 (and interesting)

% no ah - working seeds: 24, 1, 4, 5, 6, 7, 8, 9
% no ah - failing seeds: 2, 3,  

% neither - working:
% neither - failing: 1, 2, 3, 4ish, 5, 6, 7, 8, 9, 10
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/NIf Paper - code to publish - Sept2020"; sed -n 1,200p "Vanilla NIf Model/generateOrderData.m" | grep -v "^\s*$" | head -80; echo =====; grep -v "^\s*$" "Sporadic HVC Simulations/HVCModel_sporadicSims.m" | head -90
```

```
function orderData = generateOrderData(tutorActivity, songActivity)
%%%%%%%%%%
% omg this script - it's fairly well-commented, anyway. good luck!
%%%%%%%%%%
clusterArray = cell(1,1);
tutorActivity = 2*tutorActivity;
songActivity = 2*songActivity;
% first define ensembles - assume 100ms, 1ms per timestep
clusterData = tutorActivity(:,end-799:end);
for possibleClusterIndex = 1:8
    thisCD = clusterData(:,(possibleClusterIndex-1)*100+1:possibleClusterIndex*100);
    avgAct = sum(thisCD,2)/100;
    thisC_ID = find(avgAct > 0.25);
    % determine if cluster is new
    if possibleClusterIndex > 1
        candidates = length(clusterArray);
        similarities = zeros(1,candidates);
        for oldClusterID = 1:candidates
            old_clust = clusterArray{oldClusterID};
            oc_vector = zeros(100,1);
[... 152 more lines not kept]
```

**Agent**

Paper read; model code (Supplementary Code 1) fetched from the publisher. Checking whether the code holds the model success count.

**Agent calls Bash**

```bash
cd "$TMPDIR/code/NIf Paper - code to publish - Sept2020"; grep -rn -i "success\|orderData\|numPatt =\|for seed\|seed =" --include=*.m . | grep -v "^.*%.*seed" | head -30; grep -n "orderData\|getOrder" "Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m" | head
```

```
./Rhythmic HVC Stimulation/hvc_RhythmicStim.m:66:seed = 9038; %(9038 works for all)
./Vanilla NIf Model/NIf_mainScript_diffNumber.m:22:seed = 25; 
./Vanilla NIf Model/NIf_mainScript_diffNumber.m:28:p.numPatt = 4;
./Vanilla NIf Model/NIf_mainScript.m:13:seed = 24; 
./Vanilla NIf Model/NIf_mainScript.m:19:p.numPatt = 4;
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:12:orderData = zeros(numSeeds,6);
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:14:for seedIdx = 81%:numSeeds
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:15:    clearvars -except orderData seedIdx
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:17:    seed = seedIdx;  % 24 works
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:23:    p.numPatt = 4;
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:194:    thisOD  = generateOrderData(tutorActivity, songActivity);
./Vanilla NIf Model/NIf_mainScript_getOrderNumbers.m:195:    orderData(seedIdx,:) = thisOD;
./Vanilla NIf Model/generateOrderData.m:1:function orderData = generateOrderData(tutorActivity, songActivity)
./Vanilla NIf Model/generateOrderData.m:42:orderData = zeros(1,numClusters+2);
./Vanilla NIf Model/generateOrderData.m:47:    orderData(1,2+clust_idx) = length(clusterArray{clust_idx});
./Vanilla NIf Model/generateOrderData.m:50:smallest_clust_size = min(orderData(1,3:end));
./Vanilla NIf Model/generateOrderData.m:141:    orderData(1) = str2double(tutor_seq);
./Vanilla NIf Model/generateOrderData.m:143:    orderData(1) = 0;
./Vanilla NIf Model/generateOrderData.m:146:orderData(1) = str2double(tutor_seq);
./Vanilla NIf Model/generateOrderData.m:176:    orderData(2) = str2double(song_seq);
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/NIf Paper - code to publish - Sept2020/Vanilla NIf Model"; sed -n 1,30p NIf_mainScript_getOrderNumbers.m; sed -n 180,230p NIf_mainScript_getOrderNumbers.m; grep -n "numSeeds" NIf_mainScript_getOrderNumbers.m
```

```
% Michael Happ 3/13/2019
%
% This script runs the NIf model
%
% It also outputs a set of figures, which are useful for observing the
% network's behavior. Finally, it saves a file 'customOutput.mat' that can
% be used to generate figures from the paper using the 'genFigure' scripts.
%%%%%%%%%%

close all; clear
numSeeds = 100;
orderData = zeros(numSeeds,6);

for seedIdx = 81%:numSeeds
    clearvars -except orderData seedIdx
    
    seed = seedIdx;  % 24 works
    rng(seed);
    
    %%%
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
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

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/mackevicius-2020.yaml",
 "content": "# Claims for Mackevicius, Happ & Fee (2020), \"An avian cortical circuit for chunking tutor song\n# syllables into simple vocal-motor units\", Nature Communications 11, 5029,\n# doi:10.1038/s41467-020-18732-x, tested on CRCNS am-4 (\"Single unit electrophysiological\n# recordings in Nucleus Interface in juvenile birds singing and listening to a tutor, including\n# HVC-projectors\").\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-08,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read. The version of record (PMC7538968, Europe PMC full-text XML, flattened, in\n# paper/10.1038-s41467-020-18732-x.txt): main text, figure legends, Methods, Data and Code\n# availability. Supplement: the Supplementary Information PDF (Supplementary Figs. 1 to 5, legends\n# only) and the Description of Additional Supplementary Files, both extracted into the same text\n# file. Supplementary Movie 1 and the Peer Review File were not read; no claim rests on them. No\n# figure needed the PDF: every number used is in the text or a legend.\n#\n# Code. (1) Analysis code. The paper says the analysis code and the code that makes the data\n# figures are \"posted alongside the raw data on the CRCNS data sharing platform\". It is among the\n# dataset's files, so it was not read here (the reader does not look at the dataset's files). It\n# may settle the details named as open below (PSTH smoothing kernel, raster extent, number of\n# shuffles, the statistic compared in the tutoring test); the author should read it and follow it\n# where it does, as protocol step 2 says, and record the choice. (2) Model code. Supplementary Code\n# 1 (MATLAB, M. Happ 2020), downloaded from the publisher as 41467_2020_18732_MOESM5_ESM.zip\n# (static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-18732-x/MediaObjects/,\n# sha256 98a2fbccf92f807565ddd51a7fd76a9271182cfcee154166d3e96b17a278843e), read. Folders: \"Vanilla\n# NIf Model\" (Fig. 7; NIf_mainScript.m, seed 24, 4 patterns; NIf_mainScript_getOrderNumbers.m loops\n# seeds 1 to 100 and calls generateOrderData.m, which finds ensembles in the last 800 ms of tutoring\n# as neurons with mean activity above 0.25 in each 100 ms block, merges blocks whose membership\n# agrees on more than 80% of neurons, and labels each tutoring and singing block by its best\n# matching ensemble), \"NIf to HVC Model\" (Fig. 8a; NIf output with 2 patterns, nifToHVC_process.m,\n# AlternatingDifferentiation_nifHVC.m), \"Rhythmic HVC Stimulation\" (Fig. 8b; hvc_RhythmicStim.m,\n# seed 9038) and \"Sporadic HVC Simulations\" (Fig. 8c,d; HVCModel_sporadicSims.m and\n# findChainLength_v3.m, with saved results of 250 runs per case). The code agrees with the Methods\n# on the NIf model's parameters (100 neurons, tau 10 ms, adaptation time constant 125 ms and\n# coefficient 10, normalization 0.75, anti-Hebbian rate 0.05, Hebbian rate 0.01, inputs 20%\n# nonzero, 30 ms syllables and 70 ms gaps, 20 tutoring cycles). It fixes what the Methods leave out\n# (initial recurrent weights 0.075 times uniform; onset input carried by input units 91 to 100;\n# singing-phase onset input at strength 0.5). The code holds no script that turns orderData into the\n# count of successful runs, and generateOrderData.m is hard-coded for 8 blocks of 100 ms.\n#\n# Data the paper describes. Juvenile male zebra finches implanted with a motorized microdrive in\n# NIf at 37 to 42 days post hatch (dph), with a stimulating electrode in HVC for antidromic\n# identification. Methods: 168 single units in 20 birds. Singing: 89 single units from 13 birds,\n# 44 to 92 dph, of which 29 antidromically identified HVC projectors (NIfHVC) and 60 not\n# identified; six neurons (four NIfHVC) recorded during subsong. Tutoring (song playback from a\n# speaker with an adult bird present): 103 single units from 14 birds, 41 to 67 dph, of which 29\n# putative HVC projectors. 24 neurons were recorded during both singing and tutoring (10\n# projectors). Some birds were isolates raised by females, so the tutoring was their only tutor\n# exposure; the others were raised by both parents and heard their father's song as tutor.\n# Measured variables: spike times of sorted units, simultaneous audio, syllable onsets and offsets\n# from song segmentation, syllable type labels (from t-SNE of acoustic features, confirmed by\n# spectrograms, made without reference to neural activity), the bird's age, and cell type\n# (projector or not). Projector identification: under 100 us latency jitter to HVC stimulation\n# (putative); collision test for the collision-tested ones. Song stages for Fig. 3c by age:\n# subsong 50 dph or younger, protosyllable 51 to 59 dph, multi-syllable 60 dph or older. The\n# dataset's title and description say it holds these singing (89 units, 29 projectors) and\n# tutoring (103 units, 29 projectors) recordings with audio and annotations; its files were not\n# looked at.\n#\n# Data from outside the recordings (step 4). Fig. 3d (HVC projection neuron latencies) is\n# \"reproduced from ref. 40\", Okubo et al. 2015 (Nature 528, 352), whose recordings are public as\n# CRCNS am-3. The recording-site positions of Supplementary Fig. 3 come from post-hoc histology,\n# which the dataset may not hold. The model claims use Supplementary Code 1, not the recordings.\n#\n# Methods shared by the criteria (Methods, Analysis of neural data, unless marked).\n# - PSTH. Onset-aligned rate histograms in 1 ms bins, smoothed over 20 bins. A unit's latency is\n#   the time of its PSTH maximum from 100 ms before to 100 ms after syllable onset.\n# - Single-unit test. Control rasters shift each row's (syllable's) spikes circularly by its own\n#   random amount, uniform from -100 to +100 ms; p is the fraction of control PSTHs that reach the\n#   true one; Bonferroni corrected for the number of neurons tested. Singing compares the PSTH peak\n#   to control peaks; tutoring compares the PSTH in the 0 to 25 ms window after onset to control\n#   PSTHs in that window. One-sided (Fig. 2e and Fig. 5 legends).\n# - Population test. Each unit's PSTH is z-scored (mean subtracted, divided by its standard\n#   deviation) and averaged over units. Controls shift each unit's PSTH by its own random amount,\n#   uniform from -100 to +100 ms (circularly, Fig. 2e legend); the population peak is compared with\n#   control peaks; with 5 x 10^6 controls, a peak above all of them is reported as p < 2 x 10^-6.\n#   Shaded bands are the p = 0.01 two-sided extremes.\n# - Syllable selectivity. One-way ANOVA of spike counts from 50 ms before to 20 ms after syllable\n#   onset across syllable types; significance at 0.05 Bonferroni corrected (Fig. 4f, 6e legends).\n#\n# Details none of the paper's text or the model code fixes (the analysis code on CRCNS may):\n# - Smoothing \"over 20 bins\". Readings (a) a 20-bin boxcar moving average, centred; (b) a\n#   Gaussian kernel spanning 20 bins. It can shift latencies by a few ms; every latency claim is\n#   run under both.\n# - Raster and PSTH extent, which sets the z-score and the wrap of the circular shift. Readings\n#   (a) -100 to +100 ms, the latency window; (b) -200 to +200 ms, the latency window widened by\n#   the largest shift. Both are run.\n# - Number of control rasters per unit. Not given; a standard choice, 10,000, is used (enough\n#   for a Bonferroni level of 0.05/103); it cannot change an outcome beyond Monte Carlo error.\n# - Which syllables are used. Readings (a) all segmented syllables the annotation marks as\n#   selected; (b) all segmented syllables. Calls and introductory notes are not syllables of song\n#   in either reading where the annotation marks them.\n# - Tutoring test statistic in the 0 to 25 ms window. Readings (a) the mean of the PSTH in the\n#   window; (b) its maximum. An increase is significant in the upper tail, a dip in the lower.\nschema_version: 2\npaper: doi:10.1038/s41467-020-18732-x\nclaims:\n- id: fig2e-projector-population-peak\n  statement: During singing, the population average of the z-scored onset-aligned PSTHs of the 29\n    identified NIfHVC neurons peaks 19 ms before syllable onset, above all circularly shifted\n    controls.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 1; Figure 2e\n  quote: A population average over all projection neurons revealed a robust peak in the average\n    firing rate 19 ms prior to syllable onset (Fig. 2 e, top; p < 2 × 10 −6\n  statistics:\n  - test: comparison with randomly shifted population controls\n    p: 2.0e-6\n    p_relation: \"<\"\n    n: 29 NIfHVC neurons\n  expected:\n  - quantity: latency of the population peak relative to syllable onset\n    value: -19\n    tolerance: 1.9\n    unit: ms\n  criterion: Population test as in the header, over the 29 identified projectors recorded during\n    singing; latency is the time of the population mean's maximum in -100 to +100 ms. Reproduced\n    when the latency is within tolerance and the peak exceeds every control under the paper's 5 x\n    10^6 controls; if that many cannot be run, with as many as can (at least 10^5), the claim\n    holds when the peak exceeds all of them, recorded as a deviation. Run under the smoothing and\n    extent readings of the header; reproduced when any reading gives both.\n- id: fig2e-projectors-song-locked\n  statement: Of the 29 identified NIfHVC neurons, 19 (66%) have a significant firing-rate peak in\n    a window from 50 ms before to 25 ms after syllable onset during singing.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 1; Figure 2e\n  quote: A more detailed analysis reveals that 66% (19/29) of the projection neurons exhibited a\n    significant firing rate peak within a window 50 ms before to +25 ms after syllable onsets\n  expected:\n  - quantity: identified projectors with a significant peak\n    value: 19\n    tolerance: 1.9\n    unit: neurons of 29\n  criterion: Single-unit singing test as in the header, one-sided, Bonferroni for 29 neurons at\n    0.05 (Fig. 2e legend). How the window enters the test is not stated. Readings (a) the PSTH\n    maximum within -50 to +25 ms is compared with control maxima within the same window; (b) the\n    unit's latency (maximum in -100 to +100 ms) must fall within -50 to +25 ms and its peak\n    exceed the control peaks taken over -100 to +100 ms. Reproduced when the count is within\n    tolerance (17 to 21) under any reading, combined with the header's readings.\n- id: fig2e-projector-latencies\n  statement: Peak latencies of the song-locked NIfHVC neurons range from 41 ms before to 25 ms\n    after syllable onset, with a median 16 ms before onset.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 1; Figure 2e\n  quote: This range of latencies in peak firing rates relative to syllable onset extended from 41\n    ms before syllable onset to 25 ms after (Fig. 2 e). Across the song-locked NIf HVC neurons, the\n    median latency of the peak was 16 ms prior to syllable onset.\n  depends_on:\n  - fig2e-projectors-song-locked\n  expected:\n  - quantity: median peak latency of song-locked projectors\n    value: -16\n    tolerance: 1.6\n    unit: ms\n  - quantity: earliest peak latency\n    value: -41\n    tolerance: 4.1\n    unit: ms\n  - quantity: latest peak latency\n    value: 25\n    tolerance: 2.5\n    unit: ms\n  criterion: Latency as the Methods define it (PSTH maximum in -100 to +100 ms) for the\n    projectors found song-locked in fig2e-projectors-song-locked. The range holds when every\n    latency lies within -45.1 to +27.5 ms (the range widened by 10% of each bound) and the median\n    is within tolerance, under any of that claim's readings.\n- id: figs2-nonidentified-population-peak\n  statement: During singing, the population average PSTH of the 60 neurons not identified as HVC\n    projectors peaks 15 ms after syllable onset, above all shifted controls.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 2;\n    Supplementary Fig. 2\n  quote: the average PSTH of these neurons during singing revealed a prominent peak at 15 ms after\n    syllable onset ( p < 2 × 10 −6\n  statistics:\n  - test: comparison with randomly shifted population controls\n    p: 2.0e-6\n    p_relation: \"<\"\n    n: 60 non-identified neurons\n  expected:\n  - quantity: latency of the population peak relative to syllable onset\n    value: 15\n    tolerance: 1.5\n    unit: ms\n  criterion: As fig2e-projector-population-peak, over the 60 non-identified units recorded during\n    singing.\n- id: figs2-nonidentified-song-locked\n  statement: Of the 60 non-identified neurons, 35 have a significant firing-rate peak between 100\n    ms before and 25 ms after syllable onset; 19 of them peak 0 to 25 ms after onset and 16 before\n    onset.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 2;\n    Supplementary Fig. 2\n  quote: A detailed analysis reveals that 35/60 individual neurons exhibited a significant peak in\n    firing rate in the −100 to +25 ms range. Of these, 19 neurons had a firing rate peak in a\n    narrow window 0–25 ms after syllable onset, while 16 neurons had a broader range of peak times\n    prior to syllable onset\n  expected:\n  - quantity: non-identified neurons with a significant peak\n    value: 35\n    tolerance: 3.5\n    unit: neurons of 60\n  - quantity: significant neurons peaking 0 to 25 ms after onset\n    value: 19\n    tolerance: 1.9\n    unit: neurons\n  - quantity: significant neurons peaking before onset\n    value: 16\n    tolerance: 1.6\n    unit: neurons\n  criterion: Single-unit singing test as in the header, with the window -100 to +25 ms entering\n    as in readings (a) and (b) of fig2e-projectors-song-locked. The Bonferroni factor is not\n    stated for this group. Readings (i) 60, the neurons of the group; (ii) 89, all units recorded\n    during singing. Reproduced when all three counts are within tolerance under one combination\n    of readings.\n- id: fig3-subsong-onset-bursts\n  statement: NIf neurons already burst at syllable onset during subsong, the earliest stage of\n    vocal development; six neurons, four of them NIfHVC, were recorded at that stage.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 3; Figure\n    3a-c\n  quote: we recorded six NIf neurons (including four NIf HVC neurons) during subsong. We found NIf\n    neurons burst at syllable onset even at this early stage of song development\n  expected:\n  - quantity: neurons recorded during subsong\n    value: 6\n    tolerance: 0\n    unit: neurons\n  criterion: Subsong is singing at 50 dph or younger (Fig. 3c legend). Each such unit gets the\n    single-unit singing test of the header (window readings of fig2e-projectors-song-locked for\n    projectors and figs2-nonidentified-song-locked for the others, Bonferroni over the group as\n    there). The count of units is a count, so its tolerance is zero. Reproduced when six units (four\n    projectors) are found at that stage and at least half of them have a significant peak; partially\n    reproduced when the count differs but at least half of the subsong units are song-locked. The\n    \"at least half\" is set here, as the paper gives no count of locked subsong units; Fig. 3c's\n    80% suggests 4 of 5.\n- id: fig3c-latencies-before-onset\n  statement: The latencies of song-locked NIf neurons are clustered before syllable onset at all\n    stages of song learning; 80%, 79% and 83% of them peak before onset in the subsong,\n    protosyllable and multi-syllable stages.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 4; Figure 3c\n  quote: The latencies of individual NIf HVC neurons are clustered prior to syllable onsets at all\n    stages of song learning, with 80%, 79%, and 83% of bursts occurring prior to syllable onset in\n    subsong, protosyllable, and multisyllable stages, respectively\n  depends_on:\n  - fig2e-projectors-song-locked\n  - figs2-nonidentified-song-locked\n  expected:\n  - quantity: song-locked neurons with negative latency, subsong (50 dph or younger)\n    value: 80\n    tolerance: 8\n    unit: percent\n  - quantity: song-locked neurons with negative latency, protosyllable (51 to 59 dph)\n    value: 79\n    tolerance: 7.9\n    unit: percent\n  - quantity: song-locked neurons with negative latency, multi-syllable (60 dph or older)\n    value: 83\n    tolerance: 8.3\n    unit: percent\n  criterion: Stage by the bird's age on the recording day (Fig. 3c legend); a burst before onset\n    is a latency below 0 ms. The set of neurons is ambiguous; the legend says \"song-locked putative\n    NIfHVC neurons\". Readings (a) the identified projectors found song-locked (19); (b) those\n    plus the non-identified song-locked neurons that peak before onset, read as putative\n    projectors (35); (c) all song-locked neurons (54, which matches the Methods' 17 + 37\n    song-locked neurons of isolate and non-isolate birds). With 19 neurons, percentages near 80%\n    in all three stages are hard to reach, which favours (c). Reproduced when all three\n    percentages are within tolerance under one reading; partially reproduced when the majority\n    peak before onset in every stage but not all three are within tolerance.\n- id: fig3cd-nif-earlier-tighter-than-hvc\n  statement: The distribution of NIf latencies is much earlier and tighter than that of HVC\n    projection neurons at the same stages.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 4; Figure\n    3c,d\n  quote: we found that the distribution of latencies of NIf neurons is much earlier and tighter\n    than that of HVC neurons\n  data: with_inputs\n  depends_on:\n  - fig3c-latencies-before-onset\n  criterion: HVC latencies are those of Okubo et al. 2015 (ref. 40), CRCNS am-3, with stages as\n    defined there (Fig. 3d legend; 19, 104 and 814 neurons); NIf latencies as in\n    fig3c-latencies-before-onset. The paper reports no test. Reproduced when, in each of the three\n    stages, the NIf median latency is earlier than the HVC median and the NIf interquartile range\n    is narrower than the HVC one; partially reproduced when this holds in two stages. The HVC\n    latencies may be taken from the HVC paper's own definition, which the author takes from that\n    paper and records.\n- id: figs3-no-latency-position-correlation\n  statement: Recordings sampled the whole extent of NIf, and response latency is not\n    significantly correlated with the recording site's position along NIf's long axis (R2 = 0.15,\n    33 neurons including 11 projectors from 6 birds).\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 5;\n    Supplementary Fig. 3\n  quote: Notably, no significant correlation between response latency and the anatomical position\n    of the recording site was observed ( R 2 = 0.15, Supplementary Fig. 3 )\n  expected:\n  - quantity: R2 between latency and position\n    value: 0.15\n    tolerance: 0.015\n  criterion: Needs each site's position along NIf from post-hoc histology, for the 33 song-locked\n    neurons whose track could be assigned (Supplementary Fig. 3 legend); the author finds whether\n    the dataset holds it, and blocks the claim as data missing when not. A claim of absence whose\n    test the paper does not name. The reading named is a linear regression of latency on position\n    (Pearson correlation) at p < 0.05. Note that R2 = 0.15 over 33 points gives r = 0.39 and p of\n    about 0.03 under that reading, so the paper's test may be another (per bird, or with bird as a\n    factor); the author shows these as variants. Reproduced when R2 is within tolerance and the\n    named test finds no correlation; the effect size is given either way.\n- id: methods-isolate-vs-raised\n  statement: Isolate birds and birds raised by both parents do not differ significantly; 17 of 21\n    neurons were song-locked in isolates (latency -21 +/- 18 ms) and 37 of 68 in the others (-1\n    +/- 27 ms); 27 of 48 were tutor-locked in isolates (15 +/- 7 ms) and 24 of 55 in the others\n    (10 +/- 29 ms).\n  source: Methods, Subjects\n  quote: We did not observe a significant difference between these groups of birds, so we combined\n    the two groups in our analyses (17/21 song-locked in isolate birds with latency −21 ± 18 ms\n    relative to syllable onset; 37/68 song-locked in non-isolate birds with latency −1 ± 27 ms\n    relative to syllable onset; 27/48 tutor-locked in isolate birds with latency 15 ± 7 ms relative\n    to syllable onset; 24/55 tutor-locked in non-isolate birds with latency 10 ± 29 ms relative to\n    syllable onset)\n  depends_on:\n  - fig2e-projectors-song-locked\n  - figs2-nonidentified-song-locked\n  - fig5-tutor-locked-neurons\n  expected:\n  - quantity: song-locked neurons in isolate birds\n    value: 17\n    tolerance: 1.7\n    unit: neurons of 21\n  - quantity: song-locked neurons in non-isolate birds\n    value: 37\n    tolerance: 3.7\n    unit: neurons of 68\n  - quantity: tutor-locked neurons in isolate birds\n    value: 27\n    tolerance: 2.7\n    unit: neurons of 48\n  - quantity: tutor-locked neurons in non-isolate birds\n    value: 24\n    tolerance: 2.4\n    unit: neurons of 55\n  - quantity: mean song latency, isolate birds\n    value: -21\n    tolerance: 18\n    unit: ms\n  - quantity: mean song latency, non-isolate birds\n    value: -1\n    tolerance: 27\n    unit: ms\n  - quantity: mean tutor latency, isolate birds\n    value: 15\n    tolerance: 7\n    unit: ms\n  - quantity: mean tutor latency, non-isolate birds\n    value: 10\n    tolerance: 29\n    unit: ms\n  criterion: Latency tolerances are the paper's stated spread (whether SD or SEM is not said).\n    Which birds are isolates must be found in the dataset's metadata; when it is not there the\n    group parts are blocked as data missing. Song-locked and tutor-locked as in the claims\n    depended on. A claim of absence whose test the paper does not name. Readings (a) Fisher's exact\n    test on the locked fractions and a two-sample t-test on the latencies, at p < 0.05; (b) the same\n    with a Mann-Whitney test on the latencies. Reproduced when the counts are within tolerance and\n    no test finds a group difference under a reading; effect sizes shown either way.\n- id: fig4-singing-syllable-selectivity\n  statement: Of the song-locked putative HVC projection neurons recorded in juveniles singing\n    several syllable types, most (6 of 8, from two birds) fire at significantly different rates\n    for different syllable types.\n  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 6; Figure 4f\n  quote: Of the song-locked putative HVC projection neurons we recorded in juveniles with multiple\n    syllable types, most had significantly different firing rates for different syllables (6/8 pass\n    ANOVA at 0.05 significance level with Bonferroni correction)\n  depends_on:\n  - fig2e-projectors-song-locked\n  expected:\n  - quantity: selective neurons\n    value: 6\n    tolerance: 0.6\n    unit: neurons of 8\n  criterion: The 8 neurons are the song-locked projectors recorded in birds whose song has more\n    than one labelled syllable type (n = 8 from two birds, Fig. 4f legend). One-way ANOVA of spike\n    counts (-50 to +20 ms around onset) across syllable types, at 0.05/8. Syllables without a type\n    label are left out. Reproduced when 6 of 8 pass; the tolerance of 0.6 admits only 6.\n- id: fig4e-example-neuron-singing\n  statement: An example NIfHVC neuron's spike counts at onset differ strongly across six syllable\n    types during singing (one-way ANOVA F = 83.6, p = 2 x 10^-65), and it fires more before\n    syllable M than syllable H.\n  source: Figure 4d,e legend\n  quote: A one-way ANOVA was run to assess whether different syllable types had significantly\n    different mean spike counts ( F = 83.6; p = 2 × 10 −65 )\n  statistics:\n  - about: spike counts across six syllable types\n    test: one-way ANOVA\n    statistic: F = 83.6\n    p: 2.0e-65\n  - about: syllable M against syllable H\n    test: two-sample t-test\n    p: 4.82e-33\n    p_relation: \"<\"\n  depends_on:\n  - fig4-singing-syllable-selectivity\n  expected:\n  - quantity: ANOVA F across syllable types\n    value: 83.6\n    tolerance: 8.36\n  criterion: The example is not named by bird or unit. Among the 8 neurons of\n    fig4-singing-syllable-selectivity, the one recorded with six labelled syllable types whose\n    ANOVA F (counts -50 to +20 ms) is nearest 83.6. Reproduced when that F is within tolerance,\n    its p is below 1e-50, and the mean count for the type with more firing exceeds the other in a\n    two-sample t-test at p < 0.05 for some pair of types read as H and M. The legend's t-test p is\n    printed \"p < 48.2e−34\", recorded here as 4.82e-33.\n- id: fig5g-tutoring-population-peak\n  statement: During tutoring, the population average PSTH of all 103 NIf neurons peaks 14 ms after\n    tutor syllable onset; the peak is also present in the projectors alone (2 ms) and in the\n    non-identified neurons alone (15 ms).\n  source: Results, NIf activity during tutoring, paragraph 1; Figure 5g\n  quote: The population average syllable-aligned PSTH exhibited a significant peak near syllable\n    onset with a latency of 14 ms post onset (Fig. 5g ; p < 2 × 10 −6 ). The onset-related peak was\n    observed separately in both the population of NIf HVC projection neurons (peak latency 2 ms; p\n    < 1 × 10 −4 ) and in the population of non-identified neurons (peak latency 15 ms; p < 2 × 10\n    −6 )\n  statistics:\n  - about: all 103 neurons\n    test: comparison with randomly shifted population controls\n    p: 2.0e-6\n    p_relation: \"<\"\n    n: 103 neurons from 14 birds\n  - about: 29 projectors\n    test: comparison with randomly shifted population controls\n    p: 1.0e-4\n    p_relation: \"<\"\n    n: 29 putative NIfHVC neurons\n  - about: 74 non-identified neurons\n    test: comparison with randomly shifted population controls\n    p: 2.0e-6\n    p_relation: \"<\"\n    n: 74 non-identified neurons\n  expected:\n  - quantity: population peak latency, all neurons\n    value: 14\n    tolerance: 1.4\n    unit: ms\n  - quantity: population peak latency, projectors\n    value: 2\n    tolerance: 0.2\n    unit: ms\n  - quantity: population peak latency, non-identified\n    value: 15\n    tolerance: 1.5\n    unit: ms\n  criterion: Population test of the header on PSTHs aligned to tutor syllable onsets. Reproduced\n    when the three peaks reach their p bounds (with fewer controls, as in\n    fig2e-projector-population-peak) and the latencies are within tolerance; partially reproduced\n    when the peaks are significant but a latency is out of tolerance. The 10% tolerance on 2 ms is\n    under one 1 ms bin, so the projector latency is taken within 1 ms (one bin), a tolerance set\n    here for that reason.\n- id: fig5-tutor-locked-neurons\n  statement: During tutoring, 51 of 103 neurons (8 of 29 projectors) have significantly elevated\n    firing 0 to 25 ms after tutor syllable onset, with a median latency of 14 ms among them.\n  source: Results, NIf activity during tutoring, paragraph 2; Figure 5h,i\n  quote: A more detailed analysis of individual neurons revealed that 51 of all 103 neurons\n    (including 8 of 29 projection neurons) exhibited significantly elevated firing rates in a\n    window between 0 and 25 ms after tutor syllable onset ... Among individual neurons with\n    significant responses, the median latency was 14 ms after syllable onset.\n  expected:\n  - quantity: neurons with elevated firing after onset\n    value: 51\n    tolerance: 5.1\n    unit: neurons of 103\n  - quantity: projectors with elevated firing after onset\n    value: 8\n    tolerance: 0.8\n    unit: neurons of 29\n  - quantity: median latency of the significant neurons\n    value: 14\n    tolerance: 1.4\n    unit: ms\n  criterion: Single-unit tutoring test of the header, one-sided, Bonferroni for 103 comparisons\n    (Fig. 5 legend), under the header's statistic readings (mean or maximum of the PSTH in 0 to 25\n    ms). Latency as the Methods define it. Reproduced when all three values are within tolerance\n    under one reading.\n- id: fig5-tutor-dips\n  statement: A small subset of neurons (6 of 103, one projector) show a dip in firing 0 to 25 ms\n    after tutor syllable onset, averaging -7 Hz, against +22 Hz for the 51 neurons with an\n    increase.\n  source: Results, NIf activity during tutoring, paragraph 2; Figure 5h,i\n  quote: we also observed a small subset of neurons that produced a dip in firing rate in the 0–25\n    ms window after syllable onset (6/103 neurons, including 1/29 projectors; p < 0.05, Bonferroni\n    corrected for 103 comparisons). For these neurons, the average firing rate change in this\n    window was −7 Hz, compared to the +22 Hz firing rate change for the 51 neurons exhibiting an\n    increase.\n  depends_on:\n  - fig5-tutor-locked-neurons\n  expected:\n  - quantity: neurons with a dip\n    value: 6\n    tolerance: 0.6\n    unit: neurons of 103\n  - quantity: projectors with a dip\n    value: 1\n    tolerance: 0\n    unit: neurons of 29\n  - quantity: mean firing rate change of the dip neurons\n    value: -7\n    tolerance: 0.7\n    unit: Hz\n  - quantity: mean firing rate change of the increasing neurons\n    value: 22\n    tolerance: 2.2\n    unit: Hz\n  criterion: The tutoring test's lower tail, as in fig5-tutor-locked-neurons. The baseline of the\n    \"firing rate change\" is not given. Readings (a) the PSTH mean in 0 to 25 ms minus the PSTH mean\n    over the whole raster window; (b) minus the mean of the control PSTHs in 0 to 25 ms; (c) minus\n    the PSTH mean in a pre-onset window of the same length (-25 to 0 ms). Counts are counts (a\n    tolerance of 0.6 admits only 6). Reproduced when both counts match and both rate changes are\n    within tolerance under one reading; partially reproduced when the counts match but the rates\n    do not.\n- id: overlap-singing-and-tutoring\n  statement: Of 24 neurons recorded during both singing and tutoring, 12 were locked only to\n    singing (7 of 10 projectors), 8 to both (1 projector), 2 only to tutoring (1 projector) and 2 to\n    neither; the 8 locked in both had singing latencies from -6 to +18 ms (mean 9.6) and tutoring\n    latencies from +6 to +45 ms (mean 20.3).\n  source: Results, NIf activity during tutoring, paragraph 2\n  quote: Of the neurons we were able to record during both singing and tutoring, some were\n    exclusively singing-locked (12/24 neurons, including 7/10 projectors), some were both\n    singing-locked and tutor-locked (8/24 neurons, including 1/10 projectors), a few were\n    exclusively tutor-locked (2/24 neurons, including 1/10 projectors), and the remaining 2/24\n    neurons did not show changes in firing rate related to singing or tutoring. Of the eight\n    neurons that were locked at syllable onsets during both singing and tutoring, we observed a\n    range of singing latencies from −6 to +18 ms, with a mean of 9.6 ms, and a range of tutoring\n    latencies from +6 to +45 ms, with a mean of +20.3 ms. For the one HVC-projecting NIf neuron, the\n    singing latency was −2 ms, and the tutoring latency was +26 ms.\n  depends_on:\n  - fig2e-projectors-song-locked\n  - figs2-nonidentified-song-locked\n  - fig5-tutor-locked-neurons\n  expected:\n  - quantity: neurons recorded in both contexts\n    value: 24\n    tolerance: 0\n    unit: neurons\n  - quantity: singing-locked only\n    value: 12\n    tolerance: 1.2\n    unit: neurons\n  - quantity: locked in both\n    value: 8\n    tolerance: 0.8\n    unit: neurons\n  - quantity: tutor-locked only\n    value: 2\n    tolerance: 0.2\n    unit: neurons\n  - quantity: locked in neither\n    value: 2\n    tolerance: 0.2\n    unit: neurons\n  - quantity: mean singing latency of the 8 neurons locked in both\n    value: 9.6\n    tolerance: 0.96\n    unit: ms\n  - quantity: mean tutoring latency of the 8 neurons locked in both\n    value: 20.3\n    tolerance: 2.03\n    unit: ms\n  criterion: A neuron is recorded in both contexts when the same unit has singing and tutoring\n    data (the author finds how the dataset links them); 24 is a count, so tolerance zero. Locking\n    as in the claims depended on, with their readings. The latency ranges (-6 to +18 and +6 to +45\n    ms) hold when the values lie within the ranges widened by 10% of each bound; the projector\n    locked in both is checked against -2 and +26 ms within 1 ms. Reproduced when all counts and\n    means are within tolerance under one reading; partially reproduced when the counts match and\n    a latency does not.\n- id: figs4-no-offset-response\n  statement: As a population, NIf neurons show no significant modulation after the offset of the\n    last syllable of a tutor song bout; only 2 of 103 neurons, neither a projector, show a\n    significant increase 0 to 25 ms after it, and both also respond to syllable onsets.\n  source: Results, NIf activity during tutoring, paragraph 3; Supplementary Fig. 4\n  quote: As a population, NIf neurons exhibited no significant modulation (either increase or\n    decrease) following last syllable offset (Supplementary Fig. 4 A). Only 2/103 neurons (neither\n    of which were projectors) exhibited a significant increase in spiking activity in a 0–25 ms\n    window following last-syllable offset\n  expected:\n  - quantity: neurons with a significant increase after last-syllable offset\n    value: 2\n    tolerance: 0.2\n    unit: neurons of 103\n  criterion: Aligned to the offset of the last syllable of each tutor bout (bout as the dataset's\n    annotation gives it; the paper does not define a bout gap). A claim of absence for the\n    population, judged on the paper's test, the population test of the header with the p = 0.01\n    two-sided band (Supplementary Fig. 4A, Fig. 5g legend); not reproduced when the population\n    mean leaves the band 0 to 25 ms after offset. The count uses the single-unit tutoring test in\n    0 to 25 ms after offset, Bonferroni for 103. Reproduced when the population shows no\n    significant modulation, the count is 2, neither is a projector, and both are tutor-locked in\n    fig5-tutor-locked-neurons.\n  depends_on:\n  - fig5-tutor-locked-neurons\n- id: fig6-tutoring-syllable-selectivity\n  statement: Of the 8 putative projectors with significant responses to tutor syllable onsets, 6\n    fire at different rates for different tutor syllable types; for these the F statistic averages\n    13.\n  source: Results, NIf activity during tutoring, paragraph 4; Figure 6e\n  quote: of the putative projection neurons that had significantly elevated responses to tutor\n    syllable onsets, most (6 of 8 neurons) also had different firing rates for different syllable\n    types (Fig. 6 ; ANOVA at p < 0.05 with Bonferroni correction). For these selective neurons,\n    firing rate variances across syllable types were 13 times larger than within syllable types (\n    F -test statistic was on average 13)\n  depends_on:\n  - fig5-tutor-locked-neurons\n  expected:\n  - quantity: selective neurons among the 8 tutor-locked projectors\n    value: 6\n    tolerance: 0.6\n    unit: neurons of 8\n  - quantity: mean ANOVA F of the selective neurons\n    value: 13\n    tolerance: 1.3\n  criterion: The 8 tutor-locked projectors of fig5-tutor-locked-neurons; one-way ANOVA of spike\n    counts (-50 to +20 ms around tutor syllable onset) across tutor syllable types at 0.05/8 (Fig.\n    6e legend). Reproduced when 6 pass and their mean F is within tolerance.\n- id: fig6d-example-neuron-tutoring\n  statement: An example NIfHVC neuron's spike counts at tutor syllable onsets differ across\n    syllable types (351 syllables; one-way ANOVA F = 8.5, p = 1.5 x 10^-6), and it fires more\n    before syllable P than syllable S.\n  source: Figure 6b-d legend\n  quote: A one-way ANOVA was run to assess whether different syllable types had significantly\n    different mean spike counts ( F = 8.5; p = 1.5 × 10 −6 )\n  statistics:\n  - about: spike counts across syllable types\n    test: one-way ANOVA\n    statistic: F = 8.5\n    p: 1.5e-6\n    n: 351 syllables\n  - about: syllable P against syllable S\n    test: two-sample t-test\n    p: 9.5e-5\n    p_relation: \"<\"\n  depends_on:\n  - fig6-tutoring-syllable-selectivity\n  expected:\n  - quantity: ANOVA F across syllable types\n    value: 8.5\n    tolerance: 0.85\n  - quantity: syllables in the ANOVA\n    value: 351\n    tolerance: 35.1\n    unit: syllables\n  criterion: The example is not named. Among the selective neurons of\n    fig6-tutoring-syllable-selectivity, the one whose ANOVA has n nearest 351 syllables and F\n    nearest 8.5. Reproduced when F and n are within tolerance, p is below 1e-5, and some pair of\n    types differs by a two-sample t-test at p < 9.5e-5.\n- id: model-ensemble-formation-success\n  statement: The NIf network model, tutored with four syllables, forms the correct number of\n    syllable-specific ensembles and reproduces them during singing in 98 of 100 random\n    initializations; with three syllables in 81 of 100 and with five in 79 of 100.\n  source: Results, Mechanistic model and discussion, paragraph 6\n  quote: when tutored with four syllables, the network both formed the correct number of\n    syllable-specific ensembles during the tutoring phase and reproduced those syllables during the\n    singing phase on 98/100 random initializations. The network was also largely successful when\n    trained on three (81/100 successful runs) or five (79/100) syllables.\n  data: elsewhere\n  where: Supplementary Code 1 of the article (41467_2020_18732_MOESM5_ESM.zip, sha256\n    98a2fbccf92f807565ddd51a7fd76a9271182cfcee154166d3e96b17a278843e); a simulation, no recorded\n    data\n  expected:\n  - quantity: successful runs, four syllables\n    value: 98\n    tolerance: 9.8\n    unit: runs of 100\n  - quantity: successful runs, three syllables\n    value: 81\n    tolerance: 8.1\n    unit: runs of 100\n  - quantity: successful runs, five syllables\n    value: 79\n    tolerance: 7.9\n    unit: runs of 100\n  criterion: Run NIf_mainScript_getOrderNumbers.m (seeds 1 to 100, Methods parameters, as in the\n    code) with p.numPatt set to 3, 4 and 5, and generateOrderData.m on each run. The code does not\n    say how a run is judged a success. Readings (a) the number of ensembles equals the number of\n    syllables and the singing timeline (generateOrderData's second output) is non-zero, that is,\n    each ensemble is followed by one fixed next ensemble; (b) the number of ensembles equals the\n    number of syllables and every ensemble appears in the singing timeline. generateOrderData.m\n    reads 8 blocks of 100 ms, which suits four syllables; for three and five the block count is set\n    to twice the number of syllables, a choice made here. Reproduced when all three counts are\n    within tolerance under one reading.\n- id: fig8a-combined-model-chain-splitting\n  statement: In the combined NIf/HVC model, replay of NIf ensembles trains HVC to grow sequences\n    and split them into a distinct chain for each tutor syllable.\n  source: Results, Mechanistic model and discussion, paragraph 7; Figure 8a\n  quote: In the combined NIf/HVC model, activity in NIf was able to train HVC to assemble new\n    sequences for each syllable in the tutor song (Fig. 8 a)\n  data: elsewhere\n  where: Supplementary Code 1 of the article (41467_2020_18732_MOESM5_ESM.zip, sha256\n    98a2fbccf92f807565ddd51a7fd76a9271182cfcee154166d3e96b17a278843e), folder \"NIf to HVC\n    Model\"; a simulation, no recorded data\n  criterion: Run as the code's README says (NIf_mainScript_outputAltDiff.m with 2 patterns,\n    nifToHVC_process.m, AlternatingDifferentiation_nifHVC.m), and also from the processed NIf\n    output the folder ships. Reproduced when, at the end of learning, the HVC neurons that fire\n    after the seed neurons form two sets, each active after one NIf ensemble's onsets and not the\n    other's, as in Fig. 8a right.\n- id: fig8bc-model-syllable-durations\n  statement: In the combined model, rhythmic NIf input sets HVC sequence durations equal to the\n    stimulation period, while irregular input at long intervals gives highly variable durations,\n    from 150 ms up to about a second.\n  source: Results, Mechanistic model and discussion, paragraph 8; Figure 8b-d\n  quote: rhythmic NIf activation led to the formation of precisely timed syllables with a duration\n    equal to the period of the stimulation, while irregular stimulation at long intervals led to\n    highly variable durations of HVC network activity, corresponding to long syllables ranging from\n    150 ms up to a second in duration\n  data: elsewhere\n  where: Supplementary Code 1 of the article (41467_2020_18732_MOESM5_ESM.zip, sha256\n    98a2fbccf92f807565ddd51a7fd76a9271182cfcee154166d3e96b17a278843e), folders \"Rhythmic HVC\n    Stimulation\" and \"Sporadic HVC Simulations\"; a simulation, no recorded data\n  criterion: Fig. 8b, hvc_RhythmicStim.m at periods of 5 and 15 timesteps (50 and 150 ms) (Methods,\n    Combined NIf/HVC model). Fig. 8c, HVCModel_sporadicSims.m with chain length from\n    findChainLength_v3.m, 10 single-pulse readouts per run (Methods, Syllable length analysis),\n    on the 250 saved runs per case and on new runs. The Methods describe the rhythmic case as four\n    pulses 10 timesteps apart (100 ms) and the non-rhythmic case as a single pulse; the code's\n    cases are named \"4x50\" and \"300\" with a comment of \"4 rhythmic pulses with 100ms ISI\". The\n    Methods' cases are the main reading and the code's are shown as a variant. Reproduced when the\n    rhythmic durations cluster at the stimulation period (median within 10%) and the non-rhythmic\n    durations span at least 150 to 900 ms (the range widened by 10%), with a wider spread than the\n    rhythmic ones.\n- id: fig9-model-failure-modes\n  statement: The NIf model sometimes deletes a tutored syllable, improvises an untutored one, or\n    duplicates a tutor syllable into two ensembles, resembling natural variation in zebra finch\n    song learning.\n  source: Results, Mechanistic model and discussion, paragraph 9; Figure 9\n  quote: during singing, our model network sometimes fails to activate a tutored ensemble\n    (deletion, Fig. 9 a), or sometimes activates a novel ensemble comprising neurons that were not\n    activated together during tutoring (improvisation, Fig. 9 b). Finally, during tutoring, the\n    model sometimes forms two distinct ensembles activated by the same tutor syllable\n  data: elsewhere\n  where: Supplementary Code 1 of the article (41467_2020_18732_MOESM5_ESM.zip, sha256\n    98a2fbccf92f807565ddd51a7fd76a9271182cfcee154166d3e96b17a278843e), folder \"Vanilla NIf Model\"\n    (genFigure1.m to genFigure3.m, delOutput.mat, impOutput.mat); a simulation, no recorded data\n  criterion: Reproduced when the genFigure scripts, from the saved outputs, show a deletion (five\n    ensembles in tutoring, four in singing), an improvisation (three tutored, a fourth in singing)\n    and a duplication (two ensembles for one tutor syllable, alternating), as the Fig. 9 legend\n    describes; and when a rerun of the model across seeds 1 to 100, classified with\n    generateOrderData.m, yields at least one run of each kind.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/mackevicius-2020.yaml paper/10.1038-s41467-020-18732-x.txt; echo EXIT $?; grep -n -- "—\|rather" claims/mackevicius-2020.yaml; grep -nE "^[^#]*[^\"']: .*: " claims/mackevicius-2020.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -nE "^ {4,}[^-#].*: " claims/mackevicius-2020.yaml | grep -vE "^[0-9]+: +(quantity|value|tolerance|unit|test|p|p_relation|n|about|statistic|corrected): " | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -c "^  criterion:" claims/mackevicius-2020.yaml; grep -c "^  statistics:" claims/mackevicius-2020.yaml; grep -c "data: elsewhere\|data: with_inputs" claims/mackevicius-2020.yaml; git status --short
```

```
23
5
5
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
?? claims/mackevicius-2020.yaml
?? scripts
```

**Agent**

I wrote `claims/mackevicius-2020.yaml`. The quote checker reports 23 claims, 23 quotes, 9 statistical values and 0 problems.

**Text read.** The version of record (PMC7538968, Europe PMC full-text XML): main text, figure legends, Methods, and the data and code availability statements. Supplement: the Supplementary Information PDF (legends of Supplementary Figs. 1 to 5) and the Description of Additional Supplementary Files. Nothing the claims need was missing from the text, so I did not open any PDF figure. I did not read Supplementary Movie 1 or the Peer Review File; no claim rests on them.

**Code.**
- **Model code (read):** Supplementary Code 1, downloaded from the publisher (`41467_2020_18732_MOESM5_ESM.zip`, sha256 recorded in the file). It agrees with the Methods' model parameters. It holds no script that turns the saved run results into the count of successful runs.
- **Analysis code (not read):** the paper says it is posted with the raw data on CRCNS, so it is one of the dataset's files. I followed the precedent in sadeghi-2019 and moaddab-2021. It may settle several of the open details below, and the file tells the author to read it.

**Claims.**
- 23 claims, all with quotes, none inferred.
- 5 claims carry statistics, 9 entries in all: the population shuffle tests, and the ANOVA and t-test for each of the two example neurons.
- All 23 have a criterion.
- 18 claims use the dataset alone.
- 1 claim is `with_inputs`: the comparison of NIf and HVC latencies, which needs the HVC data from Okubo et al. 2015 (CRCNS am-3).
- 4 model claims are `elsewhere`, run on Supplementary Code 1.

**Details the paper leaves open, with the readings named:**
- **PSTH smoothing "over 20 bins":** a 20-bin boxcar or a Gaussian spanning 20 bins.
- **Raster and PSTH extent** (sets the z-score and the wrap of the circular shift): -100 to +100 ms, or -200 to +200 ms.
- **Number of control rasters per unit:** not given. I set a standard 10,000.
- **Syllables used:** only those the annotation marks as selected, or all segmented syllables.
- **Tutoring test statistic in the 0 to 25 ms window:** the mean or the maximum of the PSTH.
- **How the -50 to +25 ms (and -100 to +25 ms) peak window enters the singing test:** the peak within the window against control peaks in the same window, or the unit's ±100 ms latency falling inside the window.
- **Bonferroni factor for the non-identified singing neurons:** 60 or 89.
- **Which neurons Fig. 3c covers:** the song-locked identified projectors (19), those plus non-identified neurons peaking before onset (35), or all song-locked neurons (54). The 54 matches the Methods' 17 + 37 and the reported percentages, so the file says it is favoured.
- **Baseline for the -7 Hz and +22 Hz rate changes:** the whole-window mean, the control mean, or a pre-onset window.
- **Test for "no difference" between isolate and parent-raised birds:** not named. Readings are Fisher's exact test with a t-test, or Fisher's exact test with a Mann-Whitney test. Whether the "±" spreads are SD or SEM is not said.
- **Test for the latency against recording-site correlation:** not named. Under a plain Pearson test, R² = 0.15 with n = 33 gives p ≈ 0.03, which contradicts "no significant correlation". Per-bird variants are named.
- **What counts as a successful model run:** two readings, based on the code's `generateOrderData.m`. For three and five syllables, its hard-coded 8 blocks are set to twice the syllable count, a choice made here.
- **Fig. 8 stimulation:** the Methods describe four pulses 100 ms apart and a single pulse; the code's cases are named "4x50" and "300". The Methods version is the main reading and the code's is a variant.

**Needed by a claim but absent or uncertain:**
- The two example neurons (Figs. 4e and 6d) are not identified by bird or unit, so the criteria pick them by their statistics.
- The recording-site positions (Supplementary Fig. 3) and the isolate or parent-raised status of each bird may not be in the dataset. Those claims are to be blocked as data missing if they are not.
- The paper does not define a tutor song bout, which the syllable-offset claim needs.

## End of run

21 turns, 4 minutes, $1.78 at API prices, result: success.
