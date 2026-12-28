# johnson-2017 · author-revise-1 · run 47984484672

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/johnson-2017/verifier-1-report.md; ls entries/johnson-2017; ls questions | head
```

```
Tue Dec  8 04:19:33 UTC 2026
**Verifier report, round 1: Johnson et al. 2017 on CRCNS pfc-5**

The claims file has 22 claims and the notebook tests all 22, marking none as blocked. I checked the helper functions on synthetic data with numpy and scipy only, in a scratch environment. The archive listing (S3 `pfc-5/live/`) matches the notebook's file list.

### A. Outcomes

| claim | outcome | reason |
|---|---|---|
| cohort-and-trials | reproduced | Cell 11: 14 patients and 20 controls; under coding A with all kept trials, 187.3 trials per subject, lesioned hemifield 94.4 ± 21.1 [55–119], intact 93.0 ± 22.1 [51–120]. This matches the paper exactly. |
| demographics-matched | reproduced | Cell 13: age t = 0.35, p = 0.725; education t = −1.38, p = 0.178; variance F = 0.76 (p = 0.685) for age and 1.42 (p = 0.237) for education. No p < 0.05. Education misses the paper's bounds (\|t\| < 1.22, F < 1.31), but the criterion only asks for p ≥ 0.05. |
| patient-factors-no-effect | reproduced | Cell 15: degrees of freedom match Table S2 (1,2 and 2,4). Smallest p is 0.106 (Gender) under both codings. |
| table-s1-patient-accuracy | partially_reproduced | Cell 17: 20 of 28 values within 0.02 under coding S1, for both trial sources; misses are pfc10–13 (all two-block subjects), pfc11 off by up to 0.098. Codings A and B give only 6–12 of 28. |
| accuracy-patients-impaired | reproduced | Cell 19: means 0.952 ± 0.031 and 0.872 ± 0.099 are within tolerance. The binomial group-only model gives p = 8.5e-7, which passes. Its F of 25.8 is outside 16.77 ± 1.68, and the linear F of 11.7 (p = 7.6e-4) would only make it partial. Cohen's d is 1.18 against the paper's 1.47. |
| patients-above-chance | reproduced | Cell 21, reading (a): t(13) = 14.13, above 13.89. Readings (b) at 13.6–13.8 and (c) down to 6.28 fail. Chance level 0.5 matches the paper. |
| accuracy-no-hemifield-condition-effect | partially_reproduced | Cell 23: the linear model under coding A has all p > 0.05 (condition p = 0.094)
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
647 docs/protocol.md
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
159:### 4. Data from outside the paper's own recordings
167:### 5. Check
180:### 6. Answer questions
193:## Author
209:### 1. Establish what can be tested
339:### 2. Check the data against its description
354:### 3. Write the entry
422:### 4. Lock, check and run
433:### 5. Record the attempt
495:### 6. Hand over for verification
533:## Repeat attempts
575:## Local and remote datasets
598:## Verifier
602:### Round 1: without the author's conclusions
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 193,
 "limit": 455
}
```

```
193	## Author
194	
195	The workflow puts the paper under `paper/`, as for the reader. Read it to
196	understand the claims, their data and their figures. The claims file still
197	decides what is tested: do not change a claim's statement, expected values or
198	criterion. A method detail the claims file lacks is taken from the paper
199	(step 6).
200	
201	**Time.** An author run is stopped five hours after it starts, and whatever
202	is not recorded by then is lost. The prompt says when the run started and the
203	time by which to finish. Check the clock (`date -u`) between steps. When that
204	time comes, stop analysing and finish: record each claim not yet tested as
205	blocked, `too_large` where the computation is what stopped it, saying how far
206	it got, then write the attempt record and run the entry's checks. A record
207	with some claims blocked for time is worth more than a run that is cut off.
208	
209	### 1. Establish what can be tested
210	
211	Do this before any analysis.
212	
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep johnson; ls executed/johnson-2017 2>/dev/null; ls transcripts/johnson-2017; wc -l entries/johnson-2017/*; cat entries/johnson-2017/entry.yaml; git log --oneline -3 -- entries/johnson-2017
```

```
johnson-2017-01.yaml
johnson-2018-01.yaml
johnson-2019-01.yaml
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
     8 entries/johnson-2017/README.md
    21 entries/johnson-2017/entry.yaml
   807 entries/johnson-2017/frontoparietal.py
  1812 entries/johnson-2017/reproduce_johnson_2017.ipynb
     6 entries/johnson-2017/requirements.in
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/johnson-2017-01.yaml
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d686d93-ad2e-41e3-a676-575cec6bb409/tool-results/bpyr48qtx.txt

Preview (first 2KB):
schema_version: 3
id: johnson-2017-01
datasets:
- archive: crcns
  id: pfc-5
  version: unversioned
  doi: 10.6080/K0ZC811B
  relation: primary
paper: doi:10.1016/j.cub.2017.05.046
date: '2026-11-09'
entry: johnson-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1d686d93-ad2e-41e3-a676-575cec6bb409/tool-results/bpyr48qtx.txt"
}
```

```
1	schema_version: 3
2	id: johnson-2017-01
3	datasets:
4	- archive: crcns
5	  id: pfc-5
6	  version: unversioned
7	  doi: 10.6080/K0ZC811B
8	  relation: primary
9	paper: doi:10.1016/j.cub.2017.05.046
10	date: '2026-11-09'
11	entry: johnson-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 472 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; python -c "
import json;nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
  s=''.join(c['source']); print('=== cell',i,c['cell_type'],c.get('metadata',{}).get('tags'), len(s.splitlines()),'lines'); print(s[:300])
"
```

```
=== cell 0 markdown None 46 lines
# Reproducing Johnson et al. (2017) on CRCNS pfc-5

**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yam
=== cell 1 code None 19 lines
import time, resource, io, tarfile, re, warnings
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import frontoparietal as fp

T0 = time.time()
print("dataset", fp.DATASET, "doi", fp.DATASET_DOI)
md5 = {}
for line in fp.fetch("checksums.md5").decode().sp
=== cell 2 markdown None 3 lines
The paper's code, deposited in the data set (`analysis_scripts.tar.gz`). The lines below are
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l claims/johnson-2017.yaml questions/johnson-2017.yaml 2>&1; grep -n "id:\|criterion\|readings\|O[0-9]" claims/johnson-2017.yaml | head -80
```

```
664 claims/johnson-2017.yaml
wc: questions/johnson-2017.yaml: No such file or directory
  664 total
51:# Index; Statistical Bootstrapping; Cluster-Based Permutation Testing), fixed for every criterion
74:# Details the paper leaves open, shared by several criteria (each criterion names those it
76:# - O1, channel neighbours for spatial clustering. Not given. Readings (a) FieldTrip's
78:# - O2, which dimensions are clustered "as appropriate". Readings (a) channels by time by
81:# - O3, the hemisphere index. "on all 54 non-midline channels" with "subtracting the signal in
85:# - O4, which 10 controls were swapped across the midline: "randomly chosen". Readings (a) the
88:# - O5, the surface Laplacian's parameters. Not given; FieldTrip's ft_scalpcurrentdensity
91:# - O6, the PFC region of interest for the PSI time courses ("the lesioned PFC region of
96:#   hemisphere", are read as P1-P3-P5-P7-P9-PO3-PO7-O1, the left posterior set Figures S3 and
98:# - O7, the group summary behind a thresholded Z ("single-subject analyses revealed ... Z >
104:- id: cohort-and-trials
130:  criterion: Subjects are counted, and trials are counted per subject and visual hemifield
135:- id: demographics-matched
166:  criterion: A claim of absence, judged on the paper's tests. Two-tailed independent-samples t
169:    in the numerator). The paper does not say which variable's variance was tested; readings
172:- id: patient-factors-no-effect
184:  criterion: A claim of absence, judged on the paper's test (STAR Methods, Behavioral Analysis;
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 40,104p claims/johnson-2017.yaml; sed -n 208,300p claims/johnson-2017.yaml; sed -n 406,430p claims/johnson-2017.yaml; sed -n 450,664p claims/johnson-2017.yaml
```

```
# removal, ICA, channel interpolation, manual trial rejection (on average 187 trials per
# subject kept). Then the surface Laplacian, swapping of channels across the midline for the 7
# right-lesioned patients and 10 randomly chosen controls, so that the lesion is on the left, and
# three segments per trial: pretrial baseline (550 to 50 ms before the start screen), encoding
# and maintenance (1500 ms from first stimulus onset; the second stimulus ends at 400 ms), and
# active processing (900 ms from the offset of the test prompt). Measured variables: accuracy,
# ERPs, baseline power spectra, task-induced power, and phase slope index (PSI) between channels.
# "Lesioned visual hemifield" trials are those whose stimuli went to the hemifield contralateral
# to the lesion (Table S1 note).
#
# Methods shared by the EEG claims below, from STAR Methods (Spectral Decomposition; Phase Slope
# Index; Statistical Bootstrapping; Cluster-Based Permutation Testing), fixed for every criterion
# that cites "the shared methods":
# - Correct trials only, except the baseline spectra (all trials). Each visual hemifield is
#   analysed separately.
# - Power, per subject: time-frequency representations at each frequency 1 to 40 Hz with a
#   Hanning-tapered window of 3 cycles (3/f), 10 ms steps, segments zero-padded to 7500 ms. The
#   baseline power of all correct trials and time points is pooled per channel and frequency;
#   r values are drawn and averaged (r = the subject's trial count), 1000 times; the mean task
#   power is Z scored on that distribution.
[... 378 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/johnson-2017/frontoparietal.py"
}
```

```
1	"""Loading and measures for Johnson et al. (2017), "Bidirectional Frontoparietal Oscillatory
2	Systems Support Working Memory" (doi:10.1016/j.cub.2017.05.046), on CRCNS data set pfc-5
3	(doi:10.6080/K0ZC811B), read as crcns:pfc-5/unversioned from the public bucket crcnsarchive.
4	
5	Where each parameter comes from:
6	
7	- The claims file (claims/johnson-2017.yaml), "shared methods", gives the measures: correct
8	  trials, 3-cycle Hanning windows (3/f), 10 ms steps for power and 100 ms for PSI, zero padding
9	  to 7500 ms, bootstrapped Z against the pretrial baseline, PSI over 2-7 and 9-24 Hz Z scored on
10	  a frequency-shuffled null, then baseline corrected, and the cluster test (independent t,
11	  cluster-forming threshold 0.05 two-tailed, sum of t, 1000 shuffles).
12	- The paper's own code, deposited in the data set (pfc-5/live/analysis_scripts.tar.gz, read in
13	  the notebook), settles the details the claims file leaves open (the claims file allows this,
14	  "Where those scripts settle a detail named as open below, the author may follow them"):
15	  FieldTrip's biosemi64 neighbour template and minnbchan = 2 (O1; *_stat_group.m); the
16	  hemisphere index as 27 left minus right channels in the code's order (O3;
17	  *_stat_group_hem.m); the swap of 10 controls and the surface Laplacian already in
18	  data_derived.mat (O4, O5; the data descriptor); mtmconvol and mtmfft as FieldTrip computes them
19	  (tfr_compute.m, fft_compute.m, psi_compute.m); zbaseline.m draws r = the trial count of the data
20	  being scored (per visual hemifield); degree as FieldTrip's ft_networkanalysis 'degrees' with
[... 788 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/scr && cd $TMPDIR/scr && curl -s -o as.tgz https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-5/live/analysis_scripts.tar.gz && tar xzf as.tgz && find . -name "*.m" | grep -v "/\._" | sort && date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/scr/analysis_scripts; cat subfunctions/psianalysis.m; echo =====; diff subfunctions/psianalysis.m subfunctions/psianalysis_ver_0_60.m; echo =====; diff psi_compute.m psi_compute_ver_0_60.m
```

```
% Compute PSI, z-scored using statistical bootstrapping. Code adapted from 
% M. X. Cohen, 2014 (http://www.mikexcohen.com/book/index.html).
%
% E. L. Johnson, PhD
% Copyright (c) 2017
% UC Berkeley
% [removed: an e-mail address]

function psi = psianalysis(data)

n_permutes = 1000;

% data dimensions
[ntrials,nchan,nfidx,npts] = size(data.fourierspctrm);
freqidx = 1:nfidx;

% compute cross-spectral density
csd = zeros(ntrials, nchan, nchan, nfidx, npts);
for e = 1:nchan
    csd(:,e,:,:,:) = repmat(data.fourierspctrm(:,e,:,:), [1 nchan 1 1]).*data.fourierspctrm;
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/scr/analysis_scripts; head -20 subfunctions/psianalysis_ver_0_60.m; echo ====; cat psi_compute.m; echo; cat ../*.txt 2>/dev/null | head -50; ls ..
```

```
% Compute PSI, z-scored using statistical bootstrapping. Code adapted from 
% M. X. Cohen, 2014 (http://www.mikexcohen.com/book/index.html).
%
% E. L. Johnson, PhD
% Copyright (c) 2017
% UC Berkeley
% [removed: an e-mail address]

function psi = psianalysis(data)

n_permutes = 1000;

% data dimensions
[ntrials,nchan,nfidx,npts] = size(data.fourierspctrm);
freqidx = 1:nfidx;

% compute cross-spectral density
csd = zeros(ntrials, nchan, nchan, nfidx, npts);
for r = 1:ntrials
    for f = 1:nfidx
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/scr/analysis_scripts; cat psi_stat_group.m | sed -n 1,200p
```

```
% Compare control and patient PSI. Requires fieldtrip toolbox.
%
% Key:
% data_interval = 'encmain'/'proc' (required)
% data_vhf = 'left'/'right' (required)
% freq = 'delta-theta'/'alpha-beta' (required)
%
% E. L. Johnson, PhD
% Copyright (c) 2017
% UC Berkeley
% [removed: an e-mail address]

function [] = psi_stat_group(data_interval, data_vhf, freq)
% psi_stat_group('encmain', 'left');

% INPUT PATH TO DATA DIRECTORY
path = %%INSERT%%

dataDir = [path '/psi/' freq '/'];
saveDir = dataDir;
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/scr/analysis_scripts; cat subfunctions/subtracterp.m | grep -v "^%"; echo ====; sed -n 40,140p tfr_compute.m; echo ====; grep -n "trialinfo\|baseline\|mean" erp_compute.m
```

```
function [cond1, cond2] = subtracterp(data, ncond)

cfg = [];

cfga = [];
cfga.avgoverrpt = 'yes';

if ncond == 1
    cfg.trials = find(data.trialinfo(:,2)==1);
    
    cond1 = ft_selectdata(cfg, data);
    cond_mean = ft_selectdata(cfga, cond1);
    for r = 1:length(cond1.trial)
        cond1.trial{1,r} = cond1.trial{1,r}-cond_mean.trial{1,1};
    end
    clear cond_mean
    
elseif ncond == 2
    cfg.trials = find(data.trialinfo(:,2)==1 & data.trialinfo(:,3)==1);
    
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/scr/analysis_scripts; sed -n 55,100p erp_compute.m; grep -n "freq\|foi" fft_compute.m tfr_compute.m | head
```

```
load([dataDir subs(filenum).name '/data_derived']);
    
    % select correct trials
    cfgc.trials = find(encmain.trialinfo(:,2)==1);
    pretrial = ft_selectdata(cfgc, pretrial);
    encmain = ft_selectdata(cfgc, encmain);
    proc = ft_selectdata(cfgc, proc);
    
    % filter
    pretrial = ft_preprocessing(cfg, pretrial);
    encmain = ft_preprocessing(cfg, encmain);
    proc = ft_preprocessing(cfg, proc);

    % compute pretrial baseline temporal mean
    pretrial = ft_timelockanalysis([], pretrial); % ERP
    pretrial = ft_selectdata(cfgb, pretrial); % average over time
    
    % compute ERPs per visual hemifield
    cfgv.trials = find(encmain.trialinfo(:,3)==1);
    encmain_left = ft_selectdata(cfgv, encmain); % select trials
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; cat requirements.in; python -c "import numpy, scipy, h5py, statsmodels, pandas; print(numpy.__version__)"; nproc; free -g; ls ../../.venv* ../../executed 2>/dev/null | head; sed -n 1,80p ../../tools/entry.py | grep -n "def \|venv\|uv " | head -30
```

```
h5py
matplotlib
numpy
pandas
scipy
statsmodels
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy, scipy, h5py, statsmodels, pandas; print(numpy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          12           0           2          14
Swap:              0           0           0
77:    def __init__(self):
80:    def error(self, where, message: str) -> None:
```

**Agent calls Bash**

```bash
cd  grep -n "venv\|uv\b\|uv \|def cmd_\|executed" tools/entry.py | head -40
```

```
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
27:directory. The executed copies
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
36:(docs/protocol.md): the executed notebooks with the conclusions removed (every
39:executed/<name>/handover/. Run the entry first.
41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
65:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
67:REUSE_DAYS = 30                           # executed copies older than this are made again
535:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
544:    """The text each claim-tagged cell of an executed notebook printed, by tag."""
561:    `before` (its executed notebooks). The entry moves to the new version only when nothing differs; otherwise
576:            differ.append(f"{nb['path']}: no earlier executed copy in {before} to compare with")
606:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
613:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
637:        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
638:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
642:    venv = (output_dir / ".venv").resolve()
643:    python = venv / "bin" / "python"
[... 14 more lines not kept]
```

**Agent**

Let me build a dev venv from the lock file to develop on a subset.

**Agent calls Bash**

```bash
cd  uv venv --quiet $TMPDIR/venv --python 3.12 2>&1 | tail -2; uv pip install --quiet --python $TMPDIR/venv/bin/python -r entries/johnson-2017/requirements.lock.txt 2>&1 | tail -3; $TMPDIR/venv/bin/python -c "import numpy,h5py,statsmodels;print('ok')"; grep -n python entries/johnson-2017/requirements.lock.txt | head -3
```

```
ok
2:#    uv pip compile --generate-hashes --python-version 3.13 requirements.in -o requirements.lock.txt
646:python-dateutil==4.0.0 \
782:    # via python-dateutil
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; date -u; OMP_NUM_THREADS=1 $TMPDIR/venv/bin/python -c "
import time,pickle,resource,frontoparietal as fp
t=time.time(); f=fp.stream_subject_files('pfc02'); print('stream',time.time()-t)
pickle.dump(f,open('$TMPDIR/pfc02_files.pkl','wb'))
d=fp.read_derived(f['derived'])
import pandas as pd
for n,b in f['csv_all']: print(n); print(fp.read_trial_csv(b).head(8).to_string())
t=time.time(); r=fp.process_subject('pfc02'); print('process',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
"
```

```
Tue Dec  8 04:22:45 UTC 2026
stream 3.418260097503662
pfc02/summary_file_trial.csv
   trial  correct  vhf  type  condition  jitter    rt   t_pre   t_enc  t_proc
0      1        0    1     1          1    1150  2564    4945    6845    9395
1      2        1    2     2          2     900  1065   21137   23037   25337
2      3        0    2     2          2     900  2054   38286   40186   42486
3      4        1    1     2          2    1150   641   55982   57882   60432
4      5        0    1     2          3     900  4425   72362   74262   76562
5      6        0    2     2          3    1150  1976   94721   96621   99171
6      7        1    1     2          2     900  2078  111357  113257  115557
7      8        1    1     2          2    1150   775  135304  137204  139754
process 22.529545307159424 0.772352
```

**Agent calls Bash**

```bash
cd  ls paper/; grep -l . paper/* | head; grep -o -i "[^.]*\(start screen\|fixation\|jitter\|test prompt\|buffer\)[^.]*\." paper/*.md paper/*.txt 2>/dev/null | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "ms\b\|millisec\|0.1 s\|onset\|0.6 \|epoch\|column" paper/pfc-5.data-description.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 20,40p paper/pfc-5.data-description.txt; sed -n 125,190p paper/pfc-5.data-description.txt; sed -n 250,290p paper/pfc-5.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "segment\|1,500\|900 ms\|550\|pretrial\|buffer\|epoch" paper/10.1016-j.cub.2017.05.046.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 624,632p paper/10.1016-j.cub.2017.05.046.txt; sed -n 696,712p paper/10.1016-j.cub.2017.05.046.txt; sed -n 216,222p paper/10.1016-j.cub.2017.05.046.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -A8 "a starting$" paper/10.1016-j.cub.2017.05.046.txt | head -12; grep -n -i "starting screen\|start screen" paper/10.1016-j.cub.2017.05.046.txt; sed -n 155,162p paper/10.1016-j.cub.2017.05.046.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python -c "
import pickle,frontoparietal as fp, numpy as np, h5py, io
f=pickle.load(open('$TMPDIR/pfc02_files.pkl','rb'))
d=fp.read_derived(f['derived'])
for s in ('pretrial','encmain','proc'): print(s, d[s]['time'][:3], d[s]['time'][-1], d[s]['time_first'], d[s]['lengths'], d[s]['fsample'])
h=h5py.File(io.BytesIO(f['derived']),'r')
print(list(h['encmain'].keys()))
for k in h['encmain'].keys(): print(k, h['encmain'][k])
if 'cfg' in h['encmain']: print(list(h['encmain']['cfg'].keys()))
csv=fp.read_trial_csv(f['csv_all'][0][1]); print((csv.t_enc-csv.t_pre).describe(), (csv.t_proc-csv.t_enc-csv.jitter).describe())
"
```

```
pretrial [0.         0.00390625 0.0078125 ] 0.5 [0.0] [129] 255.64295676429566
encmain [0.         0.00390625 0.0078125 ] 1.5 [0.0] [385] 256.0
proc [0.         0.00390625 0.0078125 ] 0.8984375 [0.0] [231] 256.0
['elec', 'fsample', 'label', 'time', 'trial', 'trialinfo']
elec <HDF5 group "/encmain/elec" (3 members)>
fsample <HDF5 dataset "fsample": shape (1, 1), type "<f8">
label <HDF5 dataset "label": shape (1, 64), type "|O">
time <HDF5 dataset "time": shape (108, 1), type "|O">
trial <HDF5 dataset "trial": shape (108, 1), type "|O">
trialinfo <HDF5 dataset "trialinfo": shape (7, 108), type "<f8">
count     120.0
mean     1900.0
std         0.0
min      1900.0
25%      1900.0
50%      1900.0
75%      1900.0
max      1900.0
dtype: float64 count     120.0
mean     1400.0
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python -c "
import json;nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']=='code' or i in (0,6,8,31,48,62,74,84):
    print('=== cell',i,c.get('metadata',{}).get('tags')); print(''.join(c['source']))
" > $TMPDIR/nb_src.txt; wc -l $TMPDIR/nb_src.txt
```

```
960 /tmp/claude-1001/nb_src.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_src.txt",
 "limit": 420
}
```

```
1	=== cell 0 None
2	# Reproducing Johnson et al. (2017) on CRCNS pfc-5
3	
4	**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
5	Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
6	doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yaml`) was written from the
7	version of record with its supplemental information; it decides what is tested.
8	
9	**Dataset.** CRCNS pfc-5 (doi:10.6080/K0ZC811B), read anonymously from the public bucket
10	`crcnsarchive` under `pfc-5/live/` (`crcns:pfc-5/unversioned`). CRCNS data sets have no versions;
11	the files under `live/` are the only published state of the data (the descriptor is at its
12	version 0.8, April 2021, and `analysis_scripts.tar.gz` holds the 0.61 update of the PSI scripts),
13	so they are what is pinned. The first code cell prints the MD5 sums from the data set's
14	`checksums.md5` for every file read, so that a later change is detectable. Each subject's
15	`.tar.gz` is streamed once; `data_derived.mat` (preprocessed, surface Laplacian, lesions swapped
16	to the left) and the trial tables are read from it in memory, and the raw `.bdf` is skipped.
17	
18	**Method.** Measures follow the claims file; where it leaves a detail open, the paper's code
19	deposited in the data set settles it (the claims file allows this), and where neither does the
20	readings are all run and the choice adopted is stated (helper docstring, `frontoparietal.py`).
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb_src.txt",
 "offset": 420,
 "limit": 545
}
```

```
420	    for term in ("lesion_vhf", "condition", "lesion_vhf:condition"):
421	        r_ = lm[k][term]
422	        print(f"  {k:42s} {term:22s} F = {r_['F']:.2f}  p = {r_['p']:.3f}")
423	bB = beh["B"]
424	r_B = fp.lmm_wald(bB, "acc ~ lesion_vhf * condition")
425	print("coding B, linear:", {k: round(v["p"], 3) for k, v in r_B.items()})
426	print("mean accuracy by hemifield (coding A, subject means of cells):", b.groupby("lesion_vhf").acc.mean().round(3).to_dict(),
427	      "| by condition:", b.groupby("condition").acc.mean().round(3).to_dict())
428	=== cell 31 None
429	## EEG: group tests
430	
431	Every group test below is the cluster test of the paper's scripts (`*_stat_group.m`,
432	`*_stat_group_hem.m`): independent-samples t of controls minus patients, cluster-forming
433	threshold p < 0.05 two-tailed (|t(32)| > 2.04), cluster size the sum of t, FieldTrip's
434	biosemi64 neighbours with minnbchan = 2, 1000 shuffles of the group labels, p doubled
435	(correcttail 'prob'). A positive cluster means controls above patients. The hemisphere index
436	is left (lesioned) minus right (intact) homolog, 27 channels. Hemifield h = 2 is the
437	"lesioned" hemifield of coding A, h = 1 the "intact" one.
438	=== cell 32 None
439	SEED = {"erp": 101, "fft": 202, "pow": 303, "psi": 404, "deg": 505}
[... 522 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; OMP_NUM_THREADS=1 $TMPDIR/venv/bin/python -c "
import time,pickle,frontoparietal as fp, numpy as np
f=pickle.load(open('$TMPDIR/pfc02_files.pkl','rb'))
d=fp.read_derived(f['derived'])
ti=d['encmain']['trialinfo']; sel=(ti[:,1]==1)&(ti[:,2]==2)
x=d['encmain']['data'][sel].astype(float); x=x-x.mean(0)
for band,fr in fp.BANDS.items():
  t=time.time(); F,m,tt=fp.mtmconvol(x,fr,0.1); t1=time.time()-t
  t=time.time(); z=fp.psi_z(F,1000,1); print(band, F.shape, 'mtm',t1,'psi',time.time()-t)
"
```

```
dt (36, 64, 6, 16) mtm 0.2612731456756592 psi 0.7814853191375732
ab (36, 64, 16, 16) mtm 0.36469173431396484 psi 1.7886264324188232
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "    res[\"tfr_pre_mask\"] = mp\n    # ---------------- PSI, correct trials, trial mean subtracted (subtracterp.m)",
 "new_string": "    res[\"tfr_pre_mask\"] = mp\n    # the code's selection of processing trials (tfr_compute.m lines 61 and 94-99): encmain\n    # indices applied to proc in its stored order\n    for h in (1, 2):\n        sel = correct & (hemi == h)\n        F, _, _ = mtmconvol(proc[sel], FREQS, 0.01)\n        res[f\"tfr_proc_codeidx_{h}\"] = (np.abs(F) ** 2).mean(0).astype(np.float32)\n        del F\n    # ---------------- \"matched\" reading: 500 ms pieces of the task segments, each padded as the\n    # baseline is, scored on the baseline at the same position in the piece (FREQS_M only)\n    Fp, _, _ = mtmconvol(pre[correct], FREQS_M, 0.01)\n    Pp = np.abs(Fp) ** 2\n    del Fp\n    res[\"tfr_base_pos_mu\"] = Pp.mean(0).astype(np.float32)              # (64, nf, 51)\n    res[\"tfr_base_pos_sd\"] = Pp.std(0, ddof=1).astype(np.float32)\n    del Pp\n    for seg, x in ((\"enc\", enc), (\"proc\", proc_al)):\n        for k, s0 in enumerate(PIECES[seg]):\n            for h in (1, 2):\n                sel = correct & (hemi == h)\n                F, _, tt = mtmconvol(x[sel][..., s0:s0 + 129], FREQS_M, 0.01)\n                res[f\"tfr_piece_{seg}{k}_{h}\"] = (np.abs(F) ** 2).mean(0).astype(np.float32)\n                del F\n    res[\"tfr_piece_time\"] = tt\n    # ---------------- PSI, correct trials, trial mean subtracted (subtracterp.m)"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "                z = psi_z(F, n_perm_psi, seed=2 + h)\n                for k, v in z.items():\n                    res[f\"psi_{band}_{seg}_{h}_{k}\"] = v\n    return canonical(res)",
 "new_string": "                z = psi_z(F, n_perm_psi, seed=2 + h)\n                for k, v in z.items():\n                    res[f\"psi_{band}_{seg}_{h}_{k}\"] = v\n        # surrogate: encmain, hemifield 2, trial order shuffled independently per channel, which\n        # removes any consistent phase relation between channels and keeps each channel's spectra\n        sel = correct & (hemi == 2)\n        x = enc[sel] - enc[sel].mean(0)\n        rng = np.random.default_rng(int(hashlib.md5(sid.encode()).hexdigest()[:8], 16))\n        xs = np.stack([x[rng.permutation(len(x)), c] for c in range(x.shape[1])], 1)\n        F, _, _ = mtmconvol(xs, fr, 0.1)\n        z = psi_z(F, n_perm_psi, seed=9)\n        for k, v in z.items():\n            res[f\"psisurr_{band}_{k}\"] = v\n    return canonical(res)"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python - <<'EOF'
p='frontoparietal.py'; s=open(p).read()
s=s.replace('''        if k.startswith(("erp_", "tfr_enc_", "tfr_proc_", "tfr_base_mu", "tfr_base_sd")) or k == "fft":''','''        if k.startswith(("erp_", "tfr_enc_", "tfr_proc_", "tfr_base_mu", "tfr_base_sd", "tfr_base_pos", "tfr_piece_")) \\
                or k == "fft":''')
s=s.replace('''        elif k.startswith("psi_") and v.ndim == 3''','''        elif k.startswith(("psi_", "psisurr_")) and v.ndim == 3''')
s=s.replace('''BANDS = {"dt": np.arange(2, 8), "ab": np.arange(9, 25)}   # PSI bands (psi_compute.m)
''','''BANDS = {"dt": np.arange(2, 8), "ab": np.arange(9, 25)}   # PSI bands (psi_compute.m)
FREQS_M = np.arange(1, 13)    # frequencies of the "matched" power reading (covers 2-7 and 3-4 Hz)
# start samples of the 129-sample (500 ms) pieces of the "matched" reading: encmain 0-0.5, 0.5-1.0
# and 1.0-1.5 s; proc 0-0.5 and 0.398-0.898 s
PIECES = {"enc": (0, 128, 256), "proc": (0, 102)}
''')
open(p,'w').write(s)
EOF
grep -n "FREQS_M\|PIECES\|psisurr" frontoparietal.py | head
```

```
73:FREQS_M = np.arange(1, 13)    # frequencies of the "matched" power reading (covers 2-7 and 3-4 Hz)
76:PIECES = {"enc": (0, 128, 256), "proc": (0, 102)}
402:    # baseline is, scored on the baseline at the same position in the piece (FREQS_M only)
403:    Fp, _, _ = mtmconvol(pre[correct], FREQS_M, 0.01)
410:        for k, s0 in enumerate(PIECES[seg]):
413:                F, _, tt = mtmconvol(x[sel][..., s0:s0 + 129], FREQS_M, 0.01)
445:            res[f"psisurr_{band}_{k}"] = v
465:        elif k.startswith(("psi_", "psisurr_")) and v.ndim == 3 and v.shape[:2] == (64, 64):
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "def hem_index(x: np.ndarray, labels: list[str], axis: int = 1) -> np.ndarray:",
 "new_string": "def power_z_matched(r: dict, seg: str, k: int, h: int) -> np.ndarray:\n    \"\"\"Assumption, \"matched\" reading of the window edges: the 500 ms piece k of a task segment\n    (PIECES) is padded exactly as the 500 ms baseline is, and its trial-mean power at each\n    position in the piece is Z scored on the baseline power at the same position (mean and sd\n    over the N correct baseline trials, r = trials of the piece, with the same finite-population\n    factor as power_z). Under stationary data the padding then affects task and baseline alike,\n    so Z has no bias from the edges. Returns (64, len(FREQS_M), 51).\"\"\"\n    mu = r[\"tfr_base_pos_mu\"].astype(np.float64)\n    sd = r[\"tfr_base_pos_sd\"].astype(np.float64)\n    N = r[\"n_correct\"]\n    n = r[f\"n_{seg}_{h}\"]\n    s = sd / np.sqrt(n) * np.sqrt((N - n) / (N - 1))\n    return (r[f\"tfr_piece_{seg}{k}_{h}\"] - mu) / s\n\n\ndef hem_index(x: np.ndarray, labels: list[str], axis: int = 1) -> np.ndarray:"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "def power_z(r: dict, seg: str, h: int, reading: str = \"pad\", r_mode: str = \"hemifield\") -> np.ndarray:",
 "new_string": "def power_z(r: dict, seg: str, h: int, reading: str = \"pad\", r_mode: str = \"hemifield\",\n            codeidx: bool = False) -> np.ndarray:"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "        z = (r[f\"tfr_{seg}_{h}\"] - mu[..., None]) / s[..., None]",
 "new_string": "        key = f\"tfr_proc_codeidx_{h}\" if (codeidx and seg == \"proc\") else f\"tfr_{seg}_{h}\"\n        z = (r[key] - mu[..., None]) / s[..., None]"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; date -u; $TMPDIR/venv/bin/python -c "
import time,pickle,frontoparietal as fp,resource
t=time.time(); R=fp.process_all(fp.SUBJECTS,workers=4)
print('took',(time.time()-t)/60, {s:r['error'] for s,r in R.items() if 'error' in r})
pickle.dump(R,open('$TMPDIR/R.pkl','wb'))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
"; ls -la $TMPDIR/R.pkl; date -u
```

```
Tue Dec  8 04:25:30 UTC 2026
took 20.383568465709686 {}
1.181384
-rw-r--r-- 1 runner runner 554066370 Dec  8 04:45 /tmp/claude-1001/R.pkl
Tue Dec  8 04:45:53 UTC 2026
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/setup.py <<'EOF'
import sys, pickle, io, time, warnings, re
sys.path.insert(0, 'entries/johnson-2017')
import numpy as np, pandas as pd
from scipy import stats
import frontoparietal as fp
R = pickle.load(open('/tmp/claude-1001/R.pkl', 'rb'))
CTRL = list(fp.CONTROLS); PFC = list(fp.PATIENTS)
labels = R[CTRL[0]]["label"]
L = {c: i for i, c in enumerate(labels)}
import os
if os.path.exists('/tmp/claude-1001/adj.npy'):
    ADJ = np.load('/tmp/claude-1001/adj.npy')
else:
    ADJ = fp.neighbours(labels); np.save('/tmp/claude-1001/adj.npy', ADJ)
ADJ_HEM = ADJ[np.ix_([L[c] for c in fp.LEFT], [L[c] for c in fp.LEFT])]
pfc_doc = pd.read_csv('/tmp/claude-1001/pfc_doc.txt', sep="\t") if os.path.exists('/tmp/claude-1001/pfc_doc.txt') else None
if pfc_doc is None:
    open('/tmp/claude-1001/pfc_doc.txt','wb').write(fp.fetch("docs/summary_file_behavior_pfc.txt"))
    pfc_doc = pd.read_csv('/tmp/claude-1001/pfc_doc.txt', sep="\t")
pinfo = pfc_doc.set_index("subid")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e1.py <<'EOF'
exec(open('setup.py').read())
# trial table epoch columns
rows=[]
for s in CTRL+PFC:
    c=R[s]["csv"]
    rows.append({"s":s,"enc-pre":sorted(set((c.t_enc-c.t_pre).dropna().astype(int))),"proc-enc-jit":sorted(set((c.t_proc-c.t_enc-c.jitter).dropna().astype(int)))})
print(pd.DataFrame(rows).to_string())
# lateralisation: patients, swap known. erp_enc_h: h = trial-table vhf (1 left, 2 right)
pl=[L[c] for c in ("P7","PO7","P9","O1","P5","PO3")]; pr=[L[c] for c in ("P8","PO8","P10","O2","P6","PO4")]
def lat(s):
    e1=R[s]["erp_enc_1"]; e2=R[s]["erp_enc_2"]
    # raw left-VF minus right-VF, left-channels minus right-channels
    d=(e1[pl].mean(0)-e1[pr].mean(0))-(e2[pl].mean(0)-e2[pr].mean(0))
    if s in PFC and pinfo.loc[s,"lesion_hem"]=="R": d=-d   # channels swapped: undo
    return d
X=np.stack([lat(s) for s in PFC]); t=np.arange(385)/256*1000
tv=stats.ttest_1samp(X,0).statistic
rng=np.random.default_rng(11)
nul=np.array([np.abs(stats.ttest_1samp(X*rng.choice([-1,1],len(X))[:,None],0).statistic).max() for _ in range(1000)])
thr=np.quantile(nul,.95)
print("thr",thr, "sig times", t[np.abs(tv)>thr].round())
for a in range(0,1500,50): w=(t>=a)&(t<a+50); print(a, round(tv[w].mean(),2), round(np.abs(tv[w]).max(),2))
# controls unknown swap: use |double diff| RMS
Xc=np.stack([lat(s) for s in CTRL])
EOF
$TMPDIR/venv/bin/python e1.py
```

```
s enc-pre proc-enc-jit
0   ctrl01  [1900]       [1400]
1   ctrl02  [1900]       [1400]
2   ctrl03  [1900]       [1400]
3   ctrl04  [1900]       [1400]
4   ctrl05  [1900]       [1400]
5   ctrl06  [1900]       [1400]
6   ctrl07  [1900]       [1400]
7   ctrl08  [1900]       [1400]
8   ctrl09  [1900]       [1400]
9   ctrl10  [1900]       [1400]
10  ctrl11  [1900]       [1400]
11  ctrl12  [1900]       [1400]
12  ctrl13  [1900]       [1400]
13  ctrl14  [1900]       [1400]
14  ctrl15  [1900]       [1400]
15  ctrl16  [1900]       [1400]
16  ctrl17  [1900]       [1400]
17  ctrl18  [1900]       [1400]
18  ctrl19  [1900]       [1400]
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e2.py <<'EOF'
exec(open('setup.py').read())
pl=[L[c] for c in ("P7","PO7","P9","O1","P5","PO3")]; pr=[L[c] for c in ("P8","PO8","P10","O2","P6","PO4")]
def dd(s):
    e1=R[s]["erp_enc_1"]; e2=R[s]["erp_enc_2"]
    return (e1[pl].mean(0)-e1[pr].mean(0))-(e2[pl].mean(0)-e2[pr].mean(0))
t=np.arange(385)/256*1000
for nm, grp, flip in (("patients, swap undone",PFC,True),("patients, no flip",PFC,False),("controls",CTRL,False),("all no flip",CTRL+PFC,False)):
    X=np.stack([(-dd(s) if (flip and pinfo.loc[s,"lesion_hem"]=="R") else dd(s)) for s in grp])
    tv=stats.ttest_1samp(X,0).statistic
    print(nm, [ (a, round(tv[(t>=a)&(t<a+50)].mean(),1)) for a in range(0,1500,50)])
# per-subject energy of the double difference over time (sign-agnostic): mean square across subjects vs. pre (first 50 ms)
X=np.stack([dd(s) for s in CTRL+PFC]); X=X-X[:,:13].mean(1,keepdims=True)
ms=(X**2).mean(0)
print("RMS by 50ms", [(a, round(float(np.sqrt(ms[(t>=a)&(t<a+50)].mean())),2)) for a in range(0,1500,50)])
EOF
$TMPDIR/venv/bin/python e2.py
```

```
patients, swap undone [(0, np.float32(0.3)), (50, np.float32(-0.7)), (100, np.float32(0.3)), (150, np.float32(-0.9)), (200, np.float32(0.4)), (250, np.float32(0.5)), (300, np.float32(0.4)), (350, np.float32(0.4)), (400, np.float32(-1.0)), (450, np.float32(-0.3)), (500, np.float32(0.2)), (550, np.float32(0.0)), (600, np.float32(0.6)), (650, np.float32(-1.4)), (700, np.float32(0.7)), (750, np.float32(1.2)), (800, np.float32(0.9)), (850, np.float32(0.2)), (900, np.float32(-1.1)), (950, np.float32(-1.2)), (1000, np.float32(0.8)), (1050, np.float32(-1.0)), (1100, np.float32(0.3)), (1150, np.float32(0.9)), (1200, np.float32(-0.3)), (1250, np.float32(0.8)), (1300, np.float32(0.0)), (1350, np.float32(-0.1)), (1400, np.float32(0.1)), (1450, np.float32(-1.2))]
patients, no flip [(0, np.float32(-1.0)), (50, np.float32(-0.4)), (100, np.float32(-0.7)), (150, np.float32(-0.1)), (200, np.float32(-1.2)), (250, np.float32(0.4)), (300, np.float32(-1.1)), (350, np.float32(1.0)), (400, np.float32(0.8)), (450, np.float32(0.7)), (500, np.float32(0.4)), (550, np.float32(-0.2)), (600, np.float32(0.4)), (650, np.float32(-0.1)), (700, np.float32(-0.4)), (750, np.float32(-0.7)), (800, np.float32(-0.9)), (850, np.float32(0.6)), (900, np.float32(1.5)), (950, np.float32(0.5)), (1000, np.float32(-1.3)), (1050, np.float32(-0.1)), (1100, np.float32(-0.4)), (1150, np.float32(0.2)), (1200, np.float32(0.1)), (1250, np.float32(-0.5)), (1300, np.float32(1.6)), (1350, np.float32(-0.1)), (1400, np.float32(0.3)), (1450, np.float32(0.1))]
controls [(0, np.float32(1.1)), (50, np.float32(-0.4)), (100, np.float32(-0.0)), (150, np.float32(-0.8)), (200, np.float32(0.3)), (250, np.float32(-0.8)), (300, np.float32(0.8)), (350, np.float32(0.4)), (400, np.float32(0.3)), (450, np.float32(0.2)), (500, np.float32(1.1)), (550, np.float32(-1.0)), (600, np.float32(-0.1)), (650, np.float32(-0.4)), (700, np.float32(0.3)), (750, np.float32(-0.7)), (800, np.float32(0.6)), (850, np.float32(-0.7)), (900, np.float32(0.5)), (950,
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e3.py <<'EOF'
import sys; sys.path.insert(0,'entries/johnson-2017')
import numpy as np, frontoparietal as fp, os
os.environ["OMP_NUM_THREADS"]="1"
from concurrent.futures import ProcessPoolExecutor
def dec(sid):
    from sklearn.model_selection import cross_val_score
    from sklearn.linear_model import LogisticRegression
    d=fp.read_derived(fp.stream_subject_files(sid)["derived"])
    lab=d["label"]; post=[lab.index(c) for c in ("P7","P8","P9","P10","PO7","PO8","O1","O2","P5","P6","PO3","PO4","Oz","POz")]
    out={}
    for seg in ("encmain","proc","pretrial"):
        x=d[seg]["data"][:,post]; y=d[seg]["trialinfo"][:,2]
        res=[]
        for a in range(0,x.shape[-1]-12,13):
            f=x[:,:,a:a+13].mean(-1)
            res.append(cross_val_score(LogisticRegression(C=0.1,max_iter=500),f,y,cv=5,scoring="roc_auc").mean())
        out[seg]=np.round(res,2)
    return sid,out
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for sid,o in ex.map(dec,["ctrl01","ctrl02","ctrl03","pfc01","pfc02","pfc08","ctrl04","ctrl05"]):
            print(sid); [print(" ",k,v) for k,v in o.items()]
EOF
$TMPDIR/venv/bin/python -c "import sklearn" 2>&1 | tail -1; uv pip install --quiet --python $TMPDIR/venv/bin/python scikit-learn 2>&1|tail -1; date -u; $TMPDIR/venv/bin/python e3.py; date -u
```

```
ModuleNotFoundError: No module named 'sklearn'
Tue Dec  8 04:46:41 UTC 2026
ctrl01
  encmain [0.42 0.51 0.41 0.43 0.5  0.51 0.49 0.58 0.41 0.45 0.53 0.46 0.52 0.61
 0.46 0.47 0.51 0.48 0.52 0.5  0.44 0.46 0.49 0.48 0.52 0.43 0.5  0.44
 0.34]
  proc [0.58 0.44 0.56 0.43 0.51 0.58 0.52 0.51 0.54 0.51 0.47 0.48 0.5  0.63
 0.55 0.47 0.51]
  pretrial [0.47 0.57 0.56 0.37 0.44 0.59 0.55 0.67 0.55]
ctrl02
  encmain [0.53 0.49 0.47 0.42 0.47 0.65 0.4  0.55 0.62 0.44 0.55 0.48 0.53 0.55
 0.45 0.47 0.51 0.53 0.43 0.52 0.49 0.49 0.51 0.55 0.47 0.57 0.47 0.58
 0.45]
  proc [0.57 0.5  0.48 0.52 0.6  0.64 0.41 0.42 0.55 0.6  0.3  0.53 0.54 0.44
 0.43 0.51 0.53]
  pretrial [0.53 0.52 0.46 0.5  0.42 0.47 0.53 0.51 0.54]
ctrl03
  encmain [0.5  0.61 0.44 0.55 0.52 0.51 0.61 0.51 0.53 0.49 0.48 0.48 0.58 0.48
 0.57 0.49 0.64 0.58 0.48 0.66 0.42 0.48 0.54 0.41 0.52 0.58 0.53 0.51
 0.6 ]
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e4.py <<'EOF'
import sys; sys.path.insert(0,'entries/johnson-2017')
import numpy as np, frontoparietal as fp, os
os.environ["OMP_NUM_THREADS"]="1"
from concurrent.futures import ProcessPoolExecutor
def dec(sid):
    from sklearn.model_selection import cross_val_score
    from sklearn.linear_model import LogisticRegression
    d=fp.read_derived(fp.stream_subject_files(sid)["derived"])
    out={}
    for seg in ("encmain","proc"):
        X=d[seg]["data"]
        for col,nm in ((2,"vhf"),(3,"type"),(1,"correct")):
            y=d[seg]["trialinfo"][:,col]
            if min((y==v).sum() for v in set(y))<8: continue
            res=[]
            for a in range(0,X.shape[-1]-25,26):
                f=X[:,:,a:a+26].mean(-1)
                res.append(cross_val_score(LogisticRegression(C=0.01,max_iter=1000),f,y,cv=5,scoring="roc_auc").mean())
            out[seg+" "+nm]=np.round(res,2)
    return sid,out
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for sid,o in ex.map(dec,["ctrl01","ctrl02","ctrl03","pfc01"]):
            print(sid); [print(" ",k,v) for k,v in o.items()]
EOF
$TMPDIR/venv/bin/python e4.py
```

```
ctrl01
  encmain vhf [0.7  0.43 0.51 0.56 0.36 0.48 0.47 0.42 0.62 0.43 0.55 0.49 0.41 0.41]
  encmain type [0.5  0.5  0.49 0.54 0.6  0.59 0.55 0.47 0.49 0.46 0.52 0.47 0.49 0.51]
  encmain correct [0.58 0.58 0.49 0.53 0.5  0.24 0.68 0.59 0.36 0.65 0.53 0.54 0.43 0.33]
  proc vhf [0.47 0.58 0.48 0.52 0.38 0.59 0.59 0.55]
  proc type [0.37 0.42 0.52 0.45 0.4  0.45 0.55 0.48]
  proc correct [0.41 0.5  0.51 0.69 0.78 0.42 0.55 0.68]
ctrl02
  encmain vhf [0.5  0.52 0.57 0.33 0.54 0.48 0.51 0.46 0.49 0.42 0.47 0.52 0.55 0.57]
  encmain type [0.39 0.55 0.46 0.47 0.43 0.51 0.54 0.55 0.46 0.49 0.43 0.46 0.56 0.54]
  proc vhf [0.54 0.46 0.56 0.34 0.54 0.49 0.48 0.49]
  proc type [0.48 0.35 0.47 0.38 0.46 0.41 0.4  0.36]
ctrl03
  encmain vhf [0.57 0.51 0.58 0.56 0.46 0.51 0.59 0.52 0.69 0.58 0.53 0.56 0.53 0.53]
  encmain type [0.45 0.5  0.57 0.51 0.44 0.55 0.46 0.6  0.51 0.43 0.5  0.52 0.44 0.39]
  proc vhf [0.41 0.5  0.5  0.48 0.56 0.56 0.39 0.51]
  proc type [0.36 0.42 0.46 0.41 0.42 0.53 0.51 0.61]
pfc01
  encmain vhf [0.54 0.53 0.58 0.58 0.52 0.58 0.5  0.48 0.48 0.46 0.52 0.5  0.55 0.52]
  encmain type [0.57 0.48 0.46 0.55 0.52 0.47 0.57 0.53 0.6  0.47 0.46 0.44 0.46 0.43]
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; $TMPDIR/venv/bin/python -c "
import pickle; f=pickle.load(open('$TMPDIR/pfc02_files.pkl','rb')); print(f['members'])"
```

```
[('pfc02', 0), ('pfc02/data_primary.bdf', 392915456), ('pfc02/data_derived.mat', 42137319), ('pfc02/summary_file_trial.csv', 5212)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > bdf.py <<'EOF'
import sys; sys.path.insert(0,'entries/johnson-2017')
import numpy as np, urllib.request, tarfile, frontoparietal as fp
def read_bdf_stream(fobj, want):
    h=fobj.read(256); ns=int(h[252:256]); nrec=int(h[236:244]); dur=float(h[244:252])
    hh=fobj.read(256*ns)
    def field(off,w): return [hh[off*ns+i*w: off*ns+(i+1)*w].decode().strip() for i in range(ns)]
    labels=field(0,16); 
    o=16+80+8+8+8+8+8+80
    nsamp=[int(x) for x in [hh[o*ns+i*8:o*ns+(i+1)*8] for i in range(ns)]]
    pmin=[float(x) for x in field(16+80+8,8)]; pmax=[float(x) for x in field(16+80+8+8,8)]
    dmin=[float(x) for x in field(16+80+8+8+8,8)]; dmax=[float(x) for x in field(16+80+8+8+8+8,8)]
    idx=[labels.index(w) for w in want]
    recbytes=3*sum(nsamp); offs=np.cumsum([0]+nsamp)
    out={w:[] for w in want}
    for r in range(nrec):
        b=fobj.read(recbytes)
        if len(b)<recbytes: break
        a=np.frombuffer(b,np.uint8)
        for w,i in zip(want,idx):
            seg=a[3*offs[i]:3*offs[i+1]].reshape(-1,3).astype(np.int32)
            v=seg[:,0]|(seg[:,1]<<8)|(seg[:,2]<<16)
            out[w].append(v)
    res={}
    for w,i in zip(want,idx):
        v=np.concatenate(out[w])
        if w=="Status": res[w]=v&0xFFFF
        else:
            v=np.where(v>=1<<23, v-(1<<24), v)
            res[w]=v.astype(np.float64)*(pmax[i]-pmin[i])/(dmax[i]-dmin[i])
    return labels, nsamp[0]/dur, res
def stream(sid, want):
    with urllib.request.urlopen(fp.BUCKET+f"data/{sid}.tar.gz") as f:
        with tarfile.open(fileobj=f, mode="r|gz") as tf:
            for m in tf:
                if m.name.endswith(".bdf"):
                    return read_bdf_stream(tf.extractfile(m), want)
EOF
cat > e5.py <<'EOF'
exec(open('bdf.py').read())
import pickle
labels,fs,res=stream("pfc02",["Status","O1","O2","PO7","PO8","Oz"])
print(labels, fs, len(res["Status"])/fs)
st=res["Status"]; ch=np.flatnonzero(np.diff(st)!=0)+1
print("n changes",len(ch)); 
vals=st[ch]; print(list(zip((ch[:40]/fs*1000).round(), vals[:40])))
pickle.dump((fs,res),open('/tmp/claude-1001/pfc02_raw.pkl','wb'))
EOF
$TMPDIR/venv/bin/python e5.py
```

```
['Fp1', 'AF7', 'AF3', 'F1', 'F3', 'F5', 'F7', 'FT7', 'FC5', 'FC3', 'FC1', 'C1', 'C3', 'C5', 'T7', 'TP7', 'CP5', 'CP3', 'CP1', 'P1', 'P3', 'P5', 'P7', 'P9', 'PO7', 'PO3', 'O1', 'Iz', 'Oz', 'POz', 'Pz', 'CPz', 'Fpz', 'Fp2', 'AF8', 'AF4', 'AFz', 'Fz', 'F2', 'F4', 'F6', 'F8', 'FT8', 'FC6', 'FC4', 'FC2', 'FCz', 'Cz', 'C2', 'C4', 'C6', 'T8', 'TP8', 'CP6', 'CP4', 'CP2', 'P2', 'P4', 'P6', 'P8', 'P10', 'PO8', 'PO4', 'O2', 'EXG1', 'EXG2', 'EXG3', 'EXG4', 'EXG5', 'EXG6', 'EXG7', 'EXG8', 'Status'] 1024.0 1752.0
n changes 2559
[(np.float64(536.0), np.int32(64)), (np.float64(1000.0), np.int32(128)), (np.float64(1298.0), np.int32(192)), (np.float64(1299.0), np.int32(64)), (np.float64(3633.0), np.int32(65)), (np.float64(3634.0), np.int32(1)), (np.float64(5635.0), np.int32(3)), (np.float64(6436.0), np.int32(5)), (np.float64(6535.0), np.int32(7)), (np.float64(6735.0), np.int32(15)), (np.float64(6736.0), np.int32(9)), (np.float64(6936.0), np.int32(11)), (np.float64(7136.0), np.int32(15)), (np.float64(7137.0), np.int32(13)), (np.float64(8287.0), np.int32(15)), (np.float64(9088.0), np.int32(13)), (np.float64(10238.0), np.int32(29)), (np.float64(10239.0), np.int32(17)), (np.float64(12824.0), np.int32(13)), (np.float64(13975.0), np.int32(31)), (np.float64(13976.0), np.int32(19)), (np.float64(14775.0), np.int32(31)), (np.float64(14776.0), np.int32(13)), (np.float64(15927.0), np.int32(15)), (np.float64(16728.0), np.int32(13)), (np.float64(17878.0), np.int32(29)), (np.float64(17879.0), np.int32(21)), (np.float64(20247.0), np.int32(2)), (np.float64(22248.0), np.int32(6)), (np.float64(22249.0), np.int32(4)), (np.float64(23049.0), np.int32(6)), (np.float64(23149.0), np.int32(8)), (np.float64(23350.0), np.int32(10)), (np.float64(23550.0), np.int32(12)), (np.float64(23750.0), np.int32(14)), (np.float64(24650.0), np.int32(30)), (np.float64(24651.0), np.int32(16)), (np.float64(25451.0), np.int32(14)), (np.float64(26352.0), np.int32(30)), (np.float64(26353.0), np.int32(18))]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/scr/analysis_scripts; grep -v "^\s*%" import_bdf.m | sed -n 1,200p | grep -v "^\s*$" | head -120
```

```
function [] = import_bdf(subid, badChans, goodChans)
path = %%INSERT%%
dataDir = [path '/Johnson_CB_2017/data_indiv/' subid '/'];
saveDir = [dataDir 'data_imported'];
mkdir(saveDir);
eeglab
eegStruct = dir([dataDir '*bdf']);
for fileIt = 1:length(eegStruct)
    disp(' '); fprintf('\t%s\t%2.0f of %2.0f\n', subid, fileIt, length(eegStruct));
    data = pop_biosig([dataDir eegStruct(fileIt).name], 'ref', [69 70]);
    if nargin > 1
        if data.nbchan == 70
            for c = 1:length(goodChans)
                if goodChans(c) > 70
                    goodChans(c) = goodChans(c)-2;
                end
            end
        elseif data.nbchan == 72
        else
          disp(' '); error('wrong number of channels in bdf file');
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e6.py <<'EOF'
exec(open('bdf.py').read())
import pickle
from scipy.signal import decimate
sid="pfc02"
f=pickle.load(open('/tmp/claude-1001/pfc02_files.pkl','rb'))
d=fp.read_derived(f['derived']); csv=fp.read_trial_csv(f['csv_all'][0][1])
lab=d["label"]
labels,fs,res=stream(sid, lab+["Status"])
st=res["Status"]; ch=np.flatnonzero(np.diff(st)!=0)+1; vals=st[ch]
# stim1 onset: code 7 (odd trials) or 8 (even); take low byte values in {7,8} after 5/6
X=np.stack([res[c] for c in lab]).astype(np.float32)
del res
X=X-X.mean(0,keepdims=True)  # average reference
A=fp.neighbours(lab)
Lp=X-np.stack([X[A[i]].mean(0) for i in range(64)])
Lp=Lp.reshape(64,-1,4).mean(-1)   # 256 Hz
pickle.dump((st,Lp),open('/tmp/claude-1001/pfc02_lp.pkl','wb'))
on7=ch[np.isin(vals,[7,8])]; print("stim1 events",len(on7), (on7[:5]/fs*1000).round())
ti=d["encmain"]["trialinfo"]
for i in list(range(0,len(ti),12)):
    n=int(ti[i,0]); row=csv[csv.trial==n].iloc[0]
    y=d["encmain"]["data"][i]  # (64,385)
    y=(y-y.mean(1,keepdims=True)); 
    est=int(round(row.t_enc*1.024/4))   # csv ms -> 1024 Hz samples -> 256 Hz
    best=None
    for lag in range(-1500,1500):
        s=est+lag; seg=Lp[:,s:s+385]; seg=seg-seg.mean(1,keepdims=True)
        r=np.sum(seg*y)/np.sqrt(np.sum(seg**2)*np.sum(y**2))
        if best is None or r>best[0]: best=(r,lag)
    # nearest stim onset trigger to the best match
    s=(est+best[1])*4
    k=np.argmin(np.abs(on7-s))
    print(f"trial {n}: csv t_enc {row.t_enc} -> best r {best[0]:.2f} at lag {best[1]/256*1000:.0f} ms from csv*1.024; segment start - nearest stim1 trigger = {(s-on7[k])/1024*1000:.0f} ms (stim index {k})")
EOF
$TMPDIR/venv/bin/python e6.py
```

```
stim1 events 151 [ 6535. 23149. 39896. 56376. 72272.]
trial 1: csv t_enc 6845 -> best r 0.18 at lag -3332 ms from csv*1.024; segment start - nearest stim1 trigger = -3023 ms (stim index 0)
trial 13: csv t_enc 213605 -> best r 0.07 at lag 2844 ms from csv*1.024; segment start - nearest stim1 trigger = -4778 ms (stim index 16)
trial 25: csv t_enc 424042 -> best r 0.12 at lag 3406 ms from csv*1.024; segment start - nearest stim1 trigger = -6852 ms (stim index 30)
trial 37: csv t_enc 615127 -> best r 0.05 at lag -4168 ms from csv*1.024; segment start - nearest stim1 trigger = -6188 ms (stim index 47)
trial 49: csv t_enc 806360 -> best r 0.11 at lag 4414 ms from csv*1.024; segment start - nearest stim1 trigger = -3716 ms (stim index 62)
trial 61: csv t_enc 976693 -> best r 0.16 at lag 273 ms from csv*1.024; segment start - nearest stim1 trigger = -3265 ms (stim index 78)
trial 73: csv t_enc 1148471 -> best r 0.08 at lag -2527 ms from csv*1.024; segment start - nearest stim1 trigger = -37 ms (stim index 93)
trial 85: csv t_enc 1311887 -> best r 0.09 at lag -5645 ms from csv*1.024; segment start - nearest stim1 trigger = -463 ms (stim index 107)
trial 97: csv t_enc 1470938 -> best r 0.05 at lag -602 ms from csv*1.024; segment start - nearest stim1 trigger = -3021 ms (stim index 121)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e7.py <<'EOF'
exec(open('bdf.py').read())
import pickle
from scipy.signal import fftconvolve, butter, filtfilt
st,Lp=pickle.load(open('/tmp/claude-1001/pfc02_lp.pkl','rb'))
f=pickle.load(open('/tmp/claude-1001/pfc02_files.pkl','rb'))
d=fp.read_derived(f['derived'])
b,a=butter(4,[1/128,20/128],btype="band")
Lf=filtfilt(b,a,Lp,axis=1)
ch=np.flatnonzero(np.diff(st)!=0)+1; vals=st[ch]; on7=ch[np.isin(vals,[7,8])]
for seg,i in (("encmain",0),("encmain",1),("encmain",50),("pretrial",0),("proc",0)):
    y=d[seg]["data"][i].astype(float); y=filtfilt(b,a,y,axis=1,padlen=50)
    n=y.shape[1]
    num=sum(fftconvolve(Lf[c],y[c][::-1],mode="valid") for c in range(64))
    e2=np.sqrt(fftconvolve(np.sum(Lf**2,0),np.ones(n),mode="valid"))
    r=num/(e2*np.sqrt(np.sum(y**2)))
    top=np.argsort(r)[-3:][::-1]
    print(seg,i,"trial",d[seg]["trialinfo"][i,0],[(round(r[k],2), round(k/256,3)) for k in top], "| stim1 near:",[round(on7[j]/1024,3) for j in np.argsort(np.abs(on7/4-top[0]))[:1]])
EOF
$TMPDIR/venv/bin/python e7.py
```

```
encmain 0 trial 1.0 [(np.float64(0.33), np.float64(667.43)), (np.float64(0.33), np.float64(667.434)), (np.float64(0.33), np.float64(667.426))] | stim1 near: [np.float64(665.117)]
encmain 1 trial 2.0 [(np.float64(0.31), np.float64(1647.633)), (np.float64(0.31), np.float64(1647.629)), (np.float64(0.31), np.float64(1647.637))] | stim1 near: [np.float64(1651.0)]
encmain 50 trial 51.0 [(np.float64(0.16), np.float64(1647.156)), (np.float64(0.16), np.float64(1647.16)), (np.float64(0.16), np.float64(1647.152))] | stim1 near: [np.float64(1651.0)]
pretrial 0 trial 1.0 [(np.float64(0.35), np.float64(2.02)), (np.float64(0.35), np.float64(2.016)), (np.float64(0.35), np.float64(2.023))] | stim1 near: [np.float64(6.535)]
proc 0 trial 2.0 [(np.float64(0.35), np.float64(1647.809)), (np.float64(0.35), np.float64(1647.812)), (np.float64(0.35), np.float64(1647.805))] | stim1 near: [np.float64(1651.0)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e8.py <<'EOF'
import pickle, numpy as np, sys
sys.path.insert(0,'entries/johnson-2017'); import frontoparietal as fp
st,_=pickle.load(open('/tmp/claude-1001/pfc02_lp.pkl','rb'))
f=pickle.load(open('/tmp/claude-1001/pfc02_files.pkl','rb')); csv=fp.read_trial_csv(f['csv_all'][0][1])
ch=np.flatnonzero(np.diff(st)!=0)+1; vals=st[ch]
on7=ch[np.isin(vals,[7,8])]/1024*1000
print(len(on7), len(csv), csv.trial.min(), csv.trial.max())
# map each csv t_enc via a linear fit iteratively
a,b=0.9746,476
for it in range(3):
    pred=(csv.t_enc.values-b)/a
    j=np.array([np.argmin(np.abs(on7-p)) for p in pred]); err=on7[j]-pred
    A=np.polyfit(on7[j],csv.t_enc.values,1); a,b=A
    print(it, "slope",a,"intercept",b,"resid ms max", np.abs(np.polyval(A,on7[j])-csv.t_enc.values).max(), "unique matches", len(set(j)))
for nm in ("t_pre","t_proc"):
    pass
print("trial numbers vs matched event index:", list(zip(csv.trial.values[:10], j[:10])))
EOF
$TMPDIR/venv/bin/python e8.py
```

```
151 120 1 120
0 slope 0.9830268954822813 intercept -4436.651100760503 resid ms max 75988.73130254331 unique matches 113
1 slope 0.9885072928310118 intercept -7867.877735035462 resid ms max 69868.03210622165 unique matches 113
2 slope 0.9940249076767422 intercept -11892.447634239996 resid ms max 64275.80883979495 unique matches 112
trial numbers vs matched event index: [(np.int64(1), np.int64(1)), (np.int64(2), np.int64(1)), (np.int64(3), np.int64(3)), (np.int64(4), np.int64(4)), (np.int64(5), np.int64(5)), (np.int64(6), np.int64(7)), (np.int64(7), np.int64(9)), (np.int64(8), np.int64(11)), (np.int64(9), np.int64(12)), (np.int64(10), np.int64(13))]
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "def _safe(sid):",
 "new_string": "def decode_auc(X: np.ndarray, y: np.ndarray, win: int = 26, folds: int = 5, seed: int = 0) -> np.ndarray:\n    \"\"\"Cross-validated decoding of a two-valued trial label from single trials, in consecutive\n    windows of `win` samples (26 = about 100 ms). X: (trials, channels, samples). Features are the\n    window means per channel; the classifier is the difference of the training class means scaled\n    by the pooled per-channel variance (diagonal linear discriminant), and the score is the area\n    under the ROC curve of the held-out trials, averaged over folds. 0.5 is chance. A standard\n    choice for a clock check, not a result of the paper.\"\"\"\n    from scipy.stats import rankdata\n    vals = np.unique(y)\n    yy = (y == vals[-1]).astype(int)\n    rng = np.random.default_rng(seed)\n    fold = rng.permutation(len(yy)) % folds\n    nw = X.shape[-1] // win\n    out = np.full(nw, np.nan)\n    for w in range(nw):\n        F = X[..., w * win:(w + 1) * win].mean(-1)\n        aucs = []\n        for k in range(folds):\n            tr, te = fold != k, fold == k\n            if len(set(yy[tr])) < 2 or len(set(yy[te])) < 2:\n                continue\n            m1, m0 = F[tr & (yy == 1)].mean(0), F[tr & (yy == 0)].mean(0)\n            v = np.concatenate([F[tr & (yy == 1)] - m1, F[tr & (yy == 0)] - m0]).var(0) + 1e-12\n            s = (F[te] - (m1 + m0) / 2) @ ((m1 - m0) / v)\n            rk = rankdata(s)\n            n1, n0 = yy[te].sum(), (1 - yy[te]).sum()\n            aucs.append((rk[yy[te] == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))\n        out[w] = np.mean(aucs) if aucs else np.nan\n    return out\n\n\ndef _safe(sid):"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "    # ---------------- ERP\n    base = lowpass_fir(pre[correct].mean(0)).mean(-1)",
 "new_string": "    # ---------------- clock check: decoding of the trial labels from single trials, 100 ms windows\n    for seg, x, info in ((\"enc\", enc, ti), (\"proc\", proc, d[\"proc\"][\"trialinfo\"]), (\"pre\", pre, ti)):\n        res[f\"dec_{seg}_vhf\"] = decode_auc(x, info[:, 2], seed=1)\n        res[f\"dec_{seg}_type\"] = decode_auc(x, info[:, 3], seed=2)\n    # ---------------- ERP\n    base = lowpass_fir(pre[correct].mean(0)).mean(-1)"
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e9.py <<'EOF'
import pickle, numpy as np, sys, time
sys.path.insert(0,'entries/johnson-2017'); import frontoparietal as fp
f=pickle.load(open('/tmp/claude-1001/pfc02_files.pkl','rb')); d=fp.read_derived(f['derived'])
x=d["encmain"]["data"].astype(float); y=d["encmain"]["trialinfo"][:,2]
t=time.time(); print(np.round(fp.decode_auc(x,y,seed=1),2), time.time()-t)
xx=x.copy(); xx[y==2,:,50:80]+= 0.3*x.std()   # injected effect at 195-310 ms
print(np.round(fp.decode_auc(xx,y,seed=1),2))
EOF
$TMPDIR/venv/bin/python e9.py
```

```
[0.7  0.45 0.66 0.72 0.62 0.59 0.47 0.36 0.55 0.53 0.55 0.46 0.56 0.65] 0.4242987632751465
[0.7  0.49 0.98 0.74 0.62 0.59 0.47 0.36 0.55 0.53 0.55 0.46 0.56 0.65]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e10.py <<'EOF'
exec(open('setup.py').read())
# matched reading, anterior theta controls
ANT=[L[c] for c in ["AF7","F5","F7","FC5","FT7"]]
fi=(fp.FREQS_M>=2)&(fp.FREQS_M<=7)
tpos=R[CTRL[0]]["tfr_piece_time"]; print("piece times", tpos[0], tpos[-1], len(tpos))
for grp,nm in ((CTRL,"controls"),(PFC,"patients")):
    out={}
    for seg in ("enc","proc"):
        for k in range(len(fp.PIECES[seg])):
            z=np.stack([(fp.power_z_matched(R[s],seg,k,1)+fp.power_z_matched(R[s],seg,k,2))/2 for s in grp])
            c=z[:,ANT][:,:,fi].mean((1,2))
            out[f"{seg}{k}"]=c
    for k,v in out.items(): print(nm,k,"group mean over piece %.2f, max %.2f, min %.2f; frac subj max>3.29 %.2f"%(v.mean(0).mean(), v.mean(0).max(), v.mean(0).min(), np.mean(v.max(1)>3.29)))
# pad bias: pad Z of full segment at piece times vs matched
def padz(s,seg,h): return fp.power_z(R[s],seg,h,"pad")
for seg,k,s0 in (("enc",1,128),("proc",1,102)):
    zf=np.stack([padz(s,seg,2)[ANT][:, 1:7].mean((0,1)) for s in CTRL])  # FREQS index 1..6 = 2..7 Hz
    t0=s0/256; tt=R[CTRL[0]][f"tfr_{seg}_time"]; w=(tt>=t0-1e-9)&(tt<=t0+0.5+1e-9)
    zm=np.stack([fp.power_z_matched(R[s],seg,k,2)[ANT][:,fi].mean((0,1)) for s in CTRL])
    print(seg,k,"pad full-seg Z over piece span: %.2f ; matched: %.2f"%(zf[:,w].mean(), zm.mean()))
EOF
$TMPDIR/venv/bin/python e10.py
```

```
piece times 0.0 0.5 51
controls enc0 group mean over piece 2.13, max 3.07, min 1.10; frac subj max>3.29 0.30
controls enc1 group mean over piece 0.66, max 0.83, min 0.35; frac subj max>3.29 0.20
controls enc2 group mean over piece 0.22, max 0.86, min -0.56; frac subj max>3.29 0.15
controls proc0 group mean over piece 2.56, max 3.14, min 1.73; frac subj max>3.29 0.40
controls proc1 group mean over piece 2.42, max 2.68, min 1.79; frac subj max>3.29 0.45
patients enc0 group mean over piece 0.63, max 1.52, min -0.17; frac subj max>3.29 0.43
patients enc1 group mean over piece -0.42, max -0.18, min -0.74; frac subj max>3.29 0.00
patients enc2 group mean over piece -0.92, max -0.76, min -1.33; frac subj max>3.29 0.00
patients proc0 group mean over piece 3.64, max 4.17, min 3.17; frac subj max>3.29 0.36
patients proc1 group mean over piece 2.64, max 3.42, min 2.29; frac subj max>3.29 0.29
enc 1 pad full-seg Z over piece span: 2.54 ; matched: 0.81
proc 1 pad full-seg Z over piece span: 2.70 ; matched: 2.42
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e11.py <<'EOF'
exec(open('setup.py').read())
def les_code(s): return 2
rows=[]
for s in CTRL+PFC:
    d=R[s]["csv"][["correct","vhf","condition"]]
    for v,vn in ((2,1),(1,0)):
        for c in (1,2,3):
            x=d.loc[(d.vhf==v)&(d.condition==c),"correct"]
            rows.append({"subject":s,"group":int(s in PFC),"lesion_vhf":vn,"condition":c,"k":int(x.sum()),"n":len(x),"acc":x.mean()})
b=pd.DataFrame(rows)
b["vhf_c"]=b.lesion_vhf-0.5; b["cond_c"]=b.condition-2; b["grp_c"]=b.group-0.5; b["vhf12"]=b.lesion_vhf+1
for f in ("acc ~ lesion_vhf * condition","acc ~ vhf_c * cond_c","acc ~ vhf12 * condition","acc ~ group * lesion_vhf * condition","acc ~ grp_c * vhf_c * cond_c","acc ~ group * vhf12 * condition"):
    r=fp.lmm_wald(b,f); print(f, {k:(round(v["F"],2),round(v["p"],3)) for k,v in r.items()})
X=np.column_stack([np.ones(len(b)),b.vhf_c,b.cond_c,b.vhf_c*b.cond_c])
print("binom centered", {k:(round(v["F"],2),round(v["p"],4)) for k,v in fp.glmm_binomial(b.k.values.astype(float),b.n.values.astype(float),X,b.subject.values,["Intercept","vhf","cond","vhf:cond"]).items() if k[0]!="_"})
EOF
$TMPDIR/venv/bin/python e11.py
```

```
entries/johnson-2017/frontoparietal.py:828: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:828: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:828: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:828: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:828: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
entries/johnson-2017/frontoparietal.py:828: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
acc ~ lesion_vhf * condition {'lesion_vhf': (0.01, 0.915), 'condition': (2.84, 0.094), 'lesion_vhf:condition': (0.13, 0.715)}
acc ~ vhf_c * cond_c {'vhf_c': (0.38, 0.54), 'cond_c': (7.55, 0.007), 'vhf_c:cond_c': (0.13, 0.715)}
acc ~ vhf12 * condition {'vhf12': (0.01, 0.915), 'condition': (0.27, 0.602), 'vhf12:condition': (0.13, 0.715)}
acc ~ group * lesion_vhf * condition {'group': (0.22, 0.642), 'lesion_vhf': (0.63, 0.43), 'group:lesion_vhf': (1.85, 0.176), 'condition': (4.36, 0.038), 'group:condition': (1.55, 0.214), 'lesion_vhf:condition': (0.41, 0.525), 'group:lesion_vhf:condition': (2.04, 0.155)}
acc ~ grp_c * vhf_c * cond_c {'grp_c': (11.68, 0.001), 'vhf_c': (0.34, 0.558), 'grp_c:vhf_c': (0.01, 0.924), 'cond_c': (6.97, 0.009), 'grp_c:cond_c': (0.11, 0.74), 'vhf_c:cond_c': (0.37, 0.542), 'grp_c:vhf_c:cond_c': (2.04, 0.155)}
acc ~ group * vhf12 * condition {'group': (0.39, 0.534), 'vhf
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e12.py <<'EOF'
exec(open('setup.py').read())
rng=np.random.default_rng(5)
for band in ("dt","ab"):
    x=rng.standard_normal((90,8,385))
    F,_,_=fp.mtmconvol(x,fp.BANDS[band],0.1); z=fp.psi_z(F,1000,1)
    print(band,"white noise SD:",{k:round(float(np.nanstd(v)),2) for k,v in z.items()}, "frac|Z|>1.96:",{k:round(float(np.nanmean(np.abs(v)>1.96)),2) for k,v in z.items()})
    # directed: B = A delayed 
    a=rng.standard_normal((90,1,385+20)); lag=8 if band=="dt" else 3
    A=a[:,:,20:]; B=a[:,:,20-lag:385+20-lag]+0.5*rng.standard_normal((90,1,385))
    F,_,_=fp.mtmconvol(np.concatenate([A,B],1),fp.BANDS[band],0.1); z=fp.psi_z(F,1000,1)
    print(band,"A leads B by",lag,"samples: Z(A,B) median",{k:round(float(np.nanmedian(v[0,1])),2) for k,v in z.items()})
# surrogate from real data
for band in ("dt","ab"):
    for k in ("trialwise","nolte","literal"):
        v=np.stack([R[s][f"psisurr_{band}_{k}"] for s in CTRL+PFC])
        o=np.stack([R[s][f"psi_{band}_enc_2_{k}"] for s in CTRL+PFC])
        print(band,k,"surrogate SD %.2f frac>1.96 %.2f | observed SD %.2f frac>1.96 %.2f"%(np.nanstd(v),np.nanmean(np.abs(v)>1.96),np.nanstd(o),np.nanmean(np.abs(o)>1.96)))
EOF
$TMPDIR/venv/bin/python e12.py
```

```
dt white noise SD: {'nolte': 1.3, 'trialwise': 32.61, 'literal': 99.62} frac|Z|>1.96: {'nolte': 0.12, 'trialwise': 0.8, 'literal': 0.79}
dt A leads B by 8 samples: Z(A,B) median {'nolte': 2.03, 'trialwise': 7.95, 'literal': -12.5}
ab white noise SD: {'nolte': 1.39, 'trialwise': 34.14, 'literal': 78.92} frac|Z|>1.96: {'nolte': 0.13, 'trialwise': 0.82, 'literal': 0.84}
ab A leads B by 3 samples: Z(A,B) median {'nolte': 2.49, 'trialwise': 1.23, 'literal': 14.59}
dt trialwise surrogate SD 40.31 frac>1.96 0.91 | observed SD 35.52 frac>1.96 0.89
dt nolte surrogate SD 1.32 frac>1.96 0.13 | observed SD 1.26 frac>1.96 0.09
dt literal surrogate SD 103.84 frac>1.96 0.90 | observed SD 106.11 frac>1.96 0.90
ab trialwise surrogate SD 40.67 frac>1.96 0.92 | observed SD 37.22 frac>1.96 0.91
ab nolte surrogate SD 1.39 frac>1.96 0.14 | observed SD 1.46 frac>1.96 0.19
ab literal surrogate SD 87.00 frac>1.96 0.94 | observed SD 86.35 frac>1.96 0.94
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python -c "
import json;nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i in (2,6,8,31,48,62,74,78,56,36,42,50,53,59,65,68,71,81,33,19,16,22,28,25,10,13,39,45):
  print('=== cell',i); print(''.join(nb['cells'][i]['source']))
" | sed -n 1,400p | grep -v "^>" | head -150; curl -s -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/fieldtrip/fieldtrip/b3909bfecc5273652756ed2e41f84e9195f96186/specest/ft_specest_mtmconvol.m
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/b3909bfecc5273652756ed2e41f84e9195f96186/specest/ft_specest_mtmconvol.m | grep -n "nan\|NaN\|reqbegsample\|acttboi\|timboi" | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/b3909bfecc5273652756ed2e41f84e9195f96186/specest/ft_specest_mtmconvol.m | sed -n 300,365p
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/edit; cat > $TMPDIR/edit/cells1.py <<'PYEOF'
NEW = {}
NEW[3] = r'''scripts = {}
with tarfile.open(fileobj=io.BytesIO(fp.fetch("analysis_scripts.tar.gz")), mode="r:gz") as tf:
    for m in tf.getmembers():
        if m.isfile() and m.name.endswith(".m") and "/._" not in m.name:
            scripts[m.name.split("analysis_scripts/")[-1]] = tf.extractfile(m).read().decode("latin-1")
print(sorted(scripts))
def show(name, pattern):
    for i, line in enumerate(scripts[name].splitlines(), 1):
        if re.search(pattern, line):
            print(f"{name}:{i}: {line.strip()}")
show("tfr_stat_group.m", r"neighbours|minnbchan|numrandomization|clusteralpha|tail|layout|method =")
show("tfr_stat_group_hem.m", r"cfgl.channel|cfgr.channel|individual-|powspctrm-")
show("subfunctions/zbaseline.m", r"randsample|ntrials =")
show("psi_stat_group.m", r"for e = 1:nchan|subspctrm =")
show("fft_compute.m", r"method|foi|pad")
show("erp_compute.m", r"lpfreq|padding|cfgc.trials|cfgv.trials|ft_selectdata\(cfgv, proc\)|pretrial = ft_|avg - repmat")
show("subfunctions/subtracterp.m", r"cfg.trials =")
for name in ("subfunctions/psianalysis.m", "psi_compute.m", "tfr_compute.m"):
    print(f"\n----- {name}, full text -----")
    for i, line in enumerate(scripts[name].splitlines(), 1):
        print(f"{i:4d}  {line}")
import difflib
for new, old in (("subfunctions/psianalysis.m", "subfunctions/psianalysis_ver_0_60.m"), ("psi_compute.m", "psi_compute_ver_0_60.m")):
    print(f"\n----- {old} against {new} (unified diff, '-' lines are 0.60) -----")
    for line in difflib.unified_diff(scripts[old].splitlines(), scripts[new].splitlines(), old, new, lineterm="", n=0):
        print(line)
# FieldTrip's window rule at the pinned commit
ft_src = fp.fetch_url(f"https://raw.githubusercontent.com/fieldtrip/fieldtrip/{fp.FIELDTRIP_COMMIT}/specest/ft_specest_mtmconvol.m").decode()
print("\n----- ft_specest_mtmconvol.m at commit", fp.FIELDTRIP_COMMIT[:10], "lines 304-318 -----")
for i, line in enumerate(ft_src.splitlines()[303:318], 304):
    print(f"{i:4d}  {line}")
'''
PYEOF
echo done
```

```
done
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python - <<'EOF'
p='frontoparietal.py'; s=open(p).read()
s=s.replace('''def stream_subject_files(sid: str) -> dict:''','''def fetch_url(url: str) -> bytes:
    """A small public file from elsewhere, whole (FieldTrip's code at the pinned commit)."""
    with urllib.request.urlopen(url) as r:
        return r.read()


def stream_subject_files(sid: str) -> dict:''')
open(p,'w').write(s)
EOF
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
NEW[5] = None  # appended below
APPEND5 = r'''
# neighbour template: neighbours per channel, as loaded and matched to the labels
nn = ADJ.sum(1)
print("biosemi64 template neighbours per channel: median", int(np.median(nn)), "range", int(nn.min()), "to", int(nn.max()),
      "| channels with none:", [labels[i] for i in np.flatnonzero(nn == 0)])
print("  ", " ".join(f"{labels[i]}:{nn[i]}" for i in range(64)))
# trial-table epoch columns (H to J): differences between epoch starts, in ms
ep = pd.DataFrame({s: {"enc - pre": sorted(set((R[s]["csv"].t_enc - R[s]["csv"].t_pre).astype(int))),
                       "proc - enc - jitter": sorted(set((R[s]["csv"].t_proc - R[s]["csv"].t_enc - R[s]["csv"].jitter).astype(int)))}
                   for s in CTRL + PFC}).T
print("trial-table epoch starts: t_enc - t_pre takes the values", sorted({v for x in ep["enc - pre"] for v in x}),
      "ms and t_proc - t_enc - jitter", sorted({v for x in ep["proc - enc - jitter"] for v in x}), "ms, over every trial of every subject")
# rows per trial table, for the subjects recorded in two blocks (Table S1 misses)
for s in ["ctrl08", "pfc03", "pfc10", "pfc11", "pfc12", "pfc13", "pfc14"]:
    c = R[s]["csv"]
    per = c.groupby("block").agg(rows=("trial", "size"), first=("trial", "min"), last=("trial", "max"),
                                 dup_numbers=("trial", lambda x: int(x.duplicated().sum())))
    print(f"{s}: trial-table rows by file", per.to_dict("index"), "| total", len(c), "| derived trials", len(R[s]["encmain_trialinfo"]))
'''
NEW[6] = r'''**Do the segments share the clock of the trial table?** The Methods put time 0 of the
encoding-maintenance segment at the onset of the first shape, and the second shape at 200
ms, each shown for 200 ms to one visual hemifield. Three checks follow. (1) The trial tables'
epoch start columns (printed in the data check above). (2) The posterior ERP (P7, P8, P9, P10,
PO7, PO8, O1, O2), both hemifields, against zero across the 34 subjects at each time point; the
threshold is the 95th percentile of the largest |t| when each subject's sign is flipped at
random (1000 times); each subject's ERP is taken relative to its mean over the first 50 ms.
(3) A contrast between conditions, which an offset cannot mimic: the visual hemifield of
the stimuli, (a) as the lateralised posterior ERP (left minus right posterior channels, left
minus right hemifield) in the 14 patients, whose swap is known (right-lesioned patients'
channels are swapped back), and (b) decoded from single trials of all 64 channels in 100 ms
windows (cross-validated, area under the ROC curve, 0.5 = chance; helper `decode_auc`), with
trial type (identity or relation) as a second label. Lateralised stimuli give a
contralateral posterior response within about 100 to 300 ms, so the hemifield should be
decodable there if the segment is locked to the stimuli and the labels to the trials.'''
NEW[7] = r'''post = [L[c] for c in ("P7", "P8", "P9", "P10", "PO7", "PO8", "O1", "O2")]
def signflip_t(x, seed=11):
    tv = stats.ttest_1samp(x, 0).statistic
    rng_clock = np.random.default_rng(seed)
    nul = np.array([np.abs(stats.ttest_1samp(x * rng_clock.choice([-1, 1], len(x))[:, None], 0).statistic).max()
                    for _ in range(1000)])
    return tv, np.quantile(nul, 0.95)
def first_response(key, n_t):
    x = np.stack([(R[s][f"{key}_1"] + R[s][f"{key}_2"])[post].mean(0) / 2 for s in CTRL + PFC])[:, :n_t]
    x = x - x[:, :13].mean(1, keepdims=True)          # change from the first 50 ms
    return signflip_t(x)
tv, thr = first_response("erp_enc", 385)
tt = np.arange(len(tv)) / fp.FS
sig = np.flatnonzero(np.abs(tv) > thr)
print(f"(2) encoding-maintenance: threshold |t| > {thr:.2f}; first time above it {tt[sig[0]] * 1000:.0f} ms; "
      f"peak |t| {np.abs(tv).max():.1f} at {tt[np.abs(tv).argmax()] * 1000:.0f} ms")
for a, b in ((0, 0.06), (0.06, 0.12), (0.12, 0.2), (0.2, 0.28), (0.28, 0.4), (0.4, 0.8), (0.8, 1.5)):
    w = (tt >= a) & (tt < b)
    print(f"  {a * 1000:4.0f}-{b * 1000:4.0f} ms: max |t| = {np.abs(tv[w]).max():.1f}")
tv, thr = first_response("erp_proc", 231)
tt = np.arange(len(tv)) / fp.FS
sig = np.flatnonzero(np.abs(tv) > thr)
print(f"    processing: threshold {thr:.2f}; first time above it "
      f"{(tt[sig[0]] * 1000 if len(sig) else float('nan')):.0f} ms; peak |t| {np.abs(tv).max():.1f} at {tt[np.abs(tv).argmax()] * 1000:.0f} ms")
# (3a) lateralised posterior ERP by hemifield, patients
pl6 = [L[c] for c in ("P7", "PO7", "P9", "O1", "P5", "PO3")]
pr6 = [L[c] for c in ("P8", "PO8", "P10", "O2", "P6", "PO4")]
def lat(s):
    e1, e2 = R[s]["erp_enc_1"], R[s]["erp_enc_2"]
    d = (e1[pl6].mean(0) - e1[pr6].mean(0)) - (e2[pl6].mean(0) - e2[pr6].mean(0))
    return -d if pinfo.loc[s, "lesion_hem"] == "R" else d
tl, thr_l = signflip_t(np.stack([lat(s) for s in PFC]))
tt = np.arange(385) / fp.FS
print(f"(3a) lateralised posterior ERP, 14 patients: threshold |t| > {thr_l:.2f}; points above it: {int((np.abs(tl) > thr_l).sum())}; "
      f"max |t| {np.abs(tl).max():.2f} at {tt[np.abs(tl).argmax()] * 1000:.0f} ms")
print("     max |t| per 100 ms:", np.round([np.abs(tl[(tt >= a) & (tt < a + 0.1)]).max() for a in np.arange(0, 1.5, 0.1)], 1))
# (3b) decoding of the hemifield and the trial type from single trials
for seg, n_w in (("enc", 14), ("proc", 8), ("pre", 4)):
    for lab_ in ("vhf", "type"):
        A_ = np.stack([R[s][f"dec_{seg}_{lab_}"][:n_w] for s in CTRL + PFC])
        t_, p_ = stats.ttest_1samp(A_, 0.5)
        print(f"(3b) {seg:4s} {lab_:4s}: mean AUC per 100 ms window {np.round(A_.mean(0), 3)}")
        print(f"     {'':4s} {'':4s}  t(33) against 0.5 {np.round(t_, 1)}; windows with p < 0.05/{n_w}: {int((p_ < 0.05 / n_w).sum())}; "
              f"subjects' AUC range {A_.min():.2f} to {A_.max():.2f}")
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
NEW[29] = r'''# Parametrization (fitglme with numeric predictors fits them as given): each main effect is the
# simple effect where the other predictors are 0. Shown: lesioned hemifield coded 0/1 (1 =
# lesioned) and condition 1-3, as above; hemifield coded 1/2 (the data's own codes); both centred
# (hemifield -0.5/+0.5, condition -1/0/+1), whose main effects are averaged over the other factor.
b["vhf12"] = b.lesion_vhf + 1
b["vhf_c"] = b.lesion_vhf - 0.5
b["cond_c"] = b.condition - 2
m3 = {"linear, hemifield 0/1": fp.lmm_wald(b, "acc ~ lesion_vhf * condition"),
      "linear, hemifield 1/2": fp.lmm_wald(b, "acc ~ vhf12 * condition"),
      "linear, centred": fp.lmm_wald(b, "acc ~ vhf_c * cond_c")}
for nm, (hv, cv) in (("binomial logit, hemifield 0/1", ("lesion_vhf", "condition")), ("binomial logit, hemifield 1/2", ("vhf12", "condition")),
                     ("binomial logit, centred", ("vhf_c", "cond_c"))):
    X3 = np.column_stack([np.ones(len(b)), b[hv], b[cv], b[hv] * b[cv]]).astype(float)
    m3[nm] = fp.glmm_binomial(b.k.to_numpy(float), b.n.to_numpy(float), X3, b.subject.to_numpy(), ["Intercept", hv, cv, f"{hv}:{cv}"])
m3["linear, condition as factor (hemifield 0/1)"] = fp.lmm_wald(b, "acc ~ lesion_vhf * cond_f")
for k, v in m3.items():
    for term, r_ in v.items():
        if term.startswith("_"):
            continue
        print(f"{k:44s} {term:28s} beta {r_['beta']:+.4f}  F(1,{r_['df2']}) = {r_['F']:.2f}  p = {r_['p']:.3f}")
    if "_converged" in v:
        print(f"{k:44s} converged: {v['_converged']}")
print("\nvariant, full model (Table S3 first model), coding A:")
for k in ("full, linear, condition as number", "full, binomial logit, condition as number"):
    for term in ("lesion_vhf", "condition", "lesion_vhf:condition"):
        r_ = lm[k][term]
        print(f"  {k:42s} {term:22s} F = {r_['F']:.2f}  p = {r_['p']:.3f}")
b["grp_c"] = b.group - 0.5
for nm, f_ in (("full, linear, hemifield 1/2", "acc ~ group * vhf12 * condition"), ("full, linear, centred", "acc ~ grp_c * vhf_c * cond_c")):
    r_ = fp.lmm_wald(b, f_)
    print(f"  {nm:42s}", {k: (round(v["F"], 2), round(v["p"], 3)) for k, v in r_.items()})
bB = beh["B"]
r_B = fp.lmm_wald(bB, "acc ~ lesion_vhf * condition")
print("coding B, linear, hemifield 0/1:", {k: round(v["p"], 3) for k, v in r_B.items()})
bB = bB.assign(vhf_c=bB.lesion_vhf - 0.5, cond_c=bB.condition - 2)
print("coding B, linear, centred:", {k: round(v["p"], 3) for k, v in fp.lmm_wald(bB, "acc ~ vhf_c * cond_c").items()})
print("mean accuracy by hemifield (coding A, subject means of cells):", b.groupby("lesion_vhf").acc.mean().round(3).to_dict(),
      "| by condition:", b.groupby("condition").acc.mean().round(3).to_dict())
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
SUBST = {}  # (cell, old, new) textual substitutions in existing cells
SUBST[32] = [('''def hfor(s, h, coding="A"):
    if coding == "B" and s in PFC and pinfo.loc[s, "lesion_hem"] == "R":
        return 3 - h
    return h''', '''def hfor(s, h, coding="A"):
    """Derived hemifield code (= trial-table 1 left, 2 right) for the hemifield h of coding A
    (2 lesioned, 1 intact). B: swapped for right-lesioned patients; S1: swapped for every
    patient (the docs summary's coding, which reproduces Table S1)."""
    if coding == "B" and s in PFC and pinfo.loc[s, "lesion_hem"] == "R":
        return 3 - h
    if coding == "S1" and s in PFC:
        return 3 - h
    return h''')]
SUBST[34] = [('for coding in ("A", "B"):', 'for coding in ("A", "B", "S1"):')]
SUBST[37] = [('for coding, key in (("A", "erp_proc_{h}"), ("B", "erp_proc_{h}"), ("A", "erp_proc_codeidx_{h}")):',
              'for coding, key in (("A", "erp_proc_{h}"), ("B", "erp_proc_{h}"), ("S1", "erp_proc_{h}"), ("A", "erp_proc_codeidx_{h}")):')]
SUBST[40] = [('for coding in ("A", "B"):', 'for coding in ("A", "B", "S1"):')]
NEW[48] = r'''## Task-induced power

Readings run for the power claims (data check: the segments have no buffers):
- window **pad**: the 3/f windows run into the zero padding, so every frequency has values;
  **fit**: FieldTrip's rule (`ft_specest_mtmconvol.m` lines 305-317, printed above), NaN
  wherever the window leaves the segment, which leaves no baseline below 7 Hz and nothing at
  3-4 Hz; **matched** (helper `power_z_matched`): the task segments are cut into 500 ms pieces
  (encoding-maintenance 0-0.5, 0.5-1.0 and 1.0-1.5 s; processing 0-0.5 and 0.4-0.9 s), each
  padded as the 500 ms baseline is, and each position in a piece is scored on the baseline at
  the same position, so that the padding affects task and baseline alike (1 to 12 Hz only).
- r of the bootstrap: **hemifield** (`zbaseline.m`, the trials being scored) or **all** (the
  Methods' "number of trials in that subject's dataset").

Under pad the low frequencies are biased wherever the task segment is longer than the
baseline: the baseline is pooled over a 500 ms segment whose every time point is near an edge,
while the middle of a 1500 ms segment is not. The next cell measures this bias on stationary
noise, and the power claims then measure it on these recordings (pad against matched over the
same times).'''
NEW[49] = r'''t_enc_s = R[CTRL[0]]["tfr_enc_time"]
t_proc_s = R[CTRL[0]]["tfr_proc_time"]
def zstack(seg, h, reading="pad", r_mode="hemifield", coding="A", codeidx=False):
    """Power Z of controls and patients, (subjects, 64, 40, time)."""
    return (np.stack([fp.power_z(R[s], seg, hfor(s, h, coding), reading, r_mode, codeidx) for s in CTRL]),
            np.stack([fp.power_z(R[s], seg, hfor(s, h, coding), reading, r_mode, codeidx) for s in PFC]))
def band_course(z, chans, fmin, fmax, freqs=fp.FREQS):
    """Mean over channels and frequencies (NaN-aware) -> (subjects, time)."""
    fi = (freqs >= fmin) & (freqs <= fmax)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(z[:, [L[c] for c in chans]][:, :, fi], axis=(1, 2))
def matched_course(group, seg, chans, fmin, fmax, hs=(1, 2)):
    """Matched reading: (subjects, pieces, 51 positions), mean over the hemifields hs."""
    return np.stack([[np.mean([band_course(fp.power_z_matched(R[s], seg, k, h)[None], chans, fmin, fmax, fp.FREQS_M)[0]
                               for h in hs], 0) for k in range(len(fp.PIECES[seg]))] for s in group])
ANT_S4 = ["AF7", "F5", "F7", "FC5", "FT7"]
POST_S4 = ["P1", "P3", "P5", "P7", "P9", "PO3", "PO7", "O1"]
# Bias of the window readings on stationary noise: 90 trials of white noise, a 500 ms "baseline"
# and a 1500 ms "task" segment, 2-7 Hz Z (r = 90 of 180 baseline trials, as power_z computes it)
rng_bias = np.random.default_rng(12)
nb_, nt_ = 180, 90
f27 = np.arange(2, 8)
Fb, mb, _ = fp.mtmconvol(rng_bias.standard_normal((nb_, 1, 129)), f27, 0.01)
Ft, mt, tt_b = fp.mtmconvol(rng_bias.standard_normal((nt_, 1, 385)), f27, 0.01)
Pb, Pt = np.abs(Fb[:, 0]) ** 2, np.abs(Ft[:, 0]) ** 2
for rd, mbase, mtask in (("pad", np.ones_like(mb), np.ones_like(mt)), ("fit", mb, mt)):
    vals = np.where(mbase[None], Pb, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        mu, sd = np.nanmean(vals, (0, 2)), np.nanstd(vals, (0, 2), ddof=1)
        N = mbase.sum(1) * nb_
        z = (Pt.mean(0) - mu[:, None]) / (sd / np.sqrt(nt_) * np.sqrt((N - nt_) / (N - 1)))[:, None]
        z = np.where(mtask, z, np.nan)
        zc = np.nanmean(z, 0)
    print(f"noise, {rd}: 2-7 Hz Z over the 1500 ms segment every 100 ms", np.round(zc[::10], 1))
# matched reading on the same noise: 500 ms pieces scored position by position
mu_p, sd_p = Pb.mean(0), Pb.std(0, ddof=1)
zm = []
for s0 in (0, 128, 256):
    Fq, _, _ = fp.mtmconvol(rng_bias.standard_normal((nt_, 1, 129)), f27, 0.01)
    zm.append(((np.abs(Fq[:, 0]) ** 2).mean(0) - mu_p) / (sd_p / np.sqrt(nt_) * np.sqrt((nb_ - nt_) / (nb_ - 1))))
zm = np.concatenate(zm, 1).mean(0)
print("noise, matched: 2-7 Hz Z, mean %.2f, sd over positions %.2f, range %.1f to %.1f" % (zm.mean(), zm.std(), zm.min(), zm.max()))
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
SUBST[51] = [('''tab = pd.DataFrame(rows)
with pd.option_context("display.width", 250, "display.max_columns", 20):
    print(tab.round(2).to_string())''', '''# matched reading (r = trials of the hemifield)
for hf, hs in (("pooled", (1, 2)), (1, (1,)), (2, (2,))):
    me = matched_course(CTRL, "enc", ANT_S4, 2, 7, hs)          # (subjects, 3 pieces, 51)
    mp_ = matched_course(CTRL, "proc", ANT_S4, 2, 7, hs)        # (subjects, 2 pieces, 51)
    ge, gp = me.mean(0), mp_.mean(0)
    rows.append({"window": "matched", "r": "hemifield", "hemifield": hf,
                 "enc mean Z 0-0.4 s": ge[0][:41].mean(), "enc mean Z 0.4-1.5 s": np.concatenate([ge[0][41:], ge[1], ge[2]]).mean(),
                 "proc max group-mean Z": gp.max(), "proc frac. time group mean > 3.29": np.mean(gp > 3.29),
                 "max fraction of controls > 3.29 (proc)": np.mean(mp_ > 3.29, 0).max(),
                 "group-mean max lies in proc": bool(gp.max() > ge.max()),
                 "time of max (s, proc if in proc)": (fp.PIECES["proc"][np.unravel_index(gp.argmax(), gp.shape)[0]] / fp.FS
                                                      + np.unravel_index(gp.argmax(), gp.shape)[1] * 0.01) if gp.max() > ge.max() else
                                                     (fp.PIECES["enc"][np.unravel_index(ge.argmax(), ge.shape)[0]] / fp.FS
                                                      + np.unravel_index(ge.argmax(), ge.shape)[1] * 0.01)})
    if hf == "pooled":
        print("matched, pooled: controls' group-mean Z per piece, mean (max):",
              {f"enc {k}": f"{ge[k].mean():.2f} ({ge[k].max():.2f})" for k in range(3)},
              {f"proc {k}": f"{gp[k].mean():.2f} ({gp[k].max():.2f})" for k in range(2)})
        print("matched, pooled: max Z per control, processing", np.round(mp_.max((1, 2)), 1))
tab = pd.DataFrame(rows)
with pd.option_context("display.width", 250, "display.max_columns", 20):
    print(tab.round(2).to_string())
# the pad bias on these recordings: pad Z of the whole segment against matched Z over the same times
for seg, k in (("enc", 0), ("enc", 1), ("enc", 2), ("proc", 0), ("proc", 1)):
    s0 = fp.PIECES[seg][k] / fp.FS
    ts = t_enc_s if seg == "enc" else t_proc_s
    w = (ts >= s0 - 1e-9) & (ts <= s0 + 0.5 + 1e-9)
    zp_ = np.mean([band_course(zstack(seg, h)[0], ANT_S4, 2, 7)[:, w].mean() for h in (1, 2)])
    zm_ = matched_course(CTRL, seg, ANT_S4, 2, 7)[:, k].mean()
    print(f"controls, anterior 2-7 Hz, {seg} {s0:.2f}-{s0 + 0.5:.2f} s: pad Z {zp_:.2f}, matched Z {zm_:.2f}, difference {zp_ - zm_:+.2f}")''')]
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
SUBST[51].append(('ge[0][:41].mean(), "enc mean Z 0.4-1.5 s": np.concatenate([ge[0][41:], ge[1], ge[2]]).mean()',
                  'ge[0][:40].mean(), "enc mean Z 0.4-1.5 s": np.concatenate([ge[0][40:], ge[1], ge[2]]).mean()'))
SUBST[54] = [('''                ab_e = np.nanmean(band_course(pick(ze), POST_S4, 9, 24), 0)
                ab_p = np.nanmean(band_course(pick(zp), POST_S4, 9, 24), 0)''', '''                ab_es = band_course(pick(ze), POST_S4, 9, 24)
                ab_ps = band_course(pick(zp), POST_S4, 9, 24)
                ab_e, ab_p = np.nanmean(ab_es, 0), np.nanmean(ab_ps, 0)'''),
             ('''                                 "proc frac < -3.29": np.nanmean(ab_p < -3.29), "proc max Z": np.nanmax(ab_p),''',
              '''                                 "proc frac < -3.29": np.nanmean(ab_p < -3.29), "proc max Z": np.nanmax(ab_p),
                                 "(O7 b) maint frac majority < -1.96": np.mean(np.mean(ab_es[:, maint] < -1.96, 0) > 0.5),
                                 "(O7 b) proc frac majority < -3.29": np.mean(np.mean(ab_ps < -3.29, 0) > 0.5),''')]
NEW[57] = r'''ANT_LES = ["Fp1", "AF7", "AF3", "F1", "F3", "F5", "F7", "FT7", "FC5", "FC3", "FC1"]
lowtheta = {}
f34 = (fp.FREQS >= 3) & (fp.FREQS <= 4)
f2_40 = fp.FREQS >= 2
lt_rows = []
def lt_summary(res, reading, h, variant, f_mask=None):
    """Smallest p, and whether a cluster with p < 0.05 and patients' index below controls'
    covers 3-4 Hz in lesioned-hemisphere anterior channels."""
    ok = False
    for c in res["clusters"]:
        if c["p"] < 0.05 and c["sign"] > 0:
            m = c["mask"]
            chs = np.flatnonzero((m[:, f_mask] if f_mask is not None else m).reshape(m.shape[0], -1).any(1))
            ok = ok or any(HEM_LABELS[i] in ANT_LES for i in chs)
    lt_rows.append({"variant": variant, "reading": reading, "hemifield": h, "min p": round(minp(res), 3),
                    "min p, patients below": round(minp(res, 1), 3), "meets criterion": ok})
for h in (2, 1):
    z1, z2 = zstack("proc", h)
    i1, i2 = fp.hem_index(z1, labels), fp.hem_index(z2, labels)
    ra = fp.cluster_test(i1, i2, ADJ_HEM, seed=SEED["pow"])
    rb = fp.cluster_test(i1[:, :, f34].mean(2), i2[:, :, f34].mean(2), ADJ_HEM, seed=SEED["pow"])
    TESTS[("pow_hem", h, "a")] = ra
    TESTS[("pow_hem", h, "b")] = rb
    lt_summary(ra, "(a) chan x freq x time, 1-40 Hz", h, "coding A, pad", f34)
    lt_summary(rb, "(b) chan x time, 3-4 Hz", h, "coding A, pad")
    print(f"hemifield {h} ({'lesioned' if h == 2 else 'intact'}), (a) channel x frequency x time:")
    describe(ra, HEM_LABELS, [("frequency", fp.FREQS, "Hz"), ("time", t_proc_s * 1000, "ms")], n=4)
    for c in ra["clusters"]:
        if c["p"] < 0.05:
            m = c["mask"]
            cov34 = bool(m[:, f34].any())
            ant = [HEM_LABELS[i] for i in np.flatnonzero(m[:, f34].any((1, 2)))] if cov34 else []
            print(f"     p = {c['p']:.3f}, sign {c['sign']}: covers 3-4 Hz {cov34}; anterior channels at 3-4 Hz "
                  f"{[a for a in ant if a in ANT_LES]}")
    print(f"hemifield {h}, (b) channel x time, 3-4 Hz:")
    describe(rb, HEM_LABELS, [("time", t_proc_s * 1000, "ms")], n=3)
    for c in rb["clusters"]:
        if c["p"] < 0.05:
            lowtheta.setdefault(h, []).append([HEM_LABELS[i] for i in np.flatnonzero(c["mask"].any(1))])
    ai = [HEM_LABELS.index(c) for c in ANT_S4]
    print("   index 3-4 Hz, AF7-F5-F7-FC5-FT7, whole segment: controls %.2f, patients %.2f" % (
        np.nanmean(i1[:, ai][:, :, f34]), np.nanmean(i2[:, ai][:, :, f34])))
    # reading (a) on 2-40 Hz, the frequencies of tfr_compute.m
    r2 = fp.cluster_test(i1[:, :, f2_40], i2[:, :, f2_40], ADJ_HEM, seed=SEED["pow"])
    lt_summary(r2, "(a) chan x freq x time, 2-40 Hz", h, "coding A, pad", f34[f2_40])
print("significant 3-4 Hz clusters (reading b), channels:", lowtheta)
# variants: hemifield codings B and S1, the code's processing-trial selection, the matched window reading
for variant, kw in (("coding B, pad", {"coding": "B"}), ("coding S1, pad", {"coding": "S1"}),
                    ("tfr_compute.m trial selection, pad", {"codeidx": True})):
    for h in (2, 1):
        z1, z2 = zstack("proc", h, **kw)
        i1, i2 = fp.hem_index(z1, labels), fp.hem_index(z2, labels)
        lt_summary(fp.cluster_test(i1, i2, ADJ_HEM, seed=SEED["pow"]), "(a) chan x freq x time, 1-40 Hz", h, variant, f34)
        rb_ = fp.cluster_test(i1[:, :, f34].mean(2), i2[:, :, f34].mean(2), ADJ_HEM, seed=SEED["pow"])
        lt_summary(rb_, "(b) chan x time, 3-4 Hz", h, variant)
        ai = [HEM_LABELS.index(c) for c in ANT_S4]
        print(f"{variant}, hemifield {h}: index 3-4 Hz AF7-F5-F7-FC5-FT7, controls {np.nanmean(i1[:, ai][:, :, f34]):.2f}, "
              f"patients {np.nanmean(i2[:, ai][:, :, f34]):.2f}")
fm34 = (fp.FREQS_M >= 3) & (fp.FREQS_M <= 4)
for h in (2, 1):
    for k in range(2):
        def idx_m(s):
            return fp.hem_index(fp.power_z_matched(R[s], "proc", k, hfor(s, h))[None], labels)[0][:, fm34].mean(1)
        m1, m2 = np.stack([idx_m(s) for s in CTRL]), np.stack([idx_m(s) for s in PFC])
        rm_ = fp.cluster_test(m1, m2, ADJ_HEM, seed=SEED["pow"])
        lt_summary(rm_, f"(b) chan x time, 3-4 Hz, piece {k}", h, "coding A, matched")
        ai = [HEM_LABELS.index(c) for c in ANT_S4]
        print(f"matched, piece {k}, hemifield {h}: index AF7-F5-F7-FC5-FT7 controls {m1[:, ai].mean():.2f}, patients {m2[:, ai].mean():.2f}")
with pd.option_context("display.width", 250):
    print(pd.DataFrame(lt_rows).to_string())
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
SUBST[60] = [('''print(pd.DataFrame(nomain).round(3).to_string())''', '''# the code's processing-trial selection (tfr_compute.m applies the encmain indices to proc as stored)
for h in (2, 1):
    z1, z2 = zstack("proc", h, codeidx=True)
    r_ = fp.cluster_test(z1, z2, ADJ, seed=SEED["pow"])
    TESTS[("pow_main", "proc_codeidx", h, "pad")] = r_
    nomain.append({"segment": "proc, tfr_compute.m selection", "hemifield": h, "reading": "(a) pad", "min cluster p": minp(r_)})
    describe(r_, labels, [("frequency", fp.FREQS, "Hz"), ("time", t_proc_s * 1000, "ms")], n=2, pmax=0.2)
    for fmin, fmax in ((3, 4), (2, 7), (9, 24)):
        fi = (fp.FREQS >= fmin) & (fp.FREQS <= fmax)
        r_ = fp.cluster_test(z1[:, :, fi].mean(2), z2[:, :, fi].mean(2), ADJ, seed=SEED["pow"])
        nomain.append({"segment": "proc, tfr_compute.m selection", "hemifield": h, "reading": f"(b) {fmin}-{fmax} Hz", "min cluster p": minp(r_)})
print(pd.DataFrame(nomain).round(3).to_string())''')]
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
NEW[62] = r'''## Directional connectivity (PSI)

PSI Z per subject is computed in the helper under three readings (see its docstring):
**nolte** (PSI of the trial-averaged coherency, Nolte et al. 2008, the method the Methods cite,
Z on a null from one shuffle of the frequency bins), **trialwise** (the structure of
`psianalysis.m`: per-trial phase slopes averaged over trials, Z scored on the
frequency-shuffled trial-mean coherency, with the complex conjugate a cross-spectral density
has) and **literal** (`psianalysis.m` exactly as written, without the conjugate). The 0.60
version of the script (`psianalysis_ver_0_60.m`, printed above as a diff) does the same
arithmetic at each time point, but has no loop over time: `cs = squeeze(csd(r,:,:,:))` indexes
a five-dimensional array with four subscripts, which folds frequency and time into one
dimension, so `cs(:,:,fi)` for `fi = 1:nfidx` takes every frequency at the first time point only,
and `psi_compute_ver_0_60.m` calls it with two arguments (`psianalysis(pretrial,1)`) though it
takes one, which MATLAB rejects. The 0.60 code therefore cannot give the time courses of
Figures 3 and 4; the 0.61 code is followed, and its per-time-point arithmetic is that of 0.60.

The window reading is pad: under fit no delta-theta value exists at all (data check), and
alpha-beta exists only at the points listed there. Z is baseline corrected by the temporal mean
of the pretrial Z (`psi_compute.m`). Positive Z(A, B): A leads B. `psi_compute.m` selects the
processing trials with the processing segment's own trialinfo (`subtracterp.m`), which is
stored in the same order as its data, so the PSI uses the right trials and no code-selection
variant applies (unlike `erp_compute.m` and `tfr_compute.m`).

Below: the literal code's normalised cross-spectrum does not depend on channel A's phase
except for its sign; then the calibration of each reading's Z, on white noise, on a signal
in which A leads B, and on these recordings with the trial order shuffled independently per
channel (a surrogate with each channel's spectra and no consistent phase relation between
channels; encoding-maintenance, hemifield 2, every subject). A Z that is a Z has sd near 1
and |Z| > 1.96 in about 5% of pairs under these nulls.'''
SUBST[63] = [('''t_psi_enc = R[CTRL[0]]["psi_dt_enc_time"]''', '''rng_cal = np.random.default_rng(13)
for band in ("dt", "ab"):
    Fn, _, _ = fp.mtmconvol(rng_cal.standard_normal((90, 8, 385)), fp.BANDS[band], 0.1)
    zn = fp.psi_z(Fn, 1000, 1)
    print(f"white noise, {band}: sd of Z", {k: round(float(np.nanstd(v)), 2) for k, v in zn.items()},
          "| fraction |Z| > 1.96", {k: round(float(np.nanmean(np.abs(v) > 1.96)), 2) for k, v in zn.items()})
    lag = 8 if band == "dt" else 3          # samples (31 or 12 ms)
    src = rng_cal.standard_normal((90, 1, 405))
    A_, B_ = src[:, :, 20:], src[:, :, 20 - lag:405 - lag] + 0.5 * rng_cal.standard_normal((90, 1, 385))
    Fd, _, _ = fp.mtmconvol(np.concatenate([A_, B_], 1), fp.BANDS[band], 0.1)
    zd = fp.psi_z(Fd, 1000, 1)
    print(f"A leads B by {lag} samples, {band}: median Z(A, B) over time (positive is right)",
          {k: round(float(np.nanmedian(v[0, 1])), 2) for k, v in zd.items()})
cal = []
for band in ("dt", "ab"):
    for k in ("nolte", "trialwise", "literal"):
        v = np.stack([R[s][f"psisurr_{band}_{k}"] for s in CTRL + PFC])
        o = np.stack([R[s][f"psi_{band}_enc_2_{k}"] for s in CTRL + PFC])
        cal.append({"band": band, "reading": k, "surrogate sd": np.nanstd(v), "surrogate frac |Z|>1.96": np.nanmean(np.abs(v) > 1.96),
                    "surrogate max |Z|": np.nanmax(np.abs(v)), "data sd": np.nanstd(o), "data frac |Z|>1.96": np.nanmean(np.abs(o) > 1.96),
                    "data max |Z|": np.nanmax(np.abs(o))})
print(pd.DataFrame(cal).round(2).to_string())
t_psi_enc = R[CTRL[0]]["psi_dt_enc_time"]''')]
NEW[64] = r'''PFC_ROI = {"(b) Figure S4 ANTERIOR": ANT_S4}
if lowtheta.get(2):
    PFC_ROI["(a) power-lowtheta cluster"] = [c for c in lowtheta[2][0] if c in ANT_LES]
print("PFC regions of interest:", PFC_ROI)
PO_ROI = POST_S4
def roi_course(band, h, reading, roi, window="pad", coding="A"):
    """Baseline-corrected PSI Z from the PFC region to the parieto-occipital region, mean over
    pairs: (controls, time), (patients, time) for encoding-maintenance then processing."""
    a = [L[c] for c in roi]
    b = [L[c] for c in PO_ROI]
    def one(s):
        e = fp.psi_bc(R[s], band, "enc", hfor(s, h, coding), reading, window)[np.ix_(a, b)].mean((0, 1))
        p = fp.psi_bc(R[s], band, "proc", hfor(s, h, coding), reading, window)[np.ix_(a, b)].mean((0, 1))
        return e, p
    ce = [one(s) for s in CTRL]
    pe = [one(s) for s in PFC]
    return (np.stack([x[0] for x in ce]), np.stack([x[1] for x in ce])), (np.stack([x[0] for x in pe]), np.stack([x[1] for x in pe]))
COURSES = {}
PSI_READINGS = ("nolte", "trialwise", "literal")
for band in ("dt", "ab"):
    for reading in PSI_READINGS:
        for rn, roi in PFC_ROI.items():
            for h in (2, 1):
                for coding in ("A", "B"):
                    COURSES[(band, reading, rn, h, coding)] = roi_course(band, h, reading, roi, coding=coding)
def show_course(band, reading, rn, h, coding="A"):
    (ce, cp), (pe, pp_) = COURSES[(band, reading, rn, h, coding)]
    print(f"  {band} {reading:9s} {rn} h{h} coding {coding}: controls enc {np.round(ce.mean(0), 1)} proc {np.round(cp.mean(0), 1)}")
    print(f"  {'':2s} {'':9s} {'':{len(rn)}s}    {'':9s}  patients enc {np.round(pe.mean(0), 1)} proc {np.round(pp_.mean(0), 1)}")
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
NEW[66] = r'''near400 = (t_psi_enc >= 0.3 - 1e-6) & (t_psi_enc <= 0.5 + 1e-6)
rows = []
for reading in PSI_READINGS:
    for rn in PFC_ROI:
        for coding in ("A", "B"):
            for h in (2, 1):
                (ce, _), (pe, _) = COURSES[("dt", reading, rn, h, coding)]
                for gname, x in (("controls", ce), ("patients", pe)):
                    rows.append({"reading": reading, "ROI": rn, "coding": coding, "hemifield": h, "group": gname,
                                 "min group-mean Z 300-500 ms": x.mean(0)[near400].min(),
                                 "fraction of subjects <= -9 at some point there": np.mean((x[:, near400] <= -9).any(1)),
                                 "fraction <= -1.96": np.mean((x[:, near400] <= -1.96).any(1))})
with pd.option_context("display.width", 250, "display.max_rows", 100):
    print(pd.DataFrame(rows).round(2).to_string())
for reading in PSI_READINGS:
    show_course("dt", reading, list(PFC_ROI)[0], 2)
'''
NEW[69] = r'''maint = t_psi_enc >= 0.4 - 1e-6
early = t_psi_proc <= 0.45
rows = []
for reading in PSI_READINGS:
    for rn in PFC_ROI:
        for coding in ("A", "B"):
            for h in (2, 1):
                (ce, cp), (pe, pp_) = COURSES[("dt", reading, rn, h, coding)]
                gc = np.concatenate([ce.mean(0), cp.mean(0)])
                gpat = np.concatenate([pe.mean(0)[maint], pp_.mean(0)])
                rows.append({"reading": reading, "ROI": rn, "coding": coding, "hemifield": h,
                             "ctrl max Z maintenance": ce.mean(0)[maint].max(),
                             "ctrl max Z early proc": cp.mean(0)[early].max(),
                             "ctrl max lies in early proc": bool(np.argmax(gc) >= len(ce.mean(0)) and np.argmax(gc) - len(ce.mean(0)) < early.sum()),
                             "patients max Z (maint+proc)": gpat.max(),
                             "ctrl majority > 9 early proc": bool((np.mean(cp[:, early] >= 9, 0) > 0.5).any()),
                             "patients majority < 1.96 throughout": bool((np.mean(np.concatenate([pe[:, maint], pp_], 1) < 1.96, 0) > 0.5).all())})
with pd.option_context("display.width", 250, "display.max_rows", 100):
    print(pd.DataFrame(rows).round(2).to_string())
for reading in PSI_READINGS:
    show_course("dt", reading, list(PFC_ROI)[0], 2)
'''
NEW[72] = r'''rows = []
for reading in PSI_READINGS:
    for rn in PFC_ROI:
        for coding in ("A", "B"):
            for h in (2, 1):
                (ce, cp), (pe, pp_) = COURSES[("ab", reading, rn, h, coding)]
                for gname, e, p in (("controls", ce, cp), ("patients", pe, pp_)):
                    rows.append({"reading": reading, "ROI": rn, "coding": coding, "hemifield": h, "group": gname,
                                 "enc frac < -1.96": np.mean(e.mean(0) < -1.96), "proc frac < -1.96": np.mean(p.mean(0) < -1.96),
                                 "enc frac < 0": np.mean(e.mean(0) < 0), "proc frac < 0": np.mean(p.mean(0) < 0),
                                 "median Z": np.median(np.concatenate([e.mean(0), p.mean(0)])),
                                 "min, max group-mean Z": (round(float(min(e.mean(0).min(), p.mean(0).min())), 2),
                                                           round(float(max(e.mean(0).max(), p.mean(0).max())), 2))})
with pd.option_context("display.width", 250, "display.max_rows", 100):
    print(pd.DataFrame(rows).round(2).to_string())
for reading in PSI_READINGS:
    show_course("ab", reading, list(PFC_ROI)[0], 2)
# window reading fit, alpha-beta, where values exist
for reading in PSI_READINGS:
    a = [L[c] for c in ANT_S4]; b_ = [L[c] for c in PO_ROI]
    for h in (2, 1):
        v = np.stack([np.concatenate([fp.psi_bc(R[s], "ab", "enc", h, reading, "fit")[np.ix_(a, b_)].mean((0, 1)),
                                      fp.psi_bc(R[s], "ab", "proc", h, reading, "fit")[np.ix_(a, b_)].mean((0, 1))]) for s in CTRL + PFC])
        g = np.nanmean(v[:len(CTRL)], 0)
        print(f"fit window, {reading}, h{h}: controls' group-mean Z where defined {np.round(g[np.isfinite(g)], 1)}")
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e13.py <<'EOF'
exec(open('setup.py').read())
PAIRS, PADJ = fp.pair_adjacency(ADJ, "pairs"); _, SADJ = fp.pair_adjacency(ADJ, "seed")
def pp(band,seg,h,reading):
    f=lambda s: fp.psi_bc(R[s],band,seg,h,reading)[PAIRS[:,0],PAIRS[:,1]]
    return np.stack([f(s) for s in CTRL]), np.stack([f(s) for s in PFC])
x1,x2=pp("dt","enc",2,"nolte")
for nm,(adj,grp,mn) in {"c":(SADJ,PAIRS[:,0],2),"a":(None,None,0),"b":(PADJ,None,2)}.items():
    t=time.time(); r=fp.cluster_test(x1,x2,adj,seed=404,minnbchan=mn,node_groups=grp); print(nm, time.time()-t, sum(c["p"]<0.05 for c in r["clusters"]))
# shuffled labels per-seed
rng=np.random.default_rng(1); X=np.concatenate([x1,x2]); pm=rng.permutation(34)
t=time.time(); r=fp.cluster_test(X[pm[:20]],X[pm[20:]],SADJ,seed=404,minnbchan=2,node_groups=PAIRS[:,0]); print("shuffled", time.time()-t, sum(c["p"]<0.05 for c in r["clusters"]))
z=fp.power_z(R[CTRL[0]],"proc",2)
z1=np.stack([fp.hem_index(fp.power_z(R[s],"proc",2)[None],labels)[0] for s in CTRL]); z2=np.stack([fp.hem_index(fp.power_z(R[s],"proc",2)[None],labels)[0] for s in PFC])
t=time.time(); r=fp.cluster_test(z1,z2,ADJ_HEM,seed=303); print("pow hem a", time.time()-t)
EOF
$TMPDIR/venv/bin/python e13.py
```

```
c 4.276983737945557 3
a 2.5448074340820312 0
b 10.978395938873291 0
shuffled 4.207988262176514 1
pow hem a 5.81732439994812
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit/cells1.py <<'PYEOF'
NEW[74] = r'''### psi-deltatheta-group-clusters
> Across all 64 by 64 channel pairs, delta-theta PSI differs between groups intermittently
> during encoding and maintenance and in a sustained way during active processing.

Clustering readings: (a) per pair over time and (b) over time and pairs whose both channels
are equal or neighbours, the claims file's; (c) per seed channel A, over neighbours of B and
time, each seed its own test (`psi_stat_group.m`). Reading (c) tests each of the 64 seeds at
cluster p < 0.05 with no correction across seeds, so it finds clusters by chance; its
false-positive rate is measured below by running it with the group labels shuffled. PSI
readings nolte and trialwise under every clustering, literal under (c); hemifield codings A
and B.'''
NEW[75] = r'''PAIRS, PADJ = fp.pair_adjacency(ADJ, "pairs")
_, SADJ = fp.pair_adjacency(ADJ, "seed")
CLUST = {"(a) per pair": (None, None, 0), "(b) pairs": (PADJ, None, 2), "(c) per seed": (SADJ, PAIRS[:, 0], 2)}
def psi_pairs(band, seg, h, reading, coding="A"):
    def one(s):
        v = fp.psi_bc(R[s], band, seg, hfor(s, h, coding), reading)
        return v[PAIRS[:, 0], PAIRS[:, 1]]
    return np.stack([one(s) for s in CTRL]), np.stack([one(s) for s in PFC])
def coverage(res, times, pthr=0.05):
    """Times (ms) covered by any cluster with p < pthr, by sign."""
    out = {}
    for c in res["clusters"]:
        if c["p"] < pthr:
            ti = np.flatnonzero(c["mask"].any(0))
            out.setdefault(c["sign"], set()).update(np.round(times[ti] * 1000).astype(int).tolist())
    return {k: sorted(v) for k, v in out.items()}
PSI_TESTS = {}
def run_psi(band, readings_clust, psi_readings, codings=("A",)):
    rows = []
    for reading in psi_readings:
        for coding in codings:
            for seg, tms in (("enc", t_psi_enc), ("proc", t_psi_proc)):
                for h in (2, 1):
                    x1, x2 = psi_pairs(band, seg, h, reading, coding)
                    for cn in readings_clust:
                        adj, grp, mn = CLUST[cn]
                        r_ = fp.cluster_test(x1, x2, adj, seed=SEED["psi"], minnbchan=mn, node_groups=grp)
                        PSI_TESTS[(band, reading, coding, seg, h, cn)] = r_
                        cov = coverage(r_, tms)
                        nsig = sum(c["p"] < 0.05 for c in r_["clusters"])
                        rows.append({"PSI": reading, "coding": coding, "segment": seg, "hemifield": h, "clustering": cn,
                                     "min p": round(minp(r_), 3), "significant clusters": nsig,
                                     "ms covered, controls > patients": cov.get(1, []),
                                     "ms covered, patients > controls": cov.get(-1, [])})
    return pd.DataFrame(rows)
def perseed_null(band, reading, n_shuffle, seed):
    """Reading (c) with the 34 subjects' group labels shuffled: significant clusters per test."""
    rng_ps = np.random.default_rng(seed)
    out = []
    for i in range(n_shuffle):
        seg, h = (("enc", 2), ("enc", 1), ("proc", 2), ("proc", 1))[i % 4]
        x1, x2 = psi_pairs(band, seg, h, reading)
        X_ = np.concatenate([x1, x2])[rng_ps.permutation(len(x1) + len(x2))]
        r_ = fp.cluster_test(X_[:len(x1)], X_[len(x1):], SADJ, seed=SEED["psi"], minnbchan=2, node_groups=PAIRS[:, 0])
        out.append(sum(c["p"] < 0.05 for c in r_["clusters"]))
    return np.array(out)
'''
NEW[76] = r'''t_psi_tests = time.time()
dt_tab = pd.concat([run_psi("dt", list(CLUST), ["nolte", "trialwise"], ("A", "B")), run_psi("dt", ["(c) per seed"], ["literal"])])
with pd.option_context("display.width", 300, "display.max_colwidth", 80, "display.max_rows", 100):
    print(dt_tab.to_string())
print("windows of the paper: lesioned (h2) enc 100-200 and 700-800 ms, proc 100-700 ms; intact (h1) enc 200-300 and 1000-1200 ms, proc 0-500 ms")
nul_dt = perseed_null("dt", "nolte", 20, 21)
print(f"reading (c) with group labels shuffled (20 tests, nolte): significant clusters per test {nul_dt.tolist()}; "
      f"mean {nul_dt.mean():.1f}; tests with at least one {int((nul_dt > 0).sum())} of {len(nul_dt)}")
print(f"PSI tests took {(time.time() - t_psi_tests) / 60:.1f} min")
'''
NEW[79] = r'''rows = []
for reading in PSI_READINGS:
    for coding in (("A", "B") if reading == "nolte" else ("A",)):
        for mode in ("ft_count", "out_signed", "out_count", "abs_both"):
            for h in (2, 1):
                def deg(s):
                    base = fp.degree(fp.psi_raw(R[s], "dt", "pre", None, reading), mode).mean(-1)
                    return fp.degree(fp.psi_raw(R[s], "dt", "proc", hfor(s, h, coding), reading), mode) - base[:, None]
                d1 = np.stack([deg(s) for s in CTRL]); d2 = np.stack([deg(s) for s in PFC])
                r_ = fp.cluster_test(d1, d2, ADJ, seed=SEED["deg"])
                TESTS[("deg", reading, coding, mode, h)] = r_
                for c in r_["clusters"][:3]:
                    if c["p"] >= 0.1:
                        continue
                    ti = np.flatnonzero(c["mask"].any(0))
                    ch = [labels[i] for i in np.flatnonzero(c["mask"].any(1))]
                    rows.append({"PSI": reading, "coding": coding, "degree": mode, "hemifield": h, "p": round(c["p"], 3),
                                 "sign (+ controls > patients)": c["sign"], "ms": (t_psi_proc[ti] * 1000).round().astype(int).tolist(),
                                 "channels": " ".join(ch)})
                if not any(c["p"] < 0.1 for c in r_["clusters"]):
                    rows.append({"PSI": reading, "coding": coding, "degree": mode, "hemifield": h, "p": round(minp(r_), 3),
                                 "sign (+ controls > patients)": None, "ms": [], "channels": ""})
with pd.option_context("display.width", 300, "display.max_colwidth", 120, "display.max_rows", 100):
    print(pd.DataFrame(rows).to_string())
for reading in PSI_READINGS:
    z_ = np.stack([fp.psi_raw(R[s], "dt", "pre", None, reading) for s in CTRL + PFC])
    print(f"{reading}: fraction of baseline connections counted as true (|Z| > 1.96): {np.nanmean(np.abs(z_) > 1.96):.2f}")
'''
NEW[82] = r'''ab_tab = pd.concat([run_psi("ab", list(CLUST), ["nolte", "trialwise"], ("A", "B")), run_psi("ab", ["(c) per seed"], ["literal"])])
with pd.option_context("display.width", 300, "display.max_colwidth", 80, "display.max_rows", 100):
    print(ab_tab.to_string())
for crit_ in (["(a) per pair", "(b) pairs"], ["(c) per seed"]):
    sub = ab_tab[ab_tab.clustering.isin(crit_)]
    print(f"{' and '.join(crit_)}: tests {len(sub)}, with a cluster p < 0.05: {int((sub['min p'] < 0.05).sum())}; smallest p {sub['min p'].min():.3f}")
nul_ab = perseed_null("ab", "nolte", 20, 22)
print(f"reading (c) with group labels shuffled (20 tests, nolte): significant clusters per test {nul_ab.tolist()}; "
      f"mean {nul_ab.mean():.1f}; tests with at least one {int((nul_ab > 0).sum())} of {len(nul_ab)}")
for reading in PSI_READINGS:
    for h in (2, 1):
        (ce, cp), (pe, pp_) = COURSES[("ab", reading, list(PFC_ROI)[0], h, "A")]
        print(f"{reading}, h{h}: controls minus patients, PFC to parieto-occipital Z, enc {np.mean(ce) - np.mean(pe):+.2f}, proc {np.mean(cp) - np.mean(pp_):+.2f}")
print(f"all group tests took {(time.time() - t_tests) / 60:.1f} min; whole notebook so far {(time.time() - T0) / 60:.1f} min; "
      f"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e14.py <<'EOF'
import sys, pickle, os; sys.path.insert(0,'entries/johnson-2017')
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, frontoparietal as fp
from concurrent.futures import ProcessPoolExecutor
def one(sid):
    d=fp.read_derived(fp.stream_subject_files(sid)["derived"])
    ti=d["encmain"]["trialinfo"]; out={}
    for seg,x,info in (("enc",d["encmain"]["data"],ti),("proc",d["proc"]["data"],d["proc"]["trialinfo"]),("pre",d["pretrial"]["data"],ti)):
        out[f"dec_{seg}_vhf"]=fp.decode_auc(x.astype(float),info[:,2],seed=1); out[f"dec_{seg}_type"]=fp.decode_auc(x.astype(float),info[:,3],seed=2)
    return sid,out
if __name__=="__main__":
    R=pickle.load(open('/tmp/claude-1001/R.pkl','rb'))
    with ProcessPoolExecutor(4) as ex:
        for sid,o in ex.map(one,fp.SUBJECTS): R[sid].update(o)
    pickle.dump(R,open('/tmp/claude-1001/R.pkl','wb'))
    A=np.stack([R[s]["dec_enc_vhf"] for s in fp.SUBJECTS]); print(A.mean(0).round(3))
    A=np.stack([R[s]["dec_proc_vhf"] for s in fp.SUBJECTS]); print(A.mean(0).round(3))
EOF
date -u; $TMPDIR/venv/bin/python e14.py; date -u
```

```
Tue Dec  8 04:56:10 UTC 2026
[0.533 0.515 0.515 0.534 0.513 0.521 0.517 0.489 0.504 0.495 0.52  0.509
 0.5   0.506]
[0.494 0.51  0.509 0.486 0.505 0.508 0.504 0.509]
Tue Dec  8 04:57:26 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit/apply.py <<'PYEOF'
import json, sys
exec(open('/tmp/claude-1001/edit/cells1.py').read())
p = 'entries/johnson-2017/reproduce_johnson_2017.ipynb'
nb = json.load(open(p))
def setsrc(i, s):
    lines = s.split("\n")
    nb['cells'][i]['source'] = [l + "\n" for l in lines[:-1]] + ([lines[-1]] if lines[-1] else [])
for i, s in NEW.items():
    if s is None: continue
    setsrc(i, s.rstrip("\n"))
src5 = "".join(nb['cells'][5]['source'])
if "neighbours per channel" not in src5:
    setsrc(5, src5.rstrip("\n") + "\n" + APPEND5.rstrip("\n"))
for i, subs in SUBST.items():
    s = "".join(nb['cells'][i]['source'])
    for old, new in subs:
        if old not in s:
            if new in s: continue
            sys.exit(f"cell {i}: text not found: {old[:60]}")
        s = s.replace(old, new)
    setsrc(i, s)
for c in nb['cells']:
    if c['cell_type'] == 'code':
        c['outputs'] = []; c['execution_count'] = None
json.dump(nb, open(p, 'w'), indent=1, ensure_ascii=False)
open(p, 'a').write("\n")
print("applied")
PYEOF
cd  cp entries/johnson-2017/reproduce_johnson_2017.ipynb $TMPDIR/nb_backup.ipynb; $TMPDIR/venv/bin/python $TMPDIR/edit/apply.py; git diff --stat entries/johnson-2017/
```

```
applied
 entries/johnson-2017/frontoparietal.py            | 104 +++-
 entries/johnson-2017/reproduce_johnson_2017.ipynb | 577 ++++++++++++++++------
 2 files changed, 529 insertions(+), 152 deletions(-)
```

**Agent calls Bash**

```bash
cd  git diff entries/johnson-2017/reproduce_johnson_2017.ipynb | head -30; tail -c 200 entries/johnson-2017/reproduce_johnson_2017.ipynb | od -c | tail -3
```

```
diff --git a/entries/johnson-2017/reproduce_johnson_2017.ipynb b/entries/johnson-2017/reproduce_johnson_2017.ipynb
index 92015c0..04bfe3f 100644
--- a/entries/johnson-2017/reproduce_johnson_2017.ipynb
+++ b/entries/johnson-2017/reproduce_johnson_2017.ipynb
@@ -110,13 +110,25 @@
     "            print(f\"{name}:{i}: {line.strip()}\")\n",
     "show(\"tfr_stat_group.m\", r\"neighbours|minnbchan|numrandomization|clusteralpha|tail|layout|method =\")\n",
     "show(\"tfr_stat_group_hem.m\", r\"cfgl.channel|cfgr.channel|individual-|powspctrm-\")\n",
-    "show(\"tfr_compute.m\", r\"cfgc.trials|cfgv.trials|ft_selectdata\\(cfgv, proc\\)|foi|t_ftimwin|pad|toi_res =\")\n",
     "show(\"subfunctions/zbaseline.m\", r\"randsample|ntrials =\")\n",
-    "show(\"psi_compute.m\", r\"subtracterp|toi_res =|threshold|cfggt.method|fmin = |psianalysis\\(\")\n",
-    "show(\"subfunctions/psianalysis.m\", r\"csd\\(|ppsub\\(|psisub\\(|nulldist\\(:|psimtx\\(\")\n",
     "show(\"psi_stat_group.m\", r\"for e = 1:nchan|subspctrm =\")\n",
     "show(\"fft_compute.m\", r\"method|foi|pad\")\n",
-    "show(\"erp_compute.m\", r\"lpfreq|padding|cfgc.trials|ft_selectdata\\(cfgv, proc\\)\")"
+    "show(\"erp_compute.m\", r\"lpfreq|padding|cfgc.trials|cfgv.trials|ft_selectdata\\(cfgv, proc\\)|pretrial = ft_|avg - repmat\")\n",
+    "show(\"subfunctions/subtracterp.m\", r\"cfg.trials =\")\n",
+    "for name in (\"subfunctions/psianalysis.m\", \"psi_compute.m\", \"tfr_compute.m\"):\n",
+    "    print(f\"\\n----- {name}, full text -----\")\n",
+    "    for i, line in enumerate(scripts[name].splitlines(), 1):\n",
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit/devrun.py <<'PYEOF'
import json, sys, io, contextlib, traceback, time, os
os.chdir('entries/johnson-2017')
sys.path.insert(0, '.')
import matplotlib; matplotlib.use("Agg")
nb = json.load(open('reproduce_johnson_2017.ipynb'))
only = set(int(x) for x in sys.argv[1].split(",")) if len(sys.argv) > 1 and sys.argv[1] else None
ns = {}
state = '/tmp/claude-1001/devstate.pkl'
for i, c in enumerate(nb['cells']):
    if c['cell_type'] != 'code': continue
    src = "".join(c['source'])
    if i == 4:
        src = src.replace("R = fp.process_all(fp.SUBJECTS, workers=4)", "import pickle; R = pickle.load(open('/tmp/claude-1001/R.pkl','rb'))")
    t = time.time()
    print(f"\n######## cell {i} {c.get('metadata',{}).get('tags')}", flush=True)
    try:
        exec(compile(src, f"cell{i}", "exec"), ns)
    except Exception:
        traceback.print_exc(); print("FAILED at cell", i); break
    print(f"######## cell {i} took {time.time()-t:.1f} s", flush=True)
PYEOF
cd  date -u; OMP_NUM_THREADS=4 $TMPDIR/venv/bin/python $TMPDIR/edit/devrun.py > $TMPDIR/dev_out.txt 2>&1; date -u; grep -n "FAILED\|took" $TMPDIR/dev_out.txt | tail -50
```

```
Tue Dec  8 04:57:50 UTC 2026
Tue Dec  8 04:57:54 UTC 2026
42:######## cell 1 took 3.0 s
583:######## cell 3 took 0.2 s
587:loading and per-subject computation took 0.0 min; peak memory of this process 0.72 GB
588:######## cell 4 took 0.5 s
718:FAILED at cell 5
```

**Agent calls Bash**

```bash
sed -n 690,720p $TMPDIR/dev_out.txt
```

```
ctrl18     0.992     0.975        0.98        0.99           False            True
ctrl19     0.972     0.991        0.99        0.97           False            True
ctrl20     0.944     0.934        0.94        0.94            True            True
pfc01      0.875     0.850        0.88        0.85            True           False
pfc02      0.650     0.683        0.65        0.68            True           False
pfc03      0.981     0.983        0.98        0.98            True            True
pfc04      0.825     0.850        0.83        0.85            True           False
pfc05      0.908     0.883        0.91        0.88            True           False
pfc06      0.967     0.942        0.97        0.94            True           False
pfc07      0.808     0.917        0.81        0.92            True           False
pfc08      0.967     0.917        0.97        0.92            True           False
pfc09      0.859     0.963        0.86        0.96            True           False
pfc10      0.908     0.950        0.88        0.92           False           False
pfc11      0.692     0.650        0.79        0.70           False           False
pfc12      0.950     0.950        0.92        0.89           False           False
pfc13      0.950     0.917        0.92        0.88           False           False
pfc14      0.838     0.796        0.82        0.80           False           False
controls: docs 'vhf_lesion' equals the trial-table accuracy of hemifield 1 in 10, of hemifield 2 in 10 of 20 (within 0.006)
patients: docs 'vhf_lesion' equals the trial-table accuracy of hemifield 1 in 9, of hemifield 2 in 1 of 14 (within 0.006)
docs summary: patients 14 controls 20 | patient males 5 | control males 11
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A12 "Traceback" $TMPDIR/dev_out.txt | head -30
```

```
626-pfc14           183             178           1     178         True              [2]             True           True            False  ([129], [385], [231])  (255.64, 256.0, 256.0)       False            False            0.19
627-
628:subjects: controls Traceback (most recent call last):
629-  File "/tmp/claude-1001/edit/devrun.py", line 17, in <module>
630-    exec(compile(src, f"cell{i}", "exec"), ns)
631-  File "cell5", line 103, in <module>
632-  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/pandas/core/generic.py", line 6781, in astype
633-    new_data = self._mgr.astype(dtype=dtype, errors=errors)
634-               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
635-  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/pandas/core/internals/managers.py", line 632, in astype
636-    return self.apply("astype", dtype=dtype, errors=errors)
637-           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
638-  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/pandas/core/internals/managers.py", line 456, in apply
639-    applied = getattr(b, f)(**kwargs)
640-              ^^^^^^^^^^^^^^^^^^^^^^^
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; sed -i 's|^nb = json.load(open(p))|nb = json.load(open("/tmp/claude-1001/nb_backup.ipynb"))|' apply.py; $TMPDIR/venv/bin/python - <<'EOF'
p='/tmp/claude-1001/edit/cells1.py'; s=open(p).read()
s=s.replace('''ep = pd.DataFrame({s: {"enc - pre": sorted(set((R[s]["csv"].t_enc - R[s]["csv"].t_pre).astype(int))),
                       "proc - enc - jitter": sorted(set((R[s]["csv"].t_proc - R[s]["csv"].t_enc - R[s]["csv"].jitter).astype(int)))}
                   for s in CTRL + PFC}).T''','''ep = pd.DataFrame({s: {"enc - pre": sorted(set((R[s]["csv"].t_enc - R[s]["csv"].t_pre).dropna().astype(int))),
                       "proc - enc - jitter": sorted(set((R[s]["csv"].t_proc - R[s]["csv"].t_enc - R[s]["csv"].jitter).dropna().astype(int))),
                       "rows without times": int(R[s]["csv"][["t_pre", "t_enc", "t_proc"]].isna().any(axis=1).sum())}
                   for s in CTRL + PFC}).T''')
s=s.replace('''"ms and t_proc - t_enc - jitter", sorted({v for x in ep["proc - enc - jitter"] for v in x}), "ms, over every trial of every subject")''','''"ms and t_proc - t_enc - jitter", sorted({v for x in ep["proc - enc - jitter"] for v in x}), "ms, over every trial with times;",
      "rows without times:", int(ep["rows without times"].sum()))''')
open(p,'w').write(s)
EOF
$TMPDIR/venv/bin/python apply.py && cd  && OMP_NUM_THREADS=4 $TMPDIR/venv/bin/python $TMPDIR/edit/devrun.py > $TMPDIR/dev_out.txt 2>&1; date -u; grep -n "FAILED\|took" $TMPDIR/dev_out.txt | tail -50
```

```
applied
Tue Dec  8 04:58:16 UTC 2026
42:######## cell 1 took 0.7 s
583:######## cell 3 took 0.1 s
587:loading and per-subject computation took 0.0 min; peak memory of this process 0.71 GB
588:######## cell 4 took 0.4 s
698:######## cell 5 took 0.1 s
716:FAILED at cell 7
```

**Agent calls Bash**

```bash
sed -n 690,730p $TMPDIR/dev_out.txt
```

```
trial-table epoch starts: t_enc - t_pre takes the values [1900] ms and t_proc - t_enc - jitter [1400] ms, over every trial with times; rows without times: 43
ctrl08: trial-table rows by file {'summary_file_trial_1.csv': {'rows': 123, 'first': 1, 'last': 240, 'dup_numbers': 0}, 'summary_file_trial_2.csv': {'rows': 116, 'first': 81, 'last': 196, 'dup_numbers': 0}} | total 239 | derived trials 180
pfc03: trial-table rows by file {'summary_file_trial_1.csv': {'rows': 100, 'first': 21, 'last': 120, 'dup_numbers': 0}, 'summary_file_trial_2.csv': {'rows': 120, 'first': 2, 'last': 240, 'dup_numbers': 0}} | total 220 | derived trials 109
pfc10: trial-table rows by file {'summary_file_trial_1.csv': {'rows': 120, 'first': 1, 'last': 120, 'dup_numbers': 0}, 'summary_file_trial_2.csv': {'rows': 120, 'first': 2, 'last': 240, 'dup_numbers': 0}} | total 240 | derived trials 220
pfc11: trial-table rows by file {'summary_file_trial_1.csv': {'rows': 120, 'first': 1, 'last': 120, 'dup_numbers': 0}, 'summary_file_trial_2.csv': {'rows': 120, 'first': 121, 'last': 240, 'dup_numbers': 0}} | total 240 | derived trials 212
pfc12: trial-table rows by file {'summary_file_trial_1.csv': {'rows': 120, 'first': 1, 'last': 120, 'dup_numbers': 0}, 'summary_file_trial_2.csv': {'rows': 120, 'first': 2, 'last': 240, 'dup_numbers': 0}} | total 240 | derived trials 114
pfc13: trial-table rows by file {'summary_file_trial_1.csv': {'rows': 120, 'first': 1, 'last': 120, 'dup_numbers': 0}, 'summary_file_trial_2.csv': {'rows': 120, 'first': 2, 'last': 240, 'dup_numbers': 0}} | total 240 | derived trials 111
pfc14: trial-table rows by file {'summary_file_trial.csv': {'rows': 183, 'first': 1, 'last': 220, 'dup_numbers': 0}} | total 183 | derived trials 178
######## cell 5 took 0.1 s

######## cell 7 None
Traceback (most recent call last):
  File "/tmp/claude-1001/edit/devrun.py", line 17, in <module>
    exec(compile(src, f"cell{i}", "exec"), ns)
  File "cell7", line 32, in <module>
  File "cell7", line 31, in 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; sed -i 's|    return -d if pinfo.loc\[s, "lesion_hem"\] == "R" else d|    return -d if pat_hem[s] == "R" else d|' cells1.py; $TMPDIR/venv/bin/python apply.py && cd  && OMP_NUM_THREADS=4 $TMPDIR/venv/bin/python $TMPDIR/edit/devrun.py > $TMPDIR/dev_out.txt 2>&1; date -u; grep -n "FAILED\|took" $TMPDIR/dev_out.txt | tail -50
```

```
applied
Tue Dec  8 05:14:20 UTC 2026
42:######## cell 1 took 0.7 s
583:######## cell 3 took 0.1 s
587:loading and per-subject computation took 0.0 min; peak memory of this process 0.71 GB
588:######## cell 4 took 0.3 s
698:######## cell 5 took 0.1 s
726:######## cell 7 took 1.3 s
731:######## cell 9 took 0.1 s
749:######## cell 11 took 0.0 s
757:######## cell 14 took 0.0 s
813:######## cell 17 took 0.0 s
853:######## cell 20 took 0.2 s
876:######## cell 23 took 0.4 s
888:######## cell 26 took 0.0 s
946:######## cell 29 took 0.3 s
949:######## cell 32 took 0.0 s
976:######## cell 34 took 4.9 s
1012:######## cell 37 took 6.4 s
1042:######## cell 40 took 9.6 s
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 698,731p $TMPDIR/dev_out.txt; sed -n 853,950p $TMPDIR/dev_out.txt
```

```
######## cell 5 took 0.1 s

######## cell 7 None
(2) encoding-maintenance: threshold |t| > 3.64; first time above it 656 ms; peak |t| 5.9 at 684 ms
     0-  60 ms: max |t| = 1.1
    60- 120 ms: max |t| = 1.9
   120- 200 ms: max |t| = 2.0
   200- 280 ms: max |t| = 1.9
   280- 400 ms: max |t| = 2.1
   400- 800 ms: max |t| = 5.9
   800-1500 ms: max |t| = 5.7
    processing: threshold 2.94; first time above it 20 ms; peak |t| 8.2 at 836 ms
(3a) lateralised posterior ERP, 14 patients: threshold |t| > 4.14; points above it: 0; max |t| 2.60 at 1035 ms
     max |t| per 100 ms: [1.4 1.6 2.  1.6 1.9 1.1 2.2 1.9 1.9 1.8 2.6 2.  2.3 0.9 2.2]
(3b) enc  vhf : mean AUC per 100 ms window [0.533 0.515 0.515 0.534 0.513 0.521 0.517 0.489 0.504 0.495 0.52  0.509
 0.5   0.506]
                t(33) against 0.5 [ 2.7  1.1  1.4  2.9  1.3  2.5  1.2 -1.   0.4 -0.5  2.   0.9 -0.   0.4]; windows with p < 0.05/14: 0; subjects' AUC range 0.31 to 0.74
(3b) enc  type: mean AUC per 100 ms window [0.5   0.496 0.497 0.505 0.507 0.506 0.497 0.49  0.492 0.517 0.495 0.516
 0.526 0.521]
                t(33) against 0.5 [-0.  -0.5 -0.2  0.4  0.8  0.5 -0.2 -0.8 -0.9  1.6 -0.4  1.3  2.3  1.5]; windows with p < 0.05/14: 0; subjects' AUC range 0.28 to 0.73
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e15.py <<'EOF'
exec(open('setup.py').read())
rep=[]; 
for s in CTRL+PFC:
    ti=R[s]["encmain_trialinfo"]; v=ti[:,2]; t=ti[:,3]
    rep.append((np.mean(v[1:]==v[:-1]), np.mean(t[1:]==t[:-1])))
rep=np.array(rep); print("same vhf as previous derived trial: mean %.2f range %.2f-%.2f; same type %.2f"%(rep[:,0].mean(),rep[:,0].min(),rep[:,0].max(),rep[:,1].mean()))
c=R["ctrl01"]["csv"]; print(c.vhf.values[:40], c.type.values[:40])
EOF
$TMPDIR/venv/bin/python e15.py
```

```
same vhf as previous derived trial: mean 0.50 range 0.42-0.59; same type 0.55
[2 1 2 2 2 1 1 2 1 1 2 2 2 2 1 2 2 2 1 2 1 1 2 2 1 1 1 1 1 2 1 2 1 2 1 2 1
 1 2 2] [2 2 1 1 2 2 1 1 1 1 2 2 2 2 2 2 1 1 2 2 2 2 2 1 1 2 2 2 2 1 2 2 2 2 2 2 2
 2 2 2]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat > e16.py <<'EOF'
import sys, pickle, os; sys.path.insert(0,'entries/johnson-2017')
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, frontoparietal as fp
from scipy import stats
from concurrent.futures import ProcessPoolExecutor
def one(sid):
    d=fp.read_derived(fp.stream_subject_files(sid)["derived"])
    te=d["encmain"]["trialinfo"]; tp=d["proc"]["trialinfo"]
    out={}
    for seg in ("pretrial","encmain","proc"):
        x=d[seg]["data"].astype(float)
        for ln,info in (("enc_info",te),("proc_info",tp)):
            out[(seg,ln)]=fp.decode_auc(x,info[:,2],seed=1)
    return sid,out
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: res=dict(ex.map(one,fp.SUBJECTS))
    for k in res["ctrl01"]:
        A=np.stack([res[s][k] for s in fp.SUBJECTS]); t=stats.ttest_1samp(A,0.5).statistic
        print(k, np.round(A.mean(0),3), "max t %.1f"%t.max())
EOF
$TMPDIR/venv/bin/python e16.py
```

```
('pretrial', 'enc_info') [0.534 0.554 0.552 0.548] max t 3.6
('pretrial', 'proc_info') [0.503 0.512 0.505 0.496] max t 1.2
('encmain', 'enc_info') [0.533 0.515 0.515 0.534 0.513 0.521 0.517 0.489 0.504 0.495 0.52  0.509
 0.5   0.506] max t 2.9
('encmain', 'proc_info') [0.493 0.512 0.511 0.51  0.507 0.503 0.498 0.478 0.499 0.518 0.505 0.491
 0.501 0.493] max t 1.8
('proc', 'enc_info') [0.497 0.505 0.509 0.496 0.487 0.503 0.501 0.521] max t 2.4
('proc', 'proc_info') [0.494 0.51  0.509 0.486 0.505 0.508 0.504 0.509] max t 1.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python - <<'EOF'
p='frontoparietal.py'; s=open(p).read()
old='''    opt = optimize.minimize(nll, th0, method="BFGS")
    th = opt.x
    h = 1e-4'''
new='''    opt = optimize.minimize(nll, th0, method="BFGS")
    if not opt.success:                  # usually "precision loss" near the optimum: polish
        opt2 = optimize.minimize(nll, opt.x, method="Nelder-Mead",
                                 options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 20000, "maxfev": 40000})
        if opt2.fun <= opt.fun:
            opt = opt2
    th = opt.x
    h = 1e-4
    grad = np.array([(nll(th + np.eye(p + 1)[i] * h) - nll(th - np.eye(p + 1)[i] * h)) / (2 * h) for i in range(p + 1)])'''
assert old in s; s=s.replace(old,new)
old2='''    out["_converged"] = bool(opt.success)'''
new2='''    out["_converged"] = bool(opt.success)
    out["_max_abs_gradient"] = float(np.abs(grad).max())     # near 0 at the maximum likelihood'''
s=s.replace(old2,new2)
s=s.replace('''    """Logit mixed model with a random intercept per subject, fitted by maximum likelihood
    with Gauss-Hermite quadrature; Wald F = (beta / se)^2, p from F(1, rows - p)."""''','''    """Logit mixed model with a random intercept per subject, fitted by maximum likelihood
    with Gauss-Hermite quadrature (BFGS, polished by Nelder-Mead when BFGS stops on precision
    loss); Wald F = (beta / se)^2, p from F(1, rows - p). Returns the largest absolute gradient
    of the negative log likelihood at the estimate, as the check of convergence."""''')
open(p,'w').write(s)
EOF
cd $TMPDIR/dev; cat > e17.py <<'EOF'
exec(open('setup.py').read())
rows=[]
for s in CTRL+PFC:
    d=R[s]["csv"]
    for v,vn in ((2,1),(1,0)):
        for c in (1,2,3):
            x=d.loc[(d.vhf==v)&(d.condition==c),"correct"]; rows.append({"subject":s,"group":int(s in PFC),"lesion_vhf":vn,"condition":c,"k":int(x.sum()),"n":len(x)})
b=pd.DataFrame(rows)
Xg=np.column_stack([np.ones(len(b)),b.group])
print(fp.glmm_binomial(b.k.values.astype(float),b.n.values.astype(float),Xg,b.subject.values,["Intercept","group"]))
X3=np.column_stack([np.ones(len(b)),b.lesion_vhf-0.5,b.condition-2,(b.lesion_vhf-0.5)*(b.condition-2)])
print(fp.glmm_binomial(b.k.values.astype(float),b.n.values.astype(float),X3,b.subject.values,["Intercept","v","c","vc"]))
EOF
$TMPDIR/venv/bin/python e17.py
```

```
{'group': {'beta': -1.2006073098811714, 'F': 25.82989010765516, 'df2': 202, 'p': 8.471756158983761e-07}, '_converged': True, '_max_abs_gradient': 6.82035761201405e-06}
{'v': {'beta': 0.10803510597880345, 'F': 1.3217321793554875, 'df2': 200, 'p': 0.2516543239875044}, 'c': {'beta': 0.40725598309671235, 'F': 50.46276637052435, 'df2': 200, 'p': 2.085969568932583e-11}, 'vc': {'beta': 0.09104094204053348, 'F': 0.6327097195498101, 'df2': 200, 'p': 0.4273061153088891}, '_converged': True, '_max_abs_gradient': 4.855280621995917e-06}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 950,1110p $TMPDIR/dev_out.txt
```

```
######## cell 34 ['claim:erp-lesioned-maintenance']
coding A: encoding-maintenance, lesioned hemifield, group main effect
   - p = 0.006  sum t = -391.9  time 820.312-886.719 ms  channels (15): AF7 F5 F7 FT7 FC5 FC3 C1 C3 C5 T7 P1 Pz CPz Cz CP2
   + p = 0.014  sum t = 309.1  time 753.906-863.281 ms  channels (6): TP8 P4 P6 P8 P10 PO8
   + p = 0.206  sum t = 169.9  time 800.781-867.188 ms  channels (7): CP3 CP1 P3 P5 P7 P9 PO7
   + p = 0.562  sum t = 118.9  time 335.938-382.812 ms  channels (5): Fp1 AF3 F1 F3 AFz
   - p = 0.794  sum t = -104.1  time 917.969-953.125 ms  channels (10): CP1 P1 P3 P5 PO3 Pz CPz CP2 P2 P4
   + p = 0.842  sum t = 99.4  time 1144.53-1187.5 ms  channels (6): F3 F5 FC3 C1 C3 CP1
   cluster p = 0.006: extends past 400 ms True; includes P6/P8/P10/PO8 False; anterior channels ['F5', 'F7', 'FC5', 'FT7', 'C3', 'C5', 'T7']; mean ERP in cluster controls -0.33, patients 0.52
   cluster p = 0.014: extends past 400 ms True; includes P6/P8/P10/PO8 True; anterior channels []; mean ERP in cluster controls 1.23, patients -0.09
coding B: encoding-maintenance, lesioned hemifield, group main effect
   - p = 0.070  sum t = -209.1  time 820.312-871.094 ms  channels (15): F5 F7 FT7 FC5 C5 T7 CP3 CP1 P1 Pz CPz Cz C2 C4 C6
   - p = 0.386  sum t = -141.0  time 902.344-960.938 ms  channels (13): TP7 CP5 CP1 P1 P3 P5 P7 PO7 Pz CPz Cz CP2 P2
   + p = 0.900  sum t = 99.1  time 1156.25-1191.41 ms  channels (7): C1 C3 TP7 CP5 CP3 P3 P5
   + p = 0.932  sum t = 96.9  time 828.125-867.188 ms  channels (4): P5 P7 P9 PO7
   + p = 0.970  sum t = 95.0  time 765.625-804.688 ms  channels (4): P4 P6 P8 PO8
   + p = 1.000  sum t = 40.3  time 332.031-347.656 ms  channels (4): Fp1 AF3 Fpz AFz
coding S1: encoding-maintenance, lesioned hemifield, group main effect
   + p = 0.808  sum t = 102.6  time 757.812-792.969 ms  channels (4): P4 P6 P8 PO8
   + p = 0.944  sum t = 96.7  time 363.281-394.531 ms  channels (4): AF4 F4 F6 FC4
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1110,1280p $TMPDIR/dev_out.txt | grep -v RuntimeWarning
```

```
window          r     group hemifield  maint frac < -1.96  maint max Z  proc frac < -3.29  proc max Z  (O7 b) maint frac majority < -1.96  (O7 b) proc frac majority < -3.29  12-35 Hz mean Z 0-0.4 s
0     pad  hemifield  controls    pooled                0.01         1.19               0.01        0.07                                0.01                               0.00                     0.71
1     pad  hemifield  controls         1                0.01         1.17               0.01        0.09                                0.01                               0.01                     0.75
2     pad  hemifield  controls         2                0.01         1.24               0.01        0.08                                0.01                               0.00                     0.67
3     pad  hemifield  patients    pooled                0.01         0.57               0.01        0.24                                0.02                               0.01                     0.43
4     pad  hemifield  patients         1                0.01         0.58               0.01       -0.09                                0.02                               0.01                     0.41
5     pad  hemifield  patients         2                0.01         0.56               0.01        0.60                                0.02                               0.01                     0.44
6     pad        all  controls    pooled                0.02         1.69               0.52        0.10                                0.07                               0.51                     1.00
7     pad        all  controls         1                0.02         1.67               0.53        0.13                                0.05                               0.50                     1.07
8     pad        all  controls         2                0.04         1.75               0.51        0.10                                0.09                               0.51                   
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1280,1470p $TMPDIR/dev_out.txt | grep -v "trialwise\|literal" | head -120
```

```
######## cell 66 ['claim:psi-deltatheta-bottomup-encoding']
      reading                         ROI coding  hemifield     group  min group-mean Z 300-500 ms  fraction of subjects <= -9 at some point there  fraction <= -1.96
0       nolte      (b) Figure S4 ANTERIOR      A          2  controls                        -0.21                                            0.00               0.00
1       nolte      (b) Figure S4 ANTERIOR      A          2  patients                         0.02                                            0.00               0.00
2       nolte      (b) Figure S4 ANTERIOR      A          1  controls                        -0.19                                            0.00               0.00
3       nolte      (b) Figure S4 ANTERIOR      A          1  patients                         0.06                                            0.00               0.00
4       nolte      (b) Figure S4 ANTERIOR      B          2  controls                        -0.21                                            0.00               0.00
5       nolte      (b) Figure S4 ANTERIOR      B          2  patients                         0.12                                            0.00               0.00
6       nolte      (b) Figure S4 ANTERIOR      B          1  controls                        -0.19                                            0.00               0.00
7       nolte      (b) Figure S4 ANTERIOR      B          1  patients                        -0.04                                            0.00               0.00
8       nolte  (a) power-lowtheta cluster      A          2  controls                        -0.21                                            0.00               0.00
9       nolte  (a) power-lowtheta cluster      A          2  patients                         0.02                                            0.00               0.00
10      nolte  (a) power-lowtheta cluster      A          1  controls                        -0.19                
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1468,1640p $TMPDIR/dev_out.txt | cut -c1-260
```

```
######## cell 76 ['claim:psi-deltatheta-group-clusters']
          PSI coding segment  hemifield    clustering  min p  significant clusters         ms covered, controls > patients                                    ms covered, patients > controls
0       nolte      A     enc          2  (a) per pair  0.104                     0                                      []                                                                 []
1       nolte      A     enc          2     (b) pairs  0.826                     0                                      []                                                                 []
2       nolte      A     enc          2  (c) per seed  0.000                     3                         [301, 398, 500]                             [0, 102, 199, 301, 398, 500, 602, 699]
3       nolte      A     enc          1  (a) per pair  0.272                     0                                      []                                                                 []
4       nolte      A     enc          1     (b) pairs  1.000                     0                                      []                                                                 []
5       nolte      A     enc          1  (c) per seed  0.006                     4  [301, 398, 500, 602, 1301, 1398, 1500]                                                       [1398, 1500]
6       nolte      A    proc          2  (a) per pair  1.000                     0                                      []                                                                 []
7       nolte      A    proc          2     (b) pairs  1.000                     0                                      []                                                                 []
8       nolte      A    proc          2  (c) per seed  0.032                     1                                      []                                                    [301, 398, 500]
9       nolte      A    proc          1  (a
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='cells1.py'; s=open(p).read()
old_start = s.index("# Bias of the window readings on stationary noise")
old_end = s.index("print(\"noise, matched: 2-7 Hz Z, mean %.2f")
old_end = s.index("\n", old_end) + 1
new = r'''# Bias of the window readings on stationary noise: 20 replicates, each 180 baseline trials of
# white noise (500 ms) and 90 task trials (1500 ms, and three 500 ms pieces for matched); 2-7 Hz
# Z as power_z and power_z_matched compute it (r = 90 of N baseline values)
rng_bias = np.random.default_rng(12)
nb_, nt_ = 180, 90
f27 = np.arange(2, 8)
zr = {"pad": [], "fit": [], "matched": []}
for rep in range(20):
    Fb, mb, _ = fp.mtmconvol(rng_bias.standard_normal((nb_, 1, 129)), f27, 0.01)
    Ft, mt, tt_b = fp.mtmconvol(rng_bias.standard_normal((nt_, 1, 385)), f27, 0.01)
    Pb, Pt = np.abs(Fb[:, 0]) ** 2, np.abs(Ft[:, 0]) ** 2
    for rd, mbase, mtask in (("pad", np.ones_like(mb), np.ones_like(mt)), ("fit", mb, mt)):
        vals = np.where(mbase[None], Pb, np.nan)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            mu, sd = np.nanmean(vals, (0, 2)), np.nanstd(vals, (0, 2), ddof=1)
            N = mbase.sum(1) * nb_
            z = (Pt.mean(0) - mu[:, None]) / (sd / np.sqrt(nt_) * np.sqrt((N - nt_) / (N - 1)))[:, None]
            zr[rd].append(np.nanmean(np.where(mtask, z, np.nan), 0))
    mu_p, sd_p = Pb.mean(0), Pb.std(0, ddof=1)
    zm = []
    for s0 in (0, 128, 256):
        Fq, _, _ = fp.mtmconvol(rng_bias.standard_normal((nt_, 1, 129)), f27, 0.01)
        zm.append((((np.abs(Fq[:, 0]) ** 2).mean(0) - mu_p) / (sd_p / np.sqrt(nt_) * np.sqrt((nb_ - nt_) / (nb_ - 1)))).mean(0))
    zr["matched"].append(np.concatenate(zm))
with warnings.catch_warnings():
    warnings.simplefilter("ignore", RuntimeWarning)
    for rd in ("pad", "fit", "matched"):
        zz_ = np.array(zr[rd])
        print(f"noise, {rd:7s}: mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment", np.round(np.nanmean(zz_, 0)[::10], 1),
              f"| mean over the middle 0.5-1.0 s {np.nanmean(zz_[:, 50:101]):.2f}")
'''
s = s[:old_start] + new + s[old_end:]
s = s.replace('''        print(f"{k:44s} converged: {v['_converged']}")''', '''        print(f"{k:44s} converged: {v['_converged']}, largest |gradient| {v['_max_abs_gradient']:.1e}")''')
s += '''
SUBST[23] = [('print("binomial fits converged:", lm["group only, binomial logit"]["_converged"], lm["full, binomial logit, condition as number"]["_converged"])',
              'print("binomial fits converged:", lm["group only, binomial logit"]["_converged"], lm["full, binomial logit, condition as number"]["_converged"],\\n'
              '      "| largest |gradient| at the estimate:", f\\'{lm["group only, binomial logit"]["_max_abs_gradient"]:.1e}\\', f\\'{lm["full, binomial logit, condition as number"]["_max_abs_gradient"]:.1e}\\')')]
'''
open(p,'w').write(s)
EOF
$TMPDIR/venv/bin/python apply.py && cd  && OMP_NUM_THREADS=4 timeout 600 $TMPDIR/venv/bin/python - <<'EOF'
import json
nb=json.load(open('entries/johnson-2017/reproduce_johnson_2017.ipynb'))
print("".join(nb['cells'][23]['source'])[-400:])
EOF
```

```
applied
int(f"Cohen's d (pooled SD, subject accuracies) = {d_cohen:.2f}")
print("binomial fits converged:", lm["group only, binomial logit"]["_converged"], lm["full, binomial logit, condition as number"]["_converged"],
      "| largest |gradient| at the estimate:", f'{lm["group only, binomial logit"]["_max_abs_gradient"]:.1e}', f'{lm["full, binomial logit, condition as number"]["_max_abs_gradient"]:.1e}')
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; sed -i 's|^    if c\[.cell_type.\] != .code.: continue|    if c["cell_type"] != "code": continue\n    if os.environ.get("STOP") and i > int(os.environ["STOP"]): break|' devrun.py; grep -n STOP devrun.py; cd  STOP=51 OMP_NUM_THREADS=4 $TMPDIR/venv/bin/python $TMPDIR/edit/devrun.py > $TMPDIR/dev_out2.txt 2>&1; grep -n "FAILED\|noise,\|converged\|gradient" $TMPDIR/dev_out2.txt
```

```
11:    if os.environ.get("STOP") and i > int(os.environ["STOP"]): break
875:binomial fits converged: True True | largest |gradient| at the estimate: 6.8e-06 6.0e-06
919:binomial logit, hemifield 0/1                converged: True, largest |gradient| 4.6e-06
923:binomial logit, hemifield 1/2                converged: True, largest |gradient| 6.1e-06
927:binomial logit, centred                      converged: True, largest |gradient| 4.9e-06
1064:noise, pad    : mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment [-3.2  0.5  1.6  2.1  2.2  2.4  2.4  2.5  2.6  2.7  2.6  2.6  2.6  1.9
1066:noise, fit    : mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment [ nan  nan  nan -0.  -0.2  0.   0.2  0.1  0.4  0.6  0.3  0.2  0.5  nan
1068:noise, matched: mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment [ 0.6  0.6  0.8  0.7  0.9  0.9  0.4  0.6  0.6  0.5  0.4  0.3  0.4  0.3
```

**Agent calls Bash**

```bash
sed -n 860,880p $TMPDIR/dev_out2.txt; sed -n 1062,1070p $TMPDIR/dev_out2.txt
```

```
entries/johnson-2017/frontoparietal.py:834: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
(a) all trials: controls 0.952 +- 0.031, patients 0.872 +- 0.099
(b) mean of six cells: controls 0.952 +- 0.031, patients 0.872 +- 0.099

per-group accuracy, by subject (a):
  controls [0.94 0.97 0.97 0.98 0.99 0.93 0.94 0.97 0.92 0.97 0.98 0.93 0.87 0.98
 0.9  0.96 0.94 0.98 0.98 0.94]
  patients [0.86 0.67 0.98 0.84 0.9  0.95 0.86 0.94 0.91 0.93 0.67 0.95 0.93 0.81]
group only, linear                            group: beta -0.080, F(1,202) = 11.68, p = 7.62e-04
full, linear, condition as number             group: beta -0.024, F(1,196) = 0.22, p = 6.42e-01
full, linear, condition as factor             group: beta -0.070, F(1,192) = 3.86, p = 5.10e-02
group only, binomial logit                    group: beta -1.201, F(1,202) = 25.83, p = 8.47e-07
full, binomial logit, condition as number     group: beta -0.067, F(1,196) = 0.03, p = 8.63e-01
Cohen's d (pooled SD, subject accuracies) = 1.18
binomial fits converged: True True | largest |gradient| at the estimate: 6.8e-06 6.0e-06
######## cell 23 took 0.5 s

######## cell 26 ['claim:patients-above-chance']
(a) overall: t(13) = 14.13, one-tailed p = 1.4e-09
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='cells1.py'; s=open(p).read()
old='''              f"| mean over the middle 0.5-1.0 s {np.nanmean(zz_[:, 50:101]):.2f}")'''
new='''              f"| mean over the middle 0.5-1.0 s {np.nanmean(zz_[:, 50:101]):.2f} "
              f"(standard error over the replicates {np.nanstd(np.nanmean(zz_[:, 50:101], 1), ddof=1) / np.sqrt(len(zz_)):.2f})")'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
$TMPDIR/venv/bin/python apply.py; date -u
```

```
applied
Tue Dec  8 05:18:04 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 1280,1470p $TMPDIR/dev_out.txt | grep "trialwise\|literal" | grep -v "^  [ad][bt] " | cut -c1-230 | head -80
```

```
16  trialwise      (b) Figure S4 ANTERIOR      A          2  controls                         6.09                                            0.50               0.60
17  trialwise      (b) Figure S4 ANTERIOR      A          2  patients                         4.72                                            0.14               0.50
18  trialwise      (b) Figure S4 ANTERIOR      A          1  controls                         8.63                                            0.45               0.75
19  trialwise      (b) Figure S4 ANTERIOR      A          1  patients                         4.37                                            0.36               0.57
20  trialwise      (b) Figure S4 ANTERIOR      B          2  controls                         6.09                                            0.50               0.60
21  trialwise      (b) Figure S4 ANTERIOR      B          2  patients                         1.21                                            0.43               0.64
22  trialwise      (b) Figure S4 ANTERIOR      B          1  controls                         8.63                                            0.45               0.75
23  trialwise      (b) Figure S4 ANTERIOR      B          1  patients                         6.63                                            0.07               0.43
24  trialwise  (a) power-lowtheta cluster      A          2  controls                         6.09                                            0.50               0.60
25  trialwise  (a) power-lowtheta cluster      A          2  patients                         4.72                                            0.14               0.50
26  trialwise  (a) power-lowtheta cluster      A          1  controls                         8.63                                            0.45               0.75
27  trialwise  (a) power-lowtheta cluster      A          1  patients                         4.37                                            0.36               0.57
28  tria
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
cd  STOP=49 OMP_NUM_THREADS=4 $TMPDIR/venv/bin/python $TMPDIR/edit/devrun.py 2>&1 | grep -A1 "noise,"
```

```
noise, pad    : mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment [-3.2  0.5  1.6  2.1  2.2  2.4  2.4  2.5  2.6  2.7  2.6  2.6  2.6  1.9
  0.5 -3.3] | mean over the middle 0.5-1.0 s 2.55 (standard error over the replicates 0.17)
noise, fit    : mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment [ nan  nan  nan -0.  -0.2  0.   0.2  0.1  0.4  0.6  0.3  0.2  0.5  nan
  nan  nan] | mean over the middle 0.5-1.0 s 0.32 (standard error over the replicates 0.23)
noise, matched: mean 2-7 Hz Z over 20 replicates every 100 ms of the 1500 ms segment [ 0.6  0.6  0.8  0.7  0.9  0.9  0.4  0.6  0.6  0.5  0.4  0.3  0.4  0.3
  0.1 -0.1] | mean over the middle 0.5-1.0 s 0.50 (standard error over the replicates 0.27)
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python -c "
import json;nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i in (12,15,18,21,24,27,30,35,38,41,44,47,52,55,58,61,67,70,73,77,80,83):
  print('=== cell',i); print(''.join(nb['cells'][i]['source']))
"
```

```
=== cell 12
**Result: reproduced.** 14 patients and 20 controls. Over all trials kept in `data_derived.mat` (reading a) subjects average 187.3 trials, 94.4 +- 21.1 (55 to 119) in the lesioned and 93.0 +- 22.1 (51 to 120) in the intact hemifield under coding A, the paper's numbers to the trial; coding B gives 93.7 +- 21.5 and 93.6 +- 21.8 with the same ranges. Correct trials only (reading b) give 172.4 per subject, outside 187 +- 18.7.
=== cell 15
**Result: reproduced.** No test gives p < 0.05: age t(32) = 0.35, p = 0.725 (paper t < 0.36, p > 0.72); education t(32) = -1.38, p = 0.178; variance F(13,19) = 0.76 (age, p = 0.685) and 1.42 (education, p = 0.237). The education test differs from the paper's bound (t < 1.22, p > 0.23), and the education variance test from F < 1.31, p > 0.31; the ages (patients 46.4 +- 16.4, controls 44.1 +- 18.8) match. The demographics come from the docs summary files.
=== cell 18
**Result: reproduced.** No term of the repeated-measures ANCOVA reaches p < 0.05 (smallest p = 0.106, gender, F(1,2) = 7.96), under the Table S1 coding and under coding B; the paper's bound is p > 0.14. The F values do not match Table S2 term by term (for example age F = 7.27 against 4.38, gender 7.96 against 5.33).
=== cell 21
**Result: partially reproduced.** 20 of the 28 values are within 0.02 of Table S1 when trial-table hemifield 1 is taken as the lesioned one in every patient (coding S1), with every trial of the trial tables or with the trials kept after cleaning; the 8 misses are the 4 patients recorded in two blocks (pfc10 to pfc13, differences 0.028 to 0.098). The paper's own coding note (the lesioned hemifield is the right one for left-lesioned patients) together with the descriptor's coding of the trial tables (1 left, 2 right) gives 6 to 12 of 28 (codings A and B). Measured values range from 0.65 to 0.98, as in the table.
=== cell 24
**Result: partially reproduced (assumption: the linear model of the Methods).** Mean accuracy is 0.952 +- 0.031 in cont
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 299,370p claims/johnson-2017.yaml; sed -n 391,405p claims/johnson-2017.yaml; sed -n 426,452p claims/johnson-2017.yaml
```

```
- id: erp-lesioned-maintenance
  statement: For stimuli presented to the lesioned visual hemifield, patients show attenuated
    positive ERPs in posterior channels and reversed-polarity signals in lesioned-hemisphere
    anterior channels early in maintenance.
  source: Results, Task-Induced ERPs; Figure S2A
  quote: PFC patients exhibited attenuated positive-polarity ERPs in parieto-occipital channels
    (pcluster = 0.03) and reversed-polarity signals in lesioned-hemisphere anterior channels
    (F5-F7-FC5-FT7-C3C5-T7; pcluster = 0.002).
  statistics:
  - about: posterior channels, group main effect
    test: cluster-based permutation test
    p: 0.03
    n: 14 patients and 20 controls
  - about: lesioned-hemisphere anterior channels, group main effect
    test: cluster-based permutation test
    p: 0.002
    n: 14 patients and 20 controls
  criterion: ERPs from STAR Methods, Event-Related Potentials. Correct lesioned-hemifield
    trials, segments zero-padded and 30 Hz low-pass FIR filtered, averaged, and the mean of the
    500 ms pretrial baseline subtracted, over the 1500 ms encoding-maintenance segment. Group
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit/md.py <<'PYEOF'
MD = {}
MD[2] = '''The paper's code, deposited in the data set (`analysis_scripts.tar.gz`). The lines below are
the ones this notebook follows where the claims file leaves a detail open; then the full text of
`psianalysis.m`, `psi_compute.m` and `tfr_compute.m`, the differences of the 0.60 PSI scripts
(the version deposited in July 2017, a month after publication; the descriptor dates the 0.61
update to 22 May 2018) from the 0.61 ones, and FieldTrip's rule for windows at the segment
edges, read at the pinned commit.'''
CLOCK_MD = '''**Result of the clock check.** The trial tables' epoch columns are consistent with the
Methods' segments: in every trial with times, the encoding-maintenance epoch starts 1900 ms
after the pretrial epoch (which the descriptor puts 1000 ms before the trial start) and the
processing epoch starts 1400 ms plus the jitter after it, the 400 ms of stimuli, the jitter and
a 1000 ms test prompt. The data do not confirm it. The posterior ERP departs from zero only at
656 ms (peak at 684 ms; |t| at most 2.1 before 400 ms). The patients' lateralised posterior ERP
never passes its threshold (largest |t| 2.60, threshold 4.14), and the stimulus hemifield cannot
be decoded from single trials of the encoding-maintenance or processing segments: the mean
AUC stays between 0.489 and 0.534, and no 100 ms window passes p < 0.05 after correction for
the number of windows. In the pretrial segment, which precedes the start screen, the
hemifield is decoded slightly above chance (mean AUC 0.534 to 0.554, all four windows pass),
though hemifields are not blocked across trials. Whether time 0 of the encoding-maintenance
segment is the first stimulus onset therefore could not be established from the data, and the
ERP, power and PSI time windows below rest on the Methods' definition of the segments. This
is recorded as a finding.'''
MD[21] = '''**Result: partially reproduced.** 20 of the 28 values are within 0.02 of Table S1 when trial-table hemifield 1 is taken as the lesioned one in every patient (coding S1), with every trial of the trial tables or with the trials kept after cleaning; the 8 misses are the 4 patients recorded in two blocks (pfc10 to pfc13, differences 0.028 to 0.098). Their two trial tables hold 120 rows each, 240 in all, numbered 1 to 120 and 2 to 240 (pfc11: 1 to 120 and 121 to 240), so the misses do not come from missing rows; pfc14 has one table of 183 rows. The paper's own coding note (the lesioned hemifield is the right one for left-lesioned patients) together with the descriptor's coding of the trial tables (1 left, 2 right) gives 6 to 12 of 28 (codings A and B). Measured values range from 0.65 to 0.98, as in the table.'''
MD[24] = '''**Result: reproduced (binomial logit reading).** Mean accuracy is 0.952 +- 0.031 in controls and 0.872 +- 0.099 in patients, within tolerance of 0.95 and 0.87. The group-only binomial logit model (reading b) gives group F(1,202) = 25.83, p = 8.5e-7, patients lower, which meets p < 7e-5; its fit converged (largest gradient 6.8e-6). The linear model (reading a) gives F = 11.68, p = 7.6e-4, which would only be partial. Neither F is within the expected 16.77 +- 1.68, and Cohen's d is 1.18 against the paper's 1.47. The full model's group effect is F(1,196) = 0.22 (p = 0.64, linear, condition as a number) against the paper's 4.70 (p = 0.03); with the predictors centred it is F = 11.68, p = 0.001 (printed under the next claim).'''
MD[30] = '''**Result: not reproduced (assumption: main effects, as the binomial reading of the previous claim and centred predictors give them).** The answer depends on the model and on how the predictors are coded, since a model fitted on raw numeric codes tests each effect where the other codes are 0. With the condition and hemifield main effects (centred predictors), condition differs: p = 0.007 in the linear model and p < 0.001 (F = 50.46) in the binomial model, and with condition as a factor the spatial condition differs from identity (p < 0.001); subject mean accuracy is 0.879, 0.956 and 0.922 in the identity, spatial and temporal conditions. Hemifield (p = 0.540 linear, 0.252 binomial) and the interaction (p = 0.715, 0.427) do not. Only the raw-coded linear models (hemifield 0/1: condition p = 0.094; hemifield 1/2: p = 0.602) and the binomial model with hemifield 1/2 (p = 0.129) give every p > 0.05, as Table S3 does. Coding B gives condition p = 0.022 (0/1) and 0.007 (centred). In the full model condition has p = 0.038 (linear, 0/1).'''
MD[35] = '''**Result: reproduced under coding A (assumption: the descriptor's hemifield coding).** Two clusters pass p < 0.05 after 400 ms: one in F5, F7, FT7, FC5, C3, C5, T7 (with FC3, C1 and others) at 820 to 887 ms, p = 0.006, where the patients' mean ERP is +0.52 and the controls' -0.33 (opposite signs), and one in TP8, P4, P6, P8, P10, PO8 at 754 to 863 ms, p = 0.014, controls above patients (1.23 against -0.09). On the Methods' clock both lie in maintenance, about 350 to 490 ms after it starts; the paper says "early during the maintenance". The clock check above could not confirm that clock. Under coding B the anterior cluster has p = 0.070, and under coding S1 nothing comes near (smallest p = 0.808).'''
MD[36] = '''### erp-processing-interaction
> At active processing, for lesioned-hemifield stimuli, ERPs show a group by hemisphere
> interaction without a group main effect; patients have enhanced signal in
> lesioned-hemisphere anterior channels 100 ms after the test prompt, relative to the intact
> homologs.

The processing segment is aligned to the encoding segment by trial number (the file stores
it in another order). Variants: codings B and S1, and the selection of `erp_compute.m`, which
applies the encoding segment's trial indices to the processing segment as stored.'''
MD[38] = '''**Result: not reproduced.** No group by hemisphere cluster passes p < 0.05 at active processing (smallest p = 0.294, coding A; 0.500, coding B; 0.126, coding S1; 0.272 with the trial selection of `erp_compute.m`), though the patients' index over FP1-AF3-AF7-F5-F7-FC5-FT7 at 50 to 150 ms is higher than the controls' (0.38 against 0.05). There is no group main effect under coding A (smallest p = 0.636) or B (0.156); coding S1 gives one (p = 0.048, right anterior channels, 441 to 531 ms) and the code's trial selection another (p = 0.036, right posterior channels, 55 to 141 ms).'''
MD[41] = '''**Result: reproduced under coding A (assumption: the descriptor's hemifield coding).** For the intact hemifield no test finds a cluster with p < 0.05 under coding A: encoding-maintenance main effect p = 0.554, processing main effect p = 0.126, processing group by hemisphere p = 0.188; under coding B 0.518, 0.180 and 0.706. Under coding S1, which swaps the patients' hemifields, the processing group by hemisphere test has a cluster over Fp1-AF7-AF3-F3-F5-F7-FT7-FC5 at 105 to 160 ms, p = 0.022, so the claim fails under that coding.'''
MD[48] = None  # set in cells1
MD[52] = '''**Result: blocked (other).** No reading gives a valid 2 to 7 Hz Z for this test. FieldTrip's window rule leaves no baseline below 7 Hz, and its maximum over processing is 0.81 to 1.36. The padded windows give a controls' maximum of 3.74 at 0.53 s of processing (3.81 and 3.69 per hemifield; 5.32 with r = all correct trials), which would meet the criterion, but on stationary noise the same procedure gives a mean Z of 2.55 in the middle of a 1500 ms segment (standard error 0.17) and about -3.2 at its edges, the shape of the controls' curve here; on these recordings the padded Z exceeds the matched Z by 1.75 at 0.5 to 1.0 s of encoding-maintenance and by 0.22 and 0.32 in processing. The matched reading, built to cancel the padding, gives a pooled maximum of 3.14 (at 0.09 s of processing, below 3.29), 2.79 for hemifield 1, and 3.49 for hemifield 2 with its maximum in encoding; on noise it gives 0.50 (standard error 0.27). The matched pieces are this attempt's construction, not the paper's method, and the outcome under them (not or partially reproduced) sits within 0.15 Z of the threshold. The paper's analysis needs the 1000 ms buffers its Methods name, which the deposited segments do not have.'''
MD[55] = '''**Result: not reproduced.** The posterior 9 to 24 Hz Z is below -1.96 at no more than 4% of maintenance time points with the padded windows, and at most 20% under FieldTrip's rule (r = all trials), in either group; the maximum over maintenance is 0.21 to 1.75. In processing it is below -3.29 at 0 to 28% (r = trials of the hemifield) and up to 54% (r = all trials) of time points. Read as most subjects (O7 b), a majority is below -1.96 at no more than 24% of maintenance points, and below -3.29 at no more than 54% of processing points. The 12 to 35 Hz Z is above zero at encoding in both groups (0.38 to 1.10), and 8 to 12 Hz is slightly negative at 0 to 0.4 s (-0.42 controls, -0.51 patients).'''
MD[56] = '''### power-lowtheta-interaction
> At active processing, patients have reduced low-theta (3 to 4 Hz) power in
> lesioned-hemisphere anterior channels relative to the intact homologs, a group by
> hemisphere interaction found both when stimuli went to the lesioned and to the intact visual
> hemifield.

O2 readings: (a) channels by frequency (1 to 40 Hz; and 2 to 40 Hz, the frequencies of
`tfr_compute.m`) by time, as `tfr_stat_group_hem.m` runs it; (b) channels by time on the 3-4 Hz
mean. Window reading pad (fit has no value at 3-4 Hz); the padding bias is the same in both
homologs, so it largely cancels in the index, and the matched reading is shown. Variants:
codings B and S1, and the processing-trial selection of `tfr_compute.m`. A positive cluster is
the patients' index below the controls'.'''
MD[58] = '''**Result: partially reproduced (assumptions: padded windows, and the test on the 3-4 Hz mean).** On the 3 to 4 Hz mean (reading b) the lesioned hemifield gives a group by hemisphere cluster over AF7, F5, F7, FT7 and FC5 at 12 to 352 ms, p = 0.040, with the patients' index below the controls' (-1.79 against 0.27 over the segment); the intact hemifield's cluster in F5-F7-FT7-FC5 has p = 0.134, though its index differs as much (-1.91 against 0.29). On channels by frequency by time (reading a, as `tfr_stat_group_hem.m` runs it) neither hemifield has a significant cluster (p = 0.508 and 0.834; 0.502 and 0.826 on 2 to 40 Hz), though the leading cluster lies at 3 to 5 Hz in the same five channels. The variants agree that at most one hemifield passes: coding B gives p = 0.040 and 0.114, coding S1 (which swaps the patients' hemifields) 0.174 and 0.022, the matched reading 0.044 (first piece, lesioned hemifield) and at least 0.212 elsewhere, and the trial selection of `tfr_compute.m` 0.056 and 1.000 (reading b).'''
MD[61] = '''**Result: reproduced.** No group main effect cluster passes on channels by frequency by time, in either segment, hemifield or window reading (smallest p = 0.388), nor with the processing-trial selection of `tfr_compute.m` (smallest p 0.632 on channels by frequency by time, 0.154 on band means). On band means (reading b) the smallest p is 0.062 (3 to 4 Hz, encoding-maintenance). Controls minus patients is +1.2 to +1.3 Z in anterior 3 to 4 Hz during encoding-maintenance and about 0 in processing; posterior 9 to 24 Hz differs by -0.43 to +0.14.'''
CAL_MD = '''**Calibration of the PSI readings.** Only Nolte's PSI gives a Z close to a Z: on white noise
its sd is 1.22 and 1.35 (9 and 11% of pairs beyond 1.96), and on the shuffled-trial surrogate of
these recordings 1.32 and 1.39 (13 and 14%), against 1.26 and 1.46 on the data themselves. The
trialwise and literal readings, the structure of `psianalysis.m`, give sd 33 to 104 under every
null, with 79 to 94% of pairs beyond 1.96, and the data are not distinguishable from the
surrogate (trialwise sd 35.5 on the data, 40.3 on the surrogate). Their observed Z is a mean of
per-trial phase slopes, which do not shrink with the trial count, scored on a null built from
the trial-averaged coherency, which does, so its scale grows with the number of trials. On a
signal in which A leads B, the literal code gives Z(A, B) = -2.09 for delta-theta and +24.69 for
alpha-beta, so its sign does not follow the lead. The thresholds of the PSI claims (|Z| > 1.96,
Z of 10 or -10) and the degree definition (a connection where |Z| > 1.96) therefore have their
stated meaning only under Nolte's PSI, which is adopted for them; the other readings are shown.
With 6 delta-theta bins, Nolte's Z reached at most 2.87 in absolute value on the surrogate and
2.69 on the data.'''
MD[67] = '''**Result: not reproduced (assumption: Nolte's PSI, the only calibrated reading).** No reading gives the PFC to parieto-occipital delta-theta Z at -9 or below near 400 ms in both groups. With Nolte's PSI the group means at 300 to 500 ms lie between -0.21 and 0.12 under codings A and B, and no subject reaches -1.96 there. With the trialwise PSI they stay positive (minima 1.2 to 8.6); with the literal code the controls' are positive (7.6 to 12.3) and the patients' -6.1 to -7.8.'''
MD[70] = '''**Result: not reproduced (assumption: Nolte's PSI).** With Nolte's PSI the controls' Z stays within -0.06 to 0.04 in maintenance and at most 0.02 in early processing, and never exceeds 1.96; the patients' stays below 0.40. In no other reading does the controls' PFC lead peak early in processing: with the trialwise PSI their maximum in early processing is 4.3 and 0.2 against 19.2 and 15.0 in maintenance, and the patients reach 10.5 to 14.4; the literal code gives controls 21 to 22 in early processing but larger values at the segment edges (up to 227), and patients up to 187.'''
MD[73] = '''**Result: not reproduced (assumption: Nolte's PSI).** With Nolte's PSI the alpha-beta Z from PFC to parieto-occipital channels never passes -1.96 in either group, hemifield or coding (group means -0.53 to 0.46). With the trialwise PSI the controls' Z is mostly positive (median 3.7 and 3.8; below -1.96 at 11 to 25% of time points). The literal code of `psianalysis.m` meets the criterion: Z below -1.96 at 94% of encoding-maintenance and 100% of processing time points in both groups, hemifields and codings (median about -23). The calibration above shows that this Z has sd 77 to 87 under the nulls and a sign that does not follow which channel leads, so it does not measure the direction the claim states.'''
MD[77] = '''**Result: not reproduced.** Clustering per pair or over neighbouring pairs (the claims file's readings a and b) finds no cluster in any segment, hemifield, coding or PSI reading (smallest p = 0.104). The per-seed test of `psi_stat_group.m` (reading c) finds clusters in every test, but with the group labels shuffled it finds 2.3 per test on average and at least one in 18 of 20 tests, so its clusters are what chance gives. Even so it does not give the paper's pattern: with Nolte's PSI under coding A its clusters cover 3 of the 7 processing points of the lesioned window (300 to 500 ms of 100 to 700 ms) and 3 to 4 of the 6 of the intact window (0 to 500 ms), with both signs; the trialwise PSI covers 3 of 7 and 2 of 6, the literal code 4 of 7 and 3 of 6.'''
MD[78] = '''### psi-network-degree
> A post hoc network analysis of delta-theta PSI shows group differences from lesioned PFC to
> bilateral central-posterior regions, sustained for 200 ms early in active processing, for
> both visual hemifields.

Degree on the Z scored PSI before baseline correction, then minus the temporal mean of the
baseline degree (`psi_compute.m`). Readings: **ft_count** (`ft_networkanalysis` 'degrees' on
Z > 1.96: in- plus out-degree; the code's), (a) out_signed, (b) out_count, (c) abs_both.
Group test over channels by time (`psi_degree_stat_group.m`). Nolte's PSI under codings A and
B; trialwise and literal under coding A.'''
MD[80] = '''**Result: not reproduced (assumption: Nolte's PSI).** With Nolte's PSI, which counts 12% of baseline connections as true, no degree reading gives a cluster with p < 0.05 in either hemifield or coding (smallest p = 0.084, coding B). The trialwise and literal readings count 93 and 97% of baseline connections as true. Among them the closest are, with the trialwise PSI, a cluster of the sum of |Z| at 0 to 100 ms in right central-posterior channels (FC6 to PO8), p = 0.046, lesioned hemifield only, and the code's degree count at 800 ms (p = 0.022); with the literal code the out-degree count gives p = 0.006 at 0 to 100 ms but with patients above controls. No reading has p <= 0.01 with patients below controls early in processing in both hemifields.'''
MD[83] = '''**Result: reproduced (assumption: the claims file's clustering readings a and b).** Clustering per pair or over neighbouring pairs finds no alpha-beta cluster with p < 0.05 in any of the 32 tests (both segments and hemifields, codings A and B, Nolte's and the trialwise PSI; smallest p = 0.346). The per-seed test of `psi_stat_group.m` finds clusters in 16 of its 20 tests (smallest p < 0.001), but with the group labels shuffled it finds 3.5 per test on average and at least one in 20 of 20 tests: it tests each of the 64 seeds at 0.05 with no correction across seeds, so its clusters do not show a group effect. Readings a and b also find nothing for delta-theta (previous claims), so their power to find an effect is low. Controls minus patients in the PFC to parieto-occipital Z is -0.22 to -0.04 with Nolte's PSI.'''
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='md.py'; s=open(p).read()
rep = [
("""Their observed Z is a mean of
per-trial phase slopes, which do not shrink with the trial count, scored on a null built from
the trial-averaged coherency, which does, so its scale grows with the number of trials. On a""","""In `psianalysis.m` the observed value
is a mean of per-trial phase slopes, while the null is built from the trial-averaged
coherency (lines 41 to 56 above). On a"""),
("""The per-seed test of `psi_stat_group.m` (reading c) finds clusters in every test, but""","""The per-seed test of `psi_stat_group.m` (reading c) finds clusters in 19 of its 20 tests, but"""),
("""and 3 to 4 of the 6 of the intact window (0 to 500 ms), with both signs; the trialwise PSI covers 3 of 7 and 2 of 6, the literal code 4 of 7 and 3 of 6.""","""and 3 of the 6 of the intact window (0 to 500 ms), with both signs; the trialwise PSI covers 2 of 7 and 2 of 6, the literal code 4 of 7 and 2 of 6."""),
("""AUC stays between 0.489 and 0.534""","""AUC stays between 0.486 and 0.534"""),
("""The trial tables' epoch columns are consistent with the
Methods' segments: in every trial with times, the encoding-maintenance epoch starts 1900 ms
after the pretrial epoch (which the descriptor puts 1000 ms before the trial start) and the
processing epoch starts 1400 ms plus the jitter after it, the 400 ms of stimuli, the jitter and
a 1000 ms test prompt. The data do not confirm it.""","""The trial tables' epoch columns are fixed offsets of each
other, as fixed event times give: in every trial with times, the encoding-maintenance epoch
starts 1900 ms after the pretrial epoch (which the descriptor puts 1000 ms before the trial
start) and the processing epoch starts 1400 ms plus the jitter after it. They do not show where
the stimuli fall in the segments, and the data do not show it either."""),
("""The matched pieces are this attempt's construction, not the paper's method, and the outcome under them (not or partially reproduced) sits within 0.15 Z of the threshold.""","""The matched pieces are this attempt's construction, not the paper's method, and under them the pooled maximum lies 0.15 Z below the threshold."""),
]
for a,b in rep:
    assert a in s, a[:50]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -n "" $TMPDIR/scr/analysis_scripts/subfunctions/psianalysis.m | sed -n 36,60p
```

```
36:            ppsub(:,:,fi) = cs(:,:,freqidx(fi))./sqrt(diag(cs(:,:,freqidx(fi)))*diag(cs(:,:,freqidx(fi)))');
37:        end
38:
39:        % average phase slope for each frequency band
40:        psisub = zeros(size(ppsub));        
41:        psisub(:,:,freqbini) = sum(imag(conj(ppsub(:,:,1:end-1)).*ppsub(:,:,2:end)),3);
42:
43:        pp(r,:,:,:,t) = ppsub;
44:        psisub2(r,:,:,t) = psisub(:,:,freqbini);
45:        clear cs ppsub psisub;
46:    end
47:
48:    pp = squeeze(mean(pp)); % trial mean
49:    psisub2 = squeeze(mean(psisub2));
50:    
51:    % z-score using frequency-shuffled data  
52:    nulldist = zeros(nchan,nchan,n_permutes);
53:    for permi = 1:n_permutes
54:        nulldist(:,:,permi) = sum(imag(conj(squeeze(pp(:,:,randperm(nfidx),t)))...
55:            .*squeeze(pp(:,:,randperm(nfidx),t))),3);
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; sed -i 's/(lines 41 to 56 above)/(lines 41 to 58 above)/' md.py; cat >> md.py <<'PYEOF'
MD[0] = '''# Reproducing Johnson et al. (2017) on CRCNS pfc-5

**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yaml`) was written from the
version of record with its supplemental information; it decides what is tested.

**Dataset.** CRCNS pfc-5 (doi:10.6080/K0ZC811B), read anonymously from the public bucket
`crcnsarchive` under `pfc-5/live/` (`crcns:pfc-5/unversioned`). CRCNS data sets have no versions;
the files under `live/` are the only published state of the data (the descriptor is at its
version 0.8, April 2021), so they are what is pinned. `analysis_scripts.tar.gz` holds both the
0.60 PSI scripts (July 2017) and the 0.61 update (May 2018); the 0.61 ones are followed, as the
0.60 ones cannot produce time courses (shown under "Directional connectivity"). The first code
cell prints the MD5 sums from the data set's `checksums.md5` for every file read, so that a
later change is detectable. Each subject's `.tar.gz` is streamed once; `data_derived.mat`
(preprocessed, surface Laplacian, lesions swapped to the left) and the trial tables are read
from it in memory, and the raw `.bdf` is skipped.

**Method.** Measures follow the claims file; where it leaves a detail open, the paper's code
deposited in the data set settles it (the claims file allows this), and where neither does the
readings are all run and the choice adopted is stated (helper docstring, `frontoparietal.py`).

| claim | tested |
|---|---|
| cohort-and-trials | tested |
| demographics-matched | tested |
| patient-factors-no-effect | tested |
| table-s1-patient-accuracy | tested |
| accuracy-patients-impaired | tested |
| patients-above-chance | tested |
| accuracy-no-hemifield-condition-effect | tested |
| erp-lesioned-maintenance | tested |
| erp-processing-interaction | tested |
| erp-intact-none | tested |
| baseline-spectral-interaction | tested |
| baseline-no-group-effect | tested |
| power-anterior-theta-controls | blocked (other): the analysis ran, but no window reading gives a valid 2-7 Hz Z on segments without buffers |
| power-posterior-alphabeta | tested |
| power-lowtheta-interaction | tested |
| power-no-group-main-effect | tested |
| psi-deltatheta-bottomup-encoding | tested |
| psi-deltatheta-pfc-lead-controls | tested |
| psi-deltatheta-group-clusters | tested |
| psi-network-degree | tested |
| psi-alphabeta-bottomup | tested |
| psi-alphabeta-no-group-effect | tested |'''
MD[84] = '''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

| claim | outcome | rests on an assumption |
|---|---|---|
| cohort-and-trials | reproduced | no |
| demographics-matched | reproduced | no |
| patient-factors-no-effect | reproduced | no |
| table-s1-patient-accuracy | partially reproduced | no |
| accuracy-patients-impaired | reproduced | no (binomial logit reading) |
| patients-above-chance | reproduced | no |
| accuracy-no-hemifield-condition-effect | not reproduced | yes (main effects, centred predictors) |
| erp-lesioned-maintenance | reproduced | yes (hemifield coding A) |
| erp-processing-interaction | not reproduced | no |
| erp-intact-none | reproduced | yes (hemifield coding A) |
| baseline-spectral-interaction | reproduced | no |
| baseline-no-group-effect | partially reproduced | no |
| power-anterior-theta-controls | blocked (other) | |
| power-posterior-alphabeta | not reproduced | no |
| power-lowtheta-interaction | partially reproduced | yes (padded windows, 3-4 Hz mean) |
| power-no-group-main-effect | reproduced | no |
| psi-deltatheta-bottomup-encoding | not reproduced | no |
| psi-deltatheta-pfc-lead-controls | not reproduced | no |
| psi-deltatheta-group-clusters | not reproduced | no |
| psi-network-degree | not reproduced | no |
| psi-alphabeta-bottomup | not reproduced | yes (Nolte's PSI) |
| psi-alphabeta-no-group-effect | reproduced | yes (clustering readings a and b) |

**How the analysis differs from the paper's.** It runs in Python, not MATLAB and FieldTrip: the
spectral estimates, the cluster test (with minnbchan and FieldTrip's neighbour template) and the
models are reimplemented. The bootstrap of the power Z is replaced by its exact expectation.
Choices the paper does not settle and that change outcomes are stated as assumptions: the
hemifield coding of `data_derived.mat` (the descriptor's, A); letting the 3/f windows run into
the zero padding (the segments have no buffers, so FieldTrip's rule leaves no value below 7 Hz in
the baseline), whose bias is measured; main effects with centred predictors for the accuracy
model; Nolte's PSI for every PSI threshold, since the Z of `psianalysis.m` is not calibrated;
and the claims file's clustering readings for the PSI group tests, since the per-seed test of
`psi_stat_group.m` finds clusters when the group labels are shuffled. The processing segment is
matched to the trials by trial number.

**What was found about the dataset.**
- The processing segments of `data_derived.mat` are stored in another trial order than the
  pretrial and encoding-maintenance segments in all 34 subjects; `erp_compute.m` and
  `tfr_compute.m` select processing trials with the encoding segment's indices, so they average
  trials of the wrong accuracy and hemifield.
- The derived hemifield column, described as 1 intact and 2 lesioned, equals the trial tables'
  left/right column in every trial of every subject, for left- and right-lesioned patients alike.
  The docs summary file (and Table S1) give the patients' lesioned-hemifield accuracy as that of
  hemifield 1 in the 9 patients with one trial table, which contradicts the paper's own note that
  the lesioned hemifield is the right one for left-lesioned patients. Which 10 controls were
  swapped is not recorded.
- The stimulus hemifield cannot be decoded from the encoding-maintenance or processing segments
  and gives no lateralised posterior ERP, and the posterior ERP shows no response before 656 ms,
  so the alignment of the segments to the stimuli could not be established from the data.
- The segments have no time buffers (500, 1500 and 900 ms), so the deposited `tfr_compute.m` and
  `psi_compute.m`, run on them with FieldTrip's mtmconvol, return no delta-theta PSI at all and no
  power below 7 Hz in the baseline.
- `psianalysis.m` multiplies Fourier coefficients without the complex conjugate, and Z scores a
  mean of per-trial phase slopes on a null from the trial-averaged coherency; its Z has an sd of
  33 to 104 on white noise and on shuffled-trial surrogates of these data, and its sign does not
  follow which channel leads. The 0.60 version computes PSI at the first time point only and is
  called with an argument it does not take.
- The per-seed cluster test of `psi_stat_group.m` tests 64 seeds without correction; with
  shuffled group labels it finds at least one significant cluster in 38 of 40 tests.
- The channel order differs between subjects' files (13 subjects), with no note in the
  descriptor.
- Six subjects were recorded in two blocks with two trial tables whose trial numbers overlap;
  derived trials can be linked to them only by trial number with response time. For 4 of these
  patients the docs summary and Table S1 accuracies do not match the two tables.
- The pretrial segment's `fsample` field reads 255.64 Hz in 33 subjects though its time axis is
  256 Hz.'''
PYEOF
cat >> apply.py <<'PYEOF'
exec(open('/tmp/claude-1001/edit/md.py').read())
nb = json.load(open(p))
for i, s in MD.items():
    if s is None: continue
    assert nb['cells'][i]['cell_type'] == 'markdown', i
    setsrc(i, s)
def newmd(s):
    lines = s.split("\n")
    return {"cell_type": "markdown", "metadata": {}, "source": [l + "\n" for l in lines[:-1]] + [lines[-1]]}
nb['cells'].insert(64, newmd(CAL_MD))   # after cell 63 (PSI calibration)
nb['cells'].insert(8, newmd(CLOCK_MD))  # after cell 7 (clock check)
json.dump(nb, open(p, 'w'), indent=1, ensure_ascii=False)
open(p, 'a').write("\n")
print("markdown applied; cells", len(nb['cells']))
PYEOF
$TMPDIR/venv/bin/python apply.py
```

```
applied
markdown applied; cells 88
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; $TMPDIR/venv/bin/python -c "
import json;nb=json.load(open('reproduce_johnson_2017.ipynb')); print(nb['nbformat'],nb['nbformat_minor'], [list(c.keys()) for c in nb['cells'][:2]])
for i in (7,8,9,64,65,66): print(i, nb['cells'][i]['cell_type'], ''.join(nb['cells'][i]['source'])[:80].replace(chr(10),' '))
"; grep -c "—" reproduce_johnson_2017.ipynb frontoparietal.py; grep -c -i "rather" reproduce_johnson_2017.ipynb frontoparietal.py
```

```
4 5 [['cell_type', 'id', 'metadata', 'source'], ['cell_type', 'execution_count', 'id', 'metadata', 'outputs', 'source']]
7 code post = [L[c] for c in ("P7", "P8", "P9", "P10", "PO7", "PO8", "O1", "O2")] def s
8 markdown **Result of the clock check.** The trial tables' epoch columns are fixed offsets
9 markdown ## Behaviour  The hemifield codes disagree (data check above): `data_derived.mat
64 code rng_lit = np.random.default_rng(7) xa = rng_lit.standard_normal(6) + 1j * rng_li
65 markdown **Calibration of the PSI readings.** Only Nolte's PSI gives a Z close to a Z: on
66 code PFC_ROI = {"(b) Figure S4 ANTERIOR": ANT_S4} if lowtheta.get(2):     PFC_ROI["(a
reproduce_johnson_2017.ipynb:0
frontoparietal.py:0
reproduce_johnson_2017.ipynb:0
frontoparietal.py:0
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='apply.py'; s=open(p).read()
s=s.replace('''def newmd(s):
    lines = s.split("\\n")
    return {"cell_type": "markdown", "metadata": {}, "source": [l + "\\n" for l in lines[:-1]] + [lines[-1]]}
nb['cells'].insert(64, newmd(CAL_MD))   # after cell 63 (PSI calibration)
nb['cells'].insert(8, newmd(CLOCK_MD))  # after cell 7 (clock check)''','''def newmd(s, cid):
    lines = s.split("\\n")
    return {"cell_type": "markdown", "id": cid, "metadata": {}, "source": [l + "\\n" for l in lines[:-1]] + [lines[-1]]}
nb['cells'].insert(64, newmd(CAL_MD, "psi-calibration-result"))   # after cell 63 (PSI calibration)
nb['cells'].insert(8, newmd(CLOCK_MD, "clock-check-result"))  # after cell 7 (clock check)''')
open(p,'w').write(s)
EOF
grep -n "newmd" apply.py; $TMPDIR/venv/bin/python apply.py; grep -n "strip_conclusions" -A15 tools/entry.py | grep -n "Result\|startswith" | head
```

```
34:def newmd(s, cid):
37:nb['cells'].insert(64, newmd(CAL_MD, "psi-calibration-result"))   # after cell 63 (PSI calibration)
38:nb['cells'].insert(8, newmd(CLOCK_MD, "clock-check-result"))  # after cell 7 (clock check)
applied
markdown applied; cells 88
6:693-        if cell.cell_type == "markdown" and text.startswith("## Summary"):
8:695-        if cell.cell_type == "markdown" and text.startswith("**Result:"):
24:718-                 for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
Shell cwd was reset to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/johnson-2017/frontoparietal.py",
 "old_string": "  * PSI. The Methods compute the cross-spectral density and PSI after Nolte et al. (2008)\n    (reading \"nolte\": coherency of the trial-averaged cross-spectrum). psianalysis.m instead\n    averages per-trial phase slopes and multiplies the Fourier coefficients without a complex\n    conjugate; reading \"trialwise\" follows its structure with the conjugate. The null shuffles\n    the frequency bins and recomputes PSI (Methods); psianalysis.m draws two independent\n    permutations, which reading \"trialwise\" follows.",
 "new_string": "  * Matched window reading (power_z_matched): 500 ms pieces of the task segments, padded as the\n    baseline is and scored on the baseline at the same position, so that the zero padding\n    affects task and baseline alike. This attempt's construction, run to measure the bias of\n    the \"pad\" reading; not the paper's method.\n  * PSI. The Methods compute the cross-spectral density and PSI after Nolte et al. (2008)\n    (reading \"nolte\": coherency of the trial-averaged cross-spectrum). psianalysis.m (0.61; the\n    0.60 version computes the first time point only) instead averages per-trial phase slopes\n    and multiplies the Fourier coefficients without a complex conjugate; reading \"trialwise\"\n    follows its structure with the conjugate, reading \"literal\" follows it as written. The null\n    shuffles the frequency bins and recomputes PSI (Methods); psianalysis.m draws two\n    independent permutations, which \"trialwise\" and \"literal\" follow. Only \"nolte\" gives a Z\n    with an sd near 1 under nulls (white noise; trials shuffled per channel, the psisurr_ keys),\n    so it is the reading adopted for the claims' Z thresholds.\n  * The code's selection of processing trials (tfr_compute.m, erp_compute.m: encmain indices\n    applied to proc as stored) is kept as a variant (erp_proc_codeidx_*, tfr_proc_codeidx_*).\n    psi_compute.m selects with proc's own trialinfo (subtracterp.m), which matches its data.\n- Clock check (decode_auc): cross-validated decoding of the hemifield and trial type from single\n  trials in 100 ms windows; a standard choice of classifier, not a measure of the paper."
}
```

```
The file entries/johnson-2017/frontoparietal.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Bash**

```bash
cd  python -c "import yaml, jsonschema, nbformat; print('ok')"; which uv; date -u
```

```
ok
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Tue Dec  8 05:21:44 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat entries/johnson-2017/README.md; sed -i 's/runtime_minutes: 30/runtime_minutes: 45/' entries/johnson-2017/entry.yaml; grep -n "uv pip compile\|def cmd_check\|def check" tools/entry.py | head
```

```
# Johnson et al. (2017) on CRCNS pfc-5

Tests the claims in `claims/johnson-2017.yaml` on CRCNS data set pfc-5 (doi:10.6080/K0ZC811B),
streamed from the public bucket `crcnsarchive`. The notebook `reproduce_johnson_2017.ipynb`
streams each subject's archive once, reduces it with `frontoparietal.py` and runs every test.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
179:def check(entry_dir: Path) -> Report:
```

**Agent**

Now the full clean run. It takes about 40 minutes (20 min loading measured in dev, 16 min analysis).

**Agent calls Bash**

```bash
cd  date -u; python tools/entry.py all entries/johnson-2017 2>&1 | tail -30; date -u
```

```
Tue Dec  8 05:21:53 UTC 2026
Installed kernelspec registry-johnson-2017 in executed/johnson-2017/.venv/share/jupyter/kernels/registry-johnson-2017
0 error(s)
pass  reproduce_johnson_2017.ipynb  (2187 s)
Tue Dec  8 05:58:26 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls executed/johnson-2017/; python - <<'EOF' > $TMPDIR/exec_out.txt
import json
nb=json.load(open('executed/johnson-2017/reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f"######## cell {i} {c.get('metadata',{}).get('tags')}")
    for o in c.get('outputs',[]):
        if o.get('name')=='stdout': print(''.join(o['text']), end='')
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/exec_out.txt; grep -n "ERROR\|loading and per-subject\|notebook ran" $TMPDIR/exec_out.txt
# compare numeric content with dev output, ignoring cell index shifts
python - <<'EOF'
import re
def lines(p):
    out=[]
    for l in open(p):
        if l.startswith('########') or 'took' in l or 'Warning' in l or 'smf.mixedlm' in l or 'peak memory' in l: continue
        out.append(l.rstrip())
    return out
a=lines('/tmp/claude-1001/dev_out.txt'); b=lines('/tmp/claude-1001/exec_out.txt')
import difflib
d=[x for x in difflib.unified_diff(a,b,lineterm='',n=0) if not x.startswith(('---','+++','@@'))]
print(len(d)); print("\n".join(d[:80]))
EOF
```

```
reproduce_johnson_2017.ipynb
result.json
1517 /tmp/claude-1001/exec_out.txt
582:loading and per-subject computation took 20.5 min; peak memory of this process 0.78 GB
1517:notebook ran in 36.4 min; peak memory of this process 5.52 GB
55
-
-
-
-
-
-
-
-
-
-
-
-binomial fits converged: False False
-
+binomial fits converged: True True | largest |gradient| at the estimate: 6.8e-06 6.0e-06
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); awk '/^verifications:/,0' $f | head -60; grep -n "verifications" -A60 schemas/attempt*.json 2>/dev/null | head -100; ls schemas
```

```
attempts/amjad-2025-01.yaml
attempts/armstrong-2026-01.yaml
attempts/ashworth-2025-01.yaml
verifications:
- date: '2026-10-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text (PMC12183687). The verifier read the
    archive's file list and metadata through the DANDI API and tested the helpers on synthetic inputs
    (beta_power, burst_onsets, window_mean, codes_per_trial, rereference, fscv_window_mean, best_lag,
    reward_blocks). It had no attempt record and took the claims from the claims file.
  results:
  - claim: insertion-yield
    agrees: true
    outcome: blocked
    reason: The archive has 3 assets with sites c8dg, c3bs, c3a and cl3, and nothing about implanted
      or failed sensors. Figure 3 names 4 functional Monkey T sites against the paper's "3/14", so
      "sensor" may mean probe. Neither count can be checked; an implant log of sensors per monkey is
      not in the archive.
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 446,520p schemas/attempt.schema.json; grep -n '"proposed"\|"assumed"\|"blocked_by"' -A12 schemas/attempt.schema.json | head -60
```

```
}
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          }
        }
      }
    },
    "findings": {
      "description": "What the attempt found about the dataset itself, whatever the outcomes. These roll up into the per-dataset report.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "kind",
          "statement"
        ],
        "properties": {
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git log -1 --format=%ci 5a37ed9; head -30 transcripts/johnson-2017/verifier-1.md | cut -c1-300
```

````
2026-11-09 22:52:28 +0000
# johnson-2017 · verifier-1 · run 42709736631

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `Tas

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; wc -c *
```

```
Exit code 1
total 324
drwxr-xr-x 6 runner runner    4096 Nov  9 22:42 .
drwxr-xr-x 7 runner runner    4096 Nov  9 22:42 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Nov  9 22:11 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Nov  9 22:11 .bashrc
drwxr-xr-x 5 runner runner    4096 Nov  9 22:42 .claude
-rw-r--r-- 1 runner runner       0 Nov  9 22:42 .env
[... 11 more lines not kept]
````

**Agent calls Bash**

```bash
cat > $TMPDIR/edit/record.py <<'PYEOF'
import yaml
p = 'attempts/johnson-2017-01.yaml'
rec = yaml.safe_load(open(p))
O = {o['claim']: o for o in rec['outcomes']}
PY = ("The analysis runs in Python, not MATLAB and FieldTrip (release 20151205); mtmconvol, mtmfft, the FIR "
      "low-pass, the cluster test (maxsum, minnbchan 2, correcttail prob) and the models are reimplemented "
      "from FieldTrip's code at commit b3909bfecc5273652756ed2e41f84e9195f96186 and the paper's scripts.")
CLOCK = ("Segment clock. Time 0 of the encoding-maintenance segment is taken as the first stimulus onset and of the "
         "processing segment as the test prompt offset, as the Methods define them (STAR Methods, Spatial "
         "Transformation, \"1,500-ms encoding-maintenance interval extending from the onset of the first stimulus\"). "
         "The data could not confirm it: the stimulus hemifield is not decodable from either segment and the posterior "
         "ERP departs from zero only at 656 ms.")
CODING_A = ("Assumption, hemifield coding. The descriptor's coding (derived hemifield 2 lesioned in every subject, "
            "coding A) is adopted, as it reproduces the paper's trial counts to the trial (claim cohort-and-trials); "
            "codings B (left/right) and S1 (the docs summary file's) are shown and give different outcomes.")
PSI_DEV = ("Assumption, PSI. Nolte's PSI of the trial-averaged coherency (the method the Methods cite, Nolte et al. "
           "2008) is adopted for every Z threshold, as it is the only reading whose Z has an sd near 1 under nulls "
           "(1.22 to 1.46 on white noise, on shuffled-trial surrogates and on the data). The structure of "
           "psianalysis.m (0.61; the 0.60 version computes only the first time point and cannot give time courses) "
           "is run with the conjugate (trialwise) and as written (literal); their Z has an sd of 33 to 104 under the "
           "same nulls, and the literal Z's sign does not follow which channel leads. Both are shown.")
WIN = "Window edges. Under FieldTrip's rule no delta-theta PSI exists in any segment (the 2 Hz window is 1.5 s), so the padded windows are used; for alpha-beta the fit reading is shown where values exist."

def setd(c, devs): O[c]['deviations'] = devs + [PY]

O['table-s1-patient-accuracy']['notes'] = (
    "20 of 28 values are within 0.02 of Table S1 when trial-table hemifield 1 is taken as the lesioned one for "
    "every patient (the coding of the docs summary file, which holds Table S1's values), with all trial-table trials "
    "(reading a) or with the trials kept after cleaning (reading b). The 8 misses are the 4 patients recorded in two "
    "blocks, pfc10 to pfc13 (|differences| 0.028 to 0.098); their two trial tables hold 120 rows each (240 in all, "
    "numbered 1 to 120 and 2 to 240; pfc11 1 to 120 and 121 to 240), so the misses do not come from missing rows. "
    "Taking the descriptor's coding of the trial tables (1 left, 2 right) with the paper's note that the lesioned "
    "hemifield is the right one for left-lesioned patients gives 6 to 12 of 28. Measured values range from 0.65 to "
    "0.98, as in the table.")

o = O['accuracy-patients-impaired']
o['outcome'] = 'reproduced'
o['measured'] = [0.952, 0.872, 25.83]
o.pop('assumed', None)
o['notes'] = (
    "Mean accuracy is 0.952 +- 0.031 in controls and 0.872 +- 0.099 in patients (subject accuracy over all trials, "
    "or the mean of six cells; identical). In the group-only binomial logit model (reading b; 204 cells weighted by "
    "trial counts, random intercept per subject) the group effect is F(1,202) = 25.83, p = 8.5e-7, patients lower, "
    "which meets p < 7e-5; the fit converged (largest gradient 6.8e-6). The linear reading (a) gives F(1,202) = "
    "11.68, p = 7.6e-4, which alone would be partial. F is outside 16.77 +- 1.68 in both, and Cohen's d on subject "
    "accuracies is 1.18 (paper 1.47). The full model's group effect is F(1,196) = 0.22, p = 0.64 (linear, predictors "
    "as raw codes; the paper's 4.70, p = 0.03) and F = 11.68, p = 0.001 with centred predictors.")
setd('accuracy-patients-impaired', [
    "The Results call the model logit, the Methods linear; the criterion names both readings and asks for the bound "
    "under one of them. The binomial logit reading meets it and the linear one does not; both are shown.",
    "Linear model fitted with statsmodels MixedLM (REML); binomial model by maximum likelihood with 30-point "
    "Gauss-Hermite quadrature (BFGS, polished by Nelder-Mead); F = (beta/se)^2 with the residual degrees of freedom, "
    "as fitglme reports."])

o = O['accuracy-no-hemifield-condition-effect']
o['outcome'] = 'not_reproduced'
o['assumed'] = True
o['notes'] = (
    "With the hemifield and condition main effects (predictors centred), condition differs: linear F(1,200) = 7.55, "
    "p = 0.007; binomial logit F = 50.46, p < 0.001; with condition as a factor the spatial condition differs from "
    "identity (F = 12.64, p < 0.001). Subject mean accuracy is 0.879, 0.956 and 0.922 in the identity, spatial and "
    "temporal conditions. Hemifield (p = 0.540 linear, 0.252 binomial) and the interaction (p = 0.715, 0.427) do "
    "not differ. With raw codes, which test each effect where the other code is 0, the linear model gives every p > "
    "0.05 (hemifield 0/1: hemifield 0.915, condition 0.094, interaction 0.715; hemifield 1/2: condition 0.602), as "
    "does the binomial model with hemifield 1/2 (condition 0.129), as Table S3 does; the binomial model with hemifield "
    "0/1 gives condition p < 0.001. Coding B: condition p = 0.022 (0/1) and 0.007 (centred). Full model, linear, "
    "0/1: condition p = 0.038.")
setd('accuracy-no-hemifield-condition-effect', [
    "Assumption, parametrization and model. A model on raw numeric codes (as fitglme fits them) tests each main "
    "effect where the other predictors are 0, which for hemifield 0/1 or 1/2 and condition 1 to 3 is not a "
    "difference between hemifields or between conditions. The claim is about main effects, so centred predictors "
    "are adopted, with the binomial logit model that reproduced claim accuracy-patients-impaired; the linear model "
    "and the raw codings are shown. The readings give different outcomes (raw-coded linear models pass)."])

o = O['erp-lesioned-maintenance']
o['notes'] = (
    "Under coding A two group clusters pass p < 0.05 after 400 ms. One covers F5, F7, FT7, FC5, C3, C5, T7 (with "
    "AF7, FC3, C1, P1, Pz, CPz, Cz, CP2) at 820 to 887 ms, p = 0.006; in it the patients' mean ERP is +0.52 and the "
    "controls' -0.33, opposite signs. The other covers TP8, P4, P6, P8, P10, PO8 at 754 to 863 ms, p = 0.014, "
    "controls 1.23 against patients -0.09 (patients attenuated). Both match the paper's channels; on the Methods' "
    "clock they lie about 350 to 490 ms into maintenance, but that clock could not be confirmed from the data (clock "
    "check). Under coding B the anterior cluster has p = 0.070 and under coding S1 the smallest p is 0.808.")
setd('erp-lesioned-maintenance', [
    "The ERP is filtered on the trial average (the filter is linear), with mirror padding to 7.5 s and FieldTrip's "
    "default FIR order; baseline is the mean over time of the correct-trial pretrial ERP pooled over both hemifields, "
    "as erp_compute.m computes it (lines 57 to 92).",
    CODING_A, CLOCK])

o = O['erp-processing-interaction']
o['notes'] = (
    "No group by hemisphere cluster passes p < 0.05 at active processing (smallest p = 0.294 under coding A, 0.500 "
    "under coding B, 0.126 under coding S1, 0.272 with the trial selection of erp_compute.m). The patients' index "
    "over FP1-AF3-AF7-F5-F7-FC5-FT7 at 50 to 150 ms is higher than the controls' (0.38 against 0.05), the direction "
    "the paper reports. No group main effect under coding A (smallest p = 0.636) or B (0.156); coding S1 gives one "
    "(p = 0.048, right anterior channels, 441 to 531 ms) and the code's selection another (p = 0.036, right posterior "
    "channels, 55 to 141 ms).")
setd('erp-processing-interaction', [
    "The processing segment is matched to trials by trial number; data_derived.mat stores it in another order than "
    "the other segments, and erp_compute.m applies the encoding segment's indices to it. The code's selection is "
    "shown as a variant.", CLOCK])

o = O['erp-intact-none']
o['assumed'] = True
o['notes'] = (
    "For the intact hemifield no cluster has p < 0.05 under coding A: encoding-maintenance main effect smallest p = "
    "0.554, processing main effect 0.126, processing group by hemisphere 0.188; 0.518, 0.180 and 0.706 under coding "
    "B. The paper gives pcluster > 0.33; two tests here fall below 0.33. Under coding S1, which swaps the patients' "
    "hemifields, the processing group by hemisphere test has a cluster over Fp1-AF7-AF3-F3-F5-F7-FT7-FC5 at 105 to "
    "160 ms, p = 0.022.")
setd('erp-intact-none', [CODING_A])

o = O['power-anterior-theta-controls']
o['outcome'] = 'blocked'
o['blocked_by'] = 'other'
o.pop('measured', None)
o.pop('assumed', None)
o['notes'] = (
    "The analysis ran, but no window reading gives a valid 2 to 7 Hz Z on the deposited segments, which have no "
    "buffers. FieldTrip's rule leaves no baseline below 7 Hz; its controls' maximum over processing is 0.81 to 1.36. "
    "Windows running into the zero padding give a maximum of 3.74 at 0.53 s of processing (3.81 and 3.69 per "
    "hemifield; 5.32 with r = all correct trials), which would meet the criterion, but on stationary noise the same "
    "procedure gives a mean Z of 2.55 in the middle of a 1500 ms segment (standard error 0.17) and about -3.2 at its "
    "edges; on these recordings the padded Z exceeds the matched Z by 1.75 at 0.5 to 1.0 s of encoding-maintenance "
    "and by 0.22 and 0.32 in processing. The matched reading (500 ms pieces padded as the baseline is, this "
    "attempt's construction; 0.50 on noise, standard error 0.27) gives a pooled maximum of 3.14 at 0.09 s of "
    "processing, below 3.29, 2.79 for hemifield 1, and 3.49 for hemifield 2 with its maximum in encoding. A test of "
    "the claim needs the 1000 ms buffers the Methods name (STAR Methods, Preprocessing, \"epoched the continuous data "
    "into trials with 1000-ms buffers\").")
setd('power-anterior-theta-controls', [
    "Window edges. FieldTrip's mtmconvol returns NaN wherever a 3/f window leaves the segment "
    "(ft_specest_mtmconvol.m lines 305 to 317 at the pinned commit), so below 7 Hz no baseline value exists. The "
    "padded and matched readings are shown with the bias of each measured on noise.",
    "The bootstrap of zbaseline.m (1000 draws of r baseline values) is replaced by its expectation, mean and sd / "
    "sqrt(r) * sqrt((N - r) / (N - 1))."])

o = O['power-posterior-alphabeta']
o['notes'] = (
    "Over P1-P3-P5-P7-P9-PO3-PO7-O1 the 9 to 24 Hz Z is below -1.96 at no more than 4% of maintenance time points "
    "with padded windows and at most 20% under FieldTrip's rule (r = all trials), in either group; the maximum over "
    "maintenance is 0.21 to 1.75. In processing the group mean is below -3.29 at 0 to 28% of time points with r = "
    "trials of the hemifield and up to 54% with r = all trials. Read as most subjects (O7 b), a majority is below "
    "-1.96 at no more than 24% of maintenance points and below -3.29 at no more than 54% of processing points. The "
    "12 to 35 Hz Z is above zero at 0 to 0.4 s in both groups (0.38 to 1.10), and 8 to 12 Hz is slightly negative "
    "there (-0.42 controls, -0.51 patients).")

o = O['power-lowtheta-interaction']
o['notes'] = (
    "On the 3 to 4 Hz mean (O2 reading b), the lesioned hemifield gives a group by hemisphere cluster over AF7, F5, "
    "F7, FT7 and FC5 at 12 to 352 ms of processing, p = 0.040 (the paper's 0.04), with the patients' index below the "
    "controls' (-1.79 against 0.27 over the segment); the intact hemifield's cluster over F5-F7-FT7-FC5 at 461 to "
    "578 ms has p = 0.134 (paper 0.036), though its index differs as much (-1.91 against 0.29). On channels by "
    "frequency by time (reading a, as tfr_stat_group_hem.m runs it) neither hemifield is significant (p = 0.508 and "
    "0.834; 0.502 and 0.826 on 2 to 40 Hz, the code's frequencies), though the leading cluster lies at 3 to 5 Hz in "
    "the same five channels. Variants, reading b: coding B p = 0.040 and 0.114; coding S1 (patients' hemifields "
    "swapped) 0.174 and 0.022; the matched window reading 0.044 (first processing piece, lesioned hemifield) and at "
    "least 0.212 otherwise; the processing-trial selection of tfr_compute.m 0.056 and 1.000. Under FieldTrip's "
    "window rule there is no value at 3 to 4 Hz.")
setd('power-lowtheta-interaction', [
    "Assumption, window edges. The padded windows are adopted; the padding bias is the same in both homologs, so it "
    "largely cancels in the hemisphere index, and the matched reading, which removes it, gives the same pattern "
    "(one hemifield).",
    "Assumption, O2. The readings differ (reading a not significant in either hemifield). Reading b is adopted, as "
    "Figure 2 reports the test on low-theta (3-4 Hz) asymmetry and the paper's tfr_stat_group.m restricts "
    "frequencies when asked; reading a is shown, on 1 to 40 Hz (claims file) and 2 to 40 Hz (tfr_compute.m).",
    CODING_A])

o = O['power-no-group-main-effect']
o['notes'] = (
    "No group main effect cluster passes on channels by frequency by time in either segment, hemifield or window "
    "reading (smallest p = 0.388), nor with the processing-trial selection of tfr_compute.m (smallest p = 0.632; "
    "0.154 on band means). On band means (O2 reading b) the smallest p is 0.062 (3 to 4 Hz, encoding-maintenance, "
    "lesioned hemifield). Controls minus patients is +1.18 to +1.31 Z in anterior 3 to 4 Hz during "
    "encoding-maintenance and -0.06 to +0.01 in processing; in posterior 9 to 24 Hz -0.43 to +0.14.")

o = O['psi-deltatheta-bottomup-encoding']
o.pop('assumed', None)
o['notes'] = (
    "No reading gives the PFC (AF7-F5-F7-FC5-FT7, which is also the power-lowtheta cluster) to parieto-occipital "
    "delta-theta Z at -9 or below within 100 ms of 400 ms in both groups. Nolte's PSI: group means at 300 to 500 ms "
    "between -0.21 and 0.12 (codings A and B), and no subject reaches -1.96 there; with 6 bins its |Z| reached at "
    "most 2.87 on the surrogate and 2.69 on the data. Trialwise: minima 1.21 to 8.63, positive. Literal code: "
    "controls 7.63 and 12.27, patients -6.08 to -7.83. At most 57% of subjects in a group reach -9 at some point "
    "there (literal, patients).")
setd('psi-deltatheta-bottomup-encoding', [PSI_DEV, WIN, CLOCK])

o = O['psi-deltatheta-pfc-lead-controls']
o['notes'] = (
    "Nolte's PSI: the controls' Z is -0.06 to 0.04 at most in maintenance and 0.02 at most in early processing, "
    "never above 1.96; the patients' at most 0.40. Trialwise: the controls' Z exceeds 1.96 in maintenance (maximum "
    "19.2 and 15.0) but in early processing reaches only 4.27 and 0.17, and the patients reach 10.5 to 14.4. The "
    "literal code gives controls 21.0 and 22.3 in early processing but larger values at the segment edges (227), "
    "and patients up to 187. No reading has the controls' maximum in early processing with patients below 1.96.")
setd('psi-deltatheta-pfc-lead-controls', [PSI_DEV, WIN, CLOCK])

o = O['psi-deltatheta-group-clusters']
o['notes'] = (
    "Clustering per pair (reading a) or over neighbouring pairs (reading b) finds no cluster in any segment, "
    "hemifield, coding (A, B) or PSI reading (Nolte, trialwise); smallest p = 0.104. The per-seed test of "
    "psi_stat_group.m (each seed channel its own test, no correction across seeds) finds clusters in 19 of 20 tests, "
    "but with the group labels shuffled it finds 2.3 per test on average and at least one in 18 of 20 tests. Its "
    "clusters do not give the paper's pattern either: with Nolte's PSI (coding A) they cover 3 of the 7 processing "
    "points of the lesioned window (300 to 500 ms of 100 to 700 ms) and 3 of 6 of the intact window (0 to 500 ms), "
    "with both signs; trialwise 2 of 7 and 2 of 6; literal 4 of 7 and 2 of 6.")
setd('psi-deltatheta-group-clusters', [PSI_DEV, WIN,
    "Clustering. Readings a and b of the claims file and the per-seed test of psi_stat_group.m are all run; none "
    "meets the criterion. The per-seed test's false-positive rate is measured with shuffled group labels.", CLOCK])

o = O['psi-network-degree']
o['notes'] = (
    "Nolte's PSI, which counts 12% of baseline connections as true (|Z| > 1.96): no degree reading gives a cluster "
    "with p < 0.05 in either hemifield or coding (smallest p = 0.084, coding B). The trialwise and literal readings "
    "count 93 and 97% of baseline connections as true. With them the closest are the sum of |Z| in either direction "
    "(reading c, trialwise) at 0 to 100 ms in FC6, C6, T8, CP6, P6, P8, P10, PO8, p = 0.046, lesioned hemifield only; "
    "the code's degree count (trialwise) at 800 ms, p = 0.022; and the literal out-degree count at 0 to 100 ms, p = "
    "0.006, with patients above controls. No reading has p <= 0.01 with patients below controls early in processing "
    "in both hemifields.")
setd('psi-network-degree', [PSI_DEV, WIN,
    "Degree. The code's ft_networkanalysis 'degrees' on Z > 1.96 (in-degree plus out-degree) is run with the claims "
    "file's three readings."])

o = O['psi-alphabeta-bottomup']
o['assumed'] = True
o['notes'] = (
    "Nolte's PSI: the alpha-beta Z from PFC to parieto-occipital channels never passes -1.96 in either group, "
    "hemifield or coding (group means -0.53 to 0.46). Trialwise: the controls' Z is mostly positive (median 3.70 and "
    "3.78; below -1.96 at 11 to 25% of time points). The literal code of psianalysis.m meets the criterion in both "
    "groups, hemifields and codings, Z below -1.96 at 94% of encoding-maintenance and 100% of processing points "
    "(median about -23), but its Z has an sd of 77 to 87 under the nulls and its sign does not follow which channel "
    "leads (on a simulated lead of A over B, Z(A, B) = +24.69 for alpha-beta and -2.09 for delta-theta), so it does "
    "not measure the direction the claim states.")
setd('psi-alphabeta-bottomup', [PSI_DEV, "Window edges. The padded windows are used; the fit reading is shown where values exist.", CLOCK])

o = O['psi-alphabeta-no-group-effect']
o['outcome'] = 'reproduced'
o['assumed'] = True
o['notes'] = (
    "Clustering per pair or over neighbouring pairs (the claims file's readings a and b) finds no alpha-beta cluster "
    "with p < 0.05 in any of 32 tests (both segments and hemifields, codings A and B, Nolte's and the trialwise PSI; "
    "smallest p = 0.346). The per-seed test of psi_stat_group.m finds clusters in 16 of its 20 tests, but with the "
    "group labels shuffled it finds 3.5 per test on average and at least one in 20 of 20 tests, so its clusters do "
    "not show a group effect. Readings a and b also find nothing for delta-theta, so their power to detect an effect "
    "is low. Controls minus patients in the PFC to parieto-occipital Z is -0.22 to -0.04 with Nolte's PSI and +3.3 "
    "to +6.9 with the trialwise PSI.")
setd('psi-alphabeta-no-group-effect', [PSI_DEV,
    "Assumption, clustering. The claims file's readings a and b decide the outcome; the per-seed test of "
    "psi_stat_group.m, which the claims file allows the author to follow, is shown, with its false-positive rate "
    "measured on shuffled group labels (a significant cluster in 20 of 20 tests)."])

# findings
F = rec['findings']
for f in F:
    if f['kind'] == 'code_mismatch' and 'complex conjugate' in f['statement']:
        f['statement'] = (
            "psianalysis.m computes the cross-spectrum as the product of the two channels' Fourier coefficients without "
            "a complex conjugate (in both deposited versions). Its normalised cross-spectrum then equals plus or minus "
            "exp(2i phase of channel B), independent of channel A except for its sign, which is not the phase slope "
            "index of Nolte et al. (2008) that the Methods cite. It also Z scores a mean of per-trial phase slopes on a "
            "null built from the trial-averaged coherency: run as written (or with the conjugate), its Z has an sd of 33 "
            "to 104 on white noise and on trial-shuffled surrogates of these data, with 79 to 94% of pairs beyond 1.96, "
            "and on a simulated lead its sign does not follow which channel leads. This literal code reproduces the "
            "paper's alpha-beta PSI pattern (Z about -23 throughout in both groups).")
    if f['kind'] == 'other' and 'per-seed' in f['statement']:
        f['statement'] = (
            "The per-seed PSI cluster test of psi_stat_group.m tests each of the 64 seed channels at a cluster level of "
            "0.05 with no correction across seeds. With the group labels shuffled it finds at least one significant "
            "cluster in 38 of 40 tests (2.3 and 3.5 per test on average for delta-theta and alpha-beta); on the real "
            "labels it finds alpha-beta clusters in 16 of 20 tests, though the paper reports none.")
    if f['kind'] == 'other' and 'clock of the trial tables' in f['statement']:
        f['statement'] = (
            "Whether the segments share the clock of the trial tables could not be established from the data. The "
            "trial tables' epoch starts are fixed offsets (t_enc - t_pre = 1900 ms, t_proc - t_enc = 1400 ms plus the "
            "jitter, in every trial with times). But the stimulus hemifield cannot be decoded from single trials of the "
            "encoding-maintenance or processing segments (mean AUC 0.486 to 0.534 over 34 subjects, no 100 ms window "
            "significant after correction), the patients' lateralised posterior ERP never passes its threshold "
            "(largest |t| 2.60 against 4.14), and the posterior ERP departs from zero only at 656 ms, with no response "
            "to the stimuli at 0 and 200 ms. In the pretrial segment, before the start screen, the hemifield is decoded "
            "slightly above chance (mean AUC 0.534 to 0.554), though hemifields are not blocked across trials.")
F.append({'kind': 'code_mismatch', 'statement': (
    "psianalysis_ver_0_60.m, the PSI code deposited at publication, has no loop over time: cs = "
    "squeeze(csd(r,:,:,:)) indexes a five-dimensional array with four subscripts, so cs(:,:,fi) for fi = 1:nfidx "
    "takes every frequency at the first time point only, and psi_compute_ver_0_60.m calls it as "
    "psianalysis(pretrial,1) though it takes one argument. It cannot produce the PSI time courses of Figures 3 and 4; "
    "the 0.61 update (May 2018) adds the loop.")})
for f in F:
    if f['kind'] == 'methods_unavailable':
        f['statement'] = f['statement'].replace("This attempt assumed\n    the latter.", "This attempt assumed the latter.")
rec['findings'] = F

V = 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)'
res = []
def r(claim, agrees, outcome, reason, response):
    res.append({'claim': claim, 'agrees': agrees, 'outcome': outcome, 'reason': reason, 'response': response})
r('cohort-and-trials', True, 'reproduced',
  "Cell 11: 14 patients and 20 controls; under coding A with all kept trials, 187.3 trials per subject, lesioned hemifield 94.4 +- 21.1 [55-119], intact 93.0 +- 22.1 [51-120]. This matches the paper exactly.",
  "No change.")
r('demographics-matched', True, 'reproduced',
  "Cell 13: age t = 0.35, p = 0.725; education t = -1.38, p = 0.178; variance F = 0.76 (p = 0.685) for age and 1.42 (p = 0.237) for education. No p < 0.05. Education misses the paper's bounds (|t| < 1.22, F < 1.31), but the criterion only asks for p >= 0.05.",
  "No change.")
r('patient-factors-no-effect', True, 'reproduced',
  "Cell 15: degrees of freedom match Table S2 (1,2 and 2,4). Smallest p is 0.106 (Gender) under both codings.",
  "No change.")
r('table-s1-patient-accuracy', True, 'partially_reproduced',
  "Cell 17: 20 of 28 values within 0.02 under coding S1, for both trial sources; misses are pfc10-13 (all two-block subjects), pfc11 off by up to 0.098. Codings A and B give only 6-12 of 28. It could not check why pfc10-14 do not match; trial-table row counts per block against 240 would show it (problem 12: the paper's labels are inconsistent with each other).",
  "The data check now prints the rows of each trial table for the two-block subjects and pfc14: 120 rows in each table of pfc10 to pfc13 (240 in all), pfc14 one table of 183 rows, so the misses do not come from missing rows. Added to the notes. Outcome unchanged.")
r('accuracy-patients-impaired', False, 'reproduced',
  "Cell 19: means 0.952 +- 0.031 and 0.872 +- 0.099 are within tolerance. The binomial group-only model gives p = 8.5e-7, which passes. Its F of 25.8 is outside 16.77 +- 1.68, and the linear F of 11.7 (p = 7.6e-4) would only make it partial. Cohen's d is 1.18 against the paper's 1.47.",
  "Outcome changed from partially_reproduced to reproduced: the criterion asks for the bound under one reading, and the binomial logit reading meets it. The assumption that adopted the linear model is removed. The binomial fit, which reported no convergence, is now polished and its gradient at the estimate printed (6.8e-6); the estimates are unchanged.")
r('patients-above-chance', True, 'reproduced',
  "Cell 21, reading (a): t(13) = 14.13, above 13.89. Readings (b) at 13.6-13.8 and (c) down to 6.28 fail. Chance level 0.5 matches the paper.",
  "No change.")
r('accuracy-no-hemifield-condition-effect', False, 'partially_reproduced',
  "Cell 23: the linear model under coding A has all p > 0.05 (condition p = 0.094). It fails under the binomial model (condition p < 0.001, the reading that reproduced the impairment), with condition as a factor (p < 0.001), and under coding B (p = 0.022). Coding S1 was not run. Problem 7: hemifield is coded 0/1 and condition 1-3, with interactions, so condition is the simple effect at hemifield = 0 and group in the full model is extrapolated to condition = 0; the notebook does not state this parametrization.",
  "The parametrization is now stated and run three ways (hemifield 0/1, 1/2, and centred) in the linear and binomial models. With centred predictors, which give the main effects the claim is about, condition differs (linear p = 0.007, binomial p < 0.001); only the raw-coded linear models and the binomial model with hemifield 1/2 give every p > 0.05. Outcome changed from reproduced to not_reproduced, resting on the assumption of main effects with the binomial reading adopted for the impairment claim; the criterion has no partial level for this claim of absence, so the verifier's partially_reproduced is not taken, and the disagreement is recorded here. Coding S1 swaps lesioned and intact in every patient but leaves controls as in A, so it is not run for the group-level model; coding B is shown.")
r('erp-lesioned-maintenance', True, 'reproduced',
  "Cell 27, coding A: a negative cluster (p = 0.006) holds F5-F7-FC5-FT7-C3-C5-T7 with opposite signs (controls -0.33, patients 0.52). A positive cluster (p = 0.014) holds P6-P8-P10-PO8 with patients lower. Both fall at 750-890 ms. Under coding B nothing passes (p = 0.070). This depends on the segment clock (problem 1: no posterior evoked response between 0 and 400 ms, first significant point at 656 ms; if the segment starts about 550 ms before the stimulus, the clusters fall in encoding, not maintenance).",
  "Added the clock checks the verifier asked for: the trial tables' epoch columns (fixed offsets, 1900 ms and 1400 ms plus the jitter), the patients' lateralised posterior ERP by hemifield (no point passes; largest |t| 2.60 against 4.14) and single-trial decoding of the hemifield (no 100 ms window significant in either task segment). The clock could not be established from the data; this is stated in the notebook, the notes, a deviation and a finding. Coding S1 is now run (smallest p 0.808). Outcome unchanged, resting on the hemifield coding and on the Methods' definition of the segments.")
r('erp-processing-interaction', True, 'not_reproduced',
  "Cell 29: the smallest interaction p is 0.27-0.50 across both codings and the code-index selection. The index direction is right (patients 0.38, controls 0.05) but not significant.",
  "Coding S1 added (interaction p = 0.126). Outcome unchanged.")
r('erp-intact-none', True, 'reproduced',
  "Cell 31: smallest cluster p is 0.126-0.706 in all six tests.",
  "Coding S1 added: its processing group by hemisphere test has a cluster with p = 0.022, so the outcome now rests on coding A and is marked as assumed. Outcome unchanged.")
r('baseline-spectral-interaction', True, 'reproduced',
  "Cell 33: p = 0.004, patients' index above controls', over AF3, F3, F5 and FC3. The cluster spans 3-19 Hz, wider than \"about 6-18 Hz\".",
  "No change.")
r('baseline-no-group-effect', True, 'partially_reproduced',
  "Cell 35: no cluster passes (smallest p = 0.066). But 476 of 2,560 points have uncorrected p < 0.05, and the criterion then calls the claim only partly holding.",
  "No change.")
r('power-anterior-theta-controls', False, 'blocked',
  "Cell 39 meets the criterion only under the \"pad\" reading (group-mean peak Z 3.74, in processing). Under FieldTrip's \"fit\" rule the maximum is 0.81-1.36. A synthetic test shows \"pad\" alone gives stationary noise a 2-7 Hz Z of 1-2.5, with the same edge-dip shape as the controls' curve (problem 3). The deposited segments have no buffers, so a valid test is not possible.",
  "Outcome changed from reproduced to blocked (other). The notebook now measures the padding bias on noise (2.55 in the middle of a 1500 ms segment, standard error 0.17) and on these recordings (pad exceeds a matched reading by 1.75 in mid encoding-maintenance), and runs a matched reading (500 ms pieces padded as the baseline): pooled maximum 3.14, below 3.29. The matched reading is this attempt's construction and lies within 0.15 Z of the threshold, so it does not decide the claim either.")
r('power-posterior-alphabeta', True, 'not_reproduced',
  "Cell 41: the fraction of maintenance with Z < -1.96 is at most 0.20, and the maximum maintenance Z is positive, in every reading, group and hemifield. Problem 9: the \"most subjects\" reading (O7 b) is not computed; group means are near 0, so it would not change the outcome.",
  "Reading O7 b added: a majority of subjects is below -1.96 at no more than 24% of maintenance points. Outcome unchanged.")
r('power-lowtheta-interaction', True, 'partially_reproduced',
  "Cell 43: the 3-4 Hz channel-by-time reading (O2 b) gives p = 0.040 in the lesioned hemifield (AF7, F5, F7, FT7, FC5, correct sign) and p = 0.134 in the intact one. The paper code's channel-by-frequency-by-time reading (O2 a) gives p = 0.51 and 0.83. Coding B and the code's processing-trial selection were not run (problems 5 and 6). Problem 10: FREQS is 1-40 Hz while the deposited code uses 2-40 Hz.",
  "Added codings B and S1, the processing-trial selection of tfr_compute.m, reading a on 2 to 40 Hz and the matched window reading. Every variant has at most one hemifield passing (coding B 0.040 and 0.114; S1 0.174 and 0.022; matched 0.044 in one piece; code selection 0.056 and 1.000; 2 to 40 Hz 0.502 and 0.826). Outcome unchanged.")
r('power-no-group-main-effect', True, 'reproduced',
  "Cell 45: smallest p is 0.062 across 20 tests. The code-index processing selection was not run for the processing power main effect (problem 5).",
  "Added the processing-trial selection of tfr_compute.m (smallest p 0.632, and 0.154 on band means). Outcome unchanged.")
r('psi-deltatheta-bottomup-encoding', True, 'not_reproduced',
  "Cell 50: group-mean Z at 300-500 ms is positive under \"trialwise\" (4.4-8.6), about 0 under \"nolte\", and mixed in sign under \"literal\". Never <= -9 in both groups. Problem 2: on independent white noise \"trialwise\" Z has SD 34-35 and \"literal\" SD 81-82, \"nolte\" 1.2-1.4, so the PSI thresholds mean nothing under \"trialwise\" and \"literal\"; under \"nolte\" with 6 delta-theta bins Z <= -10 cannot be reached at all.",
  "The calibration is now in the notebook (white noise, a simulated lead, and a trial-shuffled surrogate of these recordings): only Nolte's PSI has an sd near 1 (1.22 to 1.46), and it is adopted for the PSI thresholds in place of the trialwise reading. Coding B added. The 0.60 scripts are read and shown to compute only the first time point. Outcome unchanged.")
r('psi-deltatheta-pfc-lead-controls', True, 'not_reproduced',
  "Cell 52: controls peak in maintenance, not early processing (4.27 and 0.17 there). Patients' maximum is 11-14 under \"trialwise\" and about 180 under \"literal\", not below 1.96.",
  "Nolte's PSI adopted (problem 2); coding B added. Outcome unchanged.")
r('psi-deltatheta-group-clusters', True, 'not_reproduced',
  "Cell 57: clustering readings (a) and (b) find no significant cluster anywhere. The code's per-seed reading (c) covers only 0-100 ms and isolated points in processing, not most of 100-700 or 0-500 ms. Problem 4: each of the 64 seeds is tested against its own maximum with no correction across seeds, so about 3 false-positive clusters are expected per test.",
  "Readings a, b and c now run with Nolte's and the trialwise PSI under codings A and B; the per-seed test's false-positive rate is measured with shuffled group labels (2.3 clusters per test, at least one in 18 of 20) and stated. PSI uses processing trials selected by their own trialinfo (subtracterp.m), so no code-index variant applies (problem 5). Outcome unchanged.")
r('psi-network-degree', True, 'not_reproduced',
  "Cell 59: no reading gives p <= 0.01 with patients lower early in processing in both hemifields. The only p <= 0.01 (literal, out_count) has patients above controls.",
  "Nolte's PSI added under codings A and B (no cluster with p < 0.05), with the fraction of connections each reading counts as true (12, 93 and 97%). Outcome unchanged.")
r('psi-alphabeta-bottomup', True, 'not_reproduced',
  "Cell 54: under \"nolte\" (the method the claims file names) group means are within +-0.5. \"Trialwise\" gives a positive median for controls (3.7). Only \"literal\" meets the criterion (about -23 everywhere), but problem 2 shows it is not a directional measure.",
  "Nolte's PSI is now the adopted reading, with the calibration shown in the notebook; coding B added. Outcome unchanged, marked as resting on the PSI reading.")
r('psi-alphabeta-no-group-effect', False, 'reproduced',
  "Cell 61: under the claims file's readings (a) and (b), no cluster in any segment or hemifield. The code's per-seed reading (c) has clusters with p = 0.002-0.046 in 7 of 8 tests, but it is uncorrected across 64 seeds (problem 4). Readings (a) and (b) also find nothing for delta-theta, so their sensitivity is low.",
  "Outcome changed from not_reproduced to reproduced, on readings a and b (32 tests, none significant), marked as assumed. With shuffled group labels the per-seed test finds a significant cluster in 20 of 20 tests, so its clusters do not show a group effect. The low sensitivity of readings a and b is stated in the notes.")
rec['verifications'] = [{
    'date': '2026-11-09', 'kind': 'agent', 'by': V,
    'reviewed': ("Round 1: the first executed notebook with the conclusion cells and the summary removed, the helper "
                 "module and the claims file, with the paper's full text. The verifier read the archive listing (S3 "
                 "pfc-5/live/) and tested the helpers on synthetic data; it had no attempt record."),
    'results': res}]
yaml.safe_dump(rec, open(p, 'w'), sort_keys=False, width=100, allow_unicode=True)
print("written")
PYEOF
cd  cp attempts/johnson-2017-01.yaml $TMPDIR/rec_backup.yaml; python $TMPDIR/edit/record.py && git diff --stat attempts/
```

```
written
 attempts/johnson-2017-01.yaml | 589 +++++++++++++++++++++++++++++++-----------
 1 file changed, 444 insertions(+), 145 deletions(-)
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='cells1.py'; s=open(p).read()
old='''print("coding B, linear, centred:", {k: round(v["p"], 3) for k, v in fp.lmm_wald(bB, "acc ~ vhf_c * cond_c").items()})'''
new='''print("coding B, linear, centred:", {k: round(v["p"], 3) for k, v in fp.lmm_wald(bB, "acc ~ vhf_c * cond_c").items()})
bS = beh["S1"].assign(vhf_c=lambda d: d.lesion_vhf - 0.5, cond_c=lambda d: d.condition - 2)
print("coding S1, linear, hemifield 0/1:", {k: round(v["p"], 3) for k, v in fp.lmm_wald(bS, "acc ~ lesion_vhf * condition").items()})
print("coding S1, linear, centred:", {k: round(v["p"], 3) for k, v in fp.lmm_wald(bS, "acc ~ vhf_c * cond_c").items()})'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
$TMPDIR/venv/bin/python apply.py; cd  STOP=30 OMP_NUM_THREADS=4 $TMPDIR/venv/bin/python $TMPDIR/edit/devrun.py 2>&1 | grep "coding S1\|coding B"
```

```
applied
markdown applied; cells 88
coding S1: smallest p = 0.106 (Gender); terms with p < 0.05: 0
coding B: smallest p = 0.106 (Gender); terms with p < 0.05: 0
coding S1, table   trials: 20 of 28 within 0.02; median |diff| 0.003; measured range 0.65 to 0.98
coding S1, derived trials: 20 of 28 within 0.02; median |diff| 0.012; measured range 0.64 to 0.98
coding B , table   trials: 9 of 28 within 0.02; median |diff| 0.028; measured range 0.65 to 0.98
coding B , derived trials: 12 of 28 within 0.02; median |diff| 0.027; measured range 0.64 to 0.98
coding B, linear, hemifield 0/1: {'lesion_vhf': 0.468, 'condition': 0.022, 'lesion_vhf:condition': 0.602}
coding B, linear, centred: {'vhf_c': 0.52, 'cond_c': 0.007, 'vhf_c:cond_c': 0.602}
coding S1, linear, hemifield 0/1: {'lesion_vhf': 0.186, 'condition': 0.004, 'lesion_vhf:condition': 0.178}
coding S1, linear, centred: {'vhf_c': 0.839, 'cond_c': 0.006, 'vhf_c:cond_c': 0.178}
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='md.py'; s=open(p).read()
old="Coding B gives condition p = 0.022 (0/1) and 0.007 (centred)."
new="Coding B gives condition p = 0.022 (0/1) and 0.007 (centred), coding S1 0.004 and 0.006."
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
p='record.py'; s=open(p).read()
old='''Coding B: condition p = 0.022 (0/1) and 0.007 (centred).'''
new='''Coding B: condition p = 0.022 (0/1) and 0.007 (centred); coding S1: 0.004 and 0.006.'''
assert old in s; s=s.replace(old,new)
old='''Coding S1 swaps lesioned and intact in every patient but leaves controls as in A, so it is not run for the group-level model; coding B is shown.'''
new='''Codings B and S1 are now shown; both give a condition effect (p = 0.022 and 0.004 with hemifield 0/1).'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
$TMPDIR/venv/bin/python apply.py; cd  cp $TMPDIR/rec_backup.yaml attempts/johnson-2017-01.yaml; python $TMPDIR/edit/record.py; date -u
```

```
applied
markdown applied; cells 88
written
Tue Dec  8 06:01:23 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/johnson-2017; python -c "
import json;nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']=='markdown':
    s=''.join(c['source'])
    for kw in ('adopted','No claim is blocked','per seed','trialwise'):
      if kw in s: print(i, kw, '|', s[:90].replace(chr(10),' '))
"
```

```
0 adopted | # Reproducing Johnson et al. (2017) on CRCNS pfc-5  **Paper.** Johnson, Dewar, Solbakk, En
63 trialwise | ## Directional connectivity (PSI)  PSI Z per subject is computed in the helper under three
65 adopted | **Calibration of the PSI readings.** Only Nolte's PSI gives a Z close to a Z: on white noi
65 trialwise | **Calibration of the PSI readings.** Only Nolte's PSI gives a Z close to a Z: on white noi
69 trialwise | **Result: not reproduced (assumption: Nolte's PSI, the only calibrated reading).** No read
72 trialwise | **Result: not reproduced (assumption: Nolte's PSI).** With Nolte's PSI the controls' Z sta
75 trialwise | **Result: not reproduced (assumption: Nolte's PSI).** With Nolte's PSI the alpha-beta Z fr
76 per seed | ### psi-deltatheta-group-clusters > Across all 64 by 64 channel pairs, delta-theta PSI dif
76 trialwise | ### psi-deltatheta-group-clusters > Across all 64 by 64 channel pairs, delta-theta PSI dif
79 trialwise | **Result: not reproduced.** Clustering per pair or over neighbouring pairs (the claims fil
80 trialwise | ### psi-network-degree > A post hoc network analysis of delta-theta PSI shows group differ
82 trialwise | **Result: not reproduced (assumption: Nolte's PSI).** With Nolte's PSI, which counts 12% o
85 trialwise | **Result: reproduced (assumption: the claims file's clustering readings a and b).** Cluste
```

**Agent calls Bash**

```bash
cd $TMPDIR/edit; $TMPDIR/venv/bin/python - <<'EOF'
p='md.py'; s=open(p).read()
for a,b in (("MD[67] = '''**Result: not reproduced (assumption: Nolte's PSI, the only calibrated reading).**","MD[67] = '''**Result: not reproduced.**"),
            ("MD[70] = '''**Result: not reproduced (assumption: Nolte's PSI).**","MD[70] = '''**Result: not reproduced.**"),
            ("MD[80] = '''**Result: not reproduced (assumption: Nolte's PSI).**","MD[80] = '''**Result: not reproduced.**")):
    assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
EOF
$TMPDIR/venv/bin/python apply.py; cd  date -u; python tools/entry.py all entries/johnson-2017 2>&1 | tail -5; date -u
```

```
applied
markdown applied; cells 88
Tue Dec  8 06:01:34 UTC 2026
Installed kernelspec registry-johnson-2017 in executed/johnson-2017/.venv/share/jupyter/kernels/registry-johnson-2017
0 error(s)
pass  reproduce_johnson_2017.ipynb  (2191 s)
Tue Dec  8 06:38:10 UTC 2026
```

**Agent calls Bash**

```bash
cd  cp $TMPDIR/exec_out.txt $TMPDIR/exec_out_prev.txt; python - <<'EOF' > $TMPDIR/exec_out.txt
import json
nb=json.load(open('executed/johnson-2017/reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    print(f"######## cell {i}")
    for o in c.get('outputs',[]):
        if o.get('name')=='stdout': print(''.join(o['text']), end='')
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
EOF
diff <(grep -v "took\|peak memory\|ran in" $TMPDIR/exec_out_prev.txt) <(grep -v "took\|peak memory\|ran in" $TMPDIR/exec_out.txt); python tools/entry.py check entries/johnson-2017 2>&1 | tail -5; ls tools | grep -i "check\|valid\|record"
```

```
1c1
< ######## cell 1 None
---
> ######## cell 1
41c41
< ######## cell 3 None
---
> ######## cell 3
580c580
< ######## cell 4 None
---
> ######## cell 4
582c582
< ######## cell 5 ['sanity']
---
> ######## cell 5
690c690
< ######## cell 7 None
---
> ######## cell 7
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml, json, jsonschema
rec=yaml.safe_load(open('attempts/johnson-2017-01.yaml'))
sch=json.load(open('schemas/attempt.schema.json'))
v=jsonschema.Draft202012Validator(sch, format_checker=jsonschema.FormatChecker())
errs=list(v.iter_errors(rec)); print(len(errs)); [print(e.message[:200], list(e.path)) for e in errs[:10]]
from collections import Counter; print(Counter(o['outcome'] for o in rec['outcomes']))
EOF
grep -rn "attempts/" tools/entry.py | head -5; grep -c "—" attempts/johnson-2017-01.yaml; grep -ci "rather" attempts/johnson-2017-01.yaml
```

```
0
Counter({'reproduced': 10, 'not_reproduced': 8, 'partially_reproduced': 3, 'blocked': 1})
0
0
```

**Agent calls Bash**

```bash
cd  grep -ln "verifications" tools/*.py tools/runner/* 2>/dev/null; grep -n "def check_attempt\|def validate" tools/*.py | head
```

```
tools/build_site.py
tools/entry.py
tools/intake.py
tools/entry.py:152:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
tools/paper_match.py:214:def validate(paths: list[Path]) -> int:
```

**Agent calls Bash**

```bash
cd  grep -n "verifications\|attempts" tools/entry.py | head -20
```

```
251:    # Claims and attempts that go with this entry.
267:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
269:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
275:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
284:            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
361:            # the attempt record). Earlier attempts were not asked.
414:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
422:        for rnd in (attempt.get("verifications") or [])[1:]:
```

**Agent calls Bash**

```bash
cd  git status --short | grep -v "^ M tools\|^?? tools\|^ D tools\|^?? docs\|^?? schemas"; date -u
```

```
M attempts/johnson-2017-01.yaml
 M entries/johnson-2017/entry.yaml
 M entries/johnson-2017/frontoparietal.py
 M entries/johnson-2017/reproduce_johnson_2017.ipynb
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
?? scripts
Tue Dec  8 06:38:47 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "claim: power-anterior-theta-controls" -A8 attempts/johnson-2017-01.yaml | head -12; grep -n "^verifications" -A12 attempts/johnson-2017-01.yaml
```

```
259:- claim: power-anterior-theta-controls
260-  outcome: blocked
261-  notebook: reproduce_johnson_2017.ipynb
262-  output: claim:power-anterior-theta-controls
263-  notes: The analysis ran, but no window reading gives a valid 2 to 7 Hz Z on the deposited segments,
264-    which have no buffers. FieldTrip's rule leaves no baseline below 7 Hz; its controls' maximum over
265-    processing is 0.81 to 1.36. Windows running into the zero padding give a maximum of 3.74 at 0.53 s
266-    of processing (3.81 and 3.69 per hemifield; 5.32 with r = all correct trials), which would meet the
267-    criterion, but on stationary noise the same procedure gives a mean Z of 2.55 in the middle of a 1500
--
696:  - claim: power-anterior-theta-controls
697-    agrees: false
585:verifications:
586-- date: '2026-11-09'
587-  kind: agent
588-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
589-  reviewed: 'Round 1: the first executed notebook with the conclusion cells and the summary removed, the
590-    helper module and the claims file, with the paper''s full text. The verifier read the archive listing
591-    (S3 pfc-5/live/) and tested the helpers on synthetic data; it had no attempt record.'
592-  results:
[... 5 more lines not kept]
```

**Agent**

I've worked through the verifier's round-1 report and re-run the entry with `python tools/entry.py all entries/johnson-2017`. It passed with 0 errors in 36.5 minutes, and `entry.py check` and the attempt schema also pass. Every conclusion now matches the executed numbers. Nothing is committed.

## Outcome changes (4)
Totals are now 10 reproduced, 3 partially reproduced, 8 not reproduced and 1 blocked.

| claim | was | now | why |
|---|---|---|---|
| accuracy-patients-impaired | partial | **reproduced** | The criterion accepts one reading, and the binomial logit model gives p = 8.5e-7. Its fit had reported "not converged"; after polishing, the estimates are the same and the largest gradient is 6.8e-6. |
| accuracy-no-hemifield-condition-effect | reproduced | **not reproduced** (assumed) | The model was fitted on raw codes, so "condition" was only the effect at hemifield = 0 (problem 7). With centred predictors, condition differs: p = 0.007 (linear) and p < 0.001 (binomial). The verifier said partial, but this criterion has no partial level, so that disagreement is recorded. |
| power-anterior-theta-controls | reproduced | **blocked (other)** | The padded-window bias is now measured: about +2.55 Z in the middle of a segment on noise, and +1.75 on the recordings. A bias-free reading I built myself gives a pooled maximum of 3.14, just under the 3.29 threshold. No valid test is possible without the epoch buffers the Methods mention, which the deposited segments lack. |
| psi-alphabeta-no-group-effect | not reproduced | **reproduced** (assumed) | The claims file's readings a and b find nothing in 32 tests. The code's per-seed test also finds clusters when the group labels are shuffled (20 of 20 tests), so its clusters show nothing. |

## What I added or corrected
- **Segment clock (problem 1):** I added the outputs the verifier asked for. The trial-table epoch columns are fixed offsets of each other (1900 ms, and 1400 ms plus the jitter). The patients' left-minus-right posterior ERP never crosses threshold, and the stimulus hemifield can't be decoded from single trials in either task segment. The clock therefore can't be confirmed from the data. This is now a finding, a stated assumption on the EEG claims, and a caveat on the ERP result.
- **PSI calibration (problem 2):** only Nolte's PSI behaves like a Z under white noise and a trial-shuffled surrogate of the real data (sd 1.2 to 1.5). The two readings that follow the paper's code have sd 33 to 104. Nolte's PSI is now the adopted reading for every Z threshold.
- **PSI code version 0.60 (problem 8):** I read it. It computes only the first time point, and its caller passes an extra argument the function doesn't take. Both are shown in the notebook and recorded as a finding.
- **Per-seed test (problem 4):** its false-positive rate is measured with shuffled labels and stated.
- **Missing variants (problems 5, 6, 9, 10):** hemifield codings B and S1, the paper code's processing-trial selection, a 2 to 40 Hz version and the bias-free window version are now run for the power claims. PSI and degree are run under coding B, and the "most subjects" reading for posterior alpha-beta. None of these changes an outcome. PSI needs no code-selection variant, because `psi_compute.m` selects processing trials with their own trial info.
- **Full script texts:** `psianalysis.m`, `psi_compute.m` and `tfr_compute.m` are printed in full, with the diffs against the 0.60 versions. The notebook also prints FieldTrip's edge rule from the pinned commit, the neighbours per channel, and the trial-table rows per block for the two-block patients.
- **Record:** the attempt record has the round-1 `verifications` block for all 22 claims, plus updated notes, deviations and findings.

## Not done
- **Raw recordings:** I tried to locate the derived trials in the raw `.bdf` recordings, to settle the clock directly. My rough approximation of their preprocessing didn't produce a reliable match, so I stopped. No number from that attempt is in the record.
- **Questions file:** the verifier didn't report any place where the claims file misreads the paper, so I added nothing to `questions/johnson-2017.yaml`.

## End of run

120 turns, 140 minutes, $10.99 at API prices, result: success.
