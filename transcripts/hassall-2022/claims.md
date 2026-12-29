# hassall-2022 · claims · run 52450306011

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2214638119.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers; cat papers/datasets/hassall-2022.yaml; grep -rn hassall papers/*.yaml queue | head; cat tools/claims_check.py | head -80; ls schemas; ls claims | grep hassall; grep -ln "ds00" claims/*.yaml | head -3; ls docs/agents
```

```
paper:
total 2440
drwxr-xr-x  2 runner runner    4096 Dec 29 04:54 .
drwxr-xr-x 20 runner runner    4096 Dec 29 04:54 ..
-rw-r--r--  1 runner runner 2430990 Dec 29 04:54 10.1073-pnas.2214638119.supp-pnas.2214638119.sapp.pdf
-rw-r--r--  1 runner runner   54431 Dec 29 04:54 10.1073-pnas.2214638119.txt

papers:
total 836
drwxr-xr-x  4 runner runner   4096 Dec 29 04:39 .
drwxr-xr-x 20 runner runner   4096 Dec 29 04:54 ..
-rw-r--r--  1 runner runner 291123 Dec 29 04:39 authors.yaml
drwxr-xr-x  2 runner runner  32768 Dec 29 04:39 datasets
-rw-r--r--  1 runner runner 148428 Dec 29 04:39 institutions.yaml
-rw-r--r--  1 runner runner  28308 Dec 29 04:39 journals.yaml
-rw-r--r--  1 runner runner  30699 Dec 29 04:39 keys.yaml
-rw-r--r--  1 runner runner 232021 Dec 29 04:39 manifest.yaml
drwxr-xr-x  2 runner runner  20480 Dec 29 04:39 match
-rw-r--r--  1 runner runner  27651 Dec 29 04:39 renamed.yaml
-rw-r--r--  1 runner runner  22479 Dec 29 04:39 triage.yaml
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
which pdftotext; mkdir -p $TMPDIR/code; cd $TMPDIR/code; git clone -q https://github.com/chassall/temporalscaling 2>&1 | tail -3; cd temporalscaling && git log -5 --format='%H %ad %s' && git ls-files | grep -v -i -E '\.(png|tif)$' | head -150
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2214638119.supp-pnas.2214638119.sapp.pdf",
 "pages": "1-20"
}
```

```
8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a Thu Aug 25 16:43:18 2022 -0700 Update README.md
a18d4bbf9bb3bcb2356c3325dc2c13f93dab4a33 Thu Aug 25 16:41:37 2022 -0700 Update README.md
108cc71a5bb433c6cac17d13f90919993dd141ab Thu Aug 25 16:40:40 2022 -0700 Update README.md
df26da9a8f76be622423edff951e738637a0c354 Thu Aug 25 16:40:18 2022 -0700 Update README.md
13a03af46c3398c9da3be902618517f992bfad57 Thu Aug 25 16:39:44 2022 -0700 Update README.md
LICENSE
README.md
simulations/lsmr.m
simulations/make_stretched_basis.m
simulations/simulate_eeg.m
simulations/squared_exponential.m
simulations/try_gaussian_processes.m
simulations/uf_vif.m
statsandfigures/figures_f1_sim.m
statsandfigures/figures_f2_beh.m
statsandfigures/figures_f3_sf5_sf6_sf7_rerps.m
statsandfigures/figures_f4_scalefactors.m
statsandfigures/figures_f5_pca.m
statsandfigures/figures_sf1_stretchmethods.m
statsandfigures/figures_sf4_erps.m
[... 65 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat docs/agents/claims.md; head -60 claims/holtze-2021.yaml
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
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdf; print(pypdf.__version__)"; which mutool gs qpdf node; pip download pymupdf -d $TMPDIR/x 2>&1 | tail -2; python --version
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling; cat README.md; cd task1-2_productionperception; cat analysis_01_bidsify.m analysis_02_beh.m analysis_03_prep.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; cat analysis_04_erps.m analysis_05_rerps.m analysis_07_residuals.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; cat analysis_06_pca.m analysis_08_sf.m private/pinv_reg.m private/find_artifacts.m private/make_erp.m
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf; print(pypdf.__version__)
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
Saved /tmp/claude-1001/x/tabulate-0.10.0-py3-none-any.whl
Successfully downloaded pymupdf pymupdf-layout pymupdf4llm networkx numpy onnxruntime protobuf flatbuffers packaging psutil pyyaml tabulate
Python 3.13.18
```

```
# Temporal Scaling  

Analysis script for "Temporal Scaling of Human Scalp-Recorded Potentials".  

/simulations: Simulate a mixture of fixed and scaled components.  
/statsandfigures: Manuscript stats and figures.  
/task1-2_productionperception: Analysis for the production and perception tasks. Data at https://doi.org/10.18112/openneuro.ds004200.v1.0.0.   
/task3_prediction: Analysis for the prediction task. Data at https://doi.org/10.5061/dryad.5vb8h.  
/task4_dm: Analysis for the decision-making task. Data at https://doi.org/10.18112/openneuro.ds002734.v1.0.2.
% Load source EEG data in CURRY format and convert to BIDS
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB with loadcurry and bids-matlab-tools extensions
% bids-matlab toolbox (https://github.com/bids-standard/bids-matlab)
% Other files required: neuroscan37.locs

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% June 2020; Last revision: 11-Jul-2022
[... 457 more lines not kept]
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/584c314d-4368-4727-addb-91c9d6a77f01/tool-results/by9jhru8s.txt

Preview (first 2KB):
% Load preprocessed EEG and make ERPs
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, make_erp.m, find_artifacts.m

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022

% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';

participants = {'01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'};
nParticipants = length(participants);
[... 43 more lines not kept]
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/584c314d-4368-4727-addb-91c9d6a77f01/tool-results/bbmnzzh4l.txt

Preview (first 2KB):
% Run PCA on residual EEG
% Also does figures - may move this to a separate script
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, subtightplot.m, makefigure.m

% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022

close all; clear all; clc; rng(41); % for reproducibility

% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q pymupdf 2>&1 | tail -1; cat > $TMPDIR/ex.py <<'E'
import sys,fitz
d=fitz.open(sys.argv[1]); out=sys.argv[2]
t=""
for i,p in enumerate(d):
    t+=f"\n=== page {i+1}\n"+p.get_text()
    p.get_pixmap(dpi=110).save(f"{out}/p{i+1}.png")
open(out+"/si.txt","w").write(t); print(len(d))
E
mkdir -p $TMPDIR/si; $TMPDIR/v/bin/python -I $TMPDIR/ex.py paper/*.pdf $TMPDIR/si; cat $TMPDIR/si/si.txt; echo $TMPDIR
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; sed -n 55,400p analysis_04_erps.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; cat analysis_05_rerps.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; cat analysis_07_residuals.m;  cat private/pinv_reg.m private/find_artifacts.m private/make_erp.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; sed -n 55,420p analysis_06_pca.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/task1-2_productionperception; sed -n 420,900p analysis_06_pca.m; echo =======SF; cat analysis_08_sf.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/statsandfigures; cat figures_f3_sf5_sf6_sf7_rerps.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/statsandfigures; cat figures_f4_scalefactors.m; cat figures_f2_beh.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/statsandfigures; cat figures_f5_pca.m; cat figures_sf9_VIF.m; cat ../task1-2_productionperception/neuroscan37.locs
```

Result: not kept, because it reads the paper's text.

```
judgeShortProbeTriggers = {43};
judgeMediumProbeTriggers = {53};
judgeLongProbeTriggers = {63};

% ERP data
doShortBeepERP = nan(nParticipants, 32, round(200 * (doShortBeepInterval(2) - doShortBeepInterval(1))));
doMediumBeepERP = nan(nParticipants, 32, round(200 * (doMediumBeepInterval(2) - doMediumBeepInterval(1))));
doLongBeepERP = nan(nParticipants, 32, round(200 * (doLongBeepInterval(2) - doLongBeepInterval(1))));
doShortResponseERP = nan(nParticipants, 32, round(200 * (doShortResponseInterval(2) - doShortResponseInterval(1))));
doMediumResponseERP = nan(nParticipants, 32, round(200 * (doMediumResponseInterval(2) - doMediumResponseInterval(1))));
doLongResponseERP = nan(nParticipants, 32, round(200 * (doLongResponseInterval(2) - doLongResponseInterval(1))));
judgeShortBeepERP = nan(nParticipants, 32, round(200 * (judgeShortBeepInterval(2) - judgeShortBeepInterval(1))));
judgeMediumBeepERP = nan(nParticipants, 32, round(200 * (judgeMediumBeepInterval(2) - judgeMediumBeepInterval(1))));
judgeLongBeepERP = nan(nParticipants, 32, round(200 * (judgeLongBeepInterval(2) - judgeLongBeepInterval(1))));
judgeShortProbeERP = nan(nParticipants, 32, round(200 * (judgeShortProbeInterval(2) - judgeShortProbeInterval(1))));
judgeMediumProbeERP = nan(nParticipants, 32, round(200 * (judgeMediumProbeInterval(2) - judgeMediumProbeInterval(1))));
judgeLongProbeERP = nan(nParticipants, 32, round(200 * (judgeLongProbeInterval(2) - judgeLongProbeInterval(1))));

% Scaled ERP data - stretch or compress to match longest interval
doShortBeepERPS = nan(nParticipants, 32, round(200 * (doLongBeepInterval(2) - doLongBeepInterval(1))));
[... 128 more lines not kept]
```

```
% Load preprocessed EEG and make regression ERPs (rERPs)
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, basicrap.m, pinv_reg.m

% Author: Cameron Hassall, Department of psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022

close all; clear all; clc; rng(41); % for reproducibility

% Set data and results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';

% Task flag ('production' or 'perception')
whichTask = 'perception';
probeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
subconditions = {'very early','early','on time','late','very late'};
[... 492 more lines not kept]
```

```
% Make ERPs based on the residual EEG
%
% Project: Temporal Scaling
% Other m-files required: EEGLAB, make_erp.m

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% March 2020; Last revision: 12-Jul-2022

close all; clear all; clc; rng(41); % for reproducibility

% Set results folders (change as needed)
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task1-2_productionperception/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';

participants = {'01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20'};
nParticipants = length(participants);
whichTask = 'production';
srate = 200;
[... 222 more lines not kept]
```

```
% else
%     % whichChannel = 4; % Channel of interest 10: fcz, 15: Cz
%     whichChannel = 1; 
% end
whichPC = 2; % PC of interest
nQuantiles = 2; % Number of quantile boundaries
quantileNames = {'q1','q2','q3'};
withinNames = [{'1'};{'2'};{'3'}];
rmModel = 'q1-q3 ~ 1';
numPCs = 6;

conditionStrings = {'Short','Medium','Long'};
triggers = {{12},{22},{32}};
for c = 1:3
    trialTimes{c} = trialLengths(c,1):1/srate:trialLengths(c,2)-1/srate;
end
baseline = [1000*margin*(1/srate) 80];

allDataForPCA{1} = [];
allDataForPCA{2} = [];
[... 347 more lines not kept]
```

```
subplot(1,3,c);
    
    for q = 1:nQuantiles+1
        plot(trialTimes{c},binERP{c,q},'Color',plotColours(q,:),'LineWidth',plotLineWidth);
        hold on;
    end
    
    if c == 2
        l = legend('very early','early','on time','late','very late');
        l.Box = 'off';
        l.Orientation = 'horizontal';
        l.Position = [0.1978    0.0118    0.6418    0.0670];
    end
    
    ax = gca();
    ax.Box = 'off';
    % ax.Color = 'k';
    ax.FontSize = plotFontSize;
    ax.XAxis.Label.String = 'Time (ms)';
    ax.YAxis.Label.String = 'Voltage (\muv)';
[... 574 more lines not kept]
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/584c314d-4368-4727-addb-91c9d6a77f01/tool-results/bte3hks1e.txt

Preview (first 2KB):
% Plots the rERPs
%
% Other m-files required: subtightplot, cbrewer, eeglab, boundedline

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% June 2020; Last revision: 18-Jun-2020

close all; clear all; clc; rng(41); % for reproducibility

% resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';
resultsFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\results';
tiffRes = '-r600';

whichTask = 'perception';
[... 18 more lines not kept]
```

```
% Figure 4, Scale Factors
%
% Other m-files required: subtightplot, sigstar, notboxplot

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% 25-Aug-2022

close all; clear all; clc;

% Set results and output folders (change as needed)
resultsFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\results';
outputFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\figures\tiffs';

subplot = @(m,n,iParticipant) subtightplot (m, n, iParticipant, [0.25 0.15], [0.15 0.1], [0.1 0.01]);
%     gap- two elements vector [vertical,horizontal] defining the gap between neighbouring axes. Default value
%              is 0.01. Note this vale will cause titles legends and labels to collide with the subplots, while presenting
%              relatively large axis. 
%     marg_h  margins in height in normalized units (0...1)
[... 275 more lines not kept]
```

```
% Figure 5, PCA and Residuals
%
% Other m-files required: subtightplot, notboxplot, plot_settings

% Author: Cameron Hassall, Department of Psychiatry, University of Oxford
% email address: [removed: an e-mail address]
% Website: http://www.cameronhassall.com
% 25-Aug-2022

%% Figures
close all; clear all;
% Set results and tiffs folders (change as needed)
resultsFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\results';
tiffFolder = 'C:\Users\chassall\OneDrive - Nexus365\Projects\2020_EEG_TimeEstimationTS_Hassall\figures\tiffs';
tiffRes = '-r600';
load(fullfile(resultsFolder,'residual_results_production_task.mat'));
close all; % There may be some figures that were loaded

plot_settings;
short = squeeze(mean(doShortERP,1));
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/statsandfigures; sed -n 30,330p figures_f3_sf5_sf6_sf7_rerps.m
```

```
case 'dm'
        numParticipants = 18;
        load(fullfile(resultsFolder,['rerp_results_dm_task_reref_' num2str(doLaplacian) '.mat']));
        % load('../results/rerp_results_dm_task_0.mat');
end
plot_settings;

%% Artifacts
disp('Artifacts');
meanA = mean(allContinuousArtifacts);
stdA = std(allContinuousArtifacts);
tVal = abs(tinv(0.025,length(participants)-1));
ciA = tVal * stdA / length(participants);
disp([meanA meanA-ciA meanA+ciA]);

%% Plot best lambdas across all channels

subplot = @(m,n,iParticipant) subtightplot (m, n, iParticipant, [0.1 0.06], [0.14 0.1], [0.04 0.01]);
%     gap- two elements vector [vertical,horizontal] defining the gap between neighbouring axes. Default value
%              is 0.01. Note this vale will cause titles legends and labels to collide with the subplots, while presenting
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling/statsandfigures; sed -n 330,900p figures_f3_sf5_sf6_sf7_rerps.m; which -a octave
```

```
Exit code 1
        if isempty(actualMaxCluster)
            clusterMasses = [clusterMasses 0];
        else
            clusterMasses = [clusterMasses actualMaxCluster];
        end
    end

end

% Look at the distribution of clustermasses (unused)
figure();
histogram(clusterMasses);
for i = 1:size(clusterInfo,1)
   if ~isempty(clusterInfo{i,2})
   xline( clusterInfo{i,2}); hold on;
   end
end

% Check our clusters against the permutation
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling; cat task1-2_productionperception/private/basicrap.m | head -150; sed -n 1,400p task4_dm/analysis_04_sf_and_beh.m | grep -v '^ *%' | head -150
```

```
% PURPOSE: subroutine for pop_continuousartdet.m
%          Identifies windows containing commonly recorded artifactual potentials (c.r.a.p.) for rejection
%
% This is a subfunction of ERPLAB
% Retrieved from: https://github.com/lucklab/erplab/blob/master/functions/basicrap.m
% on November 1st, 2019
%
% FORMAT
%
% [winrej chanrej] = basicrap(EEG, chanArray, ampth, windowms, stepms, firstdet, fcutoff, forder)
%
% INPUTS
%
% EEG         - continuous EEG dataset (EEGLAB's EEG structure)
% chanArray   - channel index(ices) to look for c.r.a.p.  (default all channels)
% ampth       - 1 single value for peak-to-peak threshold within the moving window.
%               2 values for extreme thresholds within the moving window, e.g [-200 200] or [-150 220]
% windowms    - moving window width in msec (default 2000 ms)
% stepms      - moving window step in msec (default 1000 ms)
% firstdet    - 1 means move the moving-window after detecting the first artifactual channel (faster). 0 means scan all channel
[... 258 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p11.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling; grep -rn "myrsquare" --include=*.m . | grep -v "allR2" ; grep -n "" simulations/uf_vif.m | sed -n 1,80p; cat simulations/simulate_eeg.m | head -330; cat simulations/make_stretched_basis.m | head -60
$TMPDIR/v/bin/pip install -q scipy 2>&1|tail -1; cat > $TMPDIR/nb.py <<'E'
import sys,scipy.io as s
m=s.loadmat(sys.argv[1],simplify_cells=True)['neighbours']
have="Fp1 Fp2 F7 F3 Fz F4 F8 FC5 FC1 FCz FC2 FC6 T7 C3 Cz C4 T8 CP5 CP1 CPz CP2 CP6 P7 P3 Pz P4 P8 POz O1 Oz O2 AFz".split()
for n in m:
    if n['label'] in have: print(n['label'],[x for x in n['neighblabel'] if x in have])
E
$TMPDIR/v/bin/python -I $TMPDIR/nb.py statsandfigures/private/elec1010_neighb.mat
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p ee; cd ee; for u in https://raw.githubusercontent.com/sccn/eeglab/develop/functions/popfunc/pop_rmbase.m; do curl -sSL -m 60 -o rmbase.m $u; done; sed -n 60,190p rmbase.m; curl -sS -m 60 -o /dev/null -w '%{http_code}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9618087/supplementaryFiles?includeInlineImage=true"; cd $OLDPWD; cd  grep -n -i -B2 -A22 "simulat" claims/*.yaml | grep -E "where:|data: " | sort | uniq -c | sort -rn | head -15
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/si/p8.png"
}
```

```
1:function vif = uf_vif(inp)
2:% The VIF is the diagonal of the inverse of the correlation between
3:% coefficients.
4:% This Algorithm is taken from Belsley, D. A., E. Kuh, and R. E. Welsch. Regression Diagnostics. Hoboken, NJ: John Wiley & Sons, 1980.
5:%
6:% Input: A designmatrix X with Columns => Predictors, Rows =>
7:% Trials/Timepoints. Both Xdc and X can be used.
8:%
9:% Output: Variance Inflation Factor. Keep in mind that if you use splines,
10:% a high VIF is to be expected and usually not a problem (as long as the
11:% solver converges)
12:%
13:% Memory: This function needs 3 x N² bytes Memory. So for a 40.000 predictor
14:% designmatrix, it takes ~4GB of memory
15:%
16:% Example: 
17:% > vif=uf_vif(EEG.unfold.Xdc)
18:% > plot(vif,'-o')
19:% Algorithm to calculate initial 'corrx' taken from Matthew Gunn
20:% https://stackoverflow.com/questions/32106370/corr-with-sparse-matrix-matlab/33904776#33904776
[... 334 more lines not kept]
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
sed -n 74,200p tools/claims_check.py; grep -rn "claims_check" .github docs --include=* | head; grep -rln "supp" .github/workflows/papers.yml; grep -n "supp" .github/workflows/papers.yml | head -20
```

```
out |= {plain, plain.lstrip("0")}
    return {f.lower() for f in out}


def check(claims_path: Path, paper_paths: list[Path]) -> int:
    doc = yaml.safe_load(claims_path.read_text())
    texts = [t for p in paper_paths for t in flattenings(p.read_text(encoding="utf-8", errors="replace"))]
    problems = 0
    for err in schema("claims").iter_errors(_plain(doc)):
        print("SCHEMA", "/".join(str(x) for x in err.path) or "(top level)", err.message)
        problems += 1
    quotes = values = 0
    for c in doc.get("claims", []):
        if c.get("quote"):
            quotes += 1
            if not quote_found(c["quote"], texts):
                print("QUOTE NOT FOUND", c["id"])
                problems += 1
        for s in c.get("statistics", []):
            for v in [s.get("p")] + ([s["ci"]["low"], s["ci"]["high"]] if "ci" in s else []):
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/temporalscaling; grep -v '^ *%' task4_dm/analysis_02_dm_pca.m | head -190; grep -nE "stretch|scaleLength|whichGLM|lambda|Interval =|baseline|interval" task4_dm/analysis_01_dm_rerp.m | head -50; grep -nE "imresize|iElectrode|condition|valid" task3_prediction/analysis_04_sf.m | head -30
```

```
close all; clear all; clc; rng(41); % for reproducibility

whichAnalysis = 'scaled'; % 'full' EEG, 'fixed' only (scaled regressed out), 'scaled' only (fixed regressed out)

rawFolder = '[removed: a home directory path]/Raw/doi_10.5061_dryad.5vb8h__v1';
dataFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/task4_dm/data';
resultsFolder = '[removed: a home directory path]/OneDrive - Nexus365/Projects/2020_EEG_TimeEstimationTS_Hassall/results';

participants = {'02','03','04','05','06','07','08','10','11','12','13','14','15','16','18','19','20','21'};
nParticipants = length(participants);
judgeTimes = [0.512 0.64 0.8 1 1.25; 1.056 1.32 1.65 2.0625 2.5781; 1.6 2 2.5 3.125 3.9063];
subconditions = {'fast','slow'};
srate = 200;
meanArtifacts = [];
aveChannel = 0;
pcaChannelStrings = {'Cz','FC1', 'FCz', 'FC2', 'C1', 'C2', 'CP1', 'CPz', 'CP2'};
pcaChannelStrings = {'Fp1'	'Fp2'	'F3'	'F4'	'C3'	'C4'	'P3'	'P4'	'O1'	'O2'	'F7'	'F8'	'T7'	'T8'	'P7'	'P8'	'Fz'	'Cz'	'Pz'	'Oz'	'AF1'	'AF2'	'FC1'	'FC2'	'CP1'	'CP2'	'PO1'	'PO2'	'FC5'	'FC6'	'CP5'	'CP6'	'F1'	'F2'	'C1'	'C2'	'P1'	'P2'	'AF5'	'AF6'	'FC3'	'FC4'	'CP3'	'CP4'	'PO5'	'PO6'	'F5'	'F6'	'C5'	'C6'	'P5'	'P6'	'AF7'	'AF8'	'FT7'	'FT8'	'PO7'	'PO8'	'FPz'	'FCz'	'CPz'	'NFPz'};

if aveChannel
    whichChannelIndex = 1;
[... 140 more lines not kept]
```

**Agent**

The supplement's figures confirm the electrodes, and its VIF figure matches the code's perception model instead of the Methods'. I have what I need, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/hassall-2022.yaml <<'EOF'
# Claims for Hassall, Harley, Kolling & Hunt (2022), PNAS, "Temporal scaling of human
# scalp-recorded potentials", doi:10.1073/pnas.2214638119, on OpenNeuro ds004200.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the published article as served by PubMed Central (PMC9618087, open access JATS):
# main text, figure legends and Methods; and the SI Appendix (PDF, 11 pages: Supplementary Tables
# 1 to 8 and Supplementary Figures 1 to 9). The main figures themselves were not supplied, only
# their legends. The SI is in the PDF only, so claims_check.py, run on the main text alone, lists
# the confidence intervals of the SI tables as "confirm by reading"; they were checked against text
# extracted from the PDF. "SI Table" and "SI Fig." below mean the SI Appendix.
#
# Code read: https://github.com/chassall/temporalscaling (the paper's link), commit
# 8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a. MATLAB: simulations/, statsandfigures/,
# task1-2_productionperception/ (this dataset), task3_prediction/ and task4_dm/. File names below
# are from task1-2_productionperception/ and statsandfigures/ unless said otherwise. The code calls
# production "do" and perception "judge". It lacks the function myrsquare, which computes the
# scaling index.
#
# Data the paper used. Four tasks, two of them recorded for this paper:
# - Production and perception (OpenNeuro ds004200, version 1.0.0 cited): 20 participants, both
#   tasks in one session, 18 production and 18 perception blocks of 10 trials in random order. Six
#   blocks (60 trials) per target interval would follow from an equal split, which the paper does
#   not state. Targets 0.8 s (short), 1.65 s (medium), 2.5 s (long). Production: a beep, then the
#   participant responds after the target time. Perception: two beeps, at one of five intervals (SI
#   Table 1: 0.64, 0.8, 1, 1.25 and 1.5625 times the target), judged on time or not.
#   EEG: 36 channels at 1,000 Hz, reference AFz, ground Fpz, 31 in the 10-20 layout, 2 mastoids, 3
#   ocular. Behaviour: response time, judgement, feedback, response window.
# - Prediction (Dryad doi:10.5061/dryad.5vb8h): 19 participants, intervals 700 and 1,300 ms.
# - Decision making (OpenNeuro ds002734 version 1.0.2): 18 participants, choice of two snacks.
# Claims on the last two are `data: elsewhere`.
#
# Codes, from analysis_01_bidsify.m and analysis_05_rerps.m. EEG events: tens digit 1, 2, 3 =
# production short, medium, long; 4, 5, 6 = perception short, medium, long. Units digit 1 = fixation
# cross, 2 = cue beep, 3 = response (production) or, as the analysis code uses it, the probe, the
# second beep (perception; its label in the BIDS script is "Participant response"), 4 to 6 =
# feedback. Behaviour columns: block (1 to 6 as above), responseTime, computerRT,
# computerRespCondition (1 very early to 5 very late), participantJudgement. The BIDS script labels
# judgement 1 = yes and 2 = no; analysis_02_beh.m counts 1 as yes and 0 as no.
#
# The participants. The Methods describe 20 university-aged participants, five male, two left
# handed, mean age 23.40 [21.29, 25.51]. The participant table written out in analysis_01_bidsify.m
# gives these exact figures for sub-01 to sub-10 only (recorded in 2020); sub-11 to sub-20 are
# listed as recorded in 2022, aged 39 to 77. All 20 are analysed, in the paper (t(19)) and the code.
#
# Slips in the Methods that the code settles: "Data collection" swaps the behavioural measures of
# the two tasks, and "ERPs" swaps responses and probes. Responses belong to production and probes to
# perception, as in "Apparatus and procedure".
#
# METHODS SHARED BY THE CRITERIA, for production and perception.
#
# "The cleaned EEG" (Methods, EEG preprocessing; analysis_03_prep.m):
# - Resample to 200 Hz; band-pass 0.1 to 20 Hz; notch at 50 Hz (48 to 52 Hz in the code; both with
#   pop_eegfiltnew); re-reference to the mean of LM and RM, with AFz recovered (a zero channel
#   before re-referencing); drop the ocular channels. 32 channels remain.
# - ICA (runica, extended Infomax or not is the function's default) on 3-s epochs from the fixation
#   cross. The code first drops epochs with a range over 500 uV, an absolute value over 500 uV, a
#   step over 40 uV or a flat channel (below 0.1 uV). ICLabel; components are removed when "Eye" is
#   their most probable class (code), from the continuous data.
#
# "The GLM" (Methods, Regression ERPs; analysis_05_rerps.m, private/pinv_reg.m), per task and
# participant, on the continuous cleaned EEG at every channel:
# - Fixed cue regressors from -200 to 800 ms and fixed response or probe regressors from -800 to
#   200 ms, one stick per sample (201 columns each in the code, 200 in the Methods).
# - A scaled regressor of 330 columns. An identity matrix is stretched or compressed with imresize,
#   "box" interpolation, to the number of samples it spans (rows).
# - What it spans in PRODUCTION: from the cue to the response, in Methods and code.
# - What it spans in PERCEPTION is in conflict. Reading (P1), the Methods: from the cue to the
#   probe. Reading (P2), the code (whichGLMModel = 3): from the cue to the TARGET time (0.8, 1.65 or
#   2.5 s), whatever the probe time, and set to zero after the probe when that comes earlier. The
#   paper's own SI Fig. 9 fits P2: the variance inflation factor of the perception task does not
#   rise at the end of the scaled component or before the probe, as it does in production. Every
#   claim on the perception GLM runs both. P1 is the main result, as the Methods come first; when P1
#   and P2 give different outcomes, the author adopts the one the paper best supports, as an
#   assumption (protocol, step 3), and shows both.
# - Samples left out: rows with no regressor; windows of 2,000 ms, stepped by 1,000 ms, whose
#   peak-to-peak amplitude at any channel exceeds 150 uV (basicrap); and trials with a
#   cue-to-response time under 0.2 s or over 5 s (Methods: production; the code applies the same
#   limits to both tasks, which removes no perception trial at the probe times of SI Table 1), from
#   200 ms before the cue to 200 ms after the response. The Methods report 10.16% of samples removed
#   in production and 3.75% in perception, a check on this step.
# - Regularisation: minimise |Xb - Y|^2 + lambda |Lb|^2, L = 0.5 times the first difference. The
#   solution is (X'X + lambda L'L)^-1 X'Y (code; the Methods print lambda L, which does not follow
#   from their own minimisation). L does not difference across the borders between the three
#   components; the code zeroes only the second entry of a border row, so half of the last weight of
#   each component is itself penalised.
# - lambda per participant by 10-fold cross-validation at FCz, the lowest summed squared error over
#   folds. Methods: 0.001, 0.01, 0, 1, 10, 100, 1,000, 10,000, 100,000; the code also tries 1e6 and
#   1e7. Folds are random partitions of samples (cvpartition in the code; the Methods do not say).
#   SI Table 7: 10,000 for 18 of 20 participants in production (1,000 for 2) and for all in
#   perception.
#
# "The scaled component" is the 330 weights per channel and participant. Before the cluster test the
# code (figures_f3_sf5_sf6_sf7_rerps.m) subtracts from each its mean over the first 5% of points
# (points 1 to 16). The Methods do not mention this baseline, so the code is followed. For the maps,
# the fixed components have baselines of -200 to 0 ms (cue), -800 to -750 ms (response) and -600 to
# -550 ms (probe), also from the code.
#
# "Fixed-only" and "scaled-only" EEG (Methods, Scaling index and PCA; analysis_05_rerps.m): the
# continuous cleaned EEG minus the fitted scaled part, and minus the fitted fixed parts. Both keep
# the residual.
#
# "The cluster test" (Methods, Statistics; the same figure script): one-sample t at each point and
# channel over participants. A spatial cluster is a channel with its neighbours in FieldTrip's
# elec1010_neighb template, limited to the recorded channels. A temporal cluster is a run of points
# where every channel of the spatial cluster passes the threshold (two-sided alpha 0.001 in
# production, 0.01 in perception, 0.05 in the other tasks). Its mass is the mean over channels of
# the sum of t over the run, in absolute value. Null: 1,000 random sign flips of whole participants'
# waveforms; the largest mass per spatial cluster, or 0. The code pools the null masses of all
# spatial clusters and gives p as the fraction not below the observed mass; the Methods do not say
# whether to pool, so the code is followed. Significant when the mass exceeds 95% of the null.
# Variants to show: (i) the code sums the OBSERVED t values over the run found in the flipped data,
# where the Methods imply those of the flipped data (the Methods are followed for the main result);
# (ii) the maximum over all spatial clusters as the null.
# The clusters the Methods report are P3, CP5, CP1 (production, centre P3) and F3, Fz, FCz, C3, Cz
# (perception). The template makes the latter the neighbours of FC1, which the Methods leave out of
# the list; the code and SI Fig. 6 have FC1 as the centre, so the cluster is these five and FC1.
schema_version: 2
paper: doi:10.1073/pnas.2214638119
claims:
- id: fig1-simulation-unmixing
  statement: In simulated EEG made of a cue component, a response component and a scaled-time
    component of varying duration, the regression recovers all three, while a conventional
    event-related average obscures the scaled-time component.
  source: Figure 1C and 1D; Introduction, paragraph 7 ("As a proof of concept")
  quote: Our proposed method was successful in recovering all three components ( Fig. 1 C ), whereas
    a conventional ERP approach obscured the scaled-time component ( Fig. 1 D ).
  data: elsewhere
  where: No recorded data. A simulation, whose code is
    https://github.com/chassall/temporalscaling, simulations/simulate_eeg.m, commit
    8d7b8a4c3eadeb6776aebe0b50c8a7953b139a7a
  criterion: The simulation as in Methods, Simulations, and simulate_eeg.m ("standard"), with 50
    trials each of three intervals (1, 2 and 3 s in the code), the code's three waveforms, Gaussian
    noise of SD 0.5, and 1,000 columns for each of the cue, response and scaled regressors
    ("box" stretching), solved by least squares without a penalty (lsmr). The paper judges recovery
    by eye and gives no measure. The one fixed here is the correlation of each estimate with the
    waveform put in, over the points where that waveform is defined. Reproduced when all three
    correlations exceed 0.9 and the correlation of the true scaled waveform with the cue-locked
    average, cut from cue to response in each interval, resampled to the same length and averaged
    over intervals, is lower than that of the regression estimate. Partially reproduced when only
    the first part holds.
- id: fig2a-production-intervals
  statement: In the production task participants closely matched the target intervals of 0.8, 1.65
    and 2.5 s, producing on average 0.807, 1.634 and 2.319 s.
  source: Results, paragraph 1 ("We used our approach"); Figure 2A; SI Table 2
  quote: Feedback was provided, and participants were able to closely match the target intervals.
  statistics:
  - about: mean produced interval, short
    ci: {level: 0.95, low: 0.770, high: 0.844, unit: s}
    n: 20 participants
  - about: mean produced interval, medium
    ci: {level: 0.95, low: 1.565, high: 1.703, unit: s}
    n: 20 participants
  - about: mean produced interval, long
    ci: {level: 0.95, low: 2.239, high: 2.398, unit: s}
    n: 20 participants
  expected:
  - quantity: mean produced interval, short (tolerance is half the paper's 95% CI)
    value: 0.807
    tolerance: 0.037
    unit: s
  - quantity: mean produced interval, medium (half the 95% CI)
    value: 1.634
    tolerance: 0.069
    unit: s
  - quantity: mean produced interval, long (half the 95% CI)
    value: 2.319
    tolerance: 0.08
    unit: s
  criterion: Each participant's mean response time per target interval, then the mean over
    participants (Methods, Behavioral data), with a t-based 95% CI (figures_f2_beh.m). The Methods
    name no exclusion for this measure; the code leaves out response times under 0.2 s or over five
    times the target (analysis_02_beh.m). Readings are (a) with the code's exclusion and (b) all
    trials. Reproduced when, under one reading, all three means are within tolerance; partially
    reproduced when one or two are.
- id: fig2b-perception-judgements
  statement: In the perception task participants judged the computer-produced interval properly. The
    closer it was to the target, the more often they judged it on time, in each of the short, medium
    and long conditions.
  source: Results, paragraph 1 ("We used our approach"); Figure 2B; SI Table 3
  quote: The closer the produced interval was to the target interval, the more likely participants
    were to judge the response as “on time”.
  statistics:
  - about: percent yes, short, very early
    ci: {level: 0.95, low: 2.19, high: 13.64, unit: "%"}
    n: 20 participants
  - about: percent yes, short, early
    ci: {level: 0.95, low: 30.14, high: 47.36, unit: "%"}
    n: 20 participants
  - about: percent yes, short, on time
    ci: {level: 0.95, low: 78.22, high: 90.94, unit: "%"}
    n: 20 participants
  - about: percent yes, short, late
    ci: {level: 0.95, low: 28.57, high: 53.10, unit: "%"}
    n: 20 participants
  - about: percent yes, short, very late
    ci: {level: 0.95, low: 4.35, high: 20.65, unit: "%"}
    n: 20 participants
  - about: percent yes, medium, very early
    ci: {level: 0.95, low: 4.62, high: 17.05, unit: "%"}
    n: 20 participants
  - about: percent yes, medium, early
    ci: {level: 0.95, low: 31.55, high: 48.45, unit: "%"}
    n: 20 participants
  - about: percent yes, medium, on time
    ci: {level: 0.95, low: 60.96, high: 77.38, unit: "%"}
    n: 20 participants
  - about: percent yes, medium, late
    ci: {level: 0.95, low: 25.06, high: 41.19, unit: "%"}
    n: 20 participants
  - about: percent yes, medium, very late
    ci: {level: 0.95, low: 2.52, high: 11.23, unit: "%"}
    n: 20 participants
  - about: percent yes, long, very early
    ci: {level: 0.95, low: 5.93, high: 19.90, unit: "%"}
    n: 20 participants
  - about: percent yes, long, early
    ci: {level: 0.95, low: 27.02, high: 51.31, unit: "%"}
    n: 20 participants
  - about: percent yes, long, on time
    ci: {level: 0.95, low: 49.92, high: 65.08, unit: "%"}
    n: 20 participants
  - about: percent yes, long, late
    ci: {level: 0.95, low: 16.72, high: 29.53, unit: "%"}
    n: 20 participants
  - about: percent yes, long, very late
    ci: {level: 0.95, low: 2.98, high: 8.69, unit: "%"}
    n: 20 participants
  expected:
  - {quantity: "percent yes, short, very early (tolerances here are half the paper's 95% CI)", value: 7.92, tolerance: 5.73, unit: "%"}
  - {quantity: "percent yes, short, early", value: 38.75, tolerance: 8.61, unit: "%"}
  - {quantity: "percent yes, short, on time", value: 84.58, tolerance: 6.36, unit: "%"}
  - {quantity: "percent yes, short, late", value: 40.83, tolerance: 12.27, unit: "%"}
  - {quantity: "percent yes, short, very late", value: 12.50, tolerance: 8.15, unit: "%"}
  - {quantity: "percent yes, medium, very early", value: 10.83, tolerance: 6.22, unit: "%"}
  - {quantity: "percent yes, medium, early", value: 40.00, tolerance: 8.45, unit: "%"}
  - {quantity: "percent yes, medium, on time", value: 69.17, tolerance: 8.21, unit: "%"}
  - {quantity: "percent yes, medium, late", value: 33.13, tolerance: 8.07, unit: "%"}
  - {quantity: "percent yes, medium, very late", value: 6.88, tolerance: 4.36, unit: "%"}
  - {quantity: "percent yes, long, very early", value: 12.92, tolerance: 6.99, unit: "%"}
  - {quantity: "percent yes, long, early", value: 39.17, tolerance: 12.15, unit: "%"}
  - {quantity: "percent yes, long, on time", value: 57.50, tolerance: 7.58, unit: "%"}
  - {quantity: "percent yes, long, late", value: 23.13, tolerance: 6.41, unit: "%"}
  - {quantity: "percent yes, long, very late", value: 5.83, tolerance: 2.86, unit: "%"}
  criterion: Per participant, condition and probe time, the percentage of yes among yes and no
    judgements, then the mean over participants (Methods, Behavioral data; analysis_02_beh.m).
    Reproduced when, in each condition, the mean is highest on time, lower at early and late, and
    lowest at very early and very late, and all 15 means are within tolerance. Partially reproduced
    when the order holds in all three conditions but a mean is outside tolerance, or the order holds
    in two conditions.
- id: fig2c-prediction-reaction-times
  statement: In the prediction task participants responded quickly to targets after a rhythmic or a
    repeated cue, with mean reaction times of 0.226 to 0.229 s in all four conditions.
  source: Figure 2C and its legend; SI Table 4
  quote: participants responded quickly to targets following either a rhythmic or repeated
    (nonrhythmic) cue
  statistics:
  - about: rhythmic, short
    ci: {level: 0.95, low: 0.216, high: 0.241, unit: s}
    n: 19 participants
  - about: rhythmic, long
    ci: {level: 0.95, low: 0.215, high: 0.241, unit: s}
    n: 19 participants
  - about: repeated, short
    ci: {level: 0.95, low: 0.212, high: 0.246, unit: s}
    n: 19 participants
  - about: repeated, long
    ci: {level: 0.95, low: 0.213, high: 0.239, unit: s}
    n: 19 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h
  expected:
  - {quantity: "mean reaction time, rhythmic, short (tolerances here are half the paper's 95% CI)", value: 0.228, tolerance: 0.013, unit: s}
  - {quantity: "mean reaction time, rhythmic, long", value: 0.228, tolerance: 0.013, unit: s}
  - {quantity: "mean reaction time, repeated, short", value: 0.229, tolerance: 0.017, unit: s}
  - {quantity: "mean reaction time, repeated, long", value: 0.226, tolerance: 0.013, unit: s}
- id: fig2d-decision-time
  statement: In the decision-making task participants took 763 ms on average to respond.
  source: Methods, Decision-Making Task; Figure 2D
  quote: This was not an interval timing task, and on average, participants took 763 ms, 95% CI [713,
    813], to respond.
  statistics:
  - ci: {level: 0.95, low: 713, high: 813, unit: ms}
    n: 18 participants
  data: elsewhere
  where: OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2
  expected:
    quantity: mean decision time (tolerance is half the paper's 95% CI)
    value: 763
    tolerance: 50
    unit: ms
- id: sifig3-erp-ramping
  statement: The conventional ERPs of the production and perception tasks show ramping activity
    during the delay that differs between the short, medium and long intervals.
  source: SI Fig. 3a and 3b; Discussion, paragraph 2
  quote: one signal of interest has been a ramping frontal–central signal called the CNV, which we
    observed in our conventional ERP analysis ( SI Appendix , Fig. 3 )
  criterion: Cue-locked averages at FCz per task and condition, from the cleaned EEG, epochs from
    -200 ms to the target time (0.8, 1.65 or 2.5 s), baseline -200 to 0 ms (Methods, ERPs). Trials
    are dropped for a sample-to-sample change over 50 uV or a range over 150 uV (Methods); the code
    uses other limits (make_erp.m defaults, 100 uV and 40 uV), shown as a variant. The paper names
    no test, and no window, for the difference. What SI Fig. 3 shows is a slow negativity that is
    deeper for the short interval at the same time after the cue. Readings of the window, within the
    time all three intervals share, are (a) 500 to 800 ms and (b) 300 to 800 ms. Reproduced when,
    in both tasks and under both readings, the grand-average voltage is negative in all three
    conditions and more negative for short than for medium and for long. Partially reproduced when
    this holds in one task. Paired t tests of short against long are given, as a variant only.
- id: sifig3c-prediction-erp-ramping
  statement: The conventional ERPs of the prediction task show ramping activity during the delay that
    differs between the short and long intervals.
  source: SI Fig. 3c and its legend
  inferred: Read from SI Fig. 3c and its legend, which names the prediction task; the main text
    states the finding for the conventional ERP analysis as a whole.
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h
  criterion: Cue-locked averages at FCz for the short (700 ms) and long (1,300 ms) intervals,
    baseline -200 to 0 ms, artifact limits as in Methods, ERPs. The paper names no test or window.
    Within the time both intervals share, the windows run are (a) 500 to 700 ms and (b) 300 to
    700 ms. Reproduced when, under both, the grand-average voltage is more negative for short than
    for long and, in (a), negative for both.
- id: fig3a-scaled-component-production
  statement: In the production task the scaled-time component differs significantly from zero, as a
    negative deflection, in a cluster spanning 36 to 87% of the interval.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3A; Methods, Statistics (cluster P3, CP5,
    CP1)
  quote: The differences were driven by clusters spanning 36–87% in the production task ( P < 0.001)
  statistics:
  - test: cluster-based permutation test
    p: 0.001
    p_relation: "<"
    corrected: cluster-based
    n: 20 participants
  expected:
  - {quantity: start of the cluster, value: 36, tolerance: 3.6, unit: "% of the interval"}
  - {quantity: end of the cluster, value: 87, tolerance: 8.7, unit: "% of the interval"}
  criterion: The GLM for production and the cluster test at alpha 0.001 on the scaled component (both
    in the header, from Methods and code). Judged on the largest temporal cluster of P3, CP5 and
    CP1, the one the Methods report. Reproduced when it is significant (mass above 95% of the null),
    its mean is negative, and its start and end are within tolerance. Partially reproduced when it
    is significant and negative with a different extent, or when only another spatial cluster
    qualifies. The spatial cluster with the largest mass is reported as well, and the extent at
    alpha 0.05, which the Methods say gives longer windows.
- id: fig3b-scaled-component-perception
  statement: In the perception task the scaled-time component differs significantly from zero, as a
    negative deflection, in a cluster spanning 42 to 100% of the interval.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3B; Methods, Statistics (cluster F3, Fz,
    FCz, C3, Cz)
  quote: The differences were driven by clusters spanning ... 42–100% in the perception task ( P <
    0.001)
  statistics:
  - test: cluster-based permutation test
    p: 0.001
    p_relation: "<"
    corrected: cluster-based
    n: 20 participants
  expected:
  - {quantity: start of the cluster, value: 42, tolerance: 4.2, unit: "% of the interval"}
  - {quantity: end of the cluster, value: 100, tolerance: 10, unit: "% of the interval"}
  criterion: The GLM for perception, under both readings of the scaled regressor (P1, cue to probe,
    Methods; P2, cue to target time and cut at the probe, code), and the cluster test at alpha 0.01
    on the scaled component (header). Judged on the largest temporal cluster of FC1 with F3, Fz,
    FCz, C3 and Cz. Reproduced when it is significant (mass above 95% of the null), its mean is
    negative, and its start and end are within tolerance. Partially reproduced when it is
    significant and negative with a different extent, or when only another spatial cluster
    qualifies. The spatial cluster with the largest mass is reported as well.
- id: fig3c-scaled-component-prediction
  statement: In the prediction task the scaled-time component differs significantly from zero, as a
    negative deflection, in a cluster spanning 18 to 27% of the interval.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3C; Methods, Statistics (cluster FC1,
    FCz, FC2, C1, C2, CP1, CPz, CP2)
  quote: The differences were driven by clusters spanning ... 18–27% in the prediction task ( P =
    0.004)
  statistics:
  - test: cluster-based permutation test
    p: 0.004
    corrected: cluster-based
    n: 19 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h
  expected:
  - {quantity: start of the cluster, value: 18, tolerance: 1.8, unit: "% of the interval"}
  - {quantity: end of the cluster, value: 27, tolerance: 2.7, unit: "% of the interval"}
  criterion: The GLM of Methods, Regression ERPs, with cue and target components and 200 scaled
    points, on valid rhythmic and repeated trials; the cluster test at alpha 0.05. The code centres
    the cluster on Cz (figures_f3_sf5_sf6_sf7_rerps.m). Reproduced when it is significant and
    negative with start and end within tolerance; partially reproduced when significant and negative
    with a different extent.
- id: fig3d-scaled-component-decision
  statement: In the decision-making task the scaled-time component differs significantly from zero,
    as a negative deflection, in a cluster spanning 36 to 55% of the interval.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3D; Methods, Statistics (cluster Cz, FC1,
    FCz, FC2, C1, C2, CP1, CPz, CP2)
  quote: The differences were driven by clusters spanning ... 36–55% in the decision-making task ( P
    < 0.001)
  statistics:
  - test: cluster-based permutation test
    p: 0.001
    p_relation: "<"
    corrected: cluster-based
    n: 18 participants
  data: elsewhere
  where: OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2
  expected:
  - {quantity: start of the cluster, value: 36, tolerance: 3.6, unit: "% of the interval"}
  - {quantity: end of the cluster, value: 55, tolerance: 5.5, unit: "% of the interval"}
  criterion: The GLM of Methods, Regression ERPs, with cue and decision components and 153 scaled
    points, on the preprocessed EEG re-referenced to TP7 and TP8 and low-passed at 20 Hz (Methods,
    EEG preprocessing); the cluster test at alpha 0.05, cluster centred on Cz. Reproduced when it is
    significant and negative with start and end within tolerance; partially reproduced when
    significant and negative with a different extent.
- id: fig3ab-scaled-negative-central
  statement: The scaled-time components of the production and perception tasks share a negative
    polarity and a central scalp distribution.
  source: Results, paragraph 3 ("In all four tasks"); Figure 3A and 3B, right column
  quote: The observed scaled-time components shared a common polarity (negative) and scalp
    distribution (central).
  depends_on:
  - fig3a-scaled-component-production
  - fig3b-scaled-component-perception
  criterion: The map of a task is the mean over participants of the scaled component (header, with
    its baseline) at each channel, averaged over the significant window, as in the legend of Figure
    3. If a window differs from the paper's, the paper's (36 to 87%, 42 to 100%) is run as well. The
    paper gives no measure of "central". The one fixed here is that the most negative channel is one
    of F3, Fz, FC1, FCz, FC2, C3, Cz, C4, CP5, CP1, CPz, CP2 or P3, which are the channels of the
    clusters the Methods name for the two tasks and the central ones between them. Reproduced when,
    in both tasks, the voltage at Cz is negative and the most negative channel is in that set.
    Partially reproduced when this holds in one task, or when only the polarity holds. Perception is
    run under P1 and P2 (header).
- id: fig3ab-topographies-distinct
  statement: In the production and perception tasks the scaled-time component has a scalp topography
    distinct from those of the fixed-time components.
  source: Legend of Figure 3; Results, paragraph 3
  quote: Scaled-time components were consistently observed across all four paradigms, with distinct
    scalp topographies from fixed-time components.
  depends_on:
  - fig3a-scaled-component-production
  - fig3b-scaled-component-perception
  criterion: The paper judges the maps by eye and gives no measure. Maps are grand means over the
    windows of the figure, taken from figures_f3_sf5_sf6_sf7_rerps.m, which are production cue 84 to
    124 ms and response 0 to 40 ms, perception cue and probe 84 to 124 ms, and for the scaled
    component the significant windows. Baselines as in the header. The measure is open, and two are
    run. (a) The spatial correlation over the 32 channels of a task's scaled map with each of its
    fixed maps is lower than the correlation between the scaled maps of the two tasks. (b) The
    channel of largest absolute voltage of the scaled map differs from that of each fixed map.
    Reproduced when both hold for all four fixed maps; partially reproduced when they hold for some.
    Perception is run under P1 and P2 (header).
- id: fig3-model-fit-production
  statement: In the production task a model with a scaled-time component fits the EEG better than a
    model with fixed-time components only.
  source: Results, paragraph 3 ("In all four tasks"); SI Table 8
  quote: For each task, including a scaled-time component improved model fit compared with a model with
    fixed-time components only ... t (19) = −3.97, P < 0.001, Cohen’s d = −0.89
  statistics:
  - about: error of the full model minus that of the fixed-only model
    test: t test (one sample on the paired differences, as in the code)
    statistic: t(19) = -3.97, Cohen's d = -0.89
    p: 0.001
    p_relation: "<"
    n: 20 participants
  - about: error of the full model, in 1e7 uV^2
    ci: {level: 0.95, low: 1.1631, high: 2.2380}
    n: 20 participants
  - about: error of the fixed-only model, in 1e7 uV^2
    ci: {level: 0.95, low: 1.1697, high: 2.2478}
    n: 20 participants
  criterion: For each participant, the squared error of the GLM and of a model with the cue and
    response components alone, fitted to the same samples with the same lambda
    (analysis_05_rerps.m), counted only where a fixed regressor is active (Methods, Regression
    ERPs, last paragraph), averaged over the 32 channels (figures_f3_sf5_sf6_sf7_rerps.m). A
    two-sided t test of the differences, full minus fixed-only. The error can be read as (a) the
    mean over samples, as the Methods and SI Table 8 name it, or (b) the sum over samples, as the
    code computes it and as the size of the values in SI Table 8 (1.7005 and 1.7088 times 1e7 uV^2)
    implies. Reproduced when t is negative with p < 0.05 under both; when only one gives this, both
    are shown and (b), which gave the printed values, decides. Under (b) the two errors are compared
    with SI Table 8, and t and d with the values above. The error is on the data used for the fit,
    as in the code.
- id: fig3-model-fit-perception
  statement: In the perception task a model with a scaled-time component fits the EEG better than a
    model with fixed-time components only.
  source: Results, paragraph 3 ("In all four tasks"); SI Table 8
  quote: For each task, including a scaled-time component improved model fit compared with a model with
    fixed-time components only ... t (19) = −5.09, P < 0.001, Cohen’s d = −1.14
  statistics:
  - about: error of the full model minus that of the fixed-only model
    test: t test (one sample on the paired differences, as in the code)
    statistic: t(19) = -5.09, Cohen's d = -1.14
    p: 0.001
    p_relation: "<"
    n: 20 participants
  - about: error of the full model, in 1e7 uV^2
    ci: {level: 0.95, low: 1.3233, high: 2.5116}
    n: 20 participants
  - about: error of the fixed-only model, in 1e7 uV^2
    ci: {level: 0.95, low: 1.3286, high: 2.5209}
    n: 20 participants
  criterion: As for fig3-model-fit-production, with the cue and probe components, and the scaled
    regressor under both P1 and P2 (header). SI Table 8 gives 1.9175 (full) and 1.9247 (fixed-only)
    times 1e7 uV^2. Reproduced when t is negative with p < 0.05 for both readings of the error; when
    only one gives this, both are shown and the summed error, which gave the printed values,
    decides.
- id: fig3-model-fit-prediction
  statement: In the prediction task a model with a scaled-time component fits the EEG better than a
    model with fixed-time components only.
  source: Results, paragraph 3 ("In all four tasks"); SI Table 8
  quote: For each task, including a scaled-time component improved model fit compared with a model with
    fixed-time components only ... t (18) = −4.90, P < 0.001, Cohen’s d = −1.12
  statistics:
  - test: t test (one sample on the paired differences, as in the code)
    statistic: t(18) = -4.90, Cohen's d = -1.12
    p: 0.001
    p_relation: "<"
    n: 19 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h
  criterion: As for fig3-model-fit-production, with the cue and target components and 200 scaled
    points (Methods, Regression ERPs). Reproduced when t is negative with p < 0.05.
- id: fig3-model-fit-decision
  statement: In the decision-making task a model with a scaled-time component fits the EEG better than
    a model with fixed-time components only.
  source: Results, paragraph 3 ("In all four tasks"); SI Table 8
  quote: For each task, including a scaled-time component improved model fit compared with a model with
    fixed-time components only ... t (17) = −7.77, P < 0.001, Cohen’s d = −1.83
  statistics:
  - test: t test (one sample on the paired differences, as in the code)
    statistic: t(17) = -7.77, Cohen's d = -1.83
    p: 0.001
    p_relation: "<"
    n: 18 participants
  data: elsewhere
  where: OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2
  criterion: As for fig3-model-fit-production, with the cue and decision components and 153 scaled
    points (Methods, Regression ERPs). Reproduced when t is negative with p < 0.05.
- id: sifig5-6-single-subject
  statement: In many participants the scaled-time component of the production and perception tasks is
    visible at the single-subject level.
  source: Results, paragraph 3, last sentence; SI Figs. 5 and 6
  quote: In many cases, scaled-time components were reliably observed at the single-subject level ( SI
    Appendix , Figs. 5–8 ).
  depends_on:
  - fig3a-scaled-component-production
  - fig3b-scaled-component-perception
  criterion: The paper shows every participant's waveform and gives no test or count. The measure
    fixed here is each participant's mean scaled component (baseline as in the header) over the
    paper's significant window, at the channel SI Figs. 5 and 6 plot (P3 over 36 to 87% in
    production, FC1 over 42 to 100% in perception). "Many" is read as more than half. Reproduced
    when the mean is negative in more than half of the 20 participants in each task; partially
    reproduced when in one task only. This tests the direction, not the reliability within a
    participant, for which the paper gives no measure. The counts are reported. Perception is run
    under P1 and P2 (header).
- id: fig3-preprobe-fixed-vs-scaled
  statement: Just before the response in the production task the activity is a ramping fixed-time
    component with little scaled contribution, while just before the probe in the perception task
    there is almost no fixed-time activity but a robust scaled-time component.
  source: Discussion, paragraph 4 ("Although our approach makes no assumptions"); Figure 3A and 3B
  quote: activity immediately preceding the response depended on a ramping, fixed-time, motor-related
    component, with little contribution from a scaled component ... In contrast, preprobe activity in
    the temporal perception task showed almost no fixed-time activity but a robust scaled-time
    component ( Fig. 3 B ).
  depends_on:
  - fig3a-scaled-component-production
  - fig3b-scaled-component-perception
  criterion: The paper reads this from Figure 3 and gives no test or window. Scaled part, from the
    cluster test, the significant cluster includes the last point of the interval in perception and
    does not in production (the paper's clusters end at 100% and 87%). Fixed part, the mean of the
    response- or probe-locked component at FCz, the channel of the figure script, with the script's
    baselines (header), before the event. The window is open, and (a) -200 to 0 ms and (b) -100 to
    0 ms are run. The fixed part holds when, under both, the grand mean is negative in production
    and its absolute value is larger in production than in perception by a paired t test over
    participants at p < 0.05. Reproduced when both parts hold, partially reproduced when one does.
    Perception is run under P1 and P2 (header).
- id: fig4a-scaling-index-production
  statement: In the production task the scaling index is higher for the scaled-only than for the
    fixed-only data.
  source: Results, paragraph 4 ("To further validate our method"); Figure 4
  quote: In all four tasks, the scaling index for the scaled component exceeded the scaling index for
    the fixed component ... t (19) = 2.95, P = 0.008, Cohen’s d = 0.66
  statistics:
  - about: scaling index, scaled-only against fixed-only
    test: paired-samples t test
    statistic: t(19) = 2.95, Cohen's d = 0.66
    p: 0.008
    n: 20 participants
  criterion: Fixed-only and scaled-only EEG from the production GLM (header). Epochs from cue to
    response, each resampled to 500 samples, the longest interval of 2.5 s (Methods, Scaling index;
    analysis_08_sf.m, imresize with its default bicubic kernel), averaged by condition. The scaling
    index is the coefficient of determination for predicting the long waveform from the short one
    and from the medium one, the two averaged (Methods; figures_f4_scalefactors.m). The Methods do
    not give the channel, the baseline or the trial rejection; the code uses Cz, removes the mean of
    the whole stretched epoch, and drops epochs with a range or absolute value over 150 uV, a step
    over 40 uV or a flat channel, and is followed. The formula is open, since the code's function
    (myrsquare) is not in the repository. Readings are (a) 1 - SSE/SST with the shorter condition's
    waveform itself as the prediction, which can be negative, and (b) the squared Pearson
    correlation, which is what a regression on the shorter waveform gives. A two-sided paired t test
    over participants. Reproduced when scaled-only exceeds fixed-only with p < 0.05 under both
    readings of the formula. t and d are compared with the values above under each.
- id: fig4b-scaling-index-perception
  statement: In the perception task the scaling index is higher for the scaled-only than for the
    fixed-only data.
  source: Results, paragraph 4 ("To further validate our method"); Figure 4
  quote: In all four tasks, the scaling index for the scaled component exceeded the scaling index for
    the fixed component ... t (19) = 2.63, P = 0.017, Cohen’s d = 0.59
  statistics:
  - about: scaling index, scaled-only against fixed-only
    test: paired-samples t test
    statistic: t(19) = 2.63, Cohen's d = 0.59
    p: 0.017
    n: 20 participants
  criterion: As for fig4a-scaling-index-production, with epochs from cue to probe over all five probe
    times (analysis_08_sf.m), under readings (a) and (b) of the formula and under both P1 and P2 for
    the GLM that gives the fixed-only and scaled-only EEG (header). Reproduced when scaled-only
    exceeds fixed-only with p < 0.05 under all of them.
- id: fig4c-scaling-index-prediction
  statement: In the prediction task the scaling index is higher for the scaled-only than for the
    fixed-only data.
  source: Results, paragraph 4 ("To further validate our method"); Figure 4
  quote: In all four tasks, the scaling index for the scaled component exceeded the scaling index for
    the fixed component ... t (18) =5.45, P < 0.001, Cohen’s d = 1.27
  statistics:
  - about: scaling index, scaled-only against fixed-only
    test: paired-samples t test
    statistic: t(18) = 5.45, Cohen's d = 1.27
    p: 0.001
    p_relation: "<"
    n: 19 participants
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h
  criterion: As for fig4a-scaling-index-production, with epochs from cue to target resampled to the
    long interval (1,300 ms), the long waveform predicted from the short one, at FCz
    (task3_prediction/analysis_04_sf.m), under both readings of the formula. Reproduced when
    scaled-only exceeds fixed-only with p < 0.05 under both.
- id: fig4d-scaling-index-decision
  statement: In the decision-making task the scaling index is higher for the scaled-only than for the
    fixed-only data.
  source: Results, paragraph 4 ("To further validate our method"); Figure 4
  quote: In all four tasks, the scaling index for the scaled component exceeded the scaling index for
    the fixed component ... t (17) = 5.45, P < 0.001, Cohen’s d = 1.29
  statistics:
  - about: scaling index, scaled-only against fixed-only
    test: paired-samples t test
    statistic: t(17) = 5.45, Cohen's d = 1.29
    p: 0.001
    p_relation: "<"
    n: 18 participants
  data: elsewhere
  where: OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2
  criterion: As for fig4a-scaling-index-production, with early and late decisions by a median split
    and epochs resampled to the mean duration of the late ones (Methods, ERPs and Scaling index), at
    C1 (the code), under both readings of the formula. The code instead splits at 0.765 s and
    resamples to 0.765 s (task4_dm/analysis_04_sf_and_beh.m), shown as a variant. Reproduced when
    scaled-only exceeds fixed-only with p < 0.05 under both readings.
- id: fig4-original-is-mixture
  statement: In the production and perception tasks the scaling index of the original EEG lies between
    those of the fixed-only and scaled-only EEG, as a mixture of the two would.
  source: Methods, Scaling index, last sentences; Figure 4
  quote: Interestingly, the scaling index of the original signal appeared to be a mixture of the
    scaling indices of the fixed-only and scaled-only signals in all tasks except for the temporal
    prediction task ( Fig. 4 ).
  depends_on:
  - fig4a-scaling-index-production
  - fig4b-scaling-index-perception
  criterion: The paper reads this from Figure 4 and gives no test. With the scaling index of
    fig4a-scaling-index-production and fig4b-scaling-index-perception computed also on the cleaned
    EEG ("original"), the mean over participants of the original index lies between the fixed-only
    and the scaled-only means. Reproduced when this holds in both tasks, partially reproduced when
    in one. Run under both readings of the formula and, for perception, P1 and P2 (header). The
    exception, the prediction task, is not in this dataset and is not part of the outcome.
- id: fig5-pc1-pc2-shapes
  statement: In the scaled-only EEG of the production task, the first principal component has the shape
    of the scaled-time component and the second that of its temporal derivative, in each of the three
    intervals.
  source: Results, paragraph 5 ("We then examined"); SI Fig. 4, top row
  quote: This consistently revealed a first principal component that matched the shape of the
    scaled-time component and a second principal component that matched its temporal derivative.
  criterion: The PCA of fig5d-pc2-response-time (its data, bins, signs and readings of the
    electrodes). Loadings are averaged over participants and smoothed with a 25-point moving mean
    (Methods, PCA). The paper gives no measure of "matched". The one fixed here compares absolute
    correlations over the epoch. PC1 must correlate more with the scaled-time waveform than with its
    first derivative, and PC2 more with the derivative than with the waveform. The waveform is the
    grand mean of the scaled-only EEG of the condition over the same electrodes and epoch, smoothed
    in the same way before and after differencing; the GLM's scaled component resampled to the target
    interval is a second reading. Reproduced when both parts hold in all three intervals under every
    reading, partially reproduced when they hold in some, or only for PC1.
- id: sitable5-pca-variance-production
  statement: In the production task the first principal component explains about 89% of the variance
    and the second 4 to 5%, in each of the three intervals.
  source: SI Table 5, rows 1 to 3; Methods, PCA
  inferred: Numbers from SI Table 5; the main text only refers to the table.
  statistics:
  - {about: "PC1, short", ci: {level: 0.95, low: 85.63, high: 92.77, unit: "%"}, n: 20 participants}
  - {about: "PC2, short", ci: {level: 0.95, low: 3.05, high: 6.02, unit: "%"}, n: 20 participants}
  - {about: "PC1, medium", ci: {level: 0.95, low: 85.28, high: 92.39, unit: "%"}, n: 20 participants}
  - {about: "PC2, medium", ci: {level: 0.95, low: 3.21, high: 6.84, unit: "%"}, n: 20 participants}
  - {about: "PC1, long", ci: {level: 0.95, low: 86.55, high: 92.80, unit: "%"}, n: 20 participants}
  - {about: "PC2, long", ci: {level: 0.95, low: 2.91, high: 5.55, unit: "%"}, n: 20 participants}
  expected:
  - {quantity: "variance explained by PC1, short (tolerances here are half the paper's 95% CI)", value: 89.20, tolerance: 3.57, unit: "%"}
  - {quantity: "variance explained by PC2, short", value: 4.54, tolerance: 1.49, unit: "%"}
  - {quantity: "variance explained by PC1, medium", value: 88.84, tolerance: 3.56, unit: "%"}
  - {quantity: "variance explained by PC2, medium", value: 5.03, tolerance: 1.82, unit: "%"}
  - {quantity: "variance explained by PC1, long", value: 89.68, tolerance: 3.13, unit: "%"}
  - {quantity: "variance explained by PC2, long", value: 4.23, tolerance: 1.32, unit: "%"}
  criterion: The mean over participants of the variance explained in the PCA of
    fig5d-pc2-response-time. The number depends on how many electrodes enter the PCA, where the
    paper gives more than one account (readings a to c there). Reproduced when all six values are
    within tolerance under one of them, partially reproduced when the three PC1 values are.
- id: sifig4-pc2-shifts-latency
  statement: In the production task, adding the second principal component to the first moves the peak
    of the scaled-time activity earlier and subtracting it moves the peak later.
  source: SI Fig. 4, bottom row; Results, paragraph 5
  quote: Crucially, adding or subtracting the second principal component captures variation in the
    latency of the scaled-time component ( SI Appendix , Fig. 4 ).
  depends_on:
  - fig5-pc1-pc2-shapes
  criterion: From the PCA of fig5d-pc2-response-time, the mean PC1 projection plus a multiple of the
    mean PC2 loading, both smoothed with a 25-point moving mean (Methods, PCA;
    analysis_06_pca.m). The multiples are the average minimum and maximum PC2 score of each
    interval, computed here, and also the paper's own ranges (-21 to 15 short, -41 to 38 medium, -40
    to 55 long). The peak is the time of the minimum, as in the code. The direction rests on the
    code's sign rule for PC2. Reproduced when, in all three intervals, the peak is earlier with the
    maximum score added than for PC1 alone, and with the minimum score added it is later than for
    PC1 alone, or no earlier when the PC1 peak is already at the end of the epoch. Partially
    reproduced when this holds in one or two intervals. Run under the readings of the electrodes
    given there.
- id: fig5d-pc2-response-time
  statement: In the production task the PC2 score of the scaled-only EEG depends on the response time.
    It is highest for early and lowest for late responses, so the scaled-time component peaks earlier
    when the response is faster.
  source: Results, paragraph 5; Figure 5D; SI Table 6
  quote: Across response time quantiles, we found that PC2 scores ( SI Appendix , Table 6 ) were
    significantly related to response times ( Fig. 5 D ) ( F (2,38) = 6.18, P = 0.005, η p 2 = 0.25,
    η g 2 = 0.19). This implies that the earlier in time that the scaled-time component peaked, the
    faster the subject would respond on that trial.
  statistics:
  - about: PC2 score by response-time bin
    test: repeated-measures ANOVA
    statistic: F(2,38) = 6.18, partial eta squared 0.25, generalized eta squared 0.19
    p: 0.005
    n: 20 participants
  - about: mean PC2 score, early
    ci: {level: 0.95, low: 1.24, high: 21.87}
    n: 20 participants
  - about: mean PC2 score, on time
    ci: {level: 0.95, low: -8.65, high: 6.53}
    n: 20 participants
  - about: mean PC2 score, late
    ci: {level: 0.95, low: -21.50, high: -1.51}
    n: 20 participants
  criterion: Scaled-only EEG from the production GLM (header). Epochs from the cue to the target time
    (0.8, 1.65 or 2.5 s), whatever the response time; per participant and interval, trials in three
    equal bins of response time (early, on time, late), averaged per electrode; one PCA per
    participant and interval on the electrode-by-bin averages; PC2 scores averaged over the three
    intervals for each bin; a repeated-measures ANOVA over the bins (all Methods, PCA). From
    analysis_06_pca.m, as the Methods are silent, a baseline of 0 to 80 ms after the cue; trials with
    a response time under 0.2 s or over 5 s, a range or absolute value over 150 uV, a step over 40
    uV or a flat channel are dropped before binning; the PCA is not centred; PC1 is flipped to a
    negative mean loading, and PC2 is flipped when the mean loading of its first half exceeds that of
    the whole; p is not corrected for sphericity. The electrodes are open, as the paper contradicts
    itself. Readings are (a) FC1, FCz, FC2, Cz, CP1, CPz and CP2 in the PCA, with scores averaged
    over them (Methods, PCA); (b) P3, CP5 and CP1 in the PCA, with scores averaged over them (SI Fig.
    4 legend); (c) all 32 channels in the PCA, with the scores of P3 used (the code). Reproduced when
    the bin effect has p < 0.05 and the mean score falls from early to on time to late under all
    three. The means are compared with SI Table 6 (11.56, -1.06 and -11.50) and F with the value
    above, under each.
- id: fig5e-pc2-decision-time
  statement: The relation between PC2 score and response time is replicated in the decision-making
    task.
  source: Results, paragraph 5, last sentence; Figure 5E; SI Table 6
  quote: This result was replicated in the decision-making task ( F (2,34) = 4.18, P = 0.02, η p 2 =
    0.20, η g 2 = 0.18) ( Fig. 5 E ).
  statistics:
  - about: PC2 score by response-time bin
    test: repeated-measures ANOVA
    statistic: F(2,34) = 4.18, partial eta squared 0.20, generalized eta squared 0.18
    p: 0.02
    n: 18 participants
  - about: mean PC2 score, early
    ci: {level: 0.95, low: 2.70, high: 12.41}
    n: 18 participants
  - about: mean PC2 score, on time
    ci: {level: 0.95, low: -0.24, high: 4.97}
    n: 18 participants
  - about: mean PC2 score, late
    ci: {level: 0.95, low: -7.70, high: 3.10}
    n: 18 participants
  data: elsewhere
  where: OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2
  criterion: As for fig5d-pc2-response-time, on scaled-only EEG epochs of 0 to 800 ms from the cue,
    with one PCA per participant and no baseline (task4_dm/analysis_02_dm_pca.m). Readings of the
    electrodes are (a) the 18 central ones listed in Methods, PCA, last paragraph, with scores
    averaged over them, and (b) all channels in the PCA, with the scores of Cz used (the code).
    Reproduced when the bin effect has p < 0.05 and the mean score falls from early to late under
    both. SI Table 6 gives 7.55, 2.36 and -2.30.
- id: sitable5-pca-variance-decision
  statement: In the decision-making task the first two principal components explain about 79% and 10%
    of the variance.
  source: SI Table 5, row 4
  inferred: Numbers from SI Table 5; the main text only refers to the table.
  statistics:
  - {about: PC1, ci: {level: 0.95, low: 74.06, high: 83.11, unit: "%"}, n: 18 participants}
  - {about: PC2, ci: {level: 0.95, low: 7.89, high: 11.69, unit: "%"}, n: 18 participants}
  data: elsewhere
  where: OpenNeuro ds002734 version 1.0.2, doi:10.18112/openneuro.ds002734.v1.0.2
  expected:
  - {quantity: variance explained by PC1 (tolerance is half the paper's 95% CI), value: 78.58, tolerance: 4.53, unit: "%"}
  - {quantity: variance explained by PC2 (half the 95% CI), value: 9.79, tolerance: 1.90, unit: "%"}
  criterion: The mean over participants of the variance explained in the PCA of
    fig5e-pc2-decision-time. Reproduced when both values are within tolerance under one of its two
    readings of the electrodes.
- id: sifig9-vif-low
  statement: In the production and perception tasks the variance inflation factor of the regressors is
    below 10 at nearly all points other than the start and end of the interval.
  source: Methods, Regression ERPs, paragraph 2; SI Fig. 9, rows 1 and 2
  quote: As a result, the VIF was low (<10) at nearly all points other than the start/end ( SI Appendix
    , Fig. 9 ).
  criterion: The VIF of every column of the design matrix of the GLM (header), before any sample is
    removed (figures_sf9_VIF.m), as the diagonal of the inverse of the correlation matrix of the
    columns (uf_vif, in simulations/uf_vif.m), averaged over participants. "Nearly all" is read here
    as at least 95% of the columns, a bound the paper does not give. Reproduced when, in both tasks,
    at least 95% of columns have a mean VIF below 10 and any others lie within 5% of the start or end
    of the interval. Partially reproduced when this holds in one task. Perception is run under P1
    and P2 (header).
- id: sifig9-vif-high-prediction
  statement: In the prediction task the variance inflation factor exceeds 10, unlike in the other
    tasks.
  source: Methods, Regression ERPs, paragraph 2; SI Fig. 9, row 3
  quote: This was true in all tasks except for the temporal prediction task (VIFs > 10)
  data: elsewhere
  where: Dryad doi:10.5061/dryad.5vb8h
  criterion: VIF as in sifig9-vif-low, on the design matrix of the prediction task. The paper does not
    say at which points it exceeds 10; SI Fig. 9 shows it over most of the delay. Reproduced when the
    mean VIF is above 10 for more than half of the scaled regressors.
EOF
cat paper/*.txt > /dev/null
python tools/claims_check.py claims/hassall-2022.yaml paper/*.txt | grep -v "VALUE NOT FOUND"
sed 's/^\s*$//' $TMPDIR/si/si.txt > $TMPDIR/si/s.txt
python tools/claims_check.py claims/hassall-2022.yaml paper/*.txt $TMPDIR/si/s.txt
grep -nE "—|–" claims/hassall-2022.yaml | head; grep -niw rather claims/hassall-2022.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/hassall-2022.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')],sum(c.get('data')=='elsewhere' for c in d))
ids={c['id'] for c in d}; print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short | head; grep -n "author" paper/*.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i '1,2c\# Claims for Hassall et al. (2022), PNAS, "Temporal scaling of human scalp-recorded\n# potentials", doi:10.1073/pnas.2214638119, on OpenNeuro ds004200.' claims/hassall-2022.yaml
sed -i 's/ICA (runica, extended Infomax or not is the function.s default) on/ICA (runica with its default options) on/' claims/hassall-2022.yaml
head -5 claims/hassall-2022.yaml; grep -n "runica with" claims/hassall-2022.yaml
python tools/claims_check.py claims/hassall-2022.yaml paper/*.txt $TMPDIR/si/s.txt
python tools/claims_check.py claims/hassall-2022.yaml paper/*.txt | grep -c "QUOTE\|SCHEMA"
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/hassall-2022.yaml` is written with 32 claims. It passes the schema, and all 29 quotes are found word for word in the main text.

**Text read**
- **Article:** the published version from PubMed Central (PMC9618087), with main text, legends and Methods.
- **Supplement:** the SI Appendix (Tables 1 to 8, Figs. 1 to 9). It exists only as a PDF, so I extracted its text and viewed the pages I needed.
- **Code:** `chassall/temporalscaling` at commit `8d7b8a4`.

**Checker result:** run on the main text alone, `claims_check.py` exits non-zero with 78 "VALUE NOT FOUND (confirm by reading)" lines. These are confidence bounds from the supplement's tables. With the extracted supplement text added, it reports 0 problems.

**Claims**

| | Count |
|---|---|
| Total | 32 |
| With quotes | 29 |
| Marked `inferred` | 3 |
| With statistics | 20 |
| With criteria | 30 |
| With expected values | 10 |
| Testable on ds004200 (production and perception tasks) | 19 |
| `data: elsewhere` (prediction, decision making, simulation) | 13 |

The two claims without a criterion are settled by their expected values.

**Details left open, with the readings named**
- **Perception scaled regressor:** the Methods run it from cue to probe. The code runs it from cue to target time, cut off at the probe, and SI Fig. 9 fits the code. Both are run, with the Methods as the main result.
- **Scaling index formula:** the code's function `myrsquare` is not in the repository. The readings are 1 − SSE/SST or squared correlation.
- **PCA electrodes:** three accounts conflict:
  - seven midfrontal channels (Methods)
  - P3, CP5 and CP1 (SI Fig. 4)
  - all 32 channels, scored at P3 (code)
- **Model error:** it is called a mean, but the code sums it, and the printed values fit a sum. Both are run.
- **Production intervals:** computed with or without the code's response-time exclusion.
- **Time windows:** the ERP ramping and pre-event activity claims have two windows each.
- **Findings the paper judges by eye or without a measure:** I fixed measures or bounds for these and labelled them as not from the paper:
  - simulation recovery
  - "central" and "distinct" topographies
  - matching component shapes
  - "many" participants
  - "nearly all" variance inflation points

**Missing or inconsistent in the paper**
- The main figures were not supplied, only their legends. Figure 4 might have settled the scaling index formula.
- The reported demographics (mean age 23.40, five male, two left-handed) match only sub-01 to sub-10 in the code's participant table. It lists sub-11 to sub-20 as aged 39 to 77. This is noted in the file's header.

## End of run

37 turns, 6 minutes, $2.72 at API prices, result: success.
