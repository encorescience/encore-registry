# waschke-2021 · claims · run 52682003354

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; head -c 3000 paper/*.txt; grep -rl "ds004010\|waschke" --include=* . 2>/dev/null | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper tools papers | head -80; wc paper/*.txt; head -c 1500 paper/*.txt; cat papers/datasets/waschke-2021.yaml; grep -n -A6 "waschke" papers/keys.yaml; grep -rl "ds004010" papers docs | head; which pdftotext
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.70068.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds004010.yaml; cat tools/claims_check.py; for f in paper/*.docx; do echo "== $f"; python3 -I - "$f" <<'E'
import sys,zipfile,re
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>',' ',x)
print(re.sub(r'<[^>]+>','',x))
E
done
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and both supplements are here. Next I'll read the paper's code on OSF and the claims schema.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -l "data: elsewhere" claims/*.yaml | head -5; grep -h -A12 "data: elsewhere" claims/*.yaml | head -40; curl -sS -m 60 "https://api.osf.io/v2/nodes/wyzrg/" | head -c 2500; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/wyzrg/files/osfstorage/?page%5Bsize%5D=100" | python3 -I -c "
import json,sys
for d in json.load(sys.stdin)['data']:
  a=d['attributes'];print(a['kind'],a['materialized_path'],a.get('size'),d['id'],d['links'].get('download'))"; curl -sS -m 60 "https://api.osf.io/v2/nodes/wyzrg/children/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/l.py <<'E'
import json,sys,urllib.request as u
def get(x):
    out=[]
    while x:
        d=json.load(u.urlopen(x,timeout=60)); 
        if isinstance(d['data'],dict): return d['data']
        out+=d['data']; x=d['links'].get('next')
    return out
B="https://api.osf.io/v2/nodes/"
def walk(n,dep=0):
    a=get(B+n+"/")["attributes"]; print("  "*dep,n,a['title'],'|',a['category'],'|',a['description'][:200])
    for p in get(B+n+"/files/"): print("  "*dep,"  provider",p['attributes']['name'])
    for c in get(B+n+"/children/"): walk(c['id'],dep+1)
try: walk("xchkq")
except Exception as e: print("parent",e); walk("wyzrg")
E
python3 -I $TMPDIR/l.py
```

```
xchkq MAVIS | project | A hallmark of electrophysiological brain activity is its 1/f-like spectrum – power decreases with increasing frequency. The steepness of this “roll-off” is approximated by the spectral exponent, which
   provider osfstorage
   6sntb Stimuli |  | 
     provider osfstorage
   asv7p Behaviour |  | 
     provider osfstorage
   wyzrg MAVIS EEG Data |  | 
     provider osfstorage
     vtzy8 Raw EEG |  | 
       provider osfstorage
     6qbgu Epoched EEG |  | 
       provider osfstorage
     pv5jz ERPs |  | 
       provider osfstorage
     udg4p Spectra |  | 
       provider osfstorage
     jea95 Spectral parameterization |  | 
       provider osfstorage
   75tqe Analysis Code |  | 
     provider osfstorage
[... 4 more lines not kept]
```

**Agent**

The code sits in its own component, so I'll list and download only that and leave the data components alone.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,sys,os,urllib.request as u
out=sys.argv[1]
def get(x):
    r=[]
    while x:
        d=json.load(u.urlopen(x,timeout=60)); r+=d['data']; x=d['links'].get('next')
    return r
def walk(url):
    for f in get(url):
        a=f['attributes']
        if a['kind']=='folder': walk(f['relationships']['files']['links']['related']['href']); continue
        print(n,a['materialized_path'],a['size'],'v',a['current_version'],a['date_modified'])
        ext=os.path.splitext(a['name'])[1].lower()
        if ext in('.m','.py','.r','.ipynb','.txt','.md','.rmd') and a['size']<3e6:
            p=os.path.join(out,n,a['materialized_path'].strip('/').replace('/','__').replace('..','_'))
            os.makedirs(os.path.dirname(p),exist_ok=True)
            open(p,'wb').write(u.urlopen(f['links']['download'],timeout=120).read())
for n in ("75tqe","xejsq","xf8rk"): walk(f"https://api.osf.io/v2/nodes/{n}/files/osfstorage/")
E
mkdir -p $TMPDIR/code; python3 -I $TMPDIR/c.py $TMPDIR/code; wc $TMPDIR/code/*/*; echo $TMPDIR
```

```
xejsq /MAVIS_fooof_EEG.py 2328 v 1 2021-11-18T10:04:28.172365
xf8rk /MAVIS_reproduce_EEG_tracking_results.m 48860 v 1 2021-11-18T09:44:26.412266
xf8rk /MAVIS_run_model.m 1034 v 1 2021-11-22T14:37:12.338297
xf8rk /MAVIS_run_PLS.m 484 v 1 2021-11-22T14:37:13.435426
xf8rk /MAVIS_prepare_table.m 519 v 1 2021-11-22T14:37:54.779812
   65   202  2328 /tmp/claude-1001/code/xejsq/MAVIS_fooof_EEG.py
   12    30   519 /tmp/claude-1001/code/xf8rk/MAVIS_prepare_table.m
 1210  4265 48860 /tmp/claude-1001/code/xf8rk/MAVIS_reproduce_EEG_tracking_results.m
   13    76   484 /tmp/claude-1001/code/xf8rk/MAVIS_run_PLS.m
   29    84  1034 /tmp/claude-1001/code/xf8rk/MAVIS_run_model.m
 1329  4657 53225 total
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat xejsq/*; cat xf8rk/MAVIS_prepare_table.m xf8rk/MAVIS_run_PLS.m xf8rk/MAVIS_run_model.m
```

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 29 12:20:08 2020

@author: waschke
"""


import numpy as np
import scipy.io as spio
file_prefix = 'MAVIS_PSDs_sub_'
home_dir = '[removed: a home directory path]/Documents/Projects/MAVIS/Data/EEG/PSDs/'
good_subs = np.array([1, 3,5,6,7,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28])
for s in range(0, np.size(good_subs)):
    sub =good_subs[s]
    
    fname = home_dir + file_prefix + str(sub) + '.mat'
    dat = spio.loadmat(fname, mdict = None, mat_dtype = True, struct_as_record = False)
    
[... 101 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/xf8rk/MAVIS_reproduce_EEG_tracking_results.m",
 "allow_large": true
}
```

```
1	%% MAVIS single trial models
2	% This script loads trial- and electrode-wise EEG spectral exponents as
3	% well as oscillatory estimates and models them as a function of stimulus
4	% spectral exponents (auditory & visual) as well as attentional focus.
5	% The script is intended to reproduce main results of
6	% Waschke et al., elife, 2021
7	
8	clear
9	close all
10	clc
11	
12	% set up directories etc
13	ff =  filesep;
14	file_prefix = 'MAVIS_trlEEG_sub_';
15	home_dir = '/Volumes/LNDG/Projects/Mavis/';
16	psd_dir = [home_dir 'PSDs' ff];
17	param_dir = [home_dir 'Parameterization' ff];
18	raw_data_dir =[home_dir 'Data' ff 'EEG' ff];
19	epoch_dir =[home_dir 'trl_EEG' ff];
20	stim_dir = [home_dir 'Stimuli' ff];
[... 1191 more lines not kept]
```

**Agent**

The code settles many choices, and it also shows a labelling problem in the ANOVA that the criteria need to name. Now I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/waschke-2021.yaml <<'E'
# Claims for Waschke, Donoghue, Fiedler, Smith, Garrett, Voytek & Obleser (2021), eLife,
# doi:10.7554/elife.70068, "Modality-specific tracking of attention and sensory statistics in the
# human electrophysiological spectral exponent".
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data were looked at.
#
# TEXT READ. The full text as served by PubMed Central (PMC8585481, open access JATS): main text,
# Materials and methods, all figure and figure supplement legends; and Supplementary files 1 and 2
# (mixed model tables for electrodes Cz and Oz). No PDF was supplied, so the figures themselves were
# not seen; what only a figure shows is named as open below.
#
# CODE READ. The paper's Data availability names https://osf.io/wyzrg/, whose parent project is
# OSF xchkq ("MAVIS"). Its code component is OSF 75tqe, which has no commits; every file is at version
# 1. Read: MAVIS_fooof_EEG.py (OSF xejsq, 2021-11-18), and in OSF xf8rk
# MAVIS_reproduce_EEG_tracking_results.m (2021-11-18; "the main script" below), MAVIS_run_model.m,
# MAVIS_prepare_table.m and MAVIS_run_PLS.m (2021-11-22). They hold the spectral parameterization, the
# attention and tracking statistics, the model comparisons and the PLS. They do not hold the
# preprocessing, the computation of the spectra, the ERP tests, the temporal response functions, the
# stimulus parameterization or the anaesthesia analysis. The project's data components (Stimuli
# 6sntb, Behaviour asv7p, MAVIS EEG Data wyzrg) were seen by name only and not opened.
#
# DATA THE PAPER USED.
# (1) The multisensory detection experiment, recorded for this paper. 25 students took part, one was
# excluded for performance below chance, 24 were analysed. 12 blocks of 36 trials (432 trials), the
# attended modality (auditory or visual) alternating by block. In each trial auditory noise and a
# visual disk, both amplitude modulated (AM), start together and last 4 to 4.5 s; the participant
# presses the spacebar on a 400 ms sinusoidal AM target (6 to 7.5 Hz) in the attended modality. AM
# spectral exponents between 0 and 3, drawn separately for the two modalities. 64-channel EEG at 1000
# Hz. Variables: EEG, attended modality, correct or incorrect, response time, target onset, target
# modulation depth, trial number, and the AM spectral exponent of each trial's auditory and visual
# noise. The main script numbers the 24 participants 1, 3, 5 to 7 and 10 to 28.
# (2) A published anaesthesia dataset (Sarasso et al., 2015), Zenodo doi:10.5281/zenodo.806176: 60
# channel EEG at rest and under propofol (5 participants) or ketamine (5 participants).
#
# SHARED METHODS, cited by name in the criteria.
#
# "EEG exponents" (Methods, EEG recording and pre-processing). Artifacts removed by independent
# component analysis; average reference; 0.05 to 100 Hz acausal FIR filter, order 207; epochs -1 to
# 5 s from noise onset; baseline the 1 s before; trials with artifacts removed by eye (5 +- 7 trials);
# scalp current density with FieldTrip's default settings; per trial and electrode a Welch spectrum, 1
# to 100 Hz, from 600 ms after noise onset to target onset, on data with mirrored copies appended at
# both ends; trials with a target within 500 ms of the start left out. Spectral parameterization
# (fooof) from 3 to 55 Hz; its settings are not in the Methods for this experiment and are taken from
# MAVIS_fooof_EEG.py: peak width limits 1 to 8, minimum peak height 0.05, at most 8 peaks, peak
# threshold and aperiodic mode at their defaults (2.0 and "fixed", the values the Methods give for the
# anaesthesia data). Trials with R2 below 0.2 are left out; the main script drops such a trial at all
# electrodes when any one electrode fails.
#   Open: which components and trials were rejected (chosen by eye, no list in the text), so
#   preprocessed data or a rejection list deposited by the authors is to be preferred, and otherwise
#   the choice is an assumption. Open: the Welch window and overlap; the Methods give 0.5 Hz
#   resolution, the main script's frequency axis is 1 to 100 Hz in steps of 0.25 Hz. Readings: (i) 0.5
#   Hz, (ii) 0.25 Hz, each with MATLAB's default Hamming window and 50% overlap as the standard choice.
#
# "Alpha power" (Methods, same section). The power of a peak found in the alpha range by the
# parameterization, and otherwise the mean spectral power from 8 to 12 Hz. The Methods give 8 to 12 Hz
# for the peak; the main script accepts peaks from 7 to 13 Hz and averages several (variant).
#
# "Stimulus exponents" (Methods, Stimulus generation). Each trial's AM spectrum, 1 to 30 Hz at 0.1 Hz
# resolution (pwelch), parameterized from 1 to 25 Hz with peak width limits 0.5 to 12, unlimited
# peaks, minimum peak height 0, peak threshold 2.0, aperiodic mode "fixed". The authors deposited
# stimuli on OSF (6sntb), and the main script loads one exponent per trial and modality.
#
# "Resting exponent" (Methods, EEG recording and pre-processing; main script). One value per
# participant and electrode, from the average of the spectra of the 500 ms before the fixation cross
# turned green, which is 1000 to 500 ms before noise onset.
#
# "Attention residuals" (Methods, Attention tracking; main script). Per participant and electrode, a
# multiple linear regression of single trial EEG exponents on auditory stimulus exponent, visual
# stimulus exponent, alpha power and trial number; the residuals are averaged over the trials of each
# attention condition, then over the electrodes of a region (ROI). Central ROI FC1, FC2, Fz, C1, C2,
# Cz; occipital ROI PO3, PO4, POz, O1, O2, Oz.
#
# "Tracking model" (Methods, Stimulus tracking; main script; Supplementary files 1 and 2). One linear
# mixed model per electrode over all trials of all participants, EEG exponent ~ auditory stimulus
# exponent * attention + visual stimulus exponent * attention + trial number + resting exponent + (1 +
# attention | participant), attention coded -1 (auditory) and 1 (visual), stimulus exponents z-scored.
# The main script reads the main effects of Figure 4A from this model with interactions; the same
# model without them is a variant. p-values are corrected over the 64 electrodes with Bonferroni-Holm.
#
# "Tracking electrodes". The main script fixes the electrodes the paper found: auditory, channels
# 10, 14, 48 and 49; visual, channels 30, 31 and 62. It gives no names except that 14 is Cz and 30 is
# Oz (its R-squared plot with the legend of Figure 4 supplement 2B). In the usual channel order of the
# 64-channel actiCAP the script plots on, which has Cz at 14 and Oz at 30, these are FC2, Cz, C1, C2
# and Oz, O2, POz. That reading of the numbers is to be checked against the channel order of the
# recordings.
#
# "Single-subject tracking betas" (Methods, Stimulus tracking; main script). Per participant and
# electrode, EEG exponents are regressed on attention, trial number and the other modality's stimulus
# exponent; the z-scored residuals are regressed on the z-scored exponent of the modality of
# interest; the slopes are averaged over that modality's tracking electrodes.
#
# A PROBLEM IN THE CODE THAT BEARS ON THE TWO ANOVAS (Figure 3B and alpha power). In the main script's
# ANOVA table the column named "Attention" holds the ROI and the column named "ROI" holds the
# attention condition, and both enter as the numbers 1 and 2, not centred, together with their
# product. The F it stores as the attention effect is then the ROI term evaluated at an attention code
# of 0, which for residuals that nearly cancel across conditions is close to the interaction F. The
# paper prints nearly equal F values for the two (12.98 and 12.91; 20.3 and 20.4). The Methods come
# first, so the criteria test attention as the Methods describe it, and the code's term is a variant.
schema_version: 2
paper: doi:10.7554/elife.70068
claims:
- id: fig1b-propofol-increases-exponent
  statement: Propofol anaesthesia raises the EEG spectral exponent (steeper spectrum) at five
    central electrodes relative to quiet wakefulness, in every participant.
  source: Results, Establishing the validity of the EEG spectral exponent as a non-invasive marker
    of E:I, paragraph 1; Figure 1A and 1B, left
  quote: EEG spectral exponents that were estimated while accounting for changes in oscillatory
    activity increased under propofol and decreased under ketamine anaesthesia in all participants
    (both p permuted < 0.0009
  statistics:
  - test: paired t-test with an empirical p-value from 1000 permutations of condition labels
    p: 0.0009
    p_relation: "<"
    n: 5 participants (Methods, first paragraph; the statistics paragraph says four per condition)
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.806176
  criterion: Method from Methods, Pre-processing and analysis of EEG data under different
    anaesthetics. Average reference, 1000 Hz, 0.3 to 100 Hz FIR filter (order 127), 5 s epochs, Welch
    spectra 1 to 100 Hz at 0.25 Hz, parameterized from 3 to 55 Hz (peak width 1 to 8, at most 8
    peaks, minimum height 0.05, threshold 2.0, fixed mode); exponents averaged over epochs and five
    central electrodes; paired t-test of rest against propofol, compared with 1000 permutations of
    the labels. Reproduced when all five participants have a higher exponent under propofol and the
    permutation p is below 0.05; partially reproduced when the mean rises and only one of the two
    holds. Open, the five electrodes, shown only in the inset of Figure 1. Readings are (a) Cz and
    its four nearest neighbours, (b) the five electrodes of the middle central row around Cz. Open,
    the unit permuted. Readings are (a) labels swapped within participants on their means, which with
    five participants has 32 arrangements and cannot give p below 0.0009, and (b) labels permuted
    over the 5 s epochs of each participant before averaging.
- id: fig1b-ketamine-decreases-exponent
  statement: Ketamine anaesthesia lowers the EEG spectral exponent (flatter spectrum) at five
    central electrodes relative to quiet wakefulness, in every participant.
  source: Results, Establishing the validity of the EEG spectral exponent as a non-invasive marker
    of E:I, paragraph 1; Figure 1A and 1B, right
  quote: EEG spectral exponents that were estimated while accounting for changes in oscillatory
    activity increased under propofol and decreased under ketamine anaesthesia in all participants
    (both p permuted < 0.0009
  statistics:
  - test: paired t-test with an empirical p-value from 1000 permutations of condition labels
    p: 0.0009
    p_relation: "<"
    n: 5 participants (Methods, first paragraph; the statistics paragraph says four per condition)
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.806176
  criterion: The method, the open details and their readings are those of
    fig1b-propofol-increases-exponent, for rest against ketamine. Reproduced when all five
    participants have a lower exponent under ketamine and the permutation p is below 0.05;
    partially reproduced when the mean falls and only one of the two holds.
- id: fig1a-anaesthesia-oscillatory-power
  statement: Propofol raises EEG power overall, most in the alpha-beta range, while ketamine lowers
    the frequency of alpha oscillations and suppresses beta power.
  source: Results, Establishing the validity of the EEG spectral exponent as a non-invasive marker
    of E:I, paragraph 1; Figure 1A and Figure 1 supplement 1
  quote: propofol anaesthesia led to an overall increase in EEG power which was especially pronounced
    in the alpha-beta range. Ketamine anaesthesia decreased the frequency of alpha oscillations and
    supressed power in the beta range
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.806176
  criterion: The paper shows this on spectra averaged over five participants and five central
    electrodes, without a test. Spectra as in fig1b-propofol-increases-exponent, not normalized
    (Figure 1 supplement 1). Bands from the Results, alpha 8 to 12 Hz and beta 15 to 30 Hz.
    Reproduced when, on the averages, (1) power from 1 to 55 Hz is higher under propofol than at
    rest and the ratio to rest is larger from 8 to 30 Hz than outside it, (2) the alpha peak
    frequency is lower under ketamine than at rest, and (3) beta power is lower under ketamine than
    at rest. Partially reproduced when one or two hold. The paper does not say how the alpha
    frequency was measured; the centre of the largest parameterized peak nearest the alpha range is
    the standard choice.
- id: fig1s2-anaesthesia-topography
  statement: The propofol increase of the exponent is present across the whole scalp; the ketamine
    decrease is widespread and largest at frontal and central electrodes.
  source: Figure 1 supplement 2 legend
  quote: Propofol leads to a wide-spread increase in spectral exponents that is present across the
    entire scalp (left). Ketamine leads to a reduction in spectral exponents that is widely
    distributed but appears to peak at frontal and central electrodes (right).
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.806176
  criterion: Per electrode, the paired t-value of participants' mean exponents, anaesthesia against
    rest (legend), with exponents as in fig1b-propofol-increases-exponent. The paper gives no
    threshold for "wide-spread". Reproduced when the t-value is positive at 90% or more of the
    electrodes for propofol, negative at more than half for ketamine, and the ketamine t-value is
    more negative on average over frontal and central electrodes than over the others. Partially
    reproduced when one drug's pattern holds. The two fractions are the reader's.
- id: fig2c-visual-more-accurate
  statement: Participants detect targets more accurately in visual than in auditory attention
    trials (73% against 70% correct).
  source: Results, Behavioural performance in a multimodal detection task, paragraph 1; Figure 2C
  quote: participants performed better during visual compared to auditory trials (t 23 = 5.8, p = 7 ×
    10 –6 , Cohen’s d = 1.18; Figure 2C )
  statistics:
  - test: t-test of visual against auditory accuracy across participants
    statistic: t(23) = 5.8, Cohen's d = 1.18
    p: 0.000007
    n: 24 participants
  expected:
  - quantity: mean auditory accuracy
    value: 70
    tolerance: 7
    unit: percent correct
  - quantity: mean visual accuracy
    value: 73
    tolerance: 7.3
    unit: percent correct
  criterion: Per participant, the proportion correct in auditory and in visual attention trials,
    compared with a paired t-test (23 degrees of freedom). Reproduced when both means are within
    tolerance, visual accuracy is higher and p is below 0.05. Partially reproduced when visual is
    higher with p below 0.05 and a mean is out of tolerance. The trials are open. Readings are (a)
    all 432 trials, and (b) the trials left after EEG rejection, as the main script computes it. Which
    responses count as correct is not defined in the text; the deposited correct or incorrect code of
    each trial is used where there is one.
- id: fig3b-attention-main-effect
  statement: EEG spectral exponents, controlled for alpha power and other covariates, depend on
    attentional focus across the central and occipital regions, being lower under visual than
    under auditory attention.
  source: Results, Modality-specific attention selectively reduces the EEG spectral exponent,
    paragraph 1; Figure 3B
  quote: In addition to a main effect of attentional focus (F 1,92 = 12.98, p = 0.0005, partial eta
    squared = 0.124)
  statistics:
  - test: 2 x 2 repeated measures ANOVA (attention x ROI) on a linear mixed model, main effect of
      attention
    statistic: F(1, 92) = 12.98, partial eta squared = 0.124
    p: 0.0005
    n: 24 participants, 2 attention conditions, 2 ROIs
  criterion: Attention residuals (opening comment), one value per participant, attention condition
    and ROI. Reproduced when the main effect of attention has p below 0.05 and the mean over both
    ROIs is lower under visual attention. The form of the test can be read as (a) the Methods' linear
    mixed model with ROI, attention, their interaction, and random intercepts and slopes for all of
    them by participant, followed by an ANOVA with residual degrees of freedom (92), with the two
    factors coded so that the main effect is the average over ROIs; or (b) the Results' repeated
    measures ANOVA (1 and 23 degrees of freedom). Both are run. The main script's own term, in which
    the attention and ROI columns are swapped and not centred (opening comment), is shown as a
    variant beside the printed F and does not decide the outcome.
- id: fig3b-attention-roi-interaction
  statement: The effect of attentional focus on the EEG spectral exponent differs between regions,
    with a stronger decrease under visual attention at occipital than at central electrodes.
  source: Results, Modality-specific attention selectively reduces the EEG spectral exponent,
    paragraph 1; Figure 3B
  quote: this analysis revealed an interaction between attentional focus and ROI (F 1,92 = 12.91, p =
    0.0005, partial eta squared = 0.123)
  statistics:
  - test: 2 x 2 repeated measures ANOVA (attention x ROI) on a linear mixed model, interaction
    statistic: F(1, 92) = 12.91, partial eta squared = 0.123
    p: 0.0005
    n: 24 participants, 2 attention conditions, 2 ROIs
  criterion: Attention residuals and the two readings of the test as in fig3b-attention-main-effect.
    Reproduced when the interaction has p below 0.05 and the auditory minus visual difference is
    larger in the occipital ROI. The swapped columns of the main script do not change the
    interaction.
- id: fig3b-occipital-flattening
  statement: At occipital electrodes EEG spectral exponents are lower (spectra flatter) under
    visual than under auditory attention.
  source: Results, Modality-specific attention selectively reduces the EEG spectral exponent,
    paragraph 1; Figure 3B
  quote: EEG spectral exponents at occipital electrodes strongly decreased (spectra flattened) under
    visual compared to auditory attention (t 23 = 7.4, p = 1 × 10 –7 , Cohen’s d = 1.52
  statistics:
  - test: paired t-test, auditory against visual attention, occipital ROI
    statistic: t(23) = 7.4, Cohen's d = 1.52
    p: 0.0000001
    n: 24 participants
  criterion: Attention residuals (opening comment) averaged over the occipital ROI, auditory against
    visual attention, paired t-test (Methods, Attention tracking, last paragraph). Reproduced when
    the exponent is lower under visual attention with p below 0.05. Cohen's d (mean over SD of the
    differences, as the main script computes it for tracking) is reported beside the paper's 1.52.
- id: fig3b-central-weaker-flattening
  statement: At central electrodes EEG spectral exponents are also lower under visual than under
    auditory attention, but to a much smaller extent than at occipital electrodes.
  source: Results, Modality-specific attention selectively reduces the EEG spectral exponent,
    paragraph 1; Figure 3B
  quote: while this was the case to a much lesser extent at central electrodes (t 23 = 2.6, p = 0.01,
    Cohen’s d = 0.54)
  statistics:
  - test: paired t-test, auditory against visual attention, central ROI
    statistic: t(23) = 2.6, Cohen's d = 0.54
    p: 0.01
    n: 24 participants
  criterion: As fig3b-occipital-flattening, for the central ROI. Reproduced when the exponent is lower
    under visual attention with p below 0.05 and Cohen's d is smaller than at the occipital ROI.
    Partially reproduced when it is lower and smaller than at the occipital ROI but p is 0.05 or
    more.
- id: fig3a-attention-clusters
  statement: The auditory minus visual attention difference in EEG spectral exponents, z-scored
    within participants, forms a central negative cluster and an occipital positive cluster.
  source: Results, Modality-specific attention selectively reduces the EEG spectral exponent,
    paragraph 2; Figure 3A
  quote: a cluster-based permutation test on the relative (z-scored) single-subject EEG spectral
    exponent differences between auditory and visual attention, revealing a central, negative cluster
    (p = 0.04) and an occipital positive cluster (p = 0.01)
  statistics:
  - about: central negative cluster
    test: cluster-based permutation test
    p: 0.04
    n: 24 participants, 64 electrodes
  - about: occipital positive cluster
    test: cluster-based permutation test
    p: 0.01
    n: 24 participants, 64 electrodes
  criterion: Per participant, the auditory minus visual difference at each electrode, z-scored over
    the 64 electrodes and tested against zero with a cluster-based permutation test (Results;
    Methods, Attention tracking). Settings from the main script, dependent samples t, 1000
    randomizations, cluster-forming alpha 0.05, maximum cluster sum, at least 3 neighbouring
    channels, neighbours by triangulation, two tails. The difference can be read as (a) that of the
    attention residuals (Methods and Figure 3A legend), or (b) the attention coefficient of a
    regression that also holds the covariates and trial number x attention, which the main script
    tests; its sign is visual minus auditory and is flipped here. Reproduced when a negative cluster
    over central electrodes and a positive cluster over occipital electrodes both have p below 0.05,
    the level at which the paper counts its p of 0.04 (the script sets 0.025 per tail). Partially
    reproduced when one does.
- id: fig4a-auditory-tracking-electrodes
  statement: Trial by trial, EEG spectral exponents rise with the auditory stimulus AM exponent at
    a set of four central electrodes.
  source: Results, 1/f-like stimulus properties are tracked by modality-specific changes in EEG
    spectral exponent, paragraph 2; Figure 4A, upper row
  quote: A main effect of auditory stimulus exponent, capturing the trial-wise positive linear
    relationship between auditory AM spectral exponents and EEG spectral exponents (i.e., neural
    tracking) was found at a set of four central electrodes (all z > 3.5, all p corrected < 0.02
  statistics:
  - test: linear mixed model per electrode, main effect of auditory stimulus exponent
    statistic: all z > 3.5
    p: 0.02
    p_relation: "<"
    corrected: Bonferroni-Holm over 64 electrodes
    n: 24 participants
  criterion: Tracking model (opening comment), auditory main effect, Holm-corrected p below 0.05.
    Reproduced when at least three of the four auditory tracking electrodes are significant with a
    positive slope and the largest t-value of the scalp is at a central electrode. Partially
    reproduced when one or two of them are, or only other central electrodes. Not reproduced when no
    central electrode is. The cut at three of four is the reader's, as the paper gives none. The number
    of significant electrodes, and any outside the central region, are reported.
- id: fig4a-visual-tracking-electrodes
  statement: Trial by trial, EEG spectral exponents rise with the visual stimulus AM exponent at a
    set of three occipital electrodes.
  source: Results, 1/f-like stimulus properties are tracked by modality-specific changes in EEG
    spectral exponent, paragraph 2; Figure 4A, lower row
  quote: a positive main effect of visual stimulus exponent was present at a set of three occipital
    electrodes (all z > 3.7, all p corrected < 0.01
  statistics:
  - test: linear mixed model per electrode, main effect of visual stimulus exponent
    statistic: all z > 3.7
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni-Holm over 64 electrodes
    n: 24 participants
  criterion: Tracking model (opening comment), visual main effect, Holm-corrected p below 0.05.
    Reproduced when at least two of the three visual tracking electrodes are significant with a
    positive slope and the largest t-value of the scalp is at an occipital or parieto-occipital
    electrode. Partially reproduced when one of them is, or only other occipital electrodes. Not
    reproduced when no occipital electrode is. The cut at two of three is the reader's, as the paper
    gives none.
- id: supp1-cz-tracking-model
  statement: In the tracking model at electrode Cz, the auditory stimulus exponent has a positive
    effect on the EEG exponent (estimate 0.012), attention has a negative one (-0.013), and the
    visual stimulus exponent has none (-0.001).
  source: Supplementary file 1, table
  inferred: Read from the table of Supplementary file 1; no sentence of the paper states these
    numbers.
  statistics:
  - about: auditory spectral exponent
    test: linear mixed model, t-value
    statistic: t = 4.243
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.006
      high: 0.017
    n: 24 participants, 9940 observations
  - about: attention
    test: linear mixed model, t-value
    statistic: t = -2.172
    p: 0.0299
    ci:
      level: 0.95
      low: -0.025
      high: -0.001
  - about: visual spectral exponent
    test: linear mixed model, t-value
    statistic: t = -0.418
    p: 0.6758
    ci:
      level: 0.95
      low: -0.007
      high: 0.004
  expected:
  - quantity: estimate for auditory spectral exponent at Cz
    value: 0.012
    tolerance: 0.006
  - quantity: estimate for attention at Cz
    value: -0.013
    tolerance: 0.012
  - quantity: estimate for visual spectral exponent at Cz
    value: -0.001
    tolerance: 0.006
  criterion: Tracking model (opening comment) at Cz, with the interactions the table lists. Tolerances
    are the half-widths of the printed 95% intervals, rounded. Reproduced when the three estimates are
    within tolerance, the auditory effect is positive and the attention effect negative, each with
    uncorrected p below 0.05, and the visual effect has p of 0.05 or more. Partially reproduced when
    the auditory effect meets its part and another does not. The table's note calls the coefficients
    standardized, but its intercept (1.743) is on the scale of raw exponents and the script does not
    z-score the EEG exponent, so the EEG exponent is left unscaled and the predictors z-scored; a
    fully z-scored model is a variant. The attention estimate is per unit of the -1 and 1 coding.
- id: supp2-oz-tracking-model
  statement: In the tracking model at electrode Oz, the visual stimulus exponent has a positive
    effect on the EEG exponent (estimate 0.013), attention has a negative one (-0.040), and the
    auditory stimulus exponent has no significant one (0.006).
  source: Supplementary file 2, table
  inferred: Read from the table of Supplementary file 2; no sentence of the paper states these
    numbers.
  statistics:
  - about: visual spectral exponent
    test: linear mixed model, t-value
    statistic: t = 4.100
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.007
      high: 0.019
    n: 24 participants, 9940 observations
  - about: attention
    test: linear mixed model, t-value
    statistic: t = -4.479
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: -0.058
      high: -0.023
  - about: auditory spectral exponent
    test: linear mixed model, t-value
    statistic: t = 1.865
    p: 0.0622
    ci:
      level: 0.95
      low: 0.0
      high: 0.012
  expected:
  - quantity: estimate for visual spectral exponent at Oz
    value: 0.013
    tolerance: 0.006
  - quantity: estimate for attention at Oz
    value: -0.04
    tolerance: 0.018
  - quantity: estimate for auditory spectral exponent at Oz
    value: 0.006
    tolerance: 0.006
  criterion: As supp1-cz-tracking-model, at Oz. Reproduced when the three estimates are within
    tolerance, the visual effect is positive and the attention effect negative, each with uncorrected
    p below 0.05, and the auditory effect has p of 0.05 or more. Partially reproduced when the visual
    effect meets its part and another does not.
- id: fig4a-single-subject-auditory-tracking
  statement: Single-subject estimates of auditory stimulus tracking, averaged over the central
    tracking electrodes, are positive across participants.
  source: Results, 1/f-like stimulus properties are tracked by modality-specific changes in EEG
    spectral exponent, paragraph 2; Figure 4A, upper line plot
  quote: standardized single subject estimates of stimulus tracking at both electrode clusters ...
    revealed qualitatively similar results for both auditory (t 23 = 5.1, p = 0.00004, Cohen’s d =
    1.03)
  statistics:
  - test: one-sample t-test against zero
    statistic: t(23) = 5.1, Cohen's d = 1.03
    p: 0.00004
    n: 24 participants
  criterion: Single-subject tracking betas (opening comment) for the auditory exponent over the four
    auditory tracking electrodes the main script fixes, one-sample t-test against zero (main script).
    Reproduced when the mean is positive with p below 0.05. The electrodes found significant in the
    attempt's own tracking model are a variant. Cohen's d is reported beside the paper's.
- id: fig4a-single-subject-visual-tracking
  statement: Single-subject estimates of visual stimulus tracking, averaged over the occipital
    tracking electrodes, are positive across participants.
  source: Results, 1/f-like stimulus properties are tracked by modality-specific changes in EEG
    spectral exponent, paragraph 2; Figure 4A, lower line plot
  quote: standardized single subject estimates of stimulus tracking at both electrode clusters ... and
    visual stimulus tracking (t 23 = 3.9, p = 0.0008, Cohen’s d = 0.79
  statistics:
  - test: one-sample t-test against zero
    statistic: t(23) = 3.9, Cohen's d = 0.79
    p: 0.0008
    n: 24 participants
  criterion: As fig4a-single-subject-auditory-tracking, for the visual exponent over the three visual
    tracking electrodes. Reproduced when the mean is positive with p below 0.05.
- id: fig4s2-parameterization-fit
  statement: Single-trial spectral parameterization fits the EEG spectra well, with a mean R2
    above 0.84 at every electrode.
  source: Results, 1/f-like stimulus properties are tracked by modality-specific changes in EEG
    spectral exponent, paragraph 2; Figure 4 supplement 2A (the Results cite it as Figure 1
    supplement 2b)
  quote: Single trial parameterizations of power spectra provided excellent fits for the vast majority
    of trials (mean R 2 > 0.84 at all electrodes
  criterion: R2 of each single-trial fit (EEG exponents, opening comment), averaged over trials within
    participant and then over participants, per electrode (main script), after trials below 0.2 are
    left out. Reproduced when the lowest electrode mean is 0.84 or more. Partially reproduced when it
    is within 10% below that (0.756 or more). The share of trials left out for R2 below 0.2 is reported
    beside the paper's 0.4%.
- id: fig4b-interaction-topographies
  statement: The interaction of attention with stimulus tracking is positive (better tracking of
    the attended modality) over central electrodes for auditory and over occipital electrodes for
    visual stimuli.
  source: Results, Stimulus tracking in EEG spectral exponent interacts with attentional focus,
    paragraph 2; Figure 4B, topographies
  quote: The interaction of auditory stimulus exponents and attentional focus surfaced as a positive
    central cluster, and the interaction of visual stimulus exponents and attentional focus yielded a
    positive occipital cluster (see Figure 4B ).
  criterion: Interaction t-values of the tracking model (opening comment), with the auditory one
    multiplied by -1 so that positive means better tracking under attention to that modality (Figure 4
    legend; main script). The paper shows the maps and gives no test, and at Cz and Oz its own tables
    have p of 0.0754 and 0.3100. Reproduced when the mean t-value is positive over the auditory
    tracking electrodes for the auditory interaction and over the visual tracking electrodes for the
    visual one, and each is higher there than the mean over the remaining electrodes. Partially
    reproduced when that holds for one modality. Whether any electrode passes Holm correction is
    reported.
- id: fig4b-auditory-attention-improves-tracking
  statement: Auditory stimulus tracking at the central tracking electrodes is stronger when
    attention is on the auditory than on the visual modality.
  source: Results, Stimulus tracking in EEG spectral exponent interacts with attentional focus,
    paragraph 3; Figure 4B, line plots
  quote: revealed a significant increase of auditory stimulus tracking under auditory attention (t 23
    = 2.4, p = 0.03, Cohen’s d = 0.49)
  statistics:
  - test: paired t-test of standardized regression coefficients
    statistic: t(23) = 2.4, Cohen's d = 0.49
    p: 0.03
    n: 24 participants
  criterion: Single-subject tracking betas (opening comment) for the auditory exponent over the
    auditory tracking electrodes, computed separately for auditory and visual attention trials, paired
    t-test. Reproduced when the beta is higher under auditory attention with p below 0.05. Partially
    reproduced when it is higher with p from 0.05 to 0.1. The first regression can be fitted (a) within
    the trials of one attention condition (Methods, "limiting data to trials from one attention
    condition"; attention is then constant and drops out), or (b) over all trials, with the residuals
    then split by condition and z-scored within it (main script). Both are run.
- id: fig4b-visual-attention-no-improvement
  statement: Visual stimulus tracking at the occipital tracking electrodes is not significantly
    stronger under visual than under auditory attention, though the difference has that direction.
  source: Results, Stimulus tracking in EEG spectral exponent interacts with attentional focus,
    paragraph 3; Figure 4B, line plots
  quote: Visual stimulus tracking did not significantly improve under visual attention, though the
    direction of the effect was the same (t 23 = 1.0, p =0 .33, Cohen’s d = 0.20).
  statistics:
  - test: paired t-test of standardized regression coefficients
    statistic: t(23) = 1.0, Cohen's d = 0.20
    p: 0.33
    n: 24 participants
  criterion: A claim of absence, judged on the paper's paired t-test at 0.05, with betas for the visual
    exponent over the visual tracking electrodes, computed as in
    fig4b-auditory-attention-improves-tracking. The test follows the Methods (its reading a); the main
    script's (reading b) is a variant. Reproduced when p is 0.05 or more, not reproduced when it is
    below. The size and direction of the difference are given either way.
- id: fig4s7-tracking-controlled-for-performance
  statement: The central auditory and occipital visual tracking of stimulus exponents remain when
    single-trial accuracy and its interactions with the stimulus exponents are added to the model.
  source: Discussion, EEG spectral exponents track the 1/f features of sensory stimuli, paragraph
    2; Figure 4 supplement 7
  quote: potential influences of single trial performance on stimulus tracking were ruled out by a
    control analysis that accounted for single-trial behavioural performance and replicated the
    results summarized above
  criterion: The tracking model (opening comment) with single-trial accuracy (correct 1, incorrect -1)
    and its interactions with the auditory and the visual stimulus exponent added (Methods, Control
    analyses; main script), Holm-corrected over 64 electrodes. Reproduced when at least one auditory
    tracking electrode has a significant positive auditory effect and at least one visual tracking
    electrode a significant positive visual effect, at p below 0.05. Partially reproduced when that
    holds for one modality. The legend does not say how many electrodes were significant.
- id: methods-am-exponents-uncorrelated
  statement: The AM spectral exponents of the auditory and visual stimuli are uncorrelated across
    trials.
  source: Methods, Stimulus generation, paragraph 1
  quote: AM exponents were uncorrelated between modalities across trials.
  criterion: Stimulus exponents (opening comment). The paper names no test. Per participant, the
    Pearson correlation of the two exponents over trials, and a one-sample t-test of the 24
    Fisher-transformed values against zero, a standard choice said to be one. A claim of absence,
    reproduced when that test has p of 0.05 or more. The pooled correlation over all trials is a
    variant; the size of the correlation is given either way.
- id: fig4s1-erps-do-not-track-exponents
  statement: Event-related potentials after noise onset do not track the spectral exponent of
    auditory or visual stimuli.
  source: Results, Evoked responses and spectral power estimates do not index the spectral exponent of
    audiovisual stimuli, paragraph 1; Figure 4 supplement 1
  quote: This analysis did not reveal significant ERP clusters for either auditory (p > 0 .3) or
    visual (p > 0.2) spectral AM tracking
  statistics:
  - about: auditory stimulus exponent
    test: cluster-based permutation test of single-subject correlation t-values against zero
    p: 0.3
    p_relation: ">"
    n: 24 participants
  - about: visual stimulus exponent
    test: cluster-based permutation test of single-subject correlation t-values against zero
    p: 0.2
    p_relation: ">"
    n: 24 participants
  criterion: Method from Methods, Control analyses. Per participant, electrode and time point, voltage
    correlated with the stimulus exponent across trials and turned into a t-value; the t-values tested
    against zero across participants with a cluster-based permutation test, separately for the two
    modalities. ERPs baseline corrected to the 500 ms before noise onset (Figure 4 supplement 1
    legend). A claim of absence, reproduced when no cluster has p below 0.05 in either modality and not
    reproduced when one does. The time range and the cluster settings are not given and no code is
    deposited. Range readings are (a) 0 to 600 ms after noise onset, the evoked period the paper
    excludes from tracking, and (b) noise onset to the end of the 4 s stimulus. The cluster settings of
    fig3a-attention-clusters are used. Whether the ERPs were taken before or after the current density
    transform is open; voltage, the Methods' word here, is the main reading. The outcome is that of
    voltage over range (a), as an assumption, with the others shown.
- id: fig4s6-exponent-models-fit-better
  statement: Models of single-trial stimulus exponents fit better with EEG spectral exponents than
    with low-frequency power (both modalities) or with alpha power (auditory stimuli) as the
    predictor.
  source: Results, Evoked responses and spectral power estimates do not index the spectral exponent of
    audiovisual stimuli, paragraph 2; Figure 4 supplement 6A
  quote: Model comparisons revealed better model fits based on EEG spectral exponents throughout (see
    Figure 4—figure supplement 6 ).
  criterion: Per electrode, stimulus exponent ~ predictor * attention + other modality's stimulus
    exponent + trial number + resting exponent + (1 + attention | participant), the predictor being
    EEG exponent, alpha power or low-frequency power, on the same trials, those without a detected
    alpha peak left out of all models (Methods, Model comparisons; main script). Low-frequency power is
    the mean power from 1 to 5 Hz (Methods); the main script uses a detected peak or else the mean from
    1 to 6.5 Hz (variant). The three comparisons are auditory against alpha, auditory against
    low-frequency and visual against low-frequency. The models have the same number of parameters, so a
    likelihood ratio test has no degrees of freedom and the paper does not say how its p-values were
    formed. "Throughout" can be read as (a) no electrode where the power-based model is significantly
    better (Figure 4 supplement 6 legend), taking twice the log-likelihood difference against
    chi-squared with one degree of freedom at 0.05, or (b) a higher log-likelihood for the
    exponent-based model at the tracking electrodes of that modality. Reproduced when both hold in all
    three comparisons, partially reproduced when both hold in one or two or when only one reading
    holds. The number of electrodes with a higher log-likelihood for each predictor is reported.
- id: fig4s6-alpha-visual-one-electrode
  statement: Alpha power explains visual stimulus exponents significantly better than EEG spectral
    exponents at one parietal electrode only, outside the visual tracking cluster.
  source: Results, Evoked responses and spectral power estimates do not index the spectral exponent of
    audiovisual stimuli, paragraph 2; Figure 4 supplement 6A and 6B
  quote: Only when modelling visual stimulus exponents, alpha power explained significantly more
    variance than EEG spectral exponents at one parietal electrode that was not part of the
    significant tracking cluster reported above
  statistics:
  - about: main effect of alpha power on visual stimulus exponents at the parietal electrode (Figure 4
      supplement 6B)
    test: linear mixed model, t-value
    p: 0.05
    p_relation: "<"
    corrected: FDR
  criterion: The models of fig4s6-exponent-models-fit-better for the visual stimulus exponent, alpha
    power against EEG exponent. "Significantly" can be read as (a) the likelihood ratio at p below 0.05
    as defined there, or (b) the main effect of alpha power with FDR-corrected p below 0.05 over 64
    electrodes (Figure 4 supplement 6B). The electrode is not named in the text. Reproduced when, under
    one reading, one or two electrodes pass, at least one is parietal, and none is a visual tracking
    electrode. Not reproduced when none passes or a tracking electrode does; partially reproduced
    otherwise.
- id: fig5a-pls-latent-variable
  statement: Across participants, auditory and visual stimulus tracking relate to behavioural
    performance through one significant latent variable with a fronto-central topography.
  source: Results, The extent of modality-specific spectral-exponent tracking predicts behavioural
    performance, paragraph 1; Figure 5A
  quote: This model revealed one significant latent variable (p = 0.03) that captured the
    low-dimensional latent space of the correlation between neural stimulus tracking and behavioural
    performance, which displayed a clear fronto-central topography
  statistics:
  - test: behavioural partial least squares, permutation test of the latent variable
    p: 0.03
    n: 24 participants, 5000 permutations
  criterion: Behavioural PLS with Spearman correlations between tracking betas at 64 electrodes
    (auditory and visual) and four behavioural measures (auditory and visual accuracy and response
    speed), singular value decomposition into eight latent variables, 5000 permutations of behaviour
    over participants and 5000 bootstraps (Methods, Neuro-behavioural correlation). The two sets of
    betas are stacked as two groups of 24 with the same behaviour (MAVIS_run_PLS.m), so the saliences
    form one map. Behaviour per the Methods is accuracy in each modality, residual after its own final
    target modulation depth, and the mean over trials of 1 / response time after regression on trial
    number. The code differs and is a variant; it uses logit accuracy controlled for the final depths
    of both modalities, the median of response speed controlled for trial number and depth, correct
    trials only with response times from 0.1 to 2 s, and betas with the other exponent x attention
    interaction also removed. The final depth is not defined in the Methods; the main script averages
    trials 25 to the end of each of the four exponent levels, and that is used. Which trials give
    response times is taken from the script too. Reproduced when the first latent variable has p below
    0.05, no other has, and the mean bootstrap ratio over frontal and fronto-central electrodes exceeds
    that over the rest. Partially reproduced when the first has p below 0.05 and another part fails.
- id: fig5b-latent-correlations
  statement: At the latent level, stronger auditory tracking (rho = 0.49) and stronger visual
    tracking (rho = 0.43) go with latent performance across participants.
  source: Results, The extent of modality-specific spectral-exponent tracking predicts behavioural
    performance, paragraph 2; Figure 5B
  quote: At the overall latent level, both auditory (rho = 0.49, p = 0.016) and visual stimulus
    tracking (rho = 0.43, p = 0.035) were significantly correlated with performance across subjects
  statistics:
  - about: latent auditory tracking and latent performance
    test: Spearman correlation
    statistic: rho = 0.49
    p: 0.016
    n: 24 participants
  - about: latent visual tracking and latent performance
    test: Spearman correlation
    statistic: rho = 0.43
    p: 0.035
    n: 24 participants
  depends_on:
  - fig5a-pls-latent-variable
  expected:
  - quantity: Spearman rho, latent auditory tracking and performance
    value: 0.49
    tolerance: 0.049
  - quantity: Spearman rho, latent visual tracking and performance
    value: 0.43
    tolerance: 0.043
  criterion: Spearman correlation of brain scores with behaviour scores of the first latent variable of
    fig5a-pls-latent-variable, separately for the auditory and the visual half (main script), with the
    sign set so that the mean bootstrap ratio is positive (main script). Reproduced when both are within
    tolerance with p below 0.05. Partially reproduced when both are positive with p below 0.05 but one
    is out of tolerance, or when only one has p below 0.05.
- id: fig5a-auditory-tracking-and-performance
  statement: Participants with stronger auditory stimulus tracking respond faster in auditory
    trials but slower and less accurately in visual trials.
  source: Results, The extent of modality-specific spectral-exponent tracking predicts behavioural
    performance, paragraph 2; Figure 5A, blue bars
  quote: auditory stimulus tracking was positively correlated with auditory response speed (rho = 0.30,
    CI = [0.03, 0.64]) but negatively correlated with visual accuracy (rho = –0.28, CI = [–0.62,
    –0.06]) and response speed (rho = –0.36, CI = [–0.73, –0.17])
  statistics:
  - about: auditory tracking and auditory response speed
    test: Spearman correlation in the PLS, bootstrap interval
    statistic: rho = 0.30
    ci:
      level: 0.95
      low: 0.03
      high: 0.64
    n: 24 participants
  - about: auditory tracking and visual accuracy
    test: Spearman correlation in the PLS, bootstrap interval
    statistic: rho = -0.28
    ci:
      level: 0.95
      low: -0.62
      high: -0.06
    n: 24 participants
  - about: auditory tracking and visual response speed
    test: Spearman correlation in the PLS, bootstrap interval
    statistic: rho = -0.36
    ci:
      level: 0.95
      low: -0.73
      high: -0.17
    n: 24 participants
  depends_on:
  - fig5a-pls-latent-variable
  expected:
  - quantity: rho, auditory tracking and auditory response speed
    value: 0.3
    tolerance: 0.27
  - quantity: rho, auditory tracking and visual accuracy
    value: -0.28
    tolerance: 0.22
  - quantity: rho, auditory tracking and visual response speed
    value: -0.36
    tolerance: 0.19
  criterion: Correlation of the first latent variable's auditory brain scores with each behavioural
    measure, with 95% bootstrap intervals from the PLS (Methods; the main script plots orig_corr with
    llcorr and ulcorr), sign set as in fig5b-latent-correlations. Tolerances are the distance from
    each value to the bound of its interval nearer zero. Reproduced when all three are within tolerance
    and their intervals exclude zero. Partially reproduced when all three have the paper's sign, or when
    one or two meet both conditions.
- id: fig5a-visual-tracking-and-performance
  statement: Participants with stronger visual stimulus tracking respond faster and more
    accurately in visual trials, with no significant relation to auditory performance.
  source: Results, The extent of modality-specific spectral-exponent tracking predicts behavioural
    performance, paragraph 2; Figure 5A, red bars
  quote: visual stimulus tracking was positively linked with visual accuracy (rho = 0.31, CI = [0.15,
    0.68]) and response speed (rho = 0.35, CI = [0.11, 0.72]; see Figure 5A ), but showed no
    significant relationship with auditory performance
  statistics:
  - about: visual tracking and visual accuracy
    test: Spearman correlation in the PLS, bootstrap interval
    statistic: rho = 0.31
    ci:
      level: 0.95
      low: 0.15
      high: 0.68
    n: 24 participants
  - about: visual tracking and visual response speed
    test: Spearman correlation in the PLS, bootstrap interval
    statistic: rho = 0.35
    ci:
      level: 0.95
      low: 0.11
      high: 0.72
    n: 24 participants
  depends_on:
  - fig5a-pls-latent-variable
  expected:
  - quantity: rho, visual tracking and visual accuracy
    value: 0.31
    tolerance: 0.16
  - quantity: rho, visual tracking and visual response speed
    value: 0.35
    tolerance: 0.24
  criterion: As fig5a-auditory-tracking-and-performance, for the visual brain scores. Reproduced when
    both visual measures are within tolerance with intervals that exclude zero, and the intervals for
    auditory accuracy and auditory response speed include zero. Partially reproduced when the two visual
    correlations are positive and another part fails.
- id: fig3s1-visual-attention-oz-erp
  statement: Visual attention increases the early noise-onset ERP at electrode Oz, about 80 to 150
    ms after onset.
  source: Results, Control analysis, no stimulus-exponent effects on evoked potentials or oscillatory
    power, paragraph 1; Figure 3 supplement 1, right
  quote: early ERP components at electrode Oz were increased during visual attention (~.08 –.15 s
    post-stimulus, p corrected < 0.05
  statistics:
  - test: paired t-tests per time point, visual against auditory attention, electrode Oz
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 24 participants
  criterion: Noise-onset ERPs at Oz, baseline corrected to the 500 ms before onset (Figure 3 supplement
    1 legend), averaged per attention condition and compared by paired t-tests at each time point with
    Benjamini-Hochberg correction (Methods, Control analyses). "Increased" is read as a larger absolute
    deflection. Reproduced when time points between 80 and 150 ms have corrected p below 0.05 with the
    larger deflection under visual attention. The time points corrected over are not given; readings are
    (a) 0 to 600 ms after onset, and (b) -500 ms to 4 s. Voltage or current density is open as in
    fig4s1-erps-do-not-track-exponents. All are run.
- id: fig3s1-no-attention-effect-cz-erp
  statement: The noise-onset ERP at electrode Cz does not differ between auditory and visual
    attention.
  source: Results, Control analysis, no stimulus-exponent effects on evoked potentials or oscillatory
    power, paragraph 1; Figure 3 supplement 1, left
  quote: there was no significant attention-related ERP difference found at electrode Cz
  criterion: A claim of absence, on the test of fig3s1-visual-attention-oz-erp at electrode Cz.
    Reproduced when no time point has FDR-corrected p below 0.05, not reproduced when any does. Judged
    on voltage and the range of 0 to 600 ms, as an assumption; the other readings are shown. The largest
    difference and its time are given either way.
- id: alpha-attention-main-effect
  statement: Single-trial alpha power, controlled for EEG spectral exponents, is higher under
    auditory than under visual attention across the central and occipital regions.
  source: Results, Control analysis, no stimulus-exponent effects on evoked potentials or oscillatory
    power, paragraph 2
  quote: This analysis revealed a main effect of attention ( F = 20.3, p = 0.00002, partial eta squared
    = 0.180)
  statistics:
  - test: ANOVA (attention x ROI) on a linear mixed model, main effect of attention
    statistic: F = 20.3, partial eta squared = 0.180
    p: 0.00002
    n: 24 participants, 2 attention conditions, 2 ROIs
  criterion: Alpha power (opening comment) per trial and electrode, residuals after regression on EEG
    exponent (Results), and on trial number and both stimulus exponents (main script), averaged by
    attention condition and over the ROIs of the attention residuals. The same test, readings and code
    variant as fig3b-attention-main-effect. Reproduced when the main effect of attention has p below
    0.05 and the mean over both ROIs is higher under auditory attention. Residuals after regression on
    the EEG exponent alone are a variant.
- id: alpha-attention-roi-interaction
  statement: The rise of alpha power from visual to auditory attention is stronger over occipital
    than over central areas.
  source: Results, Control analysis, no stimulus-exponent effects on evoked potentials or oscillatory
    power, paragraph 2
  quote: an interaction of attention and ROI ( F = 20.4, p = 0.00002, partial eta squared = 0.181).
    Hence, alpha power increased from visual to auditory attention in a region-specific manner, with
    stronger increases over occipital cortical areas
  statistics:
  - test: ANOVA (attention x ROI) on a linear mixed model, interaction
    statistic: F = 20.4, partial eta squared = 0.181
    p: 0.00002
    n: 24 participants, 2 attention conditions, 2 ROIs
  criterion: The measure and test of alpha-attention-main-effect. Reproduced when the interaction has p
    below 0.05 and the auditory minus visual difference is larger in the occipital ROI.
- id: alpha-and-exponent-attention-effects-uncorrelated
  statement: The attention effects on alpha power and on EEG spectral exponents are not correlated
    across participants at any electrode.
  source: Results, Control analysis, no stimulus-exponent effects on evoked potentials or oscillatory
    power, paragraph 3
  quote: attention-related modulations of alpha power and EEG spectral exponents displayed no
    significant correlation across participants (all electrode-wise p FDR > 0.15)
  statistics:
  - test: correlation across participants per electrode
    p: 0.15
    p_relation: ">"
    corrected: FDR
    n: 24 participants, 64 electrodes
  criterion: Method from the main script, as the Methods do not describe it. Per participant and
    electrode, the attention coefficient of a regression of the EEG exponent on both stimulus exponents,
    alpha power, trial number, trial number x attention and attention, and the same with alpha power as
    the outcome and the EEG exponent as covariate; each z-scored over electrodes; Spearman correlation
    over participants per electrode, Benjamini-Hochberg correction over 64. A claim of absence,
    reproduced when no electrode has corrected p below 0.05 and not reproduced when one does. The
    lowest corrected p is reported beside the paper's 0.15.
- id: fig4s3-trf-shapes
  statement: Auditory temporal response functions are unreliable, with a single peak at a lag of
    200 ms, whereas visual response functions are stable.
  source: Results, Exploratory analysis, estimating temporal response functions to link stimulus
    spectra and resulting EEG spectra, paragraph 2; Figure 4 supplement 3
  quote: auditory response functions appeared unreliable and displayed an uncommon shape with only one
    peak at a lag of 200 ms whereas visual response functions appeared stable
  expected:
    quantity: lag of the auditory response function's peak
    value: 200
    tolerance: 20
    unit: ms
  criterion: Forward models by ridge regression (mTRF toolbox) of 250 Hz EEG on the half-wave rectified
    derivative of the stimulus envelope low-passed at 20 Hz, per participant and electrode (Methods,
    Temporal response functions), averaged over participants and the electrodes highlighted in Figure 4
    supplement 3. Those electrodes are not named; readings are (a) the tracking electrodes and (b) the
    ROIs of the attention residuals. The ridge parameter is searched from 0.001 to 1000 and the one used
    is not given; 1000, the value shown in Figure 4 supplement 4C, is the main reading and the others are
    shown. The range of lags is not given; 0 to 500 ms is a standard choice. "Unreliable" and "stable"
    have no stated measure; the mean correlation of each participant's function with the average of the
    others is used, a choice of the reader. Reproduced when the largest auditory peak is within
    tolerance and the visual functions are more consistent than the auditory ones. Partially reproduced
    when one holds.
- id: fig4s4-backward-model-visual-only
  statement: Backward models reconstruct the visual stimulus significantly from the EEG, but not
    the auditory stimulus.
  source: Results, Exploratory analysis, estimating temporal response functions to link stimulus
    spectra and resulting EEG spectra, paragraph 2; Figure 4 supplement 4
  quote: backward models only yielded significant stimulus reconstruction for the visual domain
  criterion: Backward models with the stimulus features and ridge parameters of fig4s3-trf-shapes,
    trained on all but one participant and applied to the one left out; reconstructed and observed
    stimuli correlated per trial; for each participant a one-sample t-test of the trial correlations
    against zero (Methods, Temporal response functions). The text does not say how the 24 tests are
    summed up. Readings are (a) significant when most participants have a positive mean with p below 0.05,
    and (b) a one-sample t-test over participants of their mean correlation, p below 0.05. Ridge
    parameter 1000 as in fig4s3-trf-shapes. Reproduced when the visual reconstruction is significant and
    the auditory is not. Partially reproduced when both are significant and the visual correlation is
    higher. Not reproduced when the visual is not.
- id: fig4s5-canonical-trf-predicts-exponents
  statement: EEG predicted from the stimuli through one canonical (grand average visual) response
    function has spectral exponents that rise with the stimulus exponents, for auditory (beta =
    0.37) and visual (beta = 0.59) stimuli.
  source: Results, Exploratory analysis, estimating temporal response functions to link stimulus
    spectra and resulting EEG spectra, paragraph 2; Figure 4 supplement 5
  quote: This simplistic model indeed produced EEG data whose spectral exponents were positively linked
    with the spectra of presented stimuli ( Figure 4—figure supplement 5 ) both for the auditory ( β =
    0.37, SE = 0.08, t = 4.3, p < 0.0001) and the visual domain ( β = 0.59, SE = 0.07, t = 8.9, p = 0)
  statistics:
  - about: auditory stimulus exponent
    test: linear model, main effect of stimulus exponent
    statistic: beta = 0.37, SE = 0.08, t = 4.3
    p: 0.0001
    p_relation: "<"
  - about: visual stimulus exponent
    test: linear model, main effect of stimulus exponent
    statistic: beta = 0.59, SE = 0.07, t = 8.9
    p: 0
  depends_on:
  - fig4s3-trf-shapes
  expected:
  - quantity: slope of predicted EEG exponent on auditory stimulus exponent
    value: 0.37
    tolerance: 0.16
  - quantity: slope of predicted EEG exponent on visual stimulus exponent
    value: 0.59
    tolerance: 0.14
  criterion: One channel of EEG predicted from each trial's stimulus with the grand average visual
    response function of each attention condition; its spectra and exponents computed as for the EEG
    exponents (opening comment); a linear model per modality of predicted exponent on stimulus exponent
    (four bins of equal size), attention and their interaction (Methods, Temporal response functions,
    last paragraph). Tolerances are 1.96 times the printed standard errors. The scaling is open.
    Readings are (a) both variables z-scored, as elsewhere in the paper, and (b) raw exponents. Which
    trials enter (all participants or one stimulus set) is not said; all trials are used. Reproduced when
    both slopes are positive with p below 0.05 and within tolerance under one reading. Partially
    reproduced when both are positive with p below 0.05 but out of tolerance, or when one is.
E
python tools/claims_check.py claims/waschke-2021.yaml paper/10.7554-elife.70068.txt
grep -n -i "rather\|—" claims/waschke-2021.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/waschke-2021.yaml'))['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')),sum(x.get('data')=='elsewhere' for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/waschke-2021.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""based on EEG spectral exponents throughout (see
    Figure 4—figure supplement 6 ).""","""based on EEG spectral exponents throughout""")
r("""    with the spectra of presented stimuli ( Figure 4—figure supplement 5 ) both for the auditory ( β =
    0.37,""","""    with the spectra of presented stimuli ... both for the auditory ( β = 0.37,""")
r("""# product. The F it stores as the attention effect is then the ROI term evaluated at an attention code
# of 0, which""","""# product. The F it stores as the attention effect (the second term, "Attention", if MATLAB orders the
# terms as the table's columns) is then the ROI term evaluated at an attention code of 0, which""")
open(p,'w').write(s)
E
for f in paper/*.docx; do python3 -I - "$f" "$TMPDIR/$(basename $f .docx).txt" <<'E'
import sys,zipfile,re
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
open(sys.argv[2],'w').write(re.sub(r'<[^>]+>','',re.sub(r'</w:(tc|p|tr)>',' ',x)))
E
done
python tools/claims_check.py claims/waschke-2021.yaml paper/10.7554-elife.70068.txt $TMPDIR/*supp*.txt
grep -n -i "rather\|—" claims/waschke-2021.yaml; git status --short claims paper; awk 'length>112' claims/waschke-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/waschke-2021.yaml` with 37 claims. The checker reports 0 problems when it is run on the main text plus the text of the two supplementary tables. On the main text alone it flags 14 values, because those are printed only in the supplements.

## Text and code read
- **Paper:** the full text as served by PubMed Central (PMC8585481), with Methods and all legends, plus Supplementary files 1 and 2 (the Cz and Oz model tables).
- **Code:** the paper's OSF code component (75tqe, all files at version 1), under parent project xchkq. It covers the spectral fitting, attention and tracking statistics, model comparisons and partial least squares (PLS).
- **Not in the code:** preprocessing, computing the spectra, event-related potentials (ERPs), temporal response functions (TRFs), fitting the stimulus exponents, and the anaesthesia analysis.
- I saw the OSF data components by name only and opened none of them.

## Counts
| | Claims |
|---|---|
| Total | 37 |
| With a quote | 35 (the other 2 are supplementary tables, marked `inferred`) |
| With statistics | 27 |
| With a criterion | 37 |
| With expected values | 8 |
| On data elsewhere | 4 (anaesthesia, Zenodo 10.5281/zenodo.806176) |

## Likely error in the paper's code
In both ANOVAs, on exponents and on alpha power, the script swaps the attention and region columns and does not centre them. The printed "main effect of attention" is therefore probably a different term. That would explain why it nearly equals the interaction (F = 12.98 and 12.91; 20.3 and 20.4). The criteria follow the Methods, and the code's version is a variant.

## Details left open, with the readings named
- **EEG preprocessing:** components and trials were rejected by eye with no list given, so the authors' preprocessed data is preferred if it exists. Spectral resolution is 0.5 Hz (Methods) or 0.25 Hz (code).
- **Anaesthesia:** the five electrodes appear only in a figure inset (two readings). The unit permuted is participant means or 5 s epochs; with five participants, swapping means cannot give the reported p < 0.0009. The paper also gives both five and four participants per drug.
- **Accuracy:** all trials, or only those kept after EEG rejection. What counts as "correct" is not defined.
- **ANOVAs:** mixed model or repeated measures.
- **Cluster test:** attention residuals or regression coefficients.
- **Tracking split by attention:** regression fitted within each condition or over all trials.
- **ERPs:** the time range, and voltage or current density.
- **Model comparisons:** the compared models have equal numbers of parameters, so the likelihood ratio test has no degrees of freedom. Two readings are given.
- **TRFs:** electrodes, ridge parameter, lags, scaling, and how individual tests are summed up.

PLS is a disagreement, not a gap: the Methods and code define the behavioural measures differently, so the code's version is a variant.

## For the second reader
- **My own cutoffs:** where the paper gives none, I set the cutoff and in most cases labelled it as the reader's. Examples are three of four auditory electrodes, two of three visual electrodes, and the scalp fractions for the anaesthesia maps.
- **Electrode names:** the code gives the tracking electrodes only as channel numbers. I read them as FC2, Cz, C1, C2 and Oz, O2, POz from the usual cap order, which should be checked against the recordings.

## Missing from the paper
- No PDF or figures were supplied, so anything shown only in a figure was not read.
- The stimulus exponents and behaviour are in separate OSF components (6sntb, asv7p). The author may need them if ds004010 lacks them.

## End of run

14 turns, 5 minutes, $2.09 at API prices, result: success.
