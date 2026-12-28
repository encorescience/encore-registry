# racz-2025 · author · run 52076048736

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts tools docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/racz-2025.yaml; cat docs/archives/zenodo.md README.md
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11428048-84bb-4600-b57d-35bbe72b6547/tool-results/buqozlh01.txt

Preview (first 2KB):
# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
# flattened), with main text, Table 1, legends and Methods, and its supplement
# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
# repository (figures/). A value or count read from an image is marked as such.
#
# Seen of the dataset: its title and its description on the archive. No file list, file or data.
#
# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
#
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (83.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11428048-84bb-4600-b57d-35bbe72b6547/tool-results/bq2wnrr0z.txt

Preview (first 2KB):
Sun Dec 27 07:43:03 UTC 2026
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md; grep -rl 14808296 --include=* . 2>/dev/null | grep -v .git/ | head; ls -la paper entries/fouke-2025
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 docs/protocol.md | tail -c +2000
```

```
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 docs/protocol.md | head -c 28500
```

```
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57500 docs/protocol.md
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 28000 claims/racz-2025.yaml
```

```
# Claims for Racz et al. (2025), "Reduced temporal variability of cortical excitation/inhibition ratio
# in schizophrenia", Schizophrenia 11, 20, doi:10.1038/s41537-025-00568-3, tested on Zenodo 14808296.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published open access article as served by Europe PMC (PMC11836122, JATS XML
# flattened), with main text, Table 1, legends and Methods, and its supplement
# (41537_2025_568_MOESM1_ESM.docx, the IRASA theory and Figure S1). There is no PDF under paper/.
# Figures 1, 3, 4 and S1 were viewed as the image files of those figures in the paper's own code
# repository (figures/). A value or count read from an image is marked as such.
#
# Seen of the dataset: its title and its description on the archive. No file list, file or data.
#
# Dataset. The Data availability statement cites https://zenodo.org/records/14808296
# (10.5281/zenodo.14808295), raw EEG with demographic and clinical information.
#
# Data the paper used. 38 patients with schizophrenia (SZ) and 39 healthy controls (HC) enrolled; 8 of
# each excluded for low data quality, leaving 30 SZ and 31 HC. One resting-state recording each, eyes
# closed, two minutes, 64-channel Neuroscan at 1000 Hz, 10-10 locations, linked mastoid reference.
# Also age, sex, years in education, and for SZ illness duration, chlorpromazine (CPZ) equivalent dose
[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/racz-2025.yaml; cat docs/archives/zenodo.md
```

**Agent calls Bash**

```bash
head -c 28000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

```
duration and CPZ dose.
  source: Results, Correlations with clinical symptom scores; Figure 5
  quote: An anticorrelated relationship between σ ( β hi ) of DA and positive PANSS scores could be
    identified; however, assumptions of OLS regression were not satisfied (normality of the residuals in
    particular) and thus we characterized this relationship via Spearman correlation coefficient ( r =
    –0.3989, p = 0.0298) after adjusting for confounding variables (Fig. 5 ).
  statistics:
  - test: Spearman correlation
    statistic: r = -0.3989
    p: 0.0298
    corrected: none (stated as exploratory)
    n: 30 SZ
  depends_on:
  - fig4-da-variability-reduced
  expected:
    quantity: Spearman correlation of adjusted sigma(beta_hi) in DA with adjusted positive PANSS score
    value: -0.3989
    tolerance: 0.0399
  criterion: Over the 30 SZ patients. sigma(beta_hi) in DA (I, N) and the positive PANSS score are each
    regressed on age, sex, years in education, illness duration and CPZ dose, with an intercept, in one
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
L=d if isinstance(d,list) else d.get('targets',d)
for t in L:
    if '14808296' in json.dumps(t):
        s=json.dumps(t,indent=1); print(s[:9000]); print(len(s))
E
cat papers/datasets/racz-2025.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -c 6000 attempts/fouke-2025-01.yaml; ls docs papers/author-notes tools; nproc; free -g
```

```
Sun Dec 27 07:43:13 UTC 2026
{
 "id": "14808296",
 "name": "Resting-state EEG, clinical, and demographics data from schizophrenia patients and age-matched healthy controls",
 "url": "https://zenodo.org/records/14808296",
 "doi": "10.5281/zenodo.14808296",
 "published_version": "14808296",
 "concept_id": "14808295",
 "concept_doi": "10.5281/zenodo.14808295",
 "version_ids": [
  "14808296"
 ],
 "version": null,
 "resource_type": "dataset",
 "access_right": "open",
 "published": "2025-02-05",
 "license": "cc-by-4.0",
 "description": "This dataset contains the raw EEG, clinical, and demographics information from a total of 38 patients with schizophrenia, with an age- and sex-matched control sample of 39 healthy individuals. Raw EEG data was collected at 1000 Hz sampling with a 64-channel Neuroscan amplifier. For more details on data collection and population characteristics, please see Reduced temporal variability of cortical excitation/inhibition ratio in schizophrenia&nbsp;by Racz et al., 2025 (DOI:&nbsp;https://doi.org/10.1038/s41537-025-00568-3). Furthermore, the pre-processed data analyzed in this study along with analysis codes is available at the GitHub repository&nbsp;https://github.com/samuelracz/schizophrenia_EI_variability. In case of any questions, please feel free to contact the authors at [removed: an e-mail address] or [removed: an e-mail address].\n&nbsp;\nWhen using this resource, please cite Racz, F.S., Farkas, K., Becske, M.&nbsp;et al.&nbsp;Reduced temporal variability of cortical excitation/inhibition ratio in schizophrenia.&nbsp;Schizophr&nbsp;11, 20 (2025). https://doi.org/10.1038/s41537-025-00568-3",
 "asset_count": 2,
 "size_gb": 2.434,
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 https://zenodo.org/api/records/14808296 | head -c 6000; echo; curl -sS -m 60 "https://api.github.com/repos/samuelracz/schizophrenia_EI_variability/git/trees/c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e?recursive=1" | python3 -c "import json,sys
for t in json.load(sys.stdin)['tree']: print(t['path'],t.get('size'))" | head -250
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; R=https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e
for f in README.md script_00_preproc_ec_mara.m script_01_analyze_IRASA_bimodal.m script_02_statistics_IRASA_bimodal.m functions/IRASA/amri_sig_filtfft.m functions/IRASA/amri_sig_fractal.m functions/IRASA/amri_sig_plawfit.m functions/func_IRASA_plawfit_multi.m functions/func_average_RSN_results_irasa.m functions/func_aggregate_RSNs_batch.m functions/func_corr_RSN_PANSS.m functions/func_map_to_RSN.m functions/func_pairwise_FDR.m functions/func_pairwise_RSN_stat.m functions/func_pairwise_bimodal_stat.m functions/func_plot_spectral_bimodality.m miscellaneous/fnames_times_ec.mat miscellaneous/demographics_table.xlsx miscellaneous/ws_55ch_montage.mat miscellaneous/ws_correlations.mat miscellaneous/ws_55ch_chanlocs.mat results_IRASA_ec/readme_tmp.txt; do curl -sSf -m 60 -O $R/$f || echo fail $f; done; ls -la; cat README.md script_00*.m script_01*.m amri_sig_fractal.m; echo $TMPDIR
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat amri_sig_filtfft.m amri_sig_plawfit.m func_IRASA_plawfit_multi.m func_average_RSN*.m func_aggregate*.m func_map*.m func_corr_RSN*.m func_pairwise_FDR.m func_pairwise_RSN*.m func_pairwise_bi*.m readme_tmp.txt
```

```
total 176
drwxr-xr-x 2 runner runner  4096 Dec 27 07:43 .
drwx------ 7 runner runner  4096 Dec 27 07:43 ..
-rw-r--r-- 1 runner runner  1972 Dec 27 07:43 README.md
-rw-r--r-- 1 runner runner  7002 Dec 27 07:43 amri_sig_filtfft.m
-rw-r--r-- 1 runner runner  6534 Dec 27 07:43 amri_sig_fractal.m
-rw-r--r-- 1 runner runner  1682 Dec 27 07:43 amri_sig_plawfit.m
-rw-r--r-- 1 runner runner 16474 Dec 27 07:43 demographics_table.xlsx
-rw-r--r-- 1 runner runner  4636 Dec 27 07:43 fnames_times_ec.mat
-rw-r--r-- 1 runner runner  2167 Dec 27 07:43 func_IRASA_plawfit_multi.m
-rw-r--r-- 1 runner runner   508 Dec 27 07:43 func_aggregate_RSNs_batch.m
-rw-r--r-- 1 runner runner  7272 Dec 27 07:43 func_average_RSN_results_irasa.m
-rw-r--r-- 1 runner runner  2850 Dec 27 07:43 func_corr_RSN_PANSS.m
-rw-r--r-- 1 runner runner  1820 Dec 27 07:43 func_map_to_RSN.m
-rw-r--r-- 1 runner runner  1207 Dec 27 07:43 func_pairwise_FDR.m
-rw-r--r-- 1 runner runner  2043 Dec 27 07:43 func_pairwise_RSN_stat.m
-rw-r--r-- 1 runner runner  1970 Dec 27 07:43 func_pairwise_bimodal_stat.m
-rw-r--r-- 1 runner runner 11913 Dec 27 07:43 func_plot_spectral_bimodality.m
-rw-r--r-- 1 runner runner   131 Dec 27 07:43 readme_tmp.txt
-rw-r--r-- 1 runner runner  4634 Dec 27 07:43 script_00_preproc_ec_mara.m
[... 446 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat script_02*.m; sed -n 1,90p func_plot_spectral_bimodality.m
```

```
%% 
% amri_sig_filtfft() - lowpass, highpass or bandpass filtering using a pair of forward 
%             and inverse fourier transform. 
%
% Usage
%   [ts_new]=amri_sig_filtfft(ts, fs, lowcut, highcut, revfilt, trans)
%
% Inputs
%   ts:      a discrete time series vector
%   fs:      sampling frequency of the time series
%   lowcut:  lowcutoff frequency (in Hz)
%   highcut: highcutoff frequency (in Hz)
%   revfilt: 0:band-pass; 1:band-stop {default: 0}
%   trans:   relative transition zone {default: 0.15}
%
% Output:
%   ts_new:  the filtered time series vector
%
% See also:
%  fft(),ifft()
[... 889 more lines not kept]
```

```
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% This script first loads, structures and aggregates the outputs of the
% IRASA analysis, then performs the following statistical evaluations:
% - spectrum bimodality (independently for HC and SZ)
% - spectral slope mean over time
% - spectral slope variance over time
% - illustration of global EEG power spectra in HC and SZ
% - correlation analysis between findings and PANSS scores in SZ
% - demographics comparison between HC and SZ
%
% note that that is stored such that the first 30 subjects (sch_002 - 
% sch_050) are SZ patients, the remaining 31 subjects (sch_101 - sch_333)
% are healthy controls.
% 
% Author: F. Samuel Racz, The University of Texas at Austin
% email: [removed: an e-mail address]
% last modified: 02/06/2025
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

addpath(genpath('functions'))
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
python3 --version; uv --version; cd $TMPDIR; uv venv -q ve && . ve/bin/activate && uv pip install -q numpy scipy pandas openpyxl fsspec aiohttp requests matplotlib statsmodels numba nbformat jupyter_client ipykernel 2>&1 | tail -3
cat > ls.py <<'E'
import fsspec,zipfile,io,hashlib,pandas as pd,scipy.io as sio,time
b='https://zenodo.org/api/records/14808296/files/'
x=fsspec.open(b+'schizophrenia_EI_dynamics_table.xlsx/content').open().read()
print(hashlib.md5(x).hexdigest())
for n,d in pd.read_excel(io.BytesIO(x),sheet_name=None).items():
    print(n,d.shape); print(d.to_string()[:16000])
t=time.time()
f=fsspec.open(b+'sch_resting_64ch_ec.zip/content',block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size,i.compress_size,hex(i.CRC))
print(time.time()-t)
E
python -I ls.py
```

```
<persisted-output>
Output too large (62KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11428048-84bb-4600-b57d-35bbe72b6547/tool-results/btr2q192w.txt

Preview (first 2KB):
Python 3.13.18
uv 0.14.0 (x86_64-unknown-linux-gnu)
c50c01d570bf969c3fc2f7760de7ba5d
Demographic (92, 8)
       code           BNO  age     sex    edu  edu_years  first_diag  years_scz
0   sch_001         F2000   46       m      4         14      2005.0       12.0
1   sch_002         F2010   34       m      4         16      2007.0       10.0
2   sch_003         F2000   41       f      6         18      2006.0       11.0
3   sch_004  F2520, F2010   33       m      5         14      2003.0       14.0
4   sch_005         F2520   37       m      6         18      2003.0       14.0
5   sch_006         F2520   42       f      5         13      1991.0       26.0
6   sch_007         F2010   32       f      6         16      2009.0        8.0
7   sch_008         F2020   45       m      5       14.5      1996.0       21.0
8   sch_009         F2000   45       f      5         15      2013.0        4.0
9   sch_010         F2520   36       f      6         17      2000.0       17.0
10  sch_011         F2020   31       m      6         18      2012.0        5.0
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls -t /home/runner/.claude/projects/*/*/tool-results/btr2q192w.txt); wc $F; sed -n 1,230p $F | cut -c1-230 | head -c 28000
```

```
516  5855 63487 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11428048-84bb-4600-b57d-35bbe72b6547/tool-results/btr2q192w.txt
Python 3.13.18
uv 0.14.0 (x86_64-unknown-linux-gnu)
c50c01d570bf969c3fc2f7760de7ba5d
Demographic (92, 8)
       code           BNO  age     sex    edu  edu_years  first_diag  years_scz
0   sch_001         F2000   46       m      4         14      2005.0       12.0
1   sch_002         F2010   34       m      4         16      2007.0       10.0
2   sch_003         F2000   41       f      6         18      2006.0       11.0
3   sch_004  F2520, F2010   33       m      5         14      2003.0       14.0
4   sch_005         F2520   37       m      6         18      2003.0       14.0
5   sch_006         F2520   42       f      5         13      1991.0       26.0
6   sch_007         F2010   32       f      6         16      2009.0        8.0
7   sch_008         F2020   45       m      5       14.5      1996.0       21.0
8   sch_009         F2000   45       f      5         15      2013.0        4.0
9   sch_010         F2520   36       f      6         17      2000.0       17.0
10  sch_011         F2020   31       m      6         18      2012.0        5.0
11  sch_012         F2000   30       m      5       11.5      2012.0        5.0
12  sch_013         F2000   32       m      4         12      2010.0        7.0
13  sch_014         F2020   39       m      5         16      1998.0       19.0
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
F=$(ls -t /home/runner/.claude/projects/*/*/tool-results/btr2q192w.txt); sed -n 95,1000p $F | cut -c1-260 | head -c 29000
```

```
89  sch_139           NaN   36       m      3         12         NaN        NaN
90  sch_140           NaN   27       m      3         13         NaN        NaN
91  sch_333           NaN   33       m      4         15         NaN        NaN
pharmacotheraphy (50, 27)
       code  Quetiapin  Seroquel XR  Risperidon  Risperdal-Consta  Xeplion  Fluanxol-depo (2h)  Cisordinol-depo (2h)  Leponex  Haloperidol  Olanzapin  Amitrex  Cisordinol  Abilify  Zeldox  CPZ equivalent dose    Lithium  Valproate  Lamotrigin  Duloxetin       
0   sch_001        NaN          NaN         6.0               NaN    150.0                 NaN                   NaN      NaN          NaN        NaN      NaN         NaN      NaN     NaN              1500.00        NaN      900.0         NaN        NaN       
1   sch_002        NaN        800.0         NaN               NaN      NaN                 NaN                   NaN      NaN          NaN        NaN    800.0         NaN      NaN     NaN              1328.00        NaN        NaN         NaN        NaN       
2   sch_003        NaN          NaN         NaN               NaN      NaN                 NaN                   NaN      NaN          NaN        5.0    200.0         NaN      NaN     NaN               322.00        NaN        NaN         NaN        NaN       
3   sch_004        NaN          NaN         NaN               NaN      NaN                 NaN                   NaN    150.0          NaN        NaN      NaN         NaN      NaN     NaN               225.00        NaN      900.0         NaN        NaN       
4   sch_005        NaN          NaN         NaN               NaN      NaN                 NaN                   NaN     12.5          NaN        NaN      NaN         NaN     15.0     NaN               318.75      1-0-1        NaN         NaN        NaN       
5   sch_006        NaN          NaN         NaN               NaN      NaN                 NaN                   NaN    150.0          NaN        NaN      NaN         N
[... 127 more lines not kept]
```

**Agent**

The demographics, medication and PANSS sheets are readable. Next I'll check the zip listing and the authors' participant and epoch list.

**Agent calls Bash**

```bash
F=$(ls -t /home/runner/.claude/projects/*/*/tool-results/btr2q192w.txt); tail -165 $F | cut -c1-175 | head -c 15000; cat > $TMPDIR/ft.py <<'E'
import scipy.io as sio,pandas as pd,sys
c=sys.argv[1]
m=sio.loadmat(c+'/fnames_times_ec.mat',squeeze_me=True)
for k,v in m.items():
    if k[0]!='_': print(k,v.dtype,v.shape); [print(tuple(x)) for x in v]
for n,d in pd.read_excel(c+'/demographics_table.xlsx',sheet_name=None).items(): print(n);print(d.to_string())
m=sio.loadmat(c+'/ws_55ch_montage.mat',squeeze_me=True)
print(m['M']['lab'])
E
. $TMPDIR/ve/bin/activate; python -I $TMPDIR/ft.py $TMPDIR/code
```

```
Exit code 1
sch_resting_64ch_ec/sch_022_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_027_ec.dap 4038 1068 0x7f97173a
sch_resting_64ch_ec/sch_030_ec.dap 4040 1072 0x2da0f072
sch_resting_64ch_ec/sch_105_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_109_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_006_ec.dat 34582800 31796827 0xcc58fb99
sch_resting_64ch_ec/sch_123_ec.dat 30277200 27334853 0xff857bd8
sch_resting_64ch_ec/sch_038_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_118_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_101_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_007_ec.dap 4040 1073 0xc4e26a6a
sch_resting_64ch_ec/sch_013_ec.dap 7763 1499 0x1dd881e8
sch_resting_64ch_ec/sch_014_ec.dap 4040 1068 0x39e5ce5c
sch_resting_64ch_ec/sch_120_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_102_ec.dat 33478800 30055659 0xa6360550
sch_resting_64ch_ec/sch_030_ec.dat 33258000 28756553 0x421b7328
sch_resting_64ch_ec/sch_009_ec.dap 4039 1072 0x58aa7620
sch_resting_64ch_ec/sch_014_ec.rs3 5705 1316 0xdc2af76f
sch_resting_64ch_ec/sch_125_ec.dat 35134800 30673788 0xa0fa29bb
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/ft.py <<'E'
import scipy.io as sio,pandas as pd,sys
c=sys.argv[1]
m=sio.loadmat(c+'/fnames_times_ec.mat',squeeze_me=True)
for k,v in m.items():
    if k[0]!='_':
        print(k,v.dtype,v.shape); print([tuple(x) if v.dtype.names else x for x in v])
for n,d in pd.read_excel(c+'/demographics_table.xlsx',sheet_name=None).items(): print(n);print(d.to_string())
m=sio.loadmat(c+'/ws_55ch_montage.mat',squeeze_me=True)
print(m['M']['lab'])
m=sio.loadmat(c+'/ws_correlations.mat',squeeze_me=True)
print({k:(v.shape if hasattr(v,'shape') else v) for k,v in m.items()})
E
python -I $TMPDIR/ft.py $TMPDIR/code; F=$(ls -t /home/runner/.claude/projects/*/*/tool-results/btr2q192w.txt); grep -c '_ec.dat ' $F; grep -E '\.(dap|dat) ' $F | awk '{print $4}'|sort|uniq -d; grep -E 'sch_(108|110)|xlsx|\.(cef|ceo)' $F; grep -E '\.dat ' $F| awk '{print $2,$1}' | sort -n | sed -n '1,5p;60,80p'
```

```
ans uint8 (61,)
[np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30), np.uint8(30)]
fnames [('name', 'O'), ('folder', 'O'), ('date', 'O'), ('bytes', 'O'), ('isdir', 'O'), ('datenum', 'O')] (61,)
[('sch_002_ec_30s.edf', 'C:\\Users\\fsr324\\OneDrive - The University of Texas at Austin\\EEG-SZ-GitHub\\data_ec_mara_avg_256Hz', '26-Mar-2022 20:40:40', 874752, 0, 738606.861574074), ('sch_003_ec_30s.edf', 'C:\\Users\\fsr324\\OneDrive - The University of Texas at Austin\\EEG-SZ-GitHub\\data_ec_mara_avg_256Hz', '26-Mar-2022 20:42:16', 874752, 0, 738606.8626851852), ('sch_004_ec_30s.edf', 'C:\\Users\\fsr324\\OneDrive - The University of Texas at Austin\\EEG-SZ-GitHub\\data_ec_mara_avg_256Hz', '26-Mar-2022 20:43:46', 874752, 0, 738606.8637268519), ('sch_005_ec_30s.edf', 'C:\\Users\\fsr324\\OneDrive - The University of Texas at Austin\\EEG-SZ-GitHub\\data_ec_mara_avg_256Hz', '26-Mar-2022 20:45:30', 874752, 0, 738606.8649305556), ('sch_006_ec_30s.edf', 'C:\\Users\\fsr324\\OneDrive - The University of Texas at Austin\\EEG-SZ-GitHub\\data_ec_mara_avg_256Hz', '26-Mar-2022 20:47:06', 874752, 0, 738606.8660416667), ('sch_007_ec_30s.edf', 'C:\\Users\\fsr324\\OneDrive - The University of Texas at Austin\\EEG-SZ-Gi
[... 55 more lines not kept]
```

**Agent**

Important early finding: `sch_108_ec.dat` and `sch_110_ec.dat` have identical checksums, so one recording is deposited under two participants. Other files repeat too, so I'll check those.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; F=$(ls -t /home/runner/.claude/projects/*/*/tool-results/btr2q192w.txt); grep -E '0x91844e39|0xae9eb058' $F
cat > $TMPDIR/ft2.py <<'E'
import scipy.io as sio,pandas as pd,sys
c=sys.argv[1]
for n,d in pd.read_excel(c+'/demographics_table.xlsx',sheet_name=None).items(): print(n);print(d.to_string())
m=sio.loadmat(c+'/ws_55ch_montage.mat',squeeze_me=True)
print(m['M']['lab'], m['M']['xyz'])
m=sio.loadmat(c+'/ws_correlations.mat',squeeze_me=True)
print({k:(v.shape if hasattr(v,'shape') else v) for k,v in m.items()})
E
python -I $TMPDIR/ft2.py $TMPDIR/code
cat > $TMPDIR/rd.py <<'E'
import fsspec,zipfile
f=fsspec.open('https://zenodo.org/api/records/14808296/files/sch_resting_64ch_ec.zip/content',block_size=2**20).open()
z=zipfile.ZipFile(f)
print(z.read('sch_resting_64ch_ec/sch_002_ec.dap').decode('latin1'))
print(z.read('sch_resting_64ch_ec/sch_002_ec.rs3').decode('latin1')[:6000])
print(z.read('sch_resting_64ch_ec/sch_013_ec.dap').decode('latin1')[3500:])
print(z.read('sch_resting_64ch_ec/sch_046_ec.ceo').decode('latin1')[:3800])
E
python -I $TMPDIR/rd.py
```

```
sch_resting_64ch_ec/sch_021_ec.dap 4039 1070 0xae9eb058
sch_resting_64ch_ec/sch_002_ec.dat 33589200 29535446 0x91844e39
sch_resting_64ch_ec/sch_021_ec.dat 33589200 29535446 0x91844e39
sch_resting_64ch_ec/sch_002_ec.dap 4039 1070 0xae9eb058
SZ
       code  years  age sex  label  edu  edu_years      CPZ
0   sch_002     10   34   m      0    4       16.0  1328.00
1   sch_003     11   41   f      1    6       18.0   322.00
2   sch_004     14   33   m      0    5       14.0   225.00
3   sch_005     14   37   m      0    6       18.0   318.75
4   sch_006     26   42   f      1    5       13.0   225.00
5   sch_007      8   32   f      1    6       16.0   570.00
6   sch_008     21   45   m      0    5       14.5   318.75
7   sch_009      4   45   f      1    5       15.0    18.75
8   sch_013      7   32   m      0    4       12.0   988.00
9   sch_014     19   39   m      0    5       16.0   862.50
10  sch_016      3   32   m      0    6       18.0   320.00
11  sch_018     13   29   m      0    5       14.0   625.00
12  sch_021     10   27   m      0    6       17.0   649.00
13  sch_022     24   47   f      1    4       18.0     0.00
[... 953 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/edf; cd $TMPDIR/edf; R=https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/cmp.py <<'E'
import pandas as pd,sys,io,fsspec,numpy as np,time,concurrent.futures as cf
R='https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e/'
x=fsspec.open('https://zenodo.org/api/records/14808296/files/schizophrenia_EI_dynamics_table.xlsx/content').open().read()
S=pd.read_excel(io.BytesIO(x),sheet_name=None)
for n,d in S.items(): print(n,list(d.columns))
g=pd.read_excel(sys.argv[1]+'/demographics_table.xlsx',sheet_name=None)
ph=S['pharmacotheraphy'].set_index('code'); pa=S['PANSS'].set_index('code'); de=S['Demographic'].set_index('code')
sz=g['SZ'].set_index('code'); co=g['SZ_correlation_analysis'].set_index('CODE')
print(ph.loc[['sch_001','sch_026','sch_027','sch_028','sch_029','sch_030','sch_031','sch_044','sch_045','sch_046','sch_050']].dropna(axis=1,how='all').T.to_string())
t=pd.DataFrame({'zen':ph['CPZ equivalent dose'].reindex(sz.index),'git':sz.CPZ,'gitcorr':co.CPZ});t['prev']=ph['CPZ equivalent dose'].shift(1).reindex(sz.index);print(t[abs(t.zen-t.git).fillna(9)>.01])
print(pd.DataFrame({'zen':ph['CPZ equivalent dose']}).T.to_string())
m=pd.DataFrame({k:pa[z].reindex(co.index)-co[k] for k,z in dict(SUM='SUM',POS='SUM(p)',NEG='SUM(n)',GEN='SUM(g)').items()});print(m[(m!=0).any(axis=1)], pa.loc[co.index].isna().sum().sum())
for col,z in [('age','age'),('edu_years','edu_years'),('years','years_scz'),('sex','sex')]:
    a=sz[col];b=de[z].reindex(sz.index); print(col,[(i,a[i],b[i]) for i in sz.index if str(a[i])!=str(b[i]) and not (a[i]==b[i])])
hc=g['HC'].set_index('code')
for col in ['age','edu_years','sex']:
    a=hc[col];b=de[col].reindex(hc.index); print(col,[(i,a[i],b[i]) for i in hc.index if not (a[i]==b[i])])
# column sum checks
for p in 'PNG':
    c=[k for k in pa.columns if k[0]==p and k[1:].isdigit()]
    s=pa[c].sum(axis=1); print(p,(s-pa[{'P':'SUM(p)','N':'SUM(n)','G':'SUM(g)'}[p]])[lambda v:v.abs()>0])
print(pa[pa.isna().any(axis=1)])
def get(i):
    import requests
    for k in range(4):
        r=requests.get(R+f'data_ec_mara_avg_256Hz/{i}_ec_30s.edf',timeout=60)
        if r.ok: open(f'{sys.argv[2]}/{i}.edf','wb').write(r.content);return
    print('fail',i)
t0=time.time()
with cf.ThreadPoolExecutor(8) as e: list(e.map(get,list(sz.index)+list(hc.index)))
print(time.time()-t0)
E
python -I $TMPDIR/cmp.py $TMPDIR/code $TMPDIR/edf; ls $TMPDIR/edf | wc -l; head -c 256 sch_002.edf; date -u
```

```
Demographic ['code', 'BNO', 'age', 'sex', 'edu', 'edu_years', 'first_diag', 'years_scz']
pharmacotheraphy ['code', 'Quetiapin', 'Seroquel XR', 'Risperidon', 'Risperdal-Consta', 'Xeplion', 'Fluanxol-depo (2h)', 'Cisordinol-depo (2h)', 'Leponex', 'Haloperidol', 'Olanzapin', 'Amitrex', 'Cisordinol', 'Abilify', 'Zeldox', 'CPZ equivalent dose', 'Lithium', 'Valproate', 'Lamotrigin', 'Duloxetin', 'Clonazepam', 'Alprazolam', 'Ziprasidon', 'Sertralin', 'Citalopram', 'Trittico', 'Note']
current_medication ['code', 'medication_today', 'coffee', 'coffee_today', 'cigarette', 'cigarette_today', 'epilepsy', 'head inj.', 'handedness']
PANSS ['code', 'P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6', 'N7', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'G8', 'G9', 'G10', 'G11', 'G12', 'G13', 'G14', 'G15', 'G16', 'SUM', 'SUM(p)', 'SUM(n)', 'SUM(g)']
code                sch_001    sch_026 sch_027 sch_028 sch_029    sch_030  sch_031 sch_044 sch_045 sch_046 sch_050
Risperidon              6.0        NaN     7.0     3.0     NaN        NaN      NaN     NaN     NaN     NaN     NaN
Xeplion               150.0        NaN   151.0     NaN     NaN        NaN      NaN     NaN     NaN     NaN     NaN
Fluanxol-depo (2h)      NaN        NaN     NaN     NaN     NaN       20.0      NaN     NaN     NaN     NaN     NaN
Leponex                 NaN        NaN     NaN     NaN     NaN       37.5    125.0     NaN     NaN     NaN     NaN
Olanzapin               NaN        7.5     NaN     NaN     NaN        NaN      NaN    10.0     NaN     NaN     NaN
Abilify                 NaN        NaN     NaN     NaN    15.0        NaN      NaN    15.0     NaN     NaN     NaN
CPZ equivalent dose  1500.0      225.0  1606.0   300.0   300.0     356.25    187.5   600.0     0.0     0.0     NaN
Lithium                 NaN        NaN     NaN     NaN     NaN  1/2-0-1/2  1/2-0-1     NaN     NaN     NaN     NaN
Valproate             900.0        NaN   901.0     NaN     NaN        NaN      NaN     NaN     NaN 
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/racz-2025; cat > $TMPDIR/ir.py <<'E'
import numpy as np, scipy.fft as sf, os
from scipy.signal import resample_poly, detrend
from fractions import Fraction
FS=256; HSET=np.round(np.arange(1.1,2.61,.1),1); BANDS=dict(bb=(1,45),lo=(1,4),hi=(20,45))
def lowpass_fft(x,fs,hc,trans=.15):
    # x: time first
    n=x.shape[0]; nfft=2**int(np.ceil(np.log2(n))); fres=fs/nfft
    d=detrend(x,axis=0); tr=x-d
    ih=int(np.floor(hc/fres+.5)); ip=int(np.floor(hc*(1+trans)/fres+.5))
    H=np.ones(nfft//2+1); H[ih:ip+1]=.5*(1+np.sin(np.pi/2+np.linspace(0,np.pi,ip-ih+1))); H[ip:]=0
    return sf.irfft(sf.rfft(d,nfft,axis=0)*H[(slice(None),)+(None,)*(x.ndim-1)],nfft,axis=0)[:n]+tr
def irasa(w,fs=FS,hset=HSET,fkeep=(1,45),nsub=15):
    """w: samples x series -> freq, mixed, fractal (freq x series)"""
    w=detrend(np.asarray(w,float),axis=0); N=w.shape[0]
    nd=2**int(np.floor(np.log2(N*.9))); L=(N-nd)//(nsub-1); nfft=2**int(np.ceil(np.log2(np.ceil(hset[-1])*nd)))
    f=np.arange(nfft//2+1)*fs/nfft; k=(f>=fkeep[0])&(f<=fkeep[1])
    wl=lowpass_fft(w,fs,fs/(2*np.ceil(hset[-1])))
    ix=np.arange(nd)[:,None]+L*np.arange(nsub)[None]
    A=w[ix].astype(np.float32); B=wl[ix].astype(np.float32)   # nd x nsub x series
    def ps(x):
        n=x.shape[0]; t=(.5*(1-np.cos(2*np.pi*np.arange(n)/n))).astype(np.float32)
        p=sf.rfft((x*t[:,None,None]),nfft,axis=0)[k]/n*2
        return (p.real**2+p.imag**2).mean(1)
    mix=ps(A); S=[]
    for h in hset:
        q=Fraction(float(h)).limit_denominator(100); u,d=q.numerator,q.denominator
        S.append(np.sqrt(ps(resample_poly(A,u,d,axis=0,window=('kaiser',5.)))*ps(resample_poly(B,d,u,axis=0,window=('kaiser',5.)))))
    return f[k],mix,np.median(S,0)
def slope(f,P,band,interp=True):
    k=(f>=band[0])&(f<=band[1]); x=np.log10(f[k]); y=np.log10(P[k])
    if interp:
        x2=np.linspace(x[0],x[-1],len(x)); i=np.clip(np.searchsorted(x,x2,side='right')-1,0,len(x)-2)
        g=((x2-x[i])/(x[i+1]-x[i]))[:,None]; y=y[i]*(1-g)+y[i+1]*g; x=x2
    xc=x-x.mean(); return -(xc@y)/(xc@xc)
def subject(eeg):
    """eeg ch x 7680"""
    W=np.stack([eeg[:,s*512:s*512+2048] for s in range(12)],1)  # ch,win,t
    f,m,fr=irasa(W.reshape(-1,2048).T)
    out={}
    for n,b in BANDS.items():
        out[n]=slope(f,fr,b).reshape(-1,12); out[n+'_ni']=slope(f,fr,b,False).reshape(-1,12)
    out['frac']=fr.reshape(len(f),-1,12).mean(2); out['mix']=m.reshape(len(f),-1,12).mean(2); return out
def edf(b):
    ns=int(b[252:256]); hl=int(b[184:192]); nr=int(b[236:244]); h=b[256:hl]
    p=0; F=[]
    for w in (16,80,8,8,8,8,8,80,8,32): F.append([h[p+i*w:p+(i+1)*w].decode('latin1').strip() for i in range(ns)]); p+=w*ns
    lab=F[0]; pmin,pmax,dmin,dmax=[np.array(F[i],float) for i in (3,4,5,6)]; spr=np.array(F[8],int)
    raw=np.frombuffer(b[hl:],'<i2').reshape(nr,-1); o=np.r_[0,np.cumsum(spr)]; n=55
    X=np.stack([raw[:,o[i]:o[i+1]].ravel() for i in range(n)]).astype(float)
    g=((pmax-pmin)/(dmax-dmin))[:n,None]
    return lab,(X-dmin[:n,None])*g+pmin[:n,None],g[:,0]
E
cat > $TMPDIR/st.py <<'E'
import numpy as np, scipy.stats as ss
from statsmodels.stats.diagnostic import lilliefors
CH='FP1 FPZ FP2 AF3 AF4 F7 F5 F3 FZ F4 F6 F8 FT7 FC5 FC3 FC1 FC2 FC4 FC6 FT8 T7 C5 C3 C1 CZ C2 C4 C6 T8 CP5 CP3 CP1 CPZ CP2 CP4 CP6 P7 P5 P3 P1 PZ P2 P4 P6 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 O1 OZ O2'.split()
RSN=dict(VN=[37,45,46,47,48,49,50,51,52,53,54,55],SM=[22,23,24,25,26,27,28,32,33,34],DA=[31,35,38,39,40,41,42,43,44],VAL=[6,12,13,14,16,17,19,20,21,29,30,36],FP=[7,8,10,11,15,18],DMN=[1,2,3,4,5,9])
def nn(x): return lilliefors(x,pvalmethod='table')[1]<.05
def two(h,s):
    if nn(h) or nn(s):
        r=ss.mannwhitneyu(h,s,method='asymptotic'); n1,n2=len(h),len(s)
        z=np.sign(r.statistic-n1*n2/2)*ss.norm.isf(r.pvalue/2); return 'MWU',np.median(h),np.median(s),z,r.pvalue
    r=ss.ttest_ind(h,s); return 't',h.mean(),s.mean(),r.statistic,r.pvalue
def bh(p):
    p=np.asarray(p); o=np.argsort(p); q=p[o]*len(p)/np.arange(1,len(p)+1); a=np.minimum.accumulate(q[::-1])[::-1]; r=np.empty(len(p)); r[o]=np.minimum(a,1); return r
E
cat > $TMPDIR/t1.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
import os
for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
from ir import *; from st import *; import glob,time,resource,concurrent.futures as cf,pickle
def go(p):
    lab,X,g=edf(open(p,'rb').read()); s=np.linalg.svd(X,compute_uv=False); r=subject(X[:,:7680]); r['sv']=s; r['lab']=lab; r['g']=g; return r
fs=sorted(glob.glob(os.environ['TMPDIR']+'/edf/*.edf'))
if __name__=='__main__':
    t=time.time(); go(fs[0]); print('one',time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    with cf.ProcessPoolExecutor(4) as e: R=list(e.map(go,fs))
    print(time.time()-t); ids=[os.path.basename(f)[:7] for f in fs]; pickle.dump((ids,R),open(os.environ['TMPDIR']+'/auth.pkl','wb'))
    print(R[0]['lab']); assert all(r['lab'][:55]==CH for r in R)
    nsz=30
    for b in ('hi','lo','bb'):
        for nm,fn in (('sd',lambda x:x.std(1,ddof=1)),('mean',lambda x:x.mean(1))):
            T=[]
            for k,c in RSN.items():
                v=np.array([fn(r[b][np.array(c)-1].mean(0)[None])[0] for r in R]); T.append((k,)+two(v[nsz:],v[:nsz]))
            q=bh([x[-1] for x in T]); print(b,nm); [print('  ',x[0],x[1],*['%.4f'%y for y in x[2:]],'q=%.4f'%qq) for x,qq in zip(T,q)]
    # rank
    n=[int(np.argmax(np.r_[r['sv'][1:]/r['sv'][:-1],0]<0)) for r in R]
    for i,r in list(zip(ids,R))[:4]: print(i,np.round(r['sv'],1), r['g'][:3])
E
. $TMPDIR/ve/bin/activate; python $TMPDIR/t1.py
```

```
one 11.645652770996094 0.77842
302.44158005714417
['FP1', 'FPZ', 'FP2', 'AF3', 'AF4', 'F7', 'F5', 'F3', 'FZ', 'F4', 'F6', 'F8', 'FT7', 'FC5', 'FC3', 'FC1', 'FC2', 'FC4', 'FC6', 'FT8', 'T7', 'C5', 'C3', 'C1', 'CZ', 'C2', 'C4', 'C6', 'T8', 'CP5', 'CP3', 'CP1', 'CPZ', 'CP2', 'CP4', 'CP6', 'P7', 'P5', 'P3', 'P1', 'PZ', 'P2', 'P4', 'P6', 'P8', 'PO7', 'PO5', 'PO3', 'POZ', 'PO4', 'PO6', 'PO8', 'O1', 'OZ', 'O2', 'Status']
hi sd
   VN t 0.1299 0.1004 2.3317 0.0232 q=0.0695
   SM MWU 0.0947 0.0728 2.0557 0.0398 q=0.0796
   DA t 0.1264 0.0955 2.7353 0.0082 q=0.0493
   VAL MWU 0.1047 0.0864 1.5797 0.1142 q=0.1142
   FP t 0.1297 0.1064 1.6672 0.1008 q=0.1142
   DMN t 0.1398 0.1134 1.9373 0.0575 q=0.0862
hi mean
   VN MWU 1.3402 1.5759 0.3679 0.7130 q=0.7130
   SM t 1.3901 1.2278 1.2396 0.2200 q=0.3924
   DA t 1.5023 1.3643 0.9883 0.3270 q=0.3924
   VAL t 1.3251 1.1925 1.1239 0.2656 q=0.3924
   FP t 1.3720 1.2354 1.0673 0.2902 q=0.3924
   DMN t 1.3837 1.2083 1.3830 0.1719 q=0.3924
lo sd
   VN MWU 0.2197 0.2319 -0.1515 0.8796 q=0.8910
   SM MWU 0.1943 0.2077 -0.6997 0.4841 q=0.8910
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/raw.py <<'E'
import fsspec,zipfile,numpy as np,scipy.io as sio,sys,time,re,concurrent.futures as cf,os
T=os.environ['TMPDIR']; m=sio.loadmat(T+'/code/fnames_times_ec.mat',squeeze_me=True)['fnames_ec']
E={str(x['name'])[:7]:(int(x['start']),int(x['stop'])) for x in m}
U='https://zenodo.org/api/records/14808296/files/sch_resting_64ch_ec.zip/content'
def get(i):
    z=zipfile.ZipFile(fsspec.open(U,block_size=2**20).open()); d='sch_resting_64ch_ec/'+i+'_ec'
    p=z.read(d+'.dap').decode('utf-8-sig'); q=lambda k:re.search(k+r'\s*=\s*(\S+)',p)[1]
    nc,ns=int(q('NumChannels')),int(q('NumSamples')); r=z.read(d+'.rs3').decode('utf-8-sig')
    lab=re.search(r'LABELS START_LIST.*?\n(.*?)LABELS END_LIST',r,re.S)[1].split()
    a,b=E[i]; f=z.open(d+'.dat'); nb=nc*4000; f.read(a*nb); x=np.frombuffer(f.read((b-a)*nb),'<f4').reshape(-1,nc).T
    np.save(T+'/raw/'+i,x); return i,nc,ns,z.getinfo(d+'.dat').file_size==nc*ns*4,q('SampleFreqHz'),q('DataSampOrder'),q('DataUnit'),len(lab),lab,q('StartYear')+'-'+q('StartMonth')+'-'+q('StartDay')+' '+q('StartHour')+':'+q('StartMin'),x.shape
if __name__=='__main__':
    os.makedirs(T+'/raw',exist_ok=True); t=time.time()
    with cf.ThreadPoolExecutor(8) as e: R=list(e.map(get,E))
    print(time.time()-t); l0=R[0][8]
    for r in R: print(*r[:8],r[8]==l0,*r[9:])
    print(l0)
E
(timeout 900 python -I $TMPDIR/raw.py > $TMPDIR/raw.log 2>&1; head -3 $TMPDIR/raw.log) &
for r in irenne/MARA sccn/MARA; do echo "== $r"; curl -sS -m 30 https://api.github.com/repos/$r/commits?per_page=2 | grep -m2 -E '"sha"|"date"|message'; curl -sS -m 30 https://api.github.com/repos/$r/git/trees/HEAD?recursive=1 | grep -E '"path"|"size"' | paste - - ; done
wait
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/ir2.py <<'E'
import os
for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
import sys; sys.path.insert(0,os.environ['TMPDIR'])
import numpy as np, scipy.fft as sf, scipy.sparse as sp, time
from scipy.signal import resample_poly, detrend
from fractions import Fraction
from functools import lru_cache
import ir
def tap(n): return .5*(1-np.cos(2*np.pi*np.arange(n)/n))
@lru_cache(None)
def op(n,u,d):
    M=resample_poly(np.eye(n),u,d,axis=0,window=('kaiser',5.)); M[abs(M)<1e-12]=0; no=M.shape[0]
    return sp.csr_matrix(M*(tap(no)[:,None]*2/no)).astype(np.float32)
def irasa(w,fs=256,hset=ir.HSET,fkeep=(1,45),nsub=15,chunk=11):
    w=detrend(np.asarray(w,float),axis=0); N,ns=w.shape
    nd=2**int(np.floor(np.log2(N*.9))); L=(N-nd)//(nsub-1); nfft=2**int(np.ceil(np.log2(np.ceil(hset[-1])*nd)))
    f=np.arange(nfft//2+1)*fs/nfft; k=np.flatnonzero((f>=fkeep[0])&(f<=fkeep[1])); s=slice(k[0],k[-1]+1)
    wl=ir.lowpass_fft(w,fs,fs/(2*np.ceil(hset[-1]))); ix=np.arange(nd)[:,None]+L*np.arange(nsub)[None]
    q=[Fraction(float(h)).limit_denominator(100) for h in hset]; mix=np.empty((len(k),ns)); fr=np.empty((len(k),ns))
    def ps(M,X,m):
        p=sf.rfft((M@X).T,nfft,axis=1)[:,s]; return (p.real**2+p.imag**2).reshape(nsub,m,-1).mean(0)
    for c in range(0,ns,chunk):
        A=w[:,c:c+chunk][ix].astype(np.float32); m=A.shape[2]; A=A.reshape(nd,-1); B=wl[:,c:c+chunk][ix].astype(np.float32).reshape(nd,-1)
        mix[:,c:c+m]=ps(op(nd,1,1),A,m).T
        fr[:,c:c+m]=np.median([np.sqrt(ps(op(nd,x.numerator,x.denominator),A,m)*ps(op(nd,x.denominator,x.numerator),B,m)) for x in q],0).T
    return f[k],mix,fr
if __name__=='__main__':
    lab,X,g=ir.edf(open(os.environ['TMPDIR']+'/edf/sch_002.edf','rb').read())
    W=np.stack([X[:,s*512:s*512+2048] for s in range(12)],1)[:6].reshape(-1,2048).T
    a=ir.irasa(W); irasa(W[:,:1]);
    for ch in (4,11,33):
        t=time.time(); b=irasa(W,chunk=ch); print(ch,(time.time()-t)*55/6, abs(b[2]/a[2]-1).max(),abs(b[1]/a[1]-1).max())
E
python $TMPDIR/ir2.py
```

Result: the fetched text is not kept.

```
4 3.821276624997457 4.993953985898969e-07 0.0
11 3.8076128562291465 4.993953985898969e-07 0.0
33 3.7189579010009766 4.993953985898969e-07 0.0
```

**Agent calls Bash**

```bash
tail -4 $TMPDIR/raw.log; ls $TMPDIR/raw | wc -l; cd $TMPDIR/code; M=https://raw.githubusercontent.com/irenne/MARA/24e36719362bf24c7bb09f063bbca7523fb5f404; curl -sSfO $M/MARA.m; curl -sSfO $M/processMARA.m; curl -sSfO $M/fv_training_MARA.mat; curl -sSfO $M/inv_matrix_icbm152.mat; cat MARA.m; sed -n 60,170p processMARA.m; . ../ve/bin/activate; python -I -c "
import scipy.io as s
for f in ('fv_training_MARA.mat','inv_matrix_icbm152.mat'):
    m=s.loadmat(f,squeeze_me=True); print({k:(getattr(v,'shape',v),getattr(v,'dtype','')) for k,v in m.items() if k[0]!='_'})
m=s.loadmat('fv_training_MARA.mat',squeeze_me=True)
"
```

```
raise ClientResponseError(
    ...<5 lines>...
    )
aiohttp.client_exceptions.ClientResponseError: 429, message='TOO MANY REQUESTS', url='https://zenodo.org/api/records/14808296/files/sch_resting_64ch_ec.zip/content'
11
% MARA() - Automatic classification of multiple artifact components
%          Classies artifactual ICs based on 6 features from the time domain, 
%           the frequency domain, and the pattern
%
% Usage:
%   >> [artcomps, info] = MARA(EEG);
%
% Inputs: 
%   EEG         - input EEG structure
% 
% Outputs:
%   artcomps    - array containing the numbers of the artifactual 
%                 components
%   info        - struct containing more information about MARA classification 
%                   .posterior_artefactprob : posterior probability for each 
[... 457 more lines not kept]
```

**Agent**

Zenodo rate-limits small range requests, so I'll fetch each zip member with one ranged request and a CRC check. I'll time that and the Infomax step at once.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; uv pip install -q mne 2>&1|tail -2; curl -sS -D - -o /dev/null -r 0-100 "https://zenodo.org/api/records/14808296/files/sch_resting_64ch_ec.zip/content" | grep -iE "ratelimit|retry|HTTP|content-range"
cat > $TMPDIR/raw.py <<'E'
import fsspec,zipfile,zlib,numpy as np,scipy.io as sio,sys,time,re,struct,concurrent.futures as cf,os,pickle
T=os.environ['TMPDIR']; m=sio.loadmat(T+'/code/fnames_times_ec.mat',squeeze_me=True)['fnames_ec']
E={str(x['name'])[:7]:(int(x['start']),int(x['stop'])) for x in m}
U='https://zenodo.org/api/records/14808296/files/sch_resting_64ch_ec.zip/content'
fs=fsspec.filesystem('https')
def rng(a,b):
    for k in range(8):
        try: return fs.cat_file(U,start=a,end=b)
        except Exception as e: err=e; time.sleep(5*(k+1))
    raise err
def member(zi):
    b=rng(zi.header_offset,zi.header_offset+30+300+zi.compress_size); n,x=struct.unpack('<HH',b[26:30]); o=30+n+x
    d=zlib.decompress(b[o:o+zi.compress_size],-15); assert zlib.crc32(d)==zi.CRC; return d
if __name__=='__main__':
    os.makedirs(T+'/raw',exist_ok=True); t=time.time()
    z=zipfile.ZipFile(fs.open(U,block_size=2**20)); J={i.filename.split('/')[-1]:i for i in z.infolist()}
    pickle.dump(J,open(T+'/zi.pkl','wb'))
    ids=[i for i in E if not os.path.exists(f'{T}/raw/{i}.npy')]
    if len(sys.argv)>1: ids=ids[:int(sys.argv[1])]
    def g(i):
        t0=time.time(); d=member(J[i+'_ec.dat']); a,b=E[i]; x=np.frombuffer(d,'<f4').reshape(-1,69)[a*1000:b*1000].T; np.save(f'{T}/raw/{i}',x); return i,len(d),time.time()-t0
    with cf.ThreadPoolExecutor(3) as e:
        for r in e.map(g,ids): print(*r,flush=True)
    print('total',time.time()-t)
E
(timeout 240 python -I $TMPDIR/raw.py 6 2>&1 | tail -8) & 
cat > $TMPDIR/ic.py <<'E'
import os
for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
import numpy as np,time,sys,scipy.linalg as sl
from mne.preprocessing import infomax
sys.path.insert(0,os.environ['TMPDIR'])
from scipy.signal import resample_poly,butter,sosfiltfilt
from st import CH
x=np.load(os.environ['TMPDIR']+'/raw/sch_002.npy').astype(float)
t=time.time(); y=resample_poly(x[:64],32,125,axis=1); s=butter(4,[.5,100],'band',fs=256,output='sos'); y=sosfiltfilt(s,y-y.mean(1,keepdims=True)); y=y[[i for i in range(64) if i not in(8,10,18,32,33,41,42,59,63)]]; print(y.shape,y.std(1)[:5])
y-=y.mean(1,keepdims=True); S=2*np.linalg.inv(sl.sqrtm(np.cov(y)).real)
for it in (30,512):
    t=time.time(); W,n=infomax((S@y).T,extended=True,l_rate=.00065/np.log(55),block=45,w_change=1e-7,anneal_step=.98,max_iter=it,random_state=1,return_n_iter=True,verbose=False); print(n,time.time()-t)
E
ls $TMPDIR/raw | head -3; timeout 200 python $TMPDIR/ic.py; wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/runica.py <<'E'
import numpy as np, numba as nb, scipy.linalg as sl
@nb.njit(nogil=True,cache=True)
def _seed(s): np.random.seed(s)
@nb.njit(nogil=True,cache=True)
def _infomax(X,seed,lrate,block,nochange,maxsteps,annealdeg,anneal,pdfsize):
    """X: frames x chans, sphered. Extended infomax as in EEGLAB runica.m. returns weights, steps"""
    np.random.seed(seed); T,n=X.shape; lr0=lrate
    while True:
        W=np.eye(n); bias=np.zeros(n); signs=np.ones(n); signs[0]=-1.; oldk=np.zeros(n); oldsigns=np.zeros(n)
        ext=1; cnt=0; blockno=1; oldW=W.copy(); olddelta=np.zeros(n*n); oldchange=0.; blow=False; step=0
        I=np.eye(n)*block
        while step<maxsteps:
            perm=np.random.permutation(T)
            for t in range(0,T-block+1,block):
                B=np.empty((block,n))
                for i in range(block): B[i]=X[perm[t+i]]
                u=B@W.T+bias; y=np.tanh(u)
                G=I-(signs*y).T@u-u.T@u          # rows: component
                W=W+lrate*(G@W); bias=bias+lrate*(-2.*y).sum(0) if False else bias
                if np.abs(W).max()>1e8 or not np.isfinite(W[0,0]): blow=True; break
                if ext>0 and blockno%ext==0:
                    R=np.empty((pdfsize,n))
                    for i in range(pdfsize): R[i]=X[np.random.randint(0,T)]
                    P=R@W.T; k=np.empty(n)
                    m2=np.zeros(n); m4=np.zeros(n)
                    for i in range(pdfsize):
                        for j in range(n):
                            q=P[i,j]*P[i,j]; m2[j]+=q; m4[j]+=q*q
                    k=(m4/pdfsize)/(m2/pdfsize)**2-3.
                    k=.5*oldk+.5*k; oldk=k
                    signs=np.where(k+.02>=0,1.,-1.)
                    if (signs==oldsigns).all(): cnt+=1
                    else: cnt=0
                    oldsigns=signs.copy()
                    if cnt>=25: ext*=2; cnt=0
                blockno+=1
            if blow: break
            d=(W-oldW).ravel(); step+=1; change=(d*d).sum()
            if step>2:
                ang=np.arccos(max(-1.,min(1.,(d*olddelta).sum()/np.sqrt(change*oldchange))))*180/np.pi
                if ang>annealdeg: lrate*=anneal; olddelta=d; oldchange=change
            elif step==1 : olddelta=d; oldchange=change
            if step==2: olddelta=d; oldchange=change
            oldW=W.copy()
            if step>2 and change<nochange: break
            elif change>1e9: lrate*=.8
        if not blow: return W,step
        lr0*=.8; lrate=lr0
def runica(y,seed,maxsteps=512):
    n,T=y.shape; d=y-y.mean(1,keepdims=True); S=2*np.linalg.inv(sl.sqrtm(np.cov(d)).real)
    W,st=_infomax(np.ascontiguousarray((S@d).T),seed%2**32,.00065/np.log(n),int(np.ceil(min(5*np.log(T),.3*T))),1e-6 if n<=32 else 1e-7,maxsteps,60.,.98,min(6000,T))
    return W@S,st
E
cat > $TMPDIR/ic2.py <<'E'
import os,sys
for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
T=os.environ['TMPDIR']; sys.path.insert(0,T)
import numpy as np,time,scipy.linalg as sl
from runica import *
from mne.preprocessing import infomax
from scipy.signal import resample_poly,butter,sosfiltfilt
def prep(i):
    x=np.load(T+f'/raw/{i}.npy').astype(float); y=resample_poly(x[:64],32,125,axis=1); s=butter(4,[.5,100],'band',fs=256,output='sos'); y=sosfiltfilt(s,y-y.mean(1,keepdims=True)); y=y[[i for i in range(64) if i not in(8,10,18,32,33,41,42,59,63)]]; return y-y.mean(1,keepdims=True)
y=prep('sch_003')
runica(y[:8],1,2); R=[]
for s in (1,2):
    t=time.time(); W,n=runica(y,s); R.append(W); print('port',n,time.time()-t,flush=True)
S=2*np.linalg.inv(sl.sqrtm(np.cov(y)).real); t=time.time()
W,n=infomax((S@y).T,extended=True,l_rate=.00065/np.log(55),block=45,w_change=1e-7,anneal_step=.98,max_iter=512,random_state=1,return_n_iter=True,verbose=False,use_bias=False); R.append(W@S);print('mne',n,time.time()-t)
W,n=infomax((S@y).T,extended=True,l_rate=.00065/np.log(55),block=45,w_change=1e-7,anneal_step=.98,max_iter=512,random_state=2,return_n_iter=True,verbose=False); R.append(W@S);print('mne bias',n)
for a,b in ((0,1),(0,2),(2,3)):
    c=abs(np.corrcoef(R[a]@y,R[b]@y)[:55,55:]).max(1); print(a,b,np.round(np.percentile(c,[5,25,50,75]),3))
E
(timeout 400 python -I $TMPDIR/raw.py 2>&1 | tail -4) & timeout 300 python $TMPDIR/ic2.py; wait; ls $TMPDIR/raw | wc -l; sed -n '/bias/p' /dev/null; date -u
```

```
port 233 6.192392349243164
port 232 6.1826395988464355
Use rng= instead of random_state= in new code
mne 512 59.35473108291626
Use rng= instead of random_state= in new code
mne bias 233
0 1 [0.986 0.994 0.997 0.999]
0 2 [0.985 0.994 0.997 0.999]
2 3 [0.997 0.999 0.999 1.   ]
sch_138 34693200 12.925864696502686
sch_140 33837600 12.165385484695435
sch_333 33175200 10.362870216369629
total 230.96947193145752
61
Sun Dec 27 07:58:17 UTC 2026
```

**Agent calls Bash**

```bash
cat > entries/racz-2025/ei_slopes.py <<'E'
"""Time-resolved spectral slopes of resting EEG, after Racz et al. (2025), from Zenodo 14808296.

Where the parameters come from. "Claims (P)", "(I)" and so on are the shared methods at the top of
claims/racz-2025.yaml, which cite the paper and its code. "Code" is
github.com/samuelracz/schizophrenia_EI_variability at CODE_COMMIT.

- Participants and epochs: miscellaneous/fnames_times_ec.mat of the code (claims S).
- 55 channels, 256 Hz, 0.5 to 100 Hz Butterworth, notches, extended Infomax ICA, MARA, common average:
  claims (P). Filter order is open, so `preprocess` takes it: reading (a) is butter(4) run forward and
  backward, reading (b) is butter(2) run forward and backward (order 4 in total).
- IRASA and the slope fits: claims (I), from amri_sig_fractal.m, amri_sig_filtfft.m, amri_sig_plawfit.m.
- Networks: claims (N), from func_map_to_RSN.m.
- Resampling filter to 256 Hz, FIR notch length and edge padding: the defaults of EEGLAB's pop_resample
  (Kaiser FIR, cutoff 0.9 and transition 0.2 of the new Nyquist limit) and pop_eegfiltnew (Hamming FIR,
  order 3.3 / transition width), the functions script_00_preproc_ec_mara.m calls.
- Infomax constants: the defaults of EEGLAB's runica (learning rate 0.00065/log(channels), block
  5*log(frames), annealing 0.98 above 60 degrees, stop at 1e-7, at most 512 steps).
- MARA: features and linear discriminant written after MARA.m at MARA_COMMIT, trained on the plugin's own
  files fv_training_MARA.mat and inv_matrix_icbm152.mat, which are read from its repository. The curve
  fit uses SciPy's least squares in place of MATLAB's lsqcurvefit.
"""

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import concurrent.futures as cf
import hashlib
import io
import re
import struct
import time
import zipfile
import zlib
from fractions import Fraction
from functools import lru_cache

import fsspec
import numba as nb
import numpy as np
import pandas as pd
import scipy.fft as sfft
import scipy.io as sio
import scipy.linalg as sl
import scipy.sparse as sp
import scipy.stats as ss
from scipy.optimize import least_squares
from scipy.signal import butter, detrend, firwin, resample_poly, sosfiltfilt, upfirdn, welch
from statsmodels.stats.diagnostic import lilliefors

RECORD = "14808296"
BASE = f"https://zenodo.org/api/records/{RECORD}/files/"
CODE_COMMIT = "c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e"
CODE = f"https://raw.githubusercontent.com/samuelracz/schizophrenia_EI_variability/{CODE_COMMIT}/"
MARA_COMMIT = "24e36719362bf24c7bb09f063bbca7523fb5f404"
MARA_URL = f"https://raw.githubusercontent.com/irenne/MARA/{MARA_COMMIT}/"

CH = (
    "FP1 FPZ FP2 AF3 AF4 F7 F5 F3 FZ F4 F6 F8 FT7 FC5 FC3 FC1 FC2 FC4 FC6 FT8 T7 C5 C3 C1 CZ C2 C4 C6 T8 "
    "CP5 CP3 CP1 CPZ CP2 CP4 CP6 P7 P5 P3 P1 PZ P2 P4 P6 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 O1 OZ O2"
).split()
RSN = {
    "VN": "P7 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 O1 OZ O2",
    "SM": "C5 C3 C1 CZ C2 C4 C6 CP1 CPZ CP2",
    "DA": "CP3 CP4 P5 P3 P1 PZ P2 P4 P6",
    "VAL": "F7 F8 FT7 FC5 FC1 FC2 FC6 FT8 T7 T8 CP5 CP6",
    "FP": "F5 F3 F4 F6 FC3 FC4",
    "DMN": "FP1 FPZ FP2 AF3 AF4 FZ",
}
RSN = {k: [CH.index(c) for c in v.split()] for k, v in RSN.items()}
BANDS = {"lo": (1, 4), "hi": (20, 45), "bb": (1, 45)}
HSET = np.round(np.arange(1.1, 2.61, 0.1), 1)
FS, NW, WIN, STEP = 256, 12, 2048, 512


# ---------------------------------------------------------------- reading
def _retry(fn, n=8):
    for k in range(n):
        try:
            return fn()
        except Exception as e:  # Zenodo answers 429 when asked too often
            err = e
            time.sleep(5 * (k + 1))
    raise err


def fetch(url):
    return _retry(lambda: fsspec.filesystem("https").cat_file(url))


def md5(b):
    return hashlib.md5(b).hexdigest()


def read_tables():
    """The deposited workbook: dict of sheets, and its MD5."""
    b = fetch(BASE + "schizophrenia_EI_dynamics_table.xlsx/content")
    return pd.read_excel(io.BytesIO(b), sheet_name=None), md5(b)


class Archive:
    """The zip of raw Curry recordings, read in place. A recording is one ranged request (small ranges run
    into Zenodo's rate limit), checked against the CRC-32 the zip stores for it."""

    url = BASE + "sch_resting_64ch_ec.zip/content"

    def __init__(self):
        z = _retry(lambda: zipfile.ZipFile(fsspec.filesystem("https").open(self.url, block_size=2**20)))
        self.info = {i.filename.split("/")[-1]: i for i in z.infolist() if not i.is_dir()}
        self.ids = sorted(k[:7] for k in self.info if k.endswith("_ec.dat"))

    def member(self, name):
        zi = self.info[name]
        end = zi.header_offset + 1000 + zi.compress_size
        b = _retry(lambda: fsspec.filesystem("https").cat_file(self.url, start=zi.header_offset, end=end))
        n, x = struct.unpack("<HH", b[26:30])
        d = zlib.decompress(b[30 + n + x : 30 + n + x + zi.compress_size], -15)
        assert zlib.crc32(d) == zi.CRC, name
        return d

    def header(self, pid):
        p = self.member(f"{pid}_ec.dap").decode("utf-8-sig")
        r = self.member(f"{pid}_ec.rs3").decode("utf-8-sig")
        g = lambda k: re.search(rf"{k}\s*=\s*(\S+)", p)[1]
        return {
            "n_samples": int(g("NumSamples")), "n_channels": int(g("NumChannels")), "fs": int(g("SampleFreqHz")),
            "format": g("DataFormat"), "order": g("DataSampOrder"), "unit": g("DataUnit"),
            "start": "{}-{:0>2}-{:0>2} {:0>2}:{:0>2}".format(*[g("Start" + k) for k in ("Year", "Month", "Day", "Hour", "Min")]),
            "labels": re.search(r"LABELS START_LIST.*?\n(.*?)LABELS END_LIST", r, re.S)[1].split(),
        }  # fmt: skip

    def epoch(self, pid, start, stop, header):
        """The 55 analyzed channels from start to stop (s), in microvolts, channels x samples."""
        x = np.frombuffer(self.member(f"{pid}_ec.dat"), "<f4").reshape(-1, header["n_channels"])
        ix = [header["labels"].index(c) for c in CH]
        return x[start * header["fs"] : stop * header["fs"], ix].T.astype(float)


def read_epoch_list():
    m = sio.loadmat(io.BytesIO(fetch(CODE + "miscellaneous/fnames_times_ec.mat")), squeeze_me=True)["fnames_ec"]
    return {str(x["name"])[:7]: (int(x["start"]), int(x["stop"])) for x in m}


def read_author_edf(pid):
    """The authors' preprocessed epoch: 55 channels x 7680 samples at 256 Hz."""
    b = fetch(CODE + f"data_ec_mara_avg_256Hz/{pid}_ec_30s.edf")
    hl, nr, ns = int(b[184:192]), int(b[236:244]), int(b[252:256])
    h, p, F = b[256:hl], 0, []
    for w in (16, 80, 8, 8, 8, 8, 8, 80, 8, 32):
        F.append([h[p + i * w : p + (i + 1) * w].decode("latin1").strip() for i in range(ns)])
        p += w * ns
    assert F[0][:55] == CH
    pmin, pmax, dmin, dmax = (np.array(F[i][:55], float)[:, None] for i in (3, 4, 5, 6))
    o = np.r_[0, np.cumsum(np.array(F[8], int))]
    raw = np.frombuffer(b[hl:], "<i2").reshape(nr, -1)
    X = np.stack([raw[:, o[i] : o[i + 1]].ravel() for i in range(55)]).astype(float)
    return ((X - dmin) * (pmax - pmin) / (dmax - dmin) + pmin)[:, :7680]


# ---------------------------------------------------------------- preprocessing
def _pad_fir(x, b, up=1, down=1):
    """Zero-phase FIR (optionally resampling) with the first and last sample repeated at the edges, as in
    EEGLAB's firfilt and pop_resample."""
    half = (len(b) - 1) // 2  # at the upsampled rate
    n = int(np.ceil(half / up / down)) * down
    y = np.concatenate([np.repeat(x[:, :1], n, 1), x, np.repeat(x[:, -1:], n, 1)], 1)
    y = upfirdn(b, y, up, 1, axis=1)[:, half:]
    y = y[:, n * up :: down]
    return y[:, : int(np.ceil(x.shape[1] * up / down))]


@lru_cache(None)
def _resample_fir(up, down):
    nyq = 1 / max(up, down)
    df, dev = 0.2 * nyq, 0.002
    m = int(np.ceil((-20 * np.log10(dev) - 7.95) / (2.285 * df * np.pi) / 2) * 2)
    return up * firwin(m + 1, 0.9 * nyq, window=("kaiser", 5.65326))


@lru_cache(None)
def _notch_fir(lo, hi, fs):
    df = (hi - lo) / 2  # transition width, capped at half the stop band
    m = int(np.ceil(3.3 / (df / fs) / 2) * 2)
    return firwin(m + 1, [lo + df / 2, hi - df / 2], window="hamming", pass_zero="bandstop", fs=fs)


def filter_epoch(x, reading="a"):
    """1000 Hz epoch to the filtered 256 Hz epoch that goes into the ICA (claims P)."""
    y = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    n = {"a": 4, "b": 2}[reading]
    y = sosfiltfilt(butter(n, [0.5, 100], "band", fs=FS, output="sos"), y, axis=1, padlen=3 * 2 * n)
    for f in (50, 100):  # the 150 Hz notch lies above the Nyquist limit
        y = _pad_fir(y, _notch_fir(f - 0.5, f + 0.5, FS))
    return y


@nb.njit(nogil=True)
def _infomax(X, seed, lrate, block, nochange, maxsteps, annealdeg, anneal, pdfsize):
    np.random.seed(seed)
    T, n = X.shape
    lr0 = lrate
    while True:
        W, bias, signs = np.eye(n), np.zeros(n), np.ones(n)
        signs[0] = -1.0
        oldk, oldsigns, oldW, olddelta = np.zeros(n), np.zeros(n), W.copy(), np.zeros(n * n)
        ext, cnt, blockno, oldchange, blow, step = 1, 0, 1, 0.0, False, 0
        BI = np.eye(n) * block
        while step < maxsteps:
            perm = np.random.permutation(T)
            for t in range(0, T - block + 1, block):
                B = np.empty((block, n))
                for i in range(block):
                    B[i] = X[perm[t + i]]
                u = B @ W.T + bias
                y = np.tanh(u)
                W = W + lrate * ((BI - (signs * y).T @ u - u.T @ u) @ W)
                for j in range(n):
                    bias[j] -= lrate * 2.0 * y[:, j].sum()
                if not np.abs(W).max() < 1e8:
                    blow = True
                    break
                if blockno % ext == 0:  # which components are sub-Gaussian
                    R = np.empty((pdfsize, n))
                    for i in range(pdfsize):
                        R[i] = X[np.random.randint(0, T)]
                    P = R @ W.T
                    m2, m4 = np.zeros(n), np.zeros(n)
                    for i in range(pdfsize):
                        for j in range(n):
                            q = P[i, j] * P[i, j]
                            m2[j] += q
                            m4[j] += q * q
                    oldk = 0.5 * oldk + 0.5 * ((m4 / pdfsize) / (m2 / pdfsize) ** 2 - 3.0)
                    signs = np.where(oldk + 0.02 >= 0, 1.0, -1.0)
                    cnt = cnt + 1 if (signs == oldsigns).all() else 0
                    oldsigns = signs.copy()
                    if cnt >= 25:
                        ext, cnt = ext * 2, 0
                blockno += 1
            if blow:
                break
            d = (W - oldW).ravel()
            change = (d * d).sum()
            oldW = W.copy()
            step += 1
            ang = 0.0
            if step > 2:
                c = (d * olddelta).sum() / np.sqrt(change * oldchange)
                ang = np.arccos(max(-1.0, min(1.0, c))) * 180 / np.pi
            if ang > annealdeg:
                lrate *= anneal
                olddelta, oldchange = d, change
            elif step == 1:
                olddelta, oldchange = d, change
            if step > 2 and change < nochange:
                break
            elif change > 1e9:
                lrate *= 0.8
        if not blow:
            return W, step
        lr0 *= 0.8
        lrate = lr0


def runica(y, seed):
    """Extended Infomax. Returns the unmixing matrix (weights x sphere) and the number of steps."""
    n, T = y.shape
    d = y - y.mean(1, keepdims=True)
    S = 2 * np.linalg.inv(sl.sqrtm(np.cov(d)).real)
    block = int(np.ceil(min(5 * np.log(T), 0.3 * T)))
    W, steps = _infomax(np.ascontiguousarray((S @ d).T), seed % 2**32, 0.00065 / np.log(n), block, 1e-7, 512, 60.0, 0.98, min(6000, T))
    return W @ S, steps


class Mara:
    """MARA's six features and its linear discriminant (Winkler et al. 2011; MARA.m)."""

    def __init__(self, train_bytes, inv_bytes):
        fv = sio.loadmat(io.BytesIO(train_bytes), squeeze_me=True)["fv_tr"]
        fv = {k: fv[k].item() for k in ("x", "labels", "pattern", "clab")}
        inv = sio.loadmat(io.BytesIO(inv_bytes), squeeze_me=True)
        tr = {str(c).upper(): i for i, c in enumerate(fv["clab"])}
        self.common = sorted(set(CH) & set(tr))
        self.i_te = [CH.index(c) for c in self.common]
        i_tr = [tr[c] for c in self.common]
        Lc = [str(c) for c in inv["clab"]]
        names = [str(fv["clab"][i]) for i in i_tr]
        self.sel = [k for k, c in enumerate(names) if c in Lc]
        L = np.asarray(inv["L"], float)  # channels x voxels x 3
        n, N, _ = L.shape
        A = L - L.mean(0)
        G = np.einsum("ivd,jvd->ij", A, A)
        Ti = np.linalg.pinv(G)
        Wv = np.einsum("ivd,ij,jve->vde", A, Ti, A)  # sLORETA weights, one 3 x 3 block per voxel
        ev, U = np.linalg.eigh(Wv)
        Wv = np.einsum("vij,vj,vkj->vik", U, ev**-0.5, U)
        F = L[[Lc.index(names[k]) for k in self.sel]]
        H = np.eye(len(F)) - 1 / len(F)
        LW = np.einsum("ivd,vde->ive", np.einsum("ij,jvd->ivd", H, F), Wv).reshape(len(F), -1)
        d, U = np.linalg.eigh(LW @ LW.T)
        di = np.where(d < 1e-10, 0, 1 / (d + 100))
        self.M = LW.T @ (U * di) @ U.T @ H
        P = np.asarray(fv["pattern"], float)[i_tr]
        X = np.asarray(fv["x"], float).copy()
        X[:2] = self._spatial(P)
        lab = np.asarray(fv["labels"])
        lab = lab[0] if lab.ndim == 2 else lab  # 1 where the training component is an artifact is row 2; row 1 is neural
        g0, g1 = X[:, lab == 0], X[:, lab == 1]
        S = ((g0.shape[1] - 1) * np.cov(g0) + (g1.shape[1] - 1) * np.cov(g1)) / (X.shape[1] - 2)
        self.w = np.linalg.solve(S, g0.mean(1) - g1.mean(1))
        self.b = -self.w @ (g0.mean(1) + g1.mean(1)) / 2
        self.train_error = np.mean((self.w @ X + self.b > 0) != (lab == 0))

    def _spatial(self, P):
        P = P / P.std(0, ddof=1)
        return np.stack([np.log(np.sqrt(((self.M @ P[self.sel]) ** 2).sum(0))), np.log(P.max(0) - P.min(0))])

    @staticmethod
    def _temporal(s, fs=128):
        """s: components x samples at 128 Hz, unit variance."""
        fr, px = welch(s, fs, window="boxcar", nperseg=fs, noverlap=fs // 2, nfft=fs, detrend=False)
        px = 10 * np.log10(px * fs / 2)
        f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
        out = np.empty((4, len(s)))
        for i, q in enumerate(px):
            a, b = 5 + np.argmin(q[5:14]), 33 + np.argmin(q[33:40])
            x = np.array([2, 3, a, a - 1, b, b + 1])
            r = least_squares(lambda p: f(p, x) - q[x], [4, -2, 54], method="trf")
            sk = abs(ss.skew(s[i, fs - 1 : 16 * fs]))
            out[:, i] = np.log(sk), r.x[1], q[8:14].mean(), np.log(((f(r.x, np.arange(8, 16)) - q[8:16]) ** 2).sum())
        return out

    def artifacts(self, unmix, y):
        A = np.linalg.pinv(unmix)
        s = unmix @ y[:, ::2]
        s = s / s.std(1, ddof=1, keepdims=True)
        X = np.vstack([self._spatial(A[self.i_te]), self._temporal(s)])
        return self.w @ X + self.b > 0


def clean(y, seed, mara):
    """ICA, MARA, common average. Returns the clean epoch, the number of removed components, ICA steps."""
    W, steps = runica(y, seed)
    bad = mara.artifacts(W, y)
    A = np.linalg.pinv(W)
    z = y - A[:, bad] @ (W[bad] @ y)
    return z - z.mean(0), int(bad.sum()), steps


# ---------------------------------------------------------------- IRASA and slopes
def _lowpass(x, fs, hc, trans=0.15):
    n = x.shape[0]
    nfft = 2 ** int(np.ceil(np.log2(n)))
    d = detrend(x, axis=0)
    ih, ip = int(np.floor(hc * nfft / fs + 0.5)), int(np.floor(hc * (1 + trans) * nfft / fs + 0.5))
    H = np.ones(nfft // 2 + 1)
    H[ih : ip + 1] = 0.5 * (1 + np.sin(np.pi / 2 + np.linspace(0, np.pi, ip - ih + 1)))
    H[ip:] = 0
    return sfft.irfft(sfft.rfft(d, nfft, axis=0) * H[:, None], nfft, axis=0)[:n] + (x - d)


@lru_cache(None)
def _resample_op(n, u, d):
    """MATLAB's resample(x, u, d) followed by a periodic Hann taper and the amplitude scaling, as a matrix."""
    M = resample_poly(np.eye(n), u, d, axis=0, window=("kaiser", 5.0)) if u != d else np.eye(n)
    m = len(M)
    M[abs(M) < 1e-12] = 0
    return sp.csr_matrix(M * (0.5 * (1 - np.cos(2 * np.pi * np.arange(m) / m)))[:, None] * 2 / m).astype(np.float32)


def irasa(w, fs=FS, hset=HSET, keep=(1, 45), nsub=15, chunk=11):
    """w: samples x series. Returns frequency, mixed spectrum and fractal spectrum (frequency x series)."""
    w = detrend(np.asarray(w, float), axis=0)
    N, ns = w.shape
    nd = 2 ** int(np.floor(np.log2(N * 0.9)))
    L = (N - nd) // (nsub - 1)
    nfft = 2 ** int(np.ceil(np.log2(np.ceil(hset[-1]) * nd)))
    f = np.arange(nfft // 2 + 1) * fs / nfft
    k = np.flatnonzero((f >= keep[0]) & (f <= keep[1]))
    s = slice(k[0], k[-1] + 1)
    wl = _lowpass(w, fs, fs / (2 * np.ceil(hset[-1])))
    ix = np.arange(nd)[:, None] + L * np.arange(nsub)[None]
    q = [Fraction(float(h)).limit_denominator(100) for h in hset]
    mix, frac = np.empty((len(k), ns)), np.empty((len(k), ns))

    def power(op, X, m):
        p = sfft.rfft((op @ X).T, nfft, axis=1)[:, s]
        return (p.real**2 + p.imag**2).reshape(nsub, m, -1).mean(0)

    for c in range(0, ns, chunk):
        A, B = (v[:, c : c + chunk][ix].astype(np.float32) for v in (w, wl))
        m = A.shape[2]
        A, B = A.reshape(nd, -1), B.reshape(nd, -1)
        mix[:, c : c + m] = power(_resample_op(nd, 1, 1), A, m).T
        S = [np.sqrt(power(_resample_op(nd, r.numerator, r.denominator), A, m) * power(_resample_op(nd, r.denominator, r.numerator), B, m)) for r in q]
        frac[:, c : c + m] = np.median(S, 0).T
    return f[k], mix, frac


def slope(f, P, band, interp=True):
    """Minus the slope of log power on log frequency; interp first puts the points evenly in log frequency."""
    k = (f >= band[0]) & (f <= band[1])
    x, y = np.log10(f[k]), np.log10(P[k])
    if interp:
        x2 = np.linspace(x[0], x[-1], len(x))
        i = np.clip(np.searchsorted(x, x2, side="right") - 1, 0, len(x) - 2)
        g = ((x2 - x[i]) / (x[i + 1] - x[i]))[:, None]
        x, y = x2, y[i] * (1 - g) + y[i + 1] * g
    xc = x - x.mean()
    return -(xc @ y) / (xc @ xc)


def window_slopes(eeg):
    """eeg: 55 x 7680. Slopes (channel x 12 windows) per range, and the window-averaged fractal spectra."""
    W = np.stack([eeg[:, s * STEP : s * STEP + WIN] for s in range(NW)], 1).reshape(-1, WIN).T
    f, _, fr = irasa(W)
    out = {b: slope(f, fr, r).reshape(-1, NW) for b, r in BANDS.items()}
    out.update({b + "_noint": slope(f, fr, r, False).reshape(-1, NW) for b, r in BANDS.items()})
    out["f"], out["frac"] = f, fr.reshape(len(f), -1, NW).mean(2)
    return out


# ---------------------------------------------------------------- statistics
def pool_map(fn, args, workers=4):
    with cf.ProcessPoolExecutor(workers) as e:
        return list(e.map(fn, *zip(*args)))


def not_normal(x):
    return lilliefors(x, pvalmethod="table")[1] < 0.05


def group_test(h, s, force=None):
    """Claims (G). Returns test, HC centre, SZ centre, statistic, two-sided p. Positive: HC above SZ."""
    if force == "MWU" or (force is None and (not_normal(h) or not_normal(s))):
        r = ss.mannwhitneyu(h, s, method="asymptotic")
        z = np.sign(r.statistic - len(h) * len(s) / 2) * ss.norm.isf(r.pvalue / 2)
        return "MWU", np.median(h), np.median(s), z, r.pvalue
    r = ss.ttest_ind(h, s)
    return "t", h.mean(), s.mean(), r.statistic, r.pvalue


def paired_test(lo, hi):
    """Criterion of fig3-bimodality-hc. Returns test, centre of lo, centre of hi, p."""
    if not_normal(lo) or not_normal(hi):
        return "W", np.median(lo), np.median(hi), ss.wilcoxon(lo, hi, method="asymptotic", correction=False).pvalue
    return "t", lo.mean(), hi.mean(), ss.ttest_rel(lo, hi).pvalue


def fdr(p):
    """Benjamini-Hochberg adjusted p-values (claims F, the Methods)."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    r = np.empty(len(p))
    r[o] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return r


def fdr_code(p):
    """The code's rule (func_pairwise_FDR.m): stop at the first ordered p*N/rank of 0.05 or more."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    ok = np.cumprod(p[o] * len(p) / np.arange(1, len(p) + 1) < 0.05).astype(bool)
    r = np.zeros(len(p), bool)
    r[o] = ok
    return r


def network_measure(slopes, stat):
    """slopes: participants x 55 x 12. Mean over a network's channels per window, then mean or SD in time."""
    v = np.stack([slopes[:, ix].mean(1) for ix in RSN.values()], 1)
    return v.mean(2) if stat == "mean" else v.std(2, ddof=1)
E
cat > $TMPDIR/pp.py <<'E'
import os,sys
T=os.environ['TMPDIR']; sys.path.insert(0,'entries/racz-2025')
from ei_slopes import *
import pickle
ids=sorted(f[:7] for f in os.listdir(T+'/raw')); lab=None
def rawep(i):
    x=np.load(f'{T}/raw/{i}.npy').astype(float); return x[[L.index(c) for c in CH]]
L=[l for l in "FP1 FPZ FP2 AF3 AF4 F7 F5 F3 F1 FZ F2 F4 F6 F8 FT7 FC5 FC3 FC1 FCZ FC2 FC4 FC6 FT8 T7 C5 C3 C1 CZ C2 C4 C6 T8 M1 TP7 CP5 CP3 CP1 CPZ CP2 CP4 CP6 TP8 M2 P7 P5 P3 P1 PZ P2 P4 P6 P8 PO7 PO5 PO3 POZ PO4 PO6 PO8 CB1 O1 OZ O2 CB2".split()]
def mk(): return Mara(open(T+'/code/fv_training_MARA.mat','rb').read(),open(T+'/code/inv_matrix_icbm152.mat','rb').read())
def r2(Y,X):
    X=X-X.mean(1,keepdims=True);Y=Y-Y.mean(1,keepdims=True); B=np.linalg.lstsq(X.T,Y.T,rcond=None)[0]; return 1-((Y.T-X.T@B)**2).sum()/(Y**2).sum()
def one(i):
    A=pickle.load(open(T+'/auth.pkl','rb')); 
    import ir; a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; s=np.linalg.svd(a,compute_uv=False); rank=int((s>1e-3*s[0]).sum())
    x=rawep(i); o=[i,55-rank]; m=mk()
    for r in 'ab':
        y=filter_epoch(x,r); o.append(r2(a,y))
        t=time.time(); z,n,st=clean(y,1,m); o+= [n,st,round(time.time()-t,1)]
    return o
if __name__=='__main__':
    t=time.time(); m=mk(); print('mara',time.time()-t,m.train_error,len(m.common),len(m.sel),m.w,flush=True); runica(rawep(ids[0])[:6,:3000],1)
    for r in pool_map(one,[(i,) for i in ids[::5]]): print(*r,flush=True)
    print(time.time()-t)
E
. $TMPDIR/ve/bin/activate; timeout 300 python $TMPDIR/pp.py
```

```
mara 0.36168456077575684 0.08604651162790698 49 49 [ 2.07173709  7.2180533   1.48477351  0.34847032 -0.28379501 -0.68531261]
entries/racz-2025/ei_slopes.py:324: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:324: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:324: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
entries/racz-2025/ei_slopes.py:324: RuntimeWarning: overflow encountered in power
  f = lambda p, x: np.exp(p[0]) / x ** np.exp(p[1]) - p[2]
sch_002 22 0.8036162967270926 12 234 15.8 0.8155722245958341 12 230 11.7
sch_007 27 0.6103984394724002 20 512 33.5 0.6312905157817297 21 289 13.4
sch_016 24 0.5075397994008537 18 443 12.6 0.5792840251085302 18 494 12.7
sch_026 28 0.7496719789638773 14 244 15.7 0.7654449203131175 16 282 23.9
sch_033 42 0.9013434310364835 28 334 34.3 0.9165127454832269 37 325 24.0
sch_040 24 0.699174902783634 18 255 11.3 0.7277407594696459 16 367 48.7
sch_101 31 0.31072353053312074 32 249 20.5 0.35145733758312603 29 241 21.5
sch_106 31 0.5157324987988239 25 231 8.3 0.543183356130654 24 233 9.8
sch_113 29 0.7631144754953094 21 246 15.4 0.7797785440378567 17 274 15.7
sch_120 41 0.5735981606206044 44 256 13.6 0.6012193483276359 45 243 16.5
sch_125 35 0.7057584827122004 33 305 19.0 0.7303345232776639 31 378 16.7
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/al.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from pp import *; import ir
from scipy.signal import butter,sosfiltfilt
def bp(x,lo,hi): return sosfiltfilt(butter(4,[lo,hi],'band',fs=256,output='sos'),x,axis=1)
def g(i):
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; x=filter_epoch(rawep(i),'b'); o=[i]
    s=slice(512,-512)
    for lo,hi in ((.5,1),(1,4),(4,12),(12,30),(30,45),(55,90)): o.append(round(r2(bp(a,lo,hi)[:,s],bp(x,lo,hi)[:,s]),3))
    A,X=bp(a,4,30),bp(x,4,30); best=[]
    for l in range(-6,7):
        best.append((round(r2(A[:,300:-300],X[:,300+l:X.shape[1]-300+l]),4),l))
    o.append(max(best)); return o
if __name__=='__main__':
    for r in pool_map(g,[(i,) for i in ids[::7]]): print(*r)
E
timeout 100 python $TMPDIR/al.py
```

```
sch_002 1.0 1.0 1.0 0.998 0.997 0.995 (np.float64(0.9992), 0)
sch_009 1.0 1.0 1.0 0.999 0.997 0.994 (np.float64(0.9988), 0)
sch_023 1.0 1.0 1.0 0.997 0.997 0.995 (np.float64(0.9986), 0)
sch_034 1.0 1.0 1.0 0.99 0.994 0.992 (np.float64(0.9957), 0)
sch_046 1.0 1.0 1.0 0.999 0.999 0.996 (np.float64(0.9997), 0)
sch_106 1.0 1.0 1.0 0.998 0.999 0.997 (np.float64(0.999), 0)
sch_116 1.0 1.0 1.0 0.998 0.997 0.992 (np.float64(0.9993), 0)
sch_124 1.0 1.0 1.0 0.993 0.996 0.994 (np.float64(0.9971), 0)
sch_136 1.0 1.0 1.0 0.997 0.995 0.992 (np.float64(0.9993), 0)
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/tf.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from pp import *; import ir
from scipy.signal import butter,sosfiltfilt,welch,sosfreqz
def bp(x,lo,hi): return sosfiltfilt(butter(4,[lo,hi],'band',fs=256,output='sos'),x,axis=1)
def g(i):
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; s=np.linalg.svd(a,compute_uv=False); rank=int((s>1e-3*s[0]).sum())
    y=_y=__import__('ei_slopes')._pad_fir(rawep(i),__import__('ei_slopes')._resample_fir(32,125),32,125); y=y-y.mean(1,keepdims=True)
    X=bp(y,2,40)[:,300:-300]; A=bp(a,2,40)[:,300:-300]; B=np.linalg.lstsq(X.T,A.T,rcond=None)[0]
    p=B.T@y
    f,P=welch(p,256,nperseg=2560,detrend='linear'); f,Q=welch(a,256,nperseg=2560,detrend='linear'); return 55-rank,Q.sum(0)/P.sum(0)
if __name__=='__main__':
    R=pool_map(g,[(i,) for i in ids]); n=np.array([r[0] for r in R]); print('removed',n.mean(),n.std(ddof=1),'HC',n[30:].mean(),n[30:].std(ddof=1),'SZ',n[:30].mean(),n[:30].std(ddof=1),ss.ttest_ind(n[30:],n[:30]))
    H=np.median([r[1] for r in R],0); f=np.arange(1281)/10
    ha=abs(sosfreqz(butter(4,[.5,100],'band',fs=256,output='sos'),f,fs=256)[1])**4; hb=abs(sosfreqz(butter(2,[.5,100],'band',fs=256,output='sos'),f,fs=256)[1])**4
    for q in (.1,.2,.3,.4,.5,.6,.7,.8,1,1.5,2,5,10,20,30,40,45,47,48,48.5,49,49.3,49.5,49.7,50,50.3,50.5,51,52,53,55,60,70,80,90,95,98,99,99.5,100,101,105,110,120): 
        k=int(round(q*10)); print(q,'auth %.3g  a %.3g  b %.3g'%(H[k],ha[k],hb[k]))
E
timeout 100 python $TMPDIR/tf.py
```

```
removed 27.59016393442623 7.664587506144362 HC 26.677419354838708 8.105089334379947 SZ 28.533333333333335 7.195464727429227 TtestResult(statistic=np.float64(-0.9446164051789074), pvalue=np.float64(0.3487071875930709), df=np.float64(59.0))
0.1 auth 0.799  a 6.33e-12  b 2.51e-06
0.2 auth 0.952  a 4.16e-07  b 0.000614
0.3 auth 0.99  a 0.000267  b 0.013
0.4 auth 0.994  a 0.0204  b 0.0841
0.5 auth 0.998  a 0.25  b 0.25
0.6 auth 1  a 0.66  b 0.456
0.7 auth 1  a 0.879  b 0.632
0.8 auth 1.01  a 0.956  b 0.755
1 auth 1  a 0.993  b 0.889
1.5 auth 1.01  a 1  b 0.977
2 auth 1.01  a 1  b 0.993
5 auth 1.01  a 1  b 1
10 auth 1  a 1  b 1
20 auth 1.01  a 1  b 1
30 auth 1.02  a 1  b 1
40 auth 0.992  a 1  b 0.998
45 auth 1.02  a 1  b 0.996
47 auth 1.02  a 1  b 0.995
48 auth 0.752  a 1  b 0.994
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/fir.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from pp import *; import ir, ei_slopes as E
def fir(x,hp=True,order='script'):
    if hp:
        m=int(np.ceil(3.3/(.5/1000)/2)*2); b=firwin(m+1,.25,window='hamming',pass_zero=False,fs=1000); x=E._pad_fir(x,b)
    y=E._pad_fir(x,E._resample_fir(32,125),32,125)
    for f in (50,100): y=E._pad_fir(y,E._notch_fir(f-.5,f+.5,256))
    m=int(np.ceil(3.3/(25/256)/2)*2); return E._pad_fir(y,firwin(m+1,112.5,window='hamming',fs=256))
def g(i):
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; s=np.linalg.svd(a,compute_uv=False)
    lg=np.log(s[:-1]/np.maximum(s[1:],1e-12)); lg[s[1:]<1e-6]=0; k=int(np.argmax(lg[3:54]))+4
    x=rawep(i); return i,55-k,int((s<=1e-3*s[0]).sum()),np.round(s[k-1:k+1],3).tolist(),*[round(r2(a,y),4) for y in (filter_epoch(x,'a'),filter_epoch(x,'b'),fir(x),fir(x,False))]
if __name__=='__main__':
    R=pool_map(g,[(i,) for i in ids]); n=np.array([r[1] for r in R])
    print('removed',n.mean(),n.std(ddof=1),'HC',n[30:].mean(),n[30:].std(ddof=1),'SZ',n[:30].mean(),n[:30].std(ddof=1),ss.ttest_ind(n[30:],n[:30]))
    for r in R[::4]: print(*r)
    print(np.percentile([r[4:] for r in R],[0,50,100],axis=0))
E
timeout 100 python $TMPDIR/fir.py
```

```
Exit code 124
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
s=s.replace("    y = upfirdn(b, y, up, 1, axis=1)[:, half:]\n","    y = upfirdn(b, y, up, 1, axis=1) if up > 1 else oaconvolve(y, b[None], axes=1)\n    y = y[:, half:]\n").replace("firwin, resample_poly","firwin, oaconvolve, resample_poly"); open(p,'w').write(s)
E
timeout 100 python $TMPDIR/fir.py; date -u
```

```
Sun Dec 27 08:08:30 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
import re
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
a=s.index("    y = upfirdn(b, y, up, 1"); b=s.index("    return y[:, : int(np.ceil(x.shape[1]")
s=s[:a]+"""    if up == down == 1:
        y = oaconvolve(y, b[None], axes=1)[:, half + n :]
    else:
        z = -(half + n * up) % down  # leading zeros put the first wanted sample on the output grid
        y = upfirdn(np.r_[np.zeros(z), b], y, up, down, axis=1)[:, (half + n * up + z) // down :]
"""+s[b:]
open(p,'w').write(s)
E
cat > $TMPDIR/chk.py <<'E'
import sys; sys.path.insert(0,'entries/racz-2025')
from ei_slopes import *; import ei_slopes as E
x=np.random.default_rng(0).standard_normal((2,30000)).cumsum(1); b=E._resample_fir(32,125)
t=time.time(); y=E._pad_fir(x,b,32,125); print(y.shape,time.time()-t)
half=(len(b)-1)//2; n=int(np.ceil(half/32/125))*125; p=np.concatenate([np.repeat(x[:,:1],n,1),x,np.repeat(x[:,-1:],n,1)],1)
r=upfirdn(b,p,32,1,axis=1)[:,half:][:,n*32::125][:,:7680]; print(abs(r-y).max())
q=np.sin(2*np.pi*10*np.arange(30000)/1000)[None]; print(abs(E._pad_fir(q,b,32,125)[0,500:-500]-np.sin(2*np.pi*10*np.arange(7680)/256)[500:-500]).max())
E
python $TMPDIR/chk.py; timeout 100 python $TMPDIR/fir.py
```

```
(2, 7680) 0.0012545585632324219
0.0
0.0003029799150000567
removed 27.59016393442623 7.664587506144362 HC 26.677419354838708 8.105089334379947 SZ 28.533333333333335 7.195464727429227 TtestResult(statistic=np.float64(-0.9446164051789074), pvalue=np.float64(0.3487071875930709), df=np.float64(59.0))
sch_002 22 22 [44.054, 0.028] 0.8036 0.8156 0.9002 0.9846
sch_006 32 32 [30.882, 0.012] 0.7713 0.7928 0.8851 0.9294
sch_013 32 32 [173.329, 0.108] 0.5436 0.6016 0.8805 0.9782
sch_021 24 24 [37.304, 0.033] 0.8068 0.8088 0.9262 0.9905
sch_027 19 19 [27.903, 0.017] 0.8098 0.8192 0.9046 0.9898
sch_033 42 42 [38.071, 0.006] 0.9013 0.9165 0.9722 0.9726
sch_039 31 31 [93.185, 0.049] 0.5406 0.5721 0.76 0.9833
sch_046 34 34 [51.99, 0.027] 0.7873 0.8045 0.9396 0.945
sch_103 26 26 [41.022, 0.043] 0.362 0.4237 0.7298 0.968
sch_107 18 18 [98.736, 0.047] 0.2564 0.3286 0.8005 0.9929
sch_113 29 29 [36.333, 0.011] 0.7631 0.7798 0.8871 0.9689
sch_118 26 26 [33.015, 0.032] 0.7068 0.7147 0.8428 0.9884
sch_123 31 31 [73.237, 0.035] 0.2526 0.3406 0.7862 0.9795
sch_127 21 21 [70.096, 0.028] 0.7121 0.7288 0.8717 0.9898
sch_136 29 29 [30.284, 0.009] 0.8565 0.8705 0.934 0.9779
sch_333 29 29 [40.754, 0.024] 0.6298 0.6658 0.8579 0.9652
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/full.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from fir import *
def h(i):
    ar=Archive(); hd=ar.header(i); s,e=read_epoch_list()[i]
    x=np.frombuffer(ar.member(i+'_ec.dat'),'<f4').reshape(-1,69)[:,[hd['labels'].index(c) for c in CH]].T.astype(float)
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; out=[i]
    m=6600; hp=firwin(m+1,.25,window='hamming',pass_zero=False,fs=1000); y=E._pad_fir(x,hp)[:,s*1000:e*1000]; out.append(('FIR hp full',r2(a,fir(y,False))))
    for n in (2,4): 
        y=sosfiltfilt(butter(n,.5,'high',fs=1000,output='sos'),x-x.mean(1,keepdims=True),axis=1)[:,s*1000:e*1000]; out.append((f'butter{n} hp full',r2(a,fir(y,False))))
    z=x-x.mean(1,keepdims=True); z=z[:,s*1000:e*1000]; out.append(('none',r2(a,fir(z,False)))); 
    d=detrend(z,axis=1); out.append(('detrend',r2(a,fir(d,False)))); return out
if __name__=='__main__':
    for r in pool_map(h,[(i,) for i in ('sch_021','sch_039','sch_103')],3): print(r)
E
cat > $TMPDIR/tc.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from fir import *
def c(i):
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; s=np.linalg.svd(a,compute_uv=False); n=int((s<=1e-3*s[0]).sum())
    y=fir(rawep(i),False); z,k,st=clean(y,1,mk()); return i,n,k,st
if __name__=='__main__':
    R=pool_map(c,[(i,) for i in ids[::4]],3); A=np.array([r[1:3] for r in R]); print(A.T.tolist(),A.mean(0),np.corrcoef(A.T)[0,1])
E
(timeout 150 python $TMPDIR/full.py) & (timeout 150 python -W ignore $TMPDIR/tc.py) & wait
```

```
['sch_021', ('FIR hp full', np.float64(0.9304740742826251)), ('butter2 hp full', np.float64(0.8468766802443843)), ('butter4 hp full', np.float64(0.8306865836588941)), ('none', np.float64(0.992442589345622)), ('detrend', np.float64(0.9828053658985783))]
['sch_039', ('FIR hp full', np.float64(0.7564655916467293)), ('butter2 hp full', np.float64(0.5779900026860751)), ('butter4 hp full', np.float64(0.5505123487442187)), ('none', np.float64(0.9861194998141357)), ('detrend', np.float64(0.9355628358436794))]
['sch_103', ('FIR hp full', np.float64(0.7193458012284151)), ('butter2 hp full', np.float64(0.4098634442376773)), ('butter4 hp full', np.float64(0.3541152184228392)), ('none', np.float64(0.9683672047272455)), ('detrend', np.float64(0.9881183915969001))]
[[22, 32, 32, 24, 19, 42, 31, 34, 26, 18, 29, 26, 31, 21, 29, 29], [28, 38, 25, 28, 24, 37, 30, 30, 27, 19, 31, 25, 32, 12, 44, 26]] [27.8125 28.5   ] 0.6448890605149982
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; lscpu | grep -E 'Model name|Thread|Core'; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
s=s.replace("""                W = W + lrate * ((BI - (signs * y).T @ u - u.T @ u) @ W)
""","""                W = W + lrate * ((BI - (signs * y + u).T @ u) @ W)
""")
s=s.replace("""                    R = np.empty((pdfsize, n))
                    for i in range(pdfsize):
                        R[i] = X[np.random.randint(0, T)]
                    P = R @ W.T
""","""                    for i in range(pdfsize):
                        R[i] = X4[np.random.randint(0, T)]
                    P = R @ W4(W)
""")
s=s.replace("P = R @ W4(W)","P = R @ np.ascontiguousarray(W.T).astype(np.float32)  # single precision is enough for a sign")
s=s.replace("    lr0 = lrate\n    while True:","    lr0, X4, R = lrate, X.astype(np.float32), np.empty((pdfsize, n), np.float32)\n    while True:")
s=s.replace("                    m2, m4 = np.zeros(n), np.zeros(n)\n                    for i in range(pdfsize):\n                        for j in range(n):\n                            q = P[i, j] * P[i, j]\n                            m2[j] += q\n                            m4[j] += q * q\n","                    m2, m4 = np.zeros(n), np.zeros(n)\n                    for i in range(pdfsize):\n                        q = P[i] * P[i]\n                        m2 += q\n                        m4 += q * q\n")
s=s.replace("""                B = np.empty((block, n))
                for i in range(block):
""","""                for i in range(block):
""").replace("        BI = np.eye(n) * block\n","        BI, B = np.eye(n) * block, np.empty((block, n))\n")
open(p,'w').write(s)
E
cat > $TMPDIR/sp.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from pp import *
def c(i):
    y=filter_epoch(rawep(i),'a'); t=time.time(); z,k,st=clean(y,1,M()); a=time.time(); window_slopes(z); return i,k,st,round(a-t,1),round(time.time()-a,1)
_m=None
def M():
    global _m
    _m=_m or mk(); return _m
if __name__=='__main__':
    t=time.time(); runica(np.random.randn(4,2000) if False else np.random.default_rng(0).standard_normal((4,2000)),1); print('jit',time.time()-t)
    print(c('sch_002'))
    t=time.time()
    for r in pool_map(c,[(i,) for i in ('sch_007','sch_016','sch_033','sch_040','sch_101','sch_106','sch_120','sch_131')],4): print(*r)
    print(time.time()-t)
E
timeout 200 python -W ignore $TMPDIR/sp.py
```

```
Model name:                              Intel(R) Xeon(R) 6975P-C
Thread(s) per core:                      2
Core(s) per socket:                      2
jit 7.859610557556152
('sch_002', 12, 234, 11.3, 5.2)
sch_007 20 512 41.3 6.0
sch_016 18 443 12.0 5.8
sch_033 28 334 40.3 6.1
sch_040 18 255 13.0 5.8
sch_101 32 249 23.2 6.3
sch_106 25 231 8.1 5.6
sch_120 44 256 15.1 3.9
sch_131 15 351 26.7 3.8
77.22041344642639
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/pf.py <<'E'
import os
for v in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[v]='1'
import numpy as np, numba as nb, time
@nb.njit
def gather(X,R,k):
    for r in range(k):
        for i in range(R.shape[0]): R[i]=X[np.random.randint(0,X.shape[0])]
@nb.njit
def gather2(X,R,k):
    T,n=X.shape
    for r in range(k):
        for i in range(R.shape[0]):
            t=int(np.random.random()*T)
            for j in range(n): R[i,j]=X[t,j]
@nb.njit
def gemm(R,W,k):
    for r in range(k): P=R@W
    return P
@nb.njit
def mom(P,k):
    n=P.shape[1]
    for r in range(k):
        m2=np.zeros(n);m4=np.zeros(n)
        for i in range(P.shape[0]):
            q=P[i]*P[i]; m2+=q; m4+=q*q
    return m2,m4
@nb.njit(fastmath=True)
def mom2(P,k):
    n=P.shape[1]
    for r in range(k):
        m2=np.zeros(n,np.float32);m4=np.zeros(n,np.float32)
        for i in range(P.shape[0]):
            for j in range(n):
                q=P[i,j]*P[i,j]; m2[j]+=q; m4[j]+=q*q
    return m2,m4
@nb.njit
def step(X,W,k,block):
    T,n=X.shape; B=np.empty((block,n)); bias=np.zeros(n); s=np.ones(n); I=np.eye(n)*block
    for r in range(k):
        for i in range(block): B[i]=X[(r*7+i*13)%T]
        u=B@W.T+bias; y=np.tanh(u); W=W+1e-9*((I-(s*y+u).T@u)@W)
        np.abs(W).max()
    return W
@nb.njit
def step2(X,W,k,block):
    T,n=X.shape; B=np.empty((block,n)); 
    for r in range(k):
        u=B@W.T; y=np.tanh(u)
    return y
X=np.random.default_rng(0).standard_normal((7680,55)); X4=X.astype('f4'); R=np.empty((6000,55),'f4'); W=np.eye(55); W4=W.astype('f4')
for nm,f,a in (('gather',gather,(X4,R)),('gather2',gather2,(X4,R)),('gemm',gemm,(R,W4)),('mom',mom,(R,)),('mom2',mom2,(R,))):
    f(*a,1); t=time.time(); f(*a,200); print(nm,(time.time()-t)/200*1e6,'us')
step(X,W,1,45); t=time.time(); step(X,W,2000,45); print('step',(time.time()-t)/2000*1e6)
step2(X,W,1,45); t=time.time(); step2(X,W,2000,45); print('step2',(time.time()-t)/2000*1e6)
import scipy.linalg.blas as b
t=time.time()
for i in range(200): R@W4
print('np gemm',(time.time()-t)/200*1e6); B=X[:45]
t=time.time()
for i in range(2000): u=B@W.T; G=(np.eye(55)-(np.tanh(u)+u).T@u)@W
print('np step',(time.time()-t)/2000*1e6)
E
timeout 60 python $TMPDIR/pf.py
```

```
gather 230.58056831359863 us
gather2 129.25982475280762 us
gemm 365.8723831176758 us
mom 747.2598552703857 us
mom2 40.79580307006836 us
step 67.82972812652588
step2 13.751387596130371
np gemm 358.884334564209
np step 23.948192596435547
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
s=s.replace("""                W = W + lrate * ((BI - (signs * y + u).T @ u) @ W)
""","""                # W + lrate * (block * I - signs * y'u - u'u) W, multiplied out in the cheaper order
                W = (1 + lrate * block) * W - lrate * (np.ascontiguousarray((signs * y + u).T) @ (u @ W))
""")
s=s.replace("        BI, B = np.eye(n) * block, np.empty((block, n))\n","        B = np.empty((block, n))\n")
s=s.replace("""                    for i in range(pdfsize):
                        R[i] = X4[np.random.randint(0, T)]
""","""                    for i in range(pdfsize):
                        r = int(np.random.random() * T)
                        for j in range(n):
                            R[i, j] = X4[r, j]
""")
a=s.index("                    m2, m4 = np.zeros(n), np.zeros(n)\n"); b=s.index("                    oldk = 0.5 * oldk")
s=s[:a]+"                    m2, m4 = _moments(P)\n"+s[b:]
s=s.replace("""@nb.njit(nogil=True)
def _infomax(""","""@nb.njit(nogil=True, fastmath=True)
def _moments(P):
    m2, m4 = np.zeros(P.shape[1], np.float32), np.zeros(P.shape[1], np.float32)
    for i in range(P.shape[0]):
        for j in range(P.shape[1]):
            q = P[i, j] * P[i, j]
            m2[j] += q
            m4[j] += q * q
    return m2, m4


@nb.njit(nogil=True)
def _infomax(""")
open(p,'w').write(s)
E
timeout 100 python -W ignore $TMPDIR/sp.py
```

```
jit 5.990908145904541
('sch_002', 11, 240, 6.7, 5.2)
sch_007 20 512 21.3 6.1
sch_016 18 388 8.9 6.0
sch_033 28 242 14.9 5.9
sch_040 18 233 8.3 6.1
sch_101 33 241 8.1 6.2
sch_106 25 232 6.7 6.1
sch_120 44 267 11.4 3.9
sch_131 14 233 6.6 3.9
38.186869621276855
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
# clean -> returns projection
a=s.index("def clean(y, seed, mara):"); b=s.index("# ---------------------------------------------------------------- IRASA")
s=s[:a]+'''def cleaner(y, seed, mara):
    """ICA and MARA on a filtered epoch. Returns the 55 x 55 matrix that removes the rejected components and
    applies the common average reference, the number of removed components, and the ICA steps."""
    W, steps = runica(y, seed)
    bad = mara.artifacts(W, y)
    P = np.eye(len(y)) - np.linalg.pinv(W)[:, bad] @ W[bad]
    return P - P.mean(0), int(bad.sum()), steps


'''+s[b:]
a=s.index("def irasa(w, fs=FS"); b=s.index("def slope(f, P, band")
s=s[:a]+'''def irasa(X, proj, fs=FS, hset=HSET, keep=(1, 45), nsub=15):
    """IRASA of one window, channels x samples, under each channel-by-channel matrix in proj. Everything
    before the power is linear, so the matrices are applied to the Fourier coefficients and the FFTs are
    done once. Returns frequency and a list of fractal spectra (channel x frequency)."""
    w = detrend(np.asarray(X, float), axis=1)
    nc, N = w.shape
    nd = 2 ** int(np.floor(np.log2(N * 0.9)))
    L = (N - nd) // (nsub - 1)
    nfft = 2 ** int(np.ceil(np.log2(np.ceil(hset[-1]) * nd)))
    f = np.arange(nfft // 2 + 1) * fs / nfft
    k = np.flatnonzero((f >= keep[0]) & (f <= keep[1]))
    k = slice(k[0], k[-1] + 1)
    wl = _lowpass(w.T, fs, fs / (2 * np.ceil(hset[-1]))).T
    ix = np.arange(nd)[:, None] + L * np.arange(nsub)[None]
    A, B = (v.T[ix].reshape(nd, -1).astype(np.float32) for v in (w, wl))  # nd x (sub-segment, channel)
    proj = [np.asarray(P, np.float32) for P in proj]

    def power(u, d, S):
        c = sfft.rfft((_resample_op(nd, u, d) @ S).T, nfft, axis=1)[:, k]
        c = np.ascontiguousarray(c).view(np.float32).reshape(nsub, nc, -1)
        return [((P @ c) ** 2).mean(0).reshape(nc, -1, 2).sum(2) for P in proj]

    S = []
    for h in hset:
        r = Fraction(float(h)).limit_denominator(100)
        up, down = power(r.numerator, r.denominator, A), power(r.denominator, r.numerator, B)
        S.append([np.sqrt(a * b) for a, b in zip(up, down)])
    return f[k], [np.median([s[j] for s in S], 0) for j in range(len(proj))]


'''+s[b:]
a=s.index("def window_slopes(eeg):"); b=s.index("# ---------------------------------------------------------------- statistics")
s=s[:a]+'''def window_slopes(y, proj=None):
    """y: 55 x 7680. For each matrix in proj (default, y as it is), the slopes (channel x 12 windows) of each
    range, and the fractal spectra of F5 and P3 averaged over windows."""
    one = proj is None
    proj = [np.eye(len(y))] if one else proj
    W = [irasa(y[:, i * STEP : i * STEP + WIN], proj) for i in range(NW)]
    f, out = W[0][0], []
    for j in range(len(proj)):
        fr = np.stack([w[1][j] for w in W])  # window x channel x frequency
        P = fr.reshape(-1, len(f)).T
        o = {b: slope(f, P, r).reshape(NW, -1).T for b, r in BANDS.items()}
        o.update({b + "_noint": slope(f, P, r, False).reshape(NW, -1).T for b, r in BANDS.items()})
        o["spec"] = fr[:, [CH.index("F5"), CH.index("P3")]].mean(0)
        out.append(o)
    return out[0] if one else out


# ---------------------------------------------------------------- one participant, every condition
def removed_from_rank(a):
    """Components the authors removed: 55 minus the rank of their cleaned epoch, and the ratio of the
    smallest kept singular value to the next one (the size of the gap that defines the rank)."""
    s = np.linalg.svd(a - a.mean(1, keepdims=True), compute_uv=False)
    k = int((s > 1e-3 * s[0]).sum())
    return len(a) - k, s[k - 1] / s[k]


def explained(a, y, band=None):
    """Fraction of the variance of the authors' epoch a that is a linear mixture of the channels of y. ICA
    cleaning and re-referencing are linear, so it is 1 when y is the epoch, filtered as they filtered it."""
    if band:
        q = butter(4, band, "band", fs=FS, output="sos")
        a, y = (sosfiltfilt(q, v, axis=1)[:, WIN // 4 : -WIN // 4] for v in (a, y))
    a, y = (v - v.mean(1, keepdims=True) for v in (a, y))
    B = np.linalg.lstsq(y.T, a.T, rcond=None)[0]
    return 1 - ((a.T - y.T @ B) ** 2).sum() / (a**2).sum()


def gain(a, y0):
    """Power gain of the authors' filters by frequency (0.1 Hz steps): spectrum of their epoch over that of
    the same linear mixture of the unfiltered epoch y0. The mixture is fitted between 2 and 40 Hz."""
    q = butter(4, [2, 40], "band", fs=FS, output="sos")
    A, Y = (sosfiltfilt(q, v, axis=1)[:, 300:-300] for v in (a, y0))
    p = np.linalg.lstsq(Y.T, A.T, rcond=None)[0].T @ (y0 - y0.mean(1, keepdims=True))
    P, Q = (welch(v, FS, nperseg=2560, detrend="linear")[1].sum(0) for v in (p, a))
    return Q / P


_state = {}


def init_worker(archive, header, epochs, train, inv):
    _state.update(ar=archive, hd=header, ep=epochs, mara=Mara(train, inv))


def participant(pid, seeds):
    """All conditions of one participant. seeds: {filter reading: list of ICA seeds}."""
    ar, start_stop, t0 = _state["ar"], _state["ep"][pid], time.time()
    x = ar.epoch(pid, *start_stop, _state["hd"])
    a = read_author_edf(pid)
    t1 = time.time()
    y0 = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    r = {"pid": pid, "raw_sd": x.std(1), "raw_range": np.ptp(x, axis=1), "gain": gain(a, y0)}
    r["removed_authors"], r["rank_gap"] = removed_from_rank(a)
    r["authors"] = window_slopes(a)
    r["r2_band"] = explained(a, y0, (1, 45))
    for reading, sd in seeds.items():
        y = filter_epoch(x, reading)
        r["r2_" + reading] = explained(a, y)
        C = [cleaner(y, s, _state["mara"]) for s in sd]
        r["removed_" + reading] = [c[1] for c in C]
        r["steps_" + reading] = [c[2] for c in C]
        for i, o in enumerate(window_slopes(y, [c[0] for c in C])):
            r[f"{reading}{i}"] = o
    r["seconds"] = (t1 - t0, time.time() - t1)
    return r


'''+s[b:]
# filters variant
s=s.replace('''def filter_epoch(x, reading="a"):
    """1000 Hz epoch to the filtered 256 Hz epoch that goes into the ICA (claims P)."""
    y = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    n = {"a": 4, "b": 2}[reading]
''','''def filter_epoch(x, reading="a"):
    """1000 Hz epoch to the filtered 256 Hz epoch that goes into the ICA. Readings a and b are the paper's
    Butterworth filter (claims P). "fir" is a variant with the filters found in the authors' output (see the
    notebook): the FIR low-pass of script_00 (pop_eegfiltnew, hicutoff 100), its notches, no high-pass."""
    y = _pad_fir(x, _resample_fir(32, 125), 32, 125)
    if reading == "fir":
        for f in (50, 100):
            y = _pad_fir(y, _notch_fir(f - 0.5, f + 0.5, FS))
        m = int(np.ceil(3.3 / (25 / FS) / 2) * 2)  # transition width 25 Hz, a quarter of the edge
        return _pad_fir(y, firwin(m + 1, 112.5, window="hamming", fs=FS))
    n = {"a": 4, "b": 2}[reading]
''')
a=s.index("def pool_map("); b=s.index("def not_normal(")
s=s[:a]+s[b:]
open(p,'w').write(s)
E
cat > $TMPDIR/eq.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025')
from ei_slopes import *; import ei_slopes as E
T=os.environ['TMPDIR']; ar=Archive(); print(len(ar.ids)); hd=ar.header('sch_002'); ep=read_epoch_list()
E.runica(np.random.default_rng(0).standard_normal((4,2000)),1)
init_worker(ar,hd,ep,open(T+'/code/fv_training_MARA.mat','rb').read(),open(T+'/code/inv_matrix_icbm152.mat','rb').read())
t=time.time(); r=participant('sch_002',{'a':[1,2],'fir':[1]}); print(time.time()-t,r['seconds'],{k:v for k,v in r.items() if 'remo' in k or 'r2' in k or 'steps' in k})
A=pickle.load(open(T+'/auth.pkl','rb'))[1][0]; print('author vs earlier',[abs(A[b]-r['authors'][b]).max() for b in BANDS])
y=filter_epoch(ar.epoch('sch_002',*ep['sch_002'],hd),'fir'); P,n,_=cleaner(y,1,E._state['mara']); d=window_slopes(P@y); print('proj vs direct',[abs(d[b]-r['fir0'][b]).max() for b in BANDS])
t=time.time(); window_slopes(y,[P]); print('irasa1',time.time()-t); t=time.time(); window_slopes(y,[P]*5); print('irasa5',time.time()-t)
E
timeout 120 python -W ignore $TMPDIR/eq.py
```

```
Exit code 124
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; sed -i '1a import faulthandler; faulthandler.dump_traceback_later(35,exit=True)' $TMPDIR/eq.py; timeout 60 python -W ignore $TMPDIR/eq.py 2>&1 | tail -25
```

```
Thread 0x00007f38295e86c0 (most recent call first):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 90 in _worker
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 995 in run
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 1044 in _bootstrap_inner
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 1015 in _bootstrap

Thread 0x00007f382a5e96c0 (most recent call first):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/selectors.py", line 452 in select
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 2023 in _run_once
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 684 in run_forever
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 995 in run
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 1044 in _bootstrap_inner
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 1015 in _bootstrap

Thread 0x00007f384b295bc0 (most recent call first):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 363 in wait
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/threading.py", line 660 in wait
  File "/tmp/claude-1001/ve/lib/python3.13/site-packages/fsspec/asyn.py", line 94 in sync
  File "/tmp/claude-1001/ve/lib/python3.13/site-packages/fsspec/asyn.py", line 217 in wrapper
  File "entries/racz-2025/ei_slopes.py", line 116 in <lambda>
[... 5 more lines not kept]
```

**Agent**

The time is going to the download, not the analysis. I'll time Zenodo's throughput, and move all network reads to the parent process so the workers only compute.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; U=https://zenodo.org/api/records/14808296/files/sch_resting_64ch_ec.zip/content
for r in 0-19999999 500000000-519999999; do curl -sS -m 60 -r $r -o /dev/null -w '%{http_code} %{time_starttransfer} %{time_total} %{speed_download}\n' $U & done; wait
curl -sS -m 60 -r 900000000-929999999 -o /dev/null -w '%{http_code} %{time_starttransfer} %{time_total} %{speed_download}\n' $U
python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
a=s.index("_state = {}\n"); b=s.index('    t1 = time.time()\n    y0 = _pad_fir(x, _resample_fir')
s=s[:a]+'''_mara = None


def _init_worker(train, inv):
    global _mara
    _mara = Mara(train, inv)


def participant(pid, x, a, seeds):
    """All conditions of one participant. x: raw epoch (55 channels, 1000 Hz). a: the authors' preprocessed
    epoch. seeds: {filter reading: list of ICA seeds}."""
'''+s[b:]
s=s.replace('_state["mara"]','_mara').replace('    r["seconds"] = (t1 - t0, time.time() - t1)\n','    r["seconds"] = time.time() - t1\n')
s=s.rstrip()+"\n"
i=s.index("# ---------------------------------------------------------------- statistics")
s=s[:i]+'''def run_all(archive, header, epochs, seeds, train, inv, workers=4, readers=3, log=print):
    """Stream every participant's epoch (threads) and analyze it (processes). Raw epochs are not kept."""
    runica(np.random.default_rng(0).standard_normal((4, 2000)), 0)  # compile before the workers are forked
    t0, gate, out = time.time(), threading.Semaphore(readers + workers), {}
    with cf.ProcessPoolExecutor(workers, mp.get_context("fork"), _init_worker, (train, inv)) as pool:
        for f in [pool.submit(abs, -1) for _ in range(workers)]:
            f.result()

        def one(pid):
            with gate:
                x, a = archive.epoch(pid, *epochs[pid], header), read_author_edf(pid)
                r = pool.submit(participant, pid, x, a, seeds).result()
            out[pid] = r
            if len(out) % 10 == 0:
                log(f"{len(out)} of {len(epochs)} participants after {(time.time() - t0) / 60:.1f} min")

        with cf.ThreadPoolExecutor(readers + workers) as th:
            list(th.map(one, epochs))
    return [out[p] for p in epochs]


'''+s[i:]
s=s.replace("import hashlib\nimport io\n","import hashlib\nimport io\nimport multiprocessing as mp\n").replace("import struct\nimport time\n","import struct\nimport threading\nimport time\n")
open(p,'w').write(s)
E
cat > $TMPDIR/eq.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025'); sys.path.insert(0,os.environ['TMPDIR'])
import faulthandler; faulthandler.dump_traceback_later(80,exit=True)
from ei_slopes import *; import ei_slopes as E
from pp import rawep; import ir
T=os.environ['TMPDIR']
E._init_worker(open(T+'/code/fv_training_MARA.mat','rb').read(),open(T+'/code/inv_matrix_icbm152.mat','rb').read())
E.runica(np.random.default_rng(0).standard_normal((4,2000)),1)
a=ir.edf(open(T+'/edf/sch_002.edf','rb').read())[1][:,:7680]
r=participant('sch_002',rawep('sch_002'),a,{'a':[1,2],'fir':[1]}); print(r['seconds'],{k:v for k,v in r.items() if 'remo' in k or 'r2' in k or 'steps' in k})
A=pickle.load(open(T+'/auth.pkl','rb'))[1][0]; print('author vs earlier',[abs(A[b]-r['authors'][b]).max() for b in BANDS])
y=filter_epoch(rawep('sch_002'),'fir'); P,n,_=cleaner(y,1,E._mara); d=window_slopes(P@y); print('proj vs direct',[abs(d[b]-r['fir0'][b]).max() for b in BANDS])
t=time.time(); window_slopes(y,[P]); print('irasa1',time.time()-t); t=time.time(); window_slopes(y,[P]*5); print('irasa5',time.time()-t)
E
timeout 100 python -W ignore $TMPDIR/eq.py 2>&1 | tail -20
```

```
206 0.937511 10.138514 1972675
206 7.328293 16.333727 1224460
206 0.455846 21.407847 1401355
34.688135385513306 {'removed_authors': 22, 'r2_band': np.float64(0.9975893959954786), 'r2_a': np.float64(0.8036162967270926), 'removed_a': [11, 12], 'steps_a': [240, 239], 'r2_fir': np.float64(0.9846024001529374), 'removed_fir': [30], 'steps_fir': [512]}
author vs earlier [np.float64(1.3865573900151418e-07), np.float64(1.9713107990426693e-07), np.float64(2.768583817758241e-08)]
proj vs direct [np.float64(9.901826345526388e-07), np.float64(9.36068279555613e-07), np.float64(3.752602291129392e-07)]
irasa1 4.448702573776245
irasa5 8.19614863395691
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
a=s.index("    def member(self, name):"); b=s.index("    def header(self, pid):")
s=s[:a]+'''    def member(self, name, n_bytes=None):
        """A file of the zip, whole (and checked against its CRC-32), or its first n_bytes. The part of the
        compressed stream to ask for is estimated from n_bytes and extended when it falls short."""
        zi = self.info[name]
        frac = 1.0 if n_bytes is None else min(1.0, 1.05 * n_bytes / zi.file_size + 0.02)
        while True:
            a, e = zi.header_offset, zi.header_offset + 1000 + int(frac * zi.compress_size)
            b = _retry(lambda: fsspec.filesystem("https").cat_file(self.url, start=a, end=e))
            n, x = struct.unpack("<HH", b[26:30])
            d = zlib.decompressobj(-15).decompress(b[30 + n + x : 30 + n + x + zi.compress_size])
            if n_bytes is None:
                assert zlib.crc32(d) == zi.CRC, name
                return d
            if len(d) >= n_bytes:
                return d[:n_bytes]
            frac = min(1.0, frac + 0.1)

'''+s[b:]
a=s.index("    def header(self, pid):"); b=s.index("    def epoch(self, pid")
s=s[:a]+'''    def header(self, pid):
        """Recording parameters from the .dap file."""
        p = self.member(f"{pid}_ec.dap").decode("utf-8-sig")
        g = lambda k: re.search(rf"{k}\\s*=\\s*(\\S+)", p)[1]
        t = [int(g("Start" + k)) for k in ("Year", "Month", "Day", "Hour", "Min", "Sec")]
        return {
            "n_samples": int(g("NumSamples")), "n_channels": int(g("NumChannels")), "fs": int(g("SampleFreqHz")),
            "format": g("DataFormat"), "order": g("DataSampOrder"), "unit": g("DataUnit"),
            "start": "{}-{:02}-{:02} {:02}:{:02}:{:02}".format(*t),
        }  # fmt: skip

    def labels(self, pid):
        """The 64 electrode labels from the .rs3 file."""
        r = self.member(f"{pid}_ec.rs3").decode("utf-8-sig")
        return re.search(r"LABELS START_LIST.*?\\n(.*?)LABELS END_LIST", r, re.S)[1].split()

'''+s[b:]
a=s.index("    def epoch(self, pid"); b=s.index("def read_epoch_list")
s=s[:a]+'''    def epoch(self, pid, start, stop, labels, n_channels=69, fs=1000):
        """The 55 analyzed channels from start to stop (s), in microvolts, channels x samples."""
        x = np.frombuffer(self.member(f"{pid}_ec.dat", stop * fs * n_channels * 4), "<f4").reshape(-1, n_channels)
        return x[start * fs :, [labels.index(c) for c in CH]].T.astype(float)


'''+s[b:]
s=s.replace("def run_all(archive, header, epochs,","def run_all(archive, labels, epochs,").replace("*epochs[pid], header)","*epochs[pid], labels)")
open(p,'w').write(s)
E
cat > $TMPDIR/hd.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025')
from ei_slopes import *
T=os.environ['TMPDIR']; ar=Archive(); L=ar.labels('sch_002'); t=time.time()
rs=[p for p in ar.ids if p+'_ec.rs3' not in ar.info]; print('no rs3',rs,len({ar.info[p+'_ec.rs3'].CRC for p in ar.ids if p not in rs}))
with cf.ThreadPoolExecutor(4) as e: H=dict(zip(ar.ids,e.map(ar.header,ar.ids)))
pickle.dump(H,open(T+'/H.pkl','wb')); print(time.time()-t)
D=pd.DataFrame(H).T; D['ok']=[ar.info[p+'_ec.dat'].file_size==h['n_samples']*h['n_channels']*4 for p,h in H.items()]
print(D.drop(columns=['format','order','unit']).to_string()); print(D[['format','order','unit','fs','n_channels','ok']].drop_duplicates())
x=ar.epoch('sch_009',42,72,L); y=np.load(T+'/raw/sch_009.npy')[[L.index(c) for c in CH]]; print('epoch same',abs(x-y).max(), L)
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025'); sys.path.insert(0,os.environ['TMPDIR'])
from ei_slopes import *; import ei_slopes as E; import zlib
from pp import rawep; import ir
T=os.environ['TMPDIR']; seed=zlib.crc32(b"racz-2025/methods-rejected-components")
E.read_author_edf=lambda p: ir.edf(open(f'{T}/edf/{p}.edf','rb').read())[1][:,:7680]
class A:
    def epoch(self,p,a,b,l): return rawep(p)
ep={p:(0,0) for p in sorted(f[:7] for f in os.listdir(T+'/raw'))}
R=E.run_all(A(),None,ep,{k:[seed] for k in ('a','b','fir')},open(T+'/code/fv_training_MARA.mat','rb').read(),open(T+'/code/inv_matrix_icbm152.mat','rb').read())
pickle.dump(R,open(T+'/dev.pkl','wb'))
E
(timeout 1500 python -W ignore $TMPDIR/dev.py 2>&1 | tail -8) & (timeout 300 python $TMPDIR/hd.py) & wait; date -u
```

```
no rs3 [] 1
23.842390537261963
        n_samples n_channels    fs                start    ok
sch_002    121700         69  1000  2016-12-02 14:25:01  True
sch_003    120500         69  1000  2017-01-23 17:57:01  True
sch_004    120500         69  1000  2016-12-05 18:52:41  True
sch_005    120700         69  1000  2016-12-02 11:20:46  True
sch_006    125300         69  1000  2017-11-24 17:19:45  True
sch_007    124100         69  1000  2017-11-08 12:13:26  True
sch_008    121700         69  1000  2017-05-18 12:24:07  True
sch_009    118800         69  1000  2016-12-07 11:54:58  True
sch_012    120700         69  1000  2016-11-25 14:13:59  True
sch_013    120700         69  1000  2016-11-23 19:38:52  True
sch_014    120600         69  1000  2016-12-01 12:10:33  True
sch_016    122000         69  1000  2016-12-07 19:09:59  True
sch_018    120800         69  1000  2017-04-28 12:02:00  True
sch_021    121700         69  1000  2016-12-02 14:25:01  True
sch_022    120500         69  1000  2017-03-13 12:34:39  True
sch_023    120700         69  1000  2017-03-16 11:54:17  True
sch_025    120700         69  1000  2017-04-25 11:57:41  True
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/ev.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025')
from ei_slopes import *
R=pickle.load(open(os.environ['TMPDIR']+'/dev.pkl','rb')); ids=[r['pid'] for r in R]; sz=np.array([i<'sch_100' for i in ids]); hc=~sz
print('gap min',min(r['rank_gap'] for r in R)); print('r2',{k:np.round(np.percentile([r[k] for r in R],[0,50,100]),3) for k in ('r2_band','r2_a','r2_b','r2_fir')})
n0=np.array([r['removed_authors'] for r in R])
for c in ('a','b','fir'):
    n=np.array([r['removed_'+c][0] for r in R]); print(c,'removed',n.mean(),n[hc].mean(),n[sz].mean(),ss.ttest_ind(n[hc],n[sz]).pvalue,'corr',np.corrcoef(n,n0)[0,1],'max steps',sum(r['steps_'+c][0]>=512 for r in R))
for c in ('authors','a0','b0','fir0'):
  print('=====',c)
  S={b:np.stack([r[c][b] for r in R]) for b in BANDS}
  for b,st in (('hi','sd'),('hi','mean'),('lo','sd'),('lo','mean'),('bb','sd'),('bb','mean')):
    v=network_measure(S[b],st); T=[group_test(v[hc,j],v[sz,j]) for j in range(6)]; q=fdr([t[4] for t in T])
    print(b,st,' | '.join(f"{k} {t[0]} {t[1]:.4f}/{t[2]:.4f} {t[3]:.2f} p{t[4]:.3f} q{x:.3f}" for k,t,x in zip(RSN,T,q)))
    if (b,st)==('hi','sd'):
        for ex in ('sch_002','sch_021'):
            m=np.array([i!=ex for i in ids]); T=[group_test(v[hc,j],v[sz&m,j]) for j in range(6)]; q=fdr([t[4] for t in T]); print('   without',ex,' | '.join(f"{t[0]} {t[2]:.4f} p{t[4]:.4f} q{x:.4f}" for t,x in zip(T,q)))
  for g,m in (('HC',hc),('SZ',sz)):
    lo,hi=S['lo'][m].mean(2),S['hi'][m].mean(2); T=[paired_test(lo[:,j],hi[:,j]) for j in range(55)]; q=fdr([t[3] for t in T]); up=np.array([t[2]>t[1] for t in T])
    k=(q<.05)&up; print(g,'bimodal sig',k.sum(),'higher',up.sum(),'sig opposite',((q<.05)&~up).sum(),'F5',np.round(T[6][1:],3),q[6].round(4),'P3',np.round(T[38][1:],3),q[38].round(4),'code rule',(fdr_code([t[3] for t in T])&up).sum())
    f=np.arange(16,721)/16; sp_=np.mean([r[c]['spec'] for r,x in zip(R,m) if x],0); print('   fig1',[(b,np.round(slope(f,sp_.T,BANDS[b],False),3)) for b in('lo','hi')])
E
python $TMPDIR/ev.py
```

```
gap min 485.2378832392412
r2 {'r2_band': array([0.955, 0.995, 0.999]), 'r2_a': array([0.109, 0.642, 0.924]), 'r2_b': array([0.207, 0.666, 0.922]), 'r2_fir': array([0.929, 0.983, 0.995])}
a removed 18.81967213114754 19.612903225806452 18.0 0.5127348767847217 corr 0.8657971078537705 max steps 4
b removed 18.78688524590164 19.225806451612904 18.333333333333332 0.7145390847904992 corr 0.8909358745254208 max steps 7
fir removed 28.081967213114755 26.870967741935484 29.333333333333332 0.30123397026842 corr 0.8278100117324807 max steps 33
===== authors
hi sd VN t 0.1299/0.1004 2.33 p0.023 q0.069 | SM MWU 0.0947/0.0728 2.06 p0.040 q0.080 | DA t 0.1264/0.0955 2.74 p0.008 q0.049 | VAL MWU 0.1047/0.0864 1.58 p0.114 q0.114 | FP t 0.1297/0.1064 1.67 p0.101 q0.114 | DMN t 0.1398/0.1134 1.94 p0.057 q0.086
   without sch_002 t 0.0987 p0.0179 q0.0538 | MWU 0.0708 p0.0275 q0.0547 | t 0.0928 p0.0040 q0.0242 | MWU 0.0846 p0.0784 q0.0784 | t 0.1042 p0.0747 q0.0784 | t 0.1107 p0.0365 q0.0547
   without sch_021 t 0.0985 p0.0171 q0.0512 | MWU 0.0708 p0.0265 q0.0530 | t 0.0935 p0.0054 q0.0321 | MWU 0.0846 p0.0759 q0.0759 | t 0.1039 p0.0696 q0.0759 | t 0.1109 p0.0380 q0.0570
hi mean VN MWU 1.3402/1.5759 0.37 p0.713 q0.713 | SM t 1.3901/1.2278 1.24 p0.220 q0.392 | DA t 1.5023/1.3643 0.99 p0.327 q0.392 | VAL t 1.3251/1.1925 1.12 p0.266 q0.392 | FP t 1.3720/1.2354 1.07 p0.290 q0.392 | DMN t 1.3837/1.2083 1.38 p0.172 q0.392
lo sd VN MWU 0.2197/0.2319 -0.15 p0.880 q0.891 | SM MWU 0.1943/0.2077 -0.70 p0.484 q0.891 | DA t 0.2398/0.2538 -0.50 p0.621 q0.891 | VAL MWU 0.1946/0.2159 -0.87 p0.383 q0.891 | FP MWU 0.2219/0.2346 0.14 p0.891 q0.891 | DMN t 0.2582/0.2683 -0.39 p0.700 q0.891
lo mean VN t 0.9673/0.8414 1.64 p0.107 q0.239 | SM t 1.0172/0.9467 0.93 p0.358 q0.430 | DA t 0.9739/0.8804 1.23 p0.224 q0.336 | VAL t 1.0672/0.9517 1.58 p0.119 q0.239 | FP t 1.0469/0.9249 1.59 p0.118 q0.239 | DMN MWU 1.1348/1.0415 0.66 p0.512 q0.512
bb sd VN t 0.0824/0.0804 0.24 p0.814 q0.942 | SM t 0.0827/0.0816 0.12 p0.
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; cat > $TMPDIR/dec.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025'); sys.path.insert(0,os.environ['TMPDIR'])
from ei_slopes import *; import ei_slopes as E, ir
from pp import rawep,ids
T=os.environ['TMPDIR']
def f(i):
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; x=rawep(i); q=butter(4,[2,40],'band',fs=256,output='sos'); o={}
    for r in ('a','fir'):
        y=filter_epoch(x,r); A,Y=(sosfiltfilt(q,v,axis=1)[:,300:-300] for v in (a,y)); B=np.linalg.lstsq(Y.T,A.T,rcond=None)[0].T; o[r]=window_slopes(y,[B])[0]
        P,Q=(welch(v-v.mean(1,keepdims=True),256,nperseg=2560,detrend='linear')[1].sum(0) for v in (B@y,a)); o['g'+r]=Q/P
    return o
if __name__=='__main__':
    with cf.ProcessPoolExecutor(4) as e: R=list(e.map(f,ids))
    D=pickle.load(open(T+'/dev.pkl','rb')); sz=np.array([i<'sch_100' for i in ids])
    print('gain vs fir',[(k/10,round(float(np.median([r['gfir'][k] for r in R])),3)) for k in (1,2,3,5,10,40,200,450,480,520,700,900,970,1030,1050,1080,1100,1120,1150,1200)])
    for c in ('a','fir'):
        S={b:np.stack([r[c][b] for r in R]) for b in BANDS}; Z={b:np.stack([d['authors'][b] for d in D]) for b in BANDS}
        v=network_measure(S['hi'],'sd'); T_=[group_test(v[~sz,j],v[sz,j]) for j in range(6)]; print(c,'DA',T_[2],'q',fdr([t[4] for t in T_]).round(3))
        for m in (~sz,sz):
            lo,hi=S['lo'][m].mean(2),S['hi'][m].mean(2); t=[paired_test(lo[:,j],hi[:,j]) for j in range(55)]; print('  sig',((fdr([u[3] for u in t])<.05)&np.array([u[2]>u[1] for u in t])).sum(), 'mean lo hi',lo.mean().round(3),hi.mean().round(3),'authors',Z['lo'][m].mean().round(3),Z['hi'][m].mean().round(3))
E
timeout 280 python $TMPDIR/dec.py; date -u
```

```
gain vs fir [(0.1, 0.823), (0.2, 0.956), (0.3, 0.993), (0.5, 0.999), (1.0, 1.0), (4.0, 1.005), (20.0, 1.003), (45.0, 1.014), (48.0, 0.804), (52.0, 1.008), (70.0, 1.007), (90.0, 1.012), (97.0, 1.011), (103.0, 1.021), (105.0, 1.035), (108.0, 1.042), (110.0, 1.049), (112.0, 0.934), (115.0, 1.011), (120.0, 0.355)]
a DA ('MWU', np.float64(0.12104721513542648), np.float64(0.08704352802263507), np.float64(2.632789715443301), np.float64(0.00846867620861078)) q [0.026 0.052 0.026 0.082 0.082 0.033]
  sig 55 mean lo hi 0.653 1.593 authors 1.021 1.397
  sig 55 mean lo hi 0.584 1.47 authors 0.919 1.266
fir DA ('t', np.float64(0.1271131745849887), np.float64(0.09592241734188506), np.float64(2.7483085738472712), np.float64(0.007935307104890895)) q [0.049 0.064 0.048 0.135 0.135 0.088]
  sig 34 mean lo hi 1.039 1.403 authors 1.021 1.397
  sig 31 mean lo hi 0.93 1.274 authors 0.919 1.266
Sun Dec 27 08:40:26 UTC 2026
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/1a1004ef816638f80e27bbdcd7176794/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
sed -n 60,400p attempts/fouke-2025-01.yaml | grep -n -A70 '^findings' | head -110; tail -5 attempts/fouke-2025-01.yaml; ls schemas; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat_minor'])
for c in n['cells'][:7]: print('-----',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
for c in n['cells'][-4:]: print('-----',c['cell_type'],c['metadata']); print(''.join(c['source'])[:1800])
E
grep -n "literal\|embed\|limit\|timeout\|em dash\|forbid" tools/entry.py | head -60
```

```
185:findings:
186-- kind: data_missing
187-  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
188-    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
189-    the GitLab repository the paper names for all behavioural and imaging data holds analysis
190-    notebooks only. Nine of the paper's main findings cannot be tested.
191-- kind: metadata_insufficient
192-  statement: The stimulus codes 0 to 20 have no names or description in the files or the
193-    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
194-    file of its stimulus software.
195-- kind: code_mismatch
196-  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
197-    while its conversion of the stimulus software's names gives the reverse (it carries a remap
198-    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
199-    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
200-    only if the fish turn with lateral motion.
201-- kind: metadata_error
202-  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
203-    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
204-    only Danio rerio; the files hold 37 fish of two species.
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references && grep -n -iE "slot|surface|ink|diverg|#[0-9a-f]{6}" palette.md | head -60; cd - >/dev/null; python3 -c "
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties']['findings'])[:3500]); print(json.dumps(s['properties']['outcomes'])[:2500]); print(json.dumps(s['properties'].get('inputs'))[:500]); print(s.get('required'))
print(json.dumps(json.load(open('schemas/entry.schema.json'))['properties'])[:3000])"; sed -n 700,791p tools/entry.py; grep -n "max.minutes\|MAX_MIN" tools/entry.py | head; ls questions 2>/dev/null | head -3
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
a=s.index("def gain(a, y0):"); b=s.index("_mara = None\n")
s=s[:a]+'''def mixture(a, y):
    """The channel-by-channel matrix that turns the filtered epoch y into the authors' epoch a (their
    component removal and re-referencing in one), by least squares between 2 and 40 Hz."""
    q = butter(4, [2, 40], "band", fs=FS, output="sos")
    A, Y = (sosfiltfilt(q, v, axis=1)[:, 300:-300] for v in (a, y))
    return np.linalg.lstsq(Y.T, A.T, rcond=None)[0].T


def gain(a, y0):
    """Power gain of the authors' filters by frequency (0.1 Hz steps): spectrum of their epoch over that of
    the same mixture of the unfiltered epoch y0."""
    p = mixture(a, y0) @ (y0 - y0.mean(1, keepdims=True))
    P, Q = (welch(v, FS, nperseg=2560, detrend="linear")[1].sum(0) for v in (p, a))
    return Q / P


'''+s[b:]
s=s.replace('''        for i, o in enumerate(window_slopes(y, [c[0] for c in C])):
            r[f"{reading}{i}"] = o
''','''        proj = [c[0] for c in C] + [mixture(a, y)]
        for name, o in zip([f"{reading}{i}" for i in range(len(C))] + ["mix_" + reading], window_slopes(y, proj)):
            r[name] = o  # one per seed, and one with the authors' own component removal
''')
open(p,'w').write(s)
E
sed -i 's/{k:\[seed\] for k in .*},open(T+.\/code\/fv/{"a":[seed+1000*i for i in range(5)],"b":[seed+1000*i for i in range(5)],"fir":[seed]},open(T+"\/code\/fv/; s/fv_training_MARA.mat'"'"'/fv_training_MARA.mat"/; s/dev.pkl/full.pkl/' $TMPDIR/dev.py; grep -n run_all $TMPDIR/dev.py; timeout 100 python -m py_compile $TMPDIR/dev.py && echo ok
```

```
9:R=E.run_all(A(),None,ep,{"a":[seed+1000*i for i in range(5)],"b":[seed+1000*i for i in range(5)],"fir":[seed]},open(T+"/code/fv_training_MARA.mat",'rb').read(),open(T+'/code/inv_matrix_icbm152.mat','rb').read())
ok
```

**Agent**

The full run needs five ICA seeds for each Butterworth reading, about 35 minutes by my estimate. That's the minimum the protocol's seed rule allows. I'll write the notebook code alongside it.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; timeout 3500 python -W ignore $TMPDIR/dev.py 2>&1 | tail -8; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/cells.py",
 "content": "\"\"\"Code cells of the notebook, as (tag, source).\"\"\"\nC = {}\nC[\"setup\"] = (\"\", '''\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nimport scipy.stats as ss\n\nimport ei_slopes as ei\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 220, \"display.max_columns\", 40, \"display.max_rows\", 200)\nplt.rcParams.update({\"axes.spines.top\": False, \"axes.spines.right\": False, \"axes.edgecolor\": \"#9c9c9c\",\n                     \"axes.labelcolor\": \"#191919\", \"xtick.color\": \"#666666\", \"ytick.color\": \"#666666\", \"font.size\": 9})\nHC_COLOR, SZ_COLOR = \"#257de0\", \"#f47230\"\nCLAIM_SEED = zlib.crc32(b\"racz-2025/methods-rejected-components\")  # the claim that is about the ICA\nSEEDS = [CLAIM_SEED + 1000 * k for k in range(5)]\nt_start = time.time()\n''')\n\nC[\"load\"] = (\"sanity\", '''\nsheets, table_md5 = ei.read_tables()\nprint(\"schizophrenia_EI_dynamics_table.xlsx MD5\", table_md5, \"(record: c50c01d570bf969c3fc2f7760de7ba5d)\")\narchive = ei.Archive()\nepochs = ei.read_epoch_list()\ndemo = sheets[\"Demographic\"].set_index(\"code\")\ndemo = demo[demo.index.str.startswith(\"sch_\", na=False)]\npharm, panss = sheets[\"pharmacotheraphy\"].set_index(\"code\"), sheets[\"PANSS\"].set_index(\"code\")\n\nis_sz = lambda p: p < \"sch_100\"  # script_02: sch_002 to sch_050 are SZ, sch_101 to sch_333 are HC\nrec = archive.ids\nprint(f\"EEG recordings in the zip: {len(rec)} ({sum(map(is_sz, rec))} SZ, {sum(not is_sz(p) for p in rec)} HC). Paper: 38 SZ and 39 HC enrolled.\")\nprint(f\"Participants in the workbook: {sum(map(is_sz, demo.index))} SZ and {sum(not is_sz(p) for p in demo.index)} HC codes\")\nsample = list(epochs)\nsz, hc = np.array([is_sz(p) for p in sample]), np.array([not is_sz(p) for p in sample])\nprint(f\"Final sample in the authors' list: {sz.sum()} SZ, {hc.sum()} HC (paper: 30 and 31); all have EEG: {set(sample) <= set(rec)}; all in the workbook: {set(sample) <= set(demo.index)}\")\nprint(\"Epoch lengths (s):\", sorted({b - a for a, b in epochs.values()}))\n\nfrom concurrent.futures import ThreadPoolExecutor\nwith ThreadPoolExecutor(4) as ex:\n    heads = pd.DataFrame(dict(zip(rec, ex.map(archive.header, rec)))).T\nprint(\"\\\\nHeader values over all recordings:\")\nprint(heads[[\"n_channels\", \"fs\", \"format\", \"order\", \"unit\"]].drop_duplicates().to_string(index=False))\nsizes = [archive.info[f\"{p}_ec.dat\"].file_size == h.n_samples * h.n_channels * 4 for p, h in heads.iterrows()]\nprint(\"File size equals samples x channels x 4 bytes in\", sum(sizes), \"of\", len(sizes))\ndur = heads.n_samples.astype(float) / heads.fs.astype(float)\nprint(f\"Duration (s): median {dur.median():.1f}, {dur.min():.1f} to {dur.max():.1f}; over 150 s:\", dur[dur > 150].round(1).to_dict(), \"(Methods: two minutes)\")\nprint(\"Recording dates:\", heads.start.min(), \"to\", heads.start.max(), \"(Methods: May 2016 to July 2018)\")\nprint(\"Every epoch ends inside its recording:\", all(epochs[p][1] <= dur[p] for p in sample))\n''')\n\nC[\"dup\"] = (\"finding-duplicate-recordings\", '''\ndata = {p: archive.info[f\"{p}_ec.dat\"] for p in archive.ids}\nseen = {}\nfor p, i in data.items():\n    seen.setdefault((i.file_size, i.CRC), []).append(p)\npairs = [v for v in seen.values() if len(v) > 1]\nprint(\"Recordings with the same size and CRC-32:\", pairs)\nfor p, q in pairs:\n    x, y = archive.member(f\"{p}_ec.dat\"), archive.member(f\"{q}_ec.dat\")\n    print(f\"\\\\n{p} and {q}: {len(x)} bytes, identical bytes: {x == y}; start in header {heads.start[p]} and {heads.start[q]}\")\n    print(\"  in the paper's final sample:\", {k: k in epochs for k in (p, q)}, \"; epochs (s):\", {k: epochs[k] for k in (p, q) if k in epochs})\n    print(demo.loc[[p, q], [\"age\", \"sex\", \"edu_years\", \"years_scz\"]].to_string())\n    k = [c for c in sorted(archive.ids) if is_sz(c) == is_sz(p)]\n    for c in (p, q):\n        near = k[max(0, k.index(c) - 2) : k.index(c) + 3]\n        print(\"  recording dates near\", c, {n: heads.start[n][:10] for n in near})\ndel x, y\n# the authors' preprocessed epochs of the two patients, 5 to 35 s and 6 to 36 s of one recording\nA, B = ei.read_author_edf(\"sch_002\"), ei.read_author_edf(\"sch_021\")\nr = [np.corrcoef(A[c, 256:], B[c, :-256])[0, 1] for c in range(55)]\nother = ei.read_author_edf(\"sch_022\")\nr0 = [np.corrcoef(A[c, 256:], other[c, :-256])[0, 1] for c in range(55)]\nprint(f\"\\\\nAuthors' preprocessed EEG, sch_002 against sch_021 one second later, correlation per channel: median {np.median(r):.3f} ({min(r):.3f} to {max(r):.3f}); sch_002 against sch_022: median {np.median(r0):.3f}\")\n''')\n\nC[\"chan\"] = (\"finding-channel-labels\", '''\nlabels = archive.labels(\"sch_002\")\nsame = len({archive.info[f\"{p}_ec.rs3\"].CRC for p in archive.ids})\nnamed = \"AF7 AF8 AFz F1 F2 TP7 TP8 M1 M2\".upper().split()\nprint(\"Distinct electrode files (.rs3) over the recordings:\", same, \"; electrodes:\", len(labels))\nprint(\"Named as removed in the Methods and in the files:\", [c for c in named if c in labels])\nprint(\"Named as removed in the Methods, not in the files:\", [c for c in named if c not in labels])\nprint(\"In the files and not among the 55 analyzed channels:\", [c for c in labels if c not in ei.CH])\nprint(\"The 55 analyzed channels are all in the files:\", set(ei.CH) <= set(labels), len(ei.CH))\n''')\n\nC[\"fill\"] = (\"finding-sch027-medication\", '''\nnum = lambda v: pd.to_numeric(v, errors=\"coerce\")\na, b = pharm.loc[\"sch_001\"], pharm.loc[\"sch_027\"]\nboth = pd.DataFrame({\"sch_001\": a, \"sch_027\": b}).dropna(how=\"all\")\nboth[\"difference\"] = num(both.sch_027) - num(both.sch_001)\nprint(both.to_string())\nmed = sheets[\"current_medication\"].set_index(\"code\").medication_today\nprint(\"\\\\nMedication on the day of recording, sch_027:\", med[\"sch_027\"], \"; sch_001:\", med[\"sch_001\"])\nprint(\"Risperidone doses in the final sample:\", pharm.Risperidon.reindex([p for p in sample if is_sz(p)]).dropna().to_dict(), \"(Table 1 of the paper: one patient, 2 mg)\")\n''')\n\nC[\"miss\"] = (\"finding-missing-values\", '''\ns = [p for p in sample if is_sz(p)]\nprint(\"Missing in the final sample of patients:\")\nprint(\"  years in education:\", [p for p in s if pd.isna(demo.edu_years[p])], \"; CPZ equivalent dose:\", [p for p in s if pd.isna(pharm[\"CPZ equivalent dose\"][p])])\nprint(\"  PANSS items or sums:\", int(panss.loc[s].isna().sum().sum()), \"; age or sex:\", int(demo.loc[s, [\"age\", \"sex\"]].isna().sum().sum()))\nbad = {c: [f\"{p}: {v}\" for p, v in sheets[\"current_medication\"].set_index(\"code\")[c].items() if hasattr(v, \"year\")] for c in (\"coffee\", \"coffee_today\", \"cigarette\")}\nprint(\"\\\\nHabits stored as calendar dates in current_medication (a range such as 1-2 turned into a date):\")\nprint(bad)\nitems = {k: [c for c in panss.columns if c[0] == k and c[1:].isdigit()] for k in \"PNG\"}\ngap = {k: float((panss[c].sum(axis=1, min_count=1) - panss[f\"SUM({k.lower()})\"]).abs().max()) for k, c in items.items()}\nprint(\"\\\\nLargest difference between PANSS subscores and the sum of their items:\", gap)\n''')\n\nC[\"run\"] = (\"sanity\", '''\ntrain, inverse = ei.fetch(ei.MARA_URL + \"fv_training_MARA.mat\"), ei.fetch(ei.MARA_URL + \"inv_matrix_icbm152.mat\")\nprint(\"MARA files MD5:\", ei.md5(train), ei.md5(inverse))\nmara = ei.Mara(train, inverse)\nprint(f\"MARA discriminant: {len(mara.common)} of 55 channels shared with the training data; error on its own training components {mara.train_error:.3f}\")\nres = ei.run_all(archive, labels, epochs, {\"a\": SEEDS, \"b\": SEEDS, \"fir\": SEEDS[:1]}, train, inverse)\nprint(f\"analyzed {len(res)} participants, {(time.time() - t_start) / 60:.1f} min since the start\")\n''')\n\nC[\"epochcheck\"] = (\"sanity\", '''\nsd = np.concatenate([r[\"raw_sd\"] for r in res])\nprint(f\"Raw epochs, SD per channel (header unit uV): median {np.median(sd):.1f}, 5th to 95th percentile {np.percentile(sd, 5):.1f} to {np.percentile(sd, 95):.1f}\")\nv = np.array([r[\"r2_band\"] for r in res])\nprint(f\"Variance of the authors' epoch between 1 and 45 Hz that is a linear mixture of the raw epoch's channels: median {np.median(v):.4f}, lowest {v.min():.4f} ({sample[v.argmin()]})\")\nprint(\"So each participant's file and epoch are the ones the authors analyzed:\", bool((v > 0.9).all()))\nprint(\"Smallest ratio between the last kept and the first removed singular value of the authors' epochs:\", round(min(r[\"rank_gap\"] for r in res)))\n''')\n\nC[\"filter\"] = (\"finding-authors-filter\", '''\ng = np.median([r[\"gain\"] for r in res], 0)  # 0.1 Hz steps\nfrom scipy.signal import butter, sosfreqz\nf = np.arange(len(g)) / 10\nH = {k: np.abs(sosfreqz(butter(n, [0.5, 100], \"band\", fs=256, output=\"sos\"), f, fs=256)[1]) ** 4 for k, n in ((\"a\", 4), (\"b\", 2))}\npick = [0.2, 0.3, 0.5, 0.7, 1, 2, 10, 30, 49.7, 50, 50.3, 70, 90, 99, 100, 105, 110, 120]\nprint(\"Power gain by frequency: the authors' preprocessed EEG, and the Methods' Butterworth filter read as (a) and (b)\")\nprint(pd.DataFrame({\"Hz\": pick, \"authors\": [g[round(q * 10)] for q in pick], \"a\": [H[\"a\"][round(q * 10)] for q in pick], \"b\": [H[\"b\"][round(q * 10)] for q in pick]}).round(3).to_string(index=False))\nprint(\"\\\\nVariance of the authors' epoch that is a linear mixture of the filtered raw epoch (median, lowest), whole band:\")\nfor k in (\"a\", \"b\", \"fir\"):\n    v = np.array([r[\"r2_\" + k] for r in res])\n    print(f\"  filters {k:4s} {np.median(v):.3f}  {v.min():.3f}\")\n\nfig, ax = plt.subplots(1, 2, figsize=(9, 2.8), sharey=True)\nfor x, lim in zip(ax, ((0.1, 3), (60, 125))):\n    x.plot(f, g, color=\"#191919\", lw=2, label=\"authors' output\")\n    x.plot(f, H[\"a\"], color=HC_COLOR, lw=2, label=\"Butterworth (a)\")\n    x.plot(f, H[\"b\"], color=SZ_COLOR, lw=2, label=\"Butterworth (b)\")\n    x.set(xlim=lim, ylim=(0, 1.15), xlabel=\"Frequency (Hz)\")\nax[0].set_ylabel(\"Power gain\")\nax[0].legend(frameon=False)\nax[0].set_title(\"High-pass side\", loc=\"left\", fontsize=9)\nax[1].set_title(\"Low-pass side (notch at 100 Hz)\", loc=\"left\", fontsize=9)\nplt.tight_layout()\nplt.show()\n''')\n\nC[\"measures\"] = (\"\", '''\nA5, B5 = [f\"a{k}\" for k in range(5)], [f\"b{k}\" for k in range(5)]\nCONDS = [\"a0\", \"b0\", \"authors\", \"mix_a\", \"mix_fir\", \"fir0\"]\nNAMES = {\"a0\": \"raw, filter (a)\", \"b0\": \"raw, filter (b)\", \"authors\": \"authors' preprocessed\", \"mix_a\": \"raw, filter (a), authors' ICA\",\n         \"mix_fir\": \"raw, authors' filter and ICA\", \"fir0\": \"raw, authors' filter, own ICA\"}\nS = {c: {b: np.stack([r[c][b] for r in res]) for b in (\"lo\", \"hi\", \"bb\", \"lo_noint\", \"hi_noint\")} for c in A5 + B5 + CONDS[2:]}\nNETS = list(ei.RSN)\nno21 = np.array([p != \"sch_021\" for p in sample])\nno2 = np.array([p != \"sch_002\" for p in sample])\n\n\ndef networks(cond, band, stat, keep=None):\n    \"\"\"Group test per network (claims G), BH-adjusted over the six.\"\"\"\n    keep = np.ones(len(sample), bool) if keep is None else keep\n    v = ei.network_measure(S[cond][band], stat)\n    rows = []\n    for j, n in enumerate(NETS):\n        h, s = v[hc & keep, j], v[sz & keep, j]\n        t = ei.group_test(h, s)\n        rows.append([n, *t, h.mean(), s.mean(), np.median(h), np.median(s)])\n    d = pd.DataFrame(rows, columns=[\"net\", \"test\", \"HC\", \"SZ\", \"stat\", \"p\", \"HC_mean\", \"SZ_mean\", \"HC_med\", \"SZ_med\"]).set_index(\"net\")\n    d.insert(5, \"p_FDR\", ei.fdr(d.p))\n    d[\"sig_code_rule\"] = ei.fdr_code(d.p)\n    return d\n\n\ndef channels(cond, band, stat):\n    \"\"\"Group test per channel, BH-adjusted over the 55. Returns HC centre, SZ centre, p, adjusted p.\"\"\"\n    x = S[cond][band]\n    v = x.mean(2) if stat == \"mean\" else x.std(2, ddof=1)\n    t = [ei.group_test(v[hc, j], v[sz, j]) for j in range(55)]\n    p = np.array([q[4] for q in t])\n    return np.array([q[1] for q in t]), np.array([q[2] for q in t]), p, ei.fdr(p)\n\n\ndef bimodal(cond, group, lo=\"lo\", hi=\"hi\", keep=None):\n    \"\"\"Per channel mu(beta_hi) against mu(beta_lo): centres, adjusted p, significant with hi above lo.\"\"\"\n    k = group if keep is None else group & keep\n    a, b = S[cond][lo][k].mean(2), S[cond][hi][k].mean(2)\n    t = [ei.paired_test(a[:, j], b[:, j]) for j in range(55)]\n    p = np.array([q[3] for q in t])\n    lo_, hi_ = np.array([q[1] for q in t]), np.array([q[2] for q in t])\n    return {\"lo\": lo_, \"hi\": hi_, \"q\": ei.fdr(p), \"sig\": (ei.fdr(p) < 0.05) & (hi_ > lo_), \"code\": ei.fdr_code(p) & (hi_ > lo_)}\n\n\nwithin = lambda x, value, tol: bool(abs(x - value) <= tol + 1e-12)\n''')\n\nC[\"groups\"] = (\"claim:table1-groups-matched\", '''\nD = demo.loc[sample].copy()\nD[\"age\"], D[\"edu\"] = D.age.astype(float), D.edu_years.astype(float)\nf = np.array([[(D.sex[sz] == \"f\").sum(), (D.sex[sz] == \"m\").sum()], [(D.sex[hc] == \"f\").sum(), (D.sex[hc] == \"m\").sum()]])\nc = ss.chi2_contingency(f, correction=False)\nprint(f\"Sex: SZ {f[0, 0]} F / {f[0, 1]} M, HC {f[1, 0]} F / {f[1, 1]} M; chi2 = {c.statistic:.4f}, p = {c.pvalue:.4f}  (paper 11/19, 13/18, 0.1773, 0.6737)\")\nt = ei.group_test(D.age[hc].values, D.age[sz].values)\nprint(f\"Age: SZ {D.age[sz].mean():.2f} +- {D.age[sz].std():.2f}, HC {D.age[hc].mean():.2f} +- {D.age[hc].std():.2f}; test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}  (paper 33.07, 33.06, t = -0.0008, p = 0.9993)\")\ne1, e0 = D.edu[sz].dropna(), D.edu[hc].dropna()\nt = ei.group_test(e0.values, e1.values)\nprint(f\"Education: SZ median {e1.median():.1f} [{e1.min():.0f}; {e1.max():.0f}] (n {len(e1)}), HC {e0.median():.1f} [{e0.min():.0f}; {e0.max():.0f}] (n {len(e0)}); test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}  (paper 16, 16, z = 1.0439, p = 0.2965)\")\nown = pd.read_excel(ei.CODE + \"miscellaneous/demographics_table.xlsx\", sheet_name=None)\no1 = own[\"SZ\"].set_index(\"code\").edu_years.astype(float)\nt = ei.group_test(e0.values, o1.values)\nprint(f\"With the authors' own table, which has {o1['sch_046']} years for sch_046: test {t[0]}, statistic {t[3]:.4f}, p = {t[4]:.4f}, n {len(o1)}\")\n''')\n\nC[\"clinical\"] = (\"claim:table1-clinical-characteristics\", '''\ns = [p for p in sample if is_sz(p)]\nclin = pd.DataFrame({\"duration\": demo.years_scz[s].astype(float), \"CPZ\": pharm[\"CPZ equivalent dose\"][s].astype(float), \"PANSS total\": panss[\"SUM\"][s],\n                     \"general\": panss[\"SUM(g)\"][s], \"negative\": panss[\"SUM(n)\"][s], \"positive\": panss[\"SUM(p)\"][s]}).astype(float)\npaper = {\"duration\": (8.17, 0.82, 8.57), \"CPZ\": (394.16, 39.4, 346.01), \"PANSS total\": (60.63, 6.06, 17.74), \"general\": (30.1, 3.01, 9.05), \"negative\": (15.9, 1.59, 5.70), \"positive\": (14.63, 1.46, 5.12)}\nprint(pd.DataFrame({k: {\"n\": clin[k].count(), \"mean\": clin[k].mean(), \"SD\": clin[k].std(), \"paper mean\": v[0], \"paper SD\": v[2], \"within 10%\": within(clin[k].mean(), v[0], v[1])} for k, v in paper.items()}).T.to_string())\n''')\n\nC[\"cpz\"] = (\"finding-cpz-shift\", '''\ncode_tab = own[\"SZ\"].set_index(\"code\").CPZ.astype(float)\ncode_cor = own[\"SZ_correlation_analysis\"].set_index(\"CODE\")\ndose = pharm[\"CPZ equivalent dose\"].astype(float)\nx = pd.DataFrame({\"dataset\": dose[s], \"authors' table\": code_tab[s], \"dataset, previous participant\": dose.shift(1)[s]})\nd = x[(x[\"dataset\"] - x[\"authors' table\"]).abs().fillna(np.inf) > 0.01]\nprint(\"Patients whose CPZ dose differs between the dataset and the table the paper's analysis code reads:\")\nprint(d.to_string())\nr = [f\"sch_0{k}\" for k in range(26, 32) if f\"sch_0{k}\" in s]\nprint(\"\\\\nIn rows\", r, \"the authors' value equals the dataset's value of the previous participant:\", bool(np.allclose(x.loc[r, \"authors' table\"], x.loc[r, \"dataset, previous participant\"])))\nprint(f\"sch_050 has no dose in the dataset; the authors' table has {code_cor.CPZ['sch_050']:.3f}, the mean of its other 29 doses ({code_tab.drop('sch_050').mean():.3f}).\")\nprint(f\"sch_046 has no years in education in the dataset; the authors' tables have {o1['sch_046']} (sheet SZ) and {code_cor.edu_years['sch_046']} (sheet SZ_correlation_analysis).\")\nprint(\"Current medication (dataset), sch_025 and sch_030:\", med[\"sch_025\"], \"|\", med[\"sch_030\"])\nprint(\"Doses behind the dataset's CPZ value: sch_025 Leponex\", pharm.Leponex[\"sch_025\"], \"Amitrex\", pharm.Amitrex[\"sch_025\"], \"; sch_026 Olanzapin\", pharm.Olanzapin[\"sch_026\"])\n''')\n\nC[\"rejected\"] = (\"claim:methods-rejected-components\", '''\nrows = []\nfor k, name in ((\"a\", \"raw, filter (a)\"), (\"b\", \"raw, filter (b)\"), (\"fir\", \"raw, authors' filter\")):\n    for i in range(len(res[0][\"removed_\" + k])):\n        n = np.array([r[\"removed_\" + k][i] for r in res])\n        rows.append([name, i, n.mean(), n[hc].mean(), n[sz].mean(), n.std(ddof=1), ss.ttest_ind(n[hc], n[sz]).pvalue, np.corrcoef(n, [r[\"removed_authors\"] for r in res])[0, 1]])\nn = np.array([r[\"removed_authors\"] for r in res])\nrows.append([\"authors' preprocessed (55 - rank)\", 0, n.mean(), n[hc].mean(), n[sz].mean(), n.std(ddof=1), ss.ttest_ind(n[hc], n[sz]).pvalue, 1.0])\nrows.append([\"paper\", 0, 26.55, 24.94, 28.37, 10.16, 0.1804, np.nan])\nprint(pd.DataFrame(rows, columns=[\"source\", \"seed\", \"all\", \"HC\", \"SZ\", \"SD\", \"p (t-test)\", \"r with authors\"]).round(3).to_string(index=False))\nprint(\"Tolerances: all 26.55 +- 2.66, HC 24.94 +- 2.49, SZ 28.37 +- 2.84\")\nprint(\"ICA runs that reached the 512-step limit, of 61 per seed:\", {k: [int(sum(r[\"steps_\" + k][i] >= 512 for r in res)) for i in range(len(res[0][\"steps_\" + k]))] for k in (\"a\", \"b\", \"fir\")})\nprint(f\"sch_002 and sch_021, one recording with epochs 1 s apart, authors' counts: {n[sample.index('sch_002')]} and {n[sample.index('sch_021')]}\")\n''')\n\nC[\"bim\"] = (\"claim:fig3-bimodality-hc claim:fig3-bimodality-sz\", '''\nrows = []\nfor c in A5 + B5 + CONDS[2:]:\n    h, s_ = bimodal(c, hc), bimodal(c, sz)\n    rows.append([NAMES.get(c, c), h[\"sig\"].sum(), (h[\"hi\"] > h[\"lo\"]).sum(), h[\"code\"].sum(), s_[\"sig\"].sum(), (s_[\"hi\"] > s_[\"lo\"]).sum(), s_[\"code\"].sum(), h[\"lo\"].mean(), h[\"hi\"].mean(), s_[\"lo\"].mean(), s_[\"hi\"].mean()])\nprint(\"Channels of 55 with mu(beta_hi) above mu(beta_lo): significant after FDR, higher at all, significant by the code's FDR rule; and the channel average of both slopes\")\nprint(pd.DataFrame(rows, columns=[\"condition\", \"HC sig\", \"HC higher\", \"HC code\", \"SZ sig\", \"SZ higher\", \"SZ code\", \"HC lo\", \"HC hi\", \"SZ lo\", \"SZ hi\"]).round(3).to_string(index=False))\nprint(\"Expected: HC 36 +- 3.6, SZ 35 +- 3.5\")\nprint(\"Without log interpolation, filter (a): HC\", bimodal(\"a0\", hc, \"lo_noint\", \"hi_noint\")[\"sig\"].sum(), \"SZ\", bimodal(\"a0\", sz, \"lo_noint\", \"hi_noint\")[\"sig\"].sum(), \"; filter (b): HC\", bimodal(\"b0\", hc, \"lo_noint\", \"hi_noint\")[\"sig\"].sum(), \"SZ\", bimodal(\"b0\", sz, \"lo_noint\", \"hi_noint\")[\"sig\"].sum())\nprint(\"SZ without sch_021: filter (a)\", bimodal(\"a0\", sz, keep=no21)[\"sig\"].sum(), \", filter (b)\", bimodal(\"b0\", sz, keep=no21)[\"sig\"].sum(), \", authors' preprocessed\", bimodal(\"authors\", sz, keep=no21)[\"sig\"].sum())\n\nxy = archive.positions(\"sch_002\")\nP = np.array([xy[ch] for ch in ei.CH])\naz, r_ = np.arctan2(-P[:, 1], -P[:, 0]), np.arccos(np.clip((P[:, 2] - 50) / np.linalg.norm(P - [0, 0, 50], axis=1), -1, 1))\npx, py = r_ * np.cos(az), r_ * np.sin(az)\n\n\ndef scalp(ax, v, vmax, sig=None, title=\"\", cmap=\"Blues\", vmin=0):\n    m = ax.scatter(px, py, c=v, s=70, cmap=cmap, vmin=vmin, vmax=vmax, edgecolors=\"#9c9c9c\", linewidths=0.5)\n    if sig is not None:\n        ax.scatter(px[sig], py[sig], marker=\"*\", s=14, color=\"#191919\", linewidths=0)\n    ax.set_title(title, loc=\"left\", fontsize=8)\n    ax.set_aspect(\"equal\")\n    ax.axis(\"off\")\n    return m\n\n\nfig, ax = plt.subplots(2, 3, figsize=(9, 5.6))\ntop = 0\nfor i, (g_, nm) in enumerate(((hc, \"HC\"), (sz, \"SZ\"))):\n    for j, c in enumerate((\"a0\", \"b0\", \"authors\")):\n        b = bimodal(c, g_)\n        top = max(top, (b[\"hi\"] - b[\"lo\"]).max())\n        m = scalp(ax[i, j], b[\"hi\"] - b[\"lo\"], 2.0, b[\"sig\"], f\"{nm}, {NAMES[c]}\")\nfig.colorbar(m, ax=ax, shrink=0.6, label=\"mu(beta_hi) - mu(beta_lo); star: adjusted p < 0.05\")\nprint(f\"Colour scale 0 to 2.0; largest value drawn {top:.2f}\")\nplt.show()\n''')\n\nC[\"fig1\"] = (\"claim:fig1-representative-slopes\", '''\nexp = {(\"HC\", \"F5\"): (1.26, 1.32), (\"HC\", \"P3\"): (0.91, 1.85), (\"SZ\", \"F5\"): (1.12, 1.11), (\"SZ\", \"P3\"): (0.91, 1.57)}\nfreq = np.arange(16, 721) / 16\nfor c in A5 + B5 + CONDS[2:]:\n    ok, pat, txt = [], [], []\n    for nm, g_ in ((\"HC\", hc), (\"SZ\", sz)):\n        sp = np.mean([r[c][\"spec\"] for r, k in zip(res, g_) if k], 0).T\n        b = bimodal(c, g_)\n        lo, hi = ei.slope(freq, sp, (1, 4), False), ei.slope(freq, sp, (20, 45), False)\n        for j, ch in enumerate((\"F5\", \"P3\")):\n            i = ei.CH.index(ch)\n            ok += [within(lo[j], exp[nm, ch][0], 0.1 * exp[nm, ch][0]), within(hi[j], exp[nm, ch][1], 0.1 * exp[nm, ch][1])]\n            pat.append(bool(b[\"sig\"][i]) == (ch == \"P3\"))\n            txt.append(f\"{nm} {ch} lo {lo[j]:.3f} hi {hi[j]:.3f} (adj. p {b['q'][i]:.4f})\")\n    print(f\"{NAMES.get(c, c):32s} pattern holds: {all(pat)!s:5s} slopes within 10%: {sum(ok)} of 8 | \" + \" | \".join(txt))\nprint(\"Paper:\", {f\"{a} {b}\": v for (a, b), v in exp.items()})\n''')\n\nC[\"topo3\"] = (\"claim:fig3-bimodality-topography\", '''\npre = lambda *q: np.array([re.match(r\"[A-Z]+\", ch.replace(\"Z\", \"\")).group() in q if ch != \"CZ\" else \"C\" in q for ch in ei.CH])\nimport re\nPO, CE = pre(\"P\", \"PO\", \"O\"), pre(\"C\", \"CP\")\nTF = {\"without FC\": pre(\"FP\", \"AF\", \"F\", \"FT\", \"T\"), \"with FC\": pre(\"FP\", \"AF\", \"F\", \"FT\", \"T\", \"FC\")}\nprint(\"Channels:\", {\"parieto-occipital\": int(PO.sum()), \"central\": int(CE.sum()), **{\"temporal-frontal \" + k: int(v.sum()) for k, v in TF.items()}}, \"; all 55 covered:\", bool((PO | CE | TF[\"with FC\"]).all()))\nfor c in A5 + B5 + CONDS[2:]:\n    line, full, po = [], [], []\n    for nm, g_ in ((\"HC\", hc), (\"SZ\", sz)):\n        b = bimodal(c, g_)\n        d = b[\"hi\"] - b[\"lo\"]\n        frac = {k: b[\"sig\"][v].mean() for k, v in {\"PO\": PO, \"C\": CE, **TF}.items()}\n        dif = {k: d[v].mean() for k, v in {\"PO\": PO, \"C\": CE, **TF}.items()}\n        p_ = all(frac[\"PO\"] > frac[k] and dif[\"PO\"] > dif[k] for k in TF)\n        c_ = all(frac[\"C\"] > frac[k] and dif[\"C\"] > dif[k] for k in TF)\n        full.append(p_ and c_)\n        po.append(p_)\n        line.append(f\"{nm} significant PO {frac['PO']:.2f} C {frac['C']:.2f} TF {frac['without FC']:.2f}/{frac['with FC']:.2f}, difference PO {dif['PO']:.2f} C {dif['C']:.2f} TF {dif['without FC']:.2f}/{dif['with FC']:.2f}\")\n    v = \"reproduced\" if all(full) else \"partially\" if all(po) or any(full) else \"not reproduced\"\n    print(f\"{NAMES.get(c, c):32s} {v:15s} \" + \" | \".join(line))\n''')\n\nC[\"means\"] = (\"claim:mean-slopes-no-group-difference\", '''\nfor b, nm in ((\"lo\", \"mu(beta_lo)\"), (\"hi\", \"mu(beta_hi)\")):\n    for c in (\"a0\", \"b0\", \"authors\"):\n        print(f\"\\\\n{nm}, {NAMES[c]}\")\n        print(networks(c, b, \"mean\")[[\"test\", \"HC\", \"SZ\", \"stat\", \"p\", \"p_FDR\"]].round(4).to_string())\nprint(\"\\\\nSmallest unadjusted and adjusted p over networks, and channels significant after FDR over the 55:\")\nfor c in A5 + B5 + CONDS[2:]:\n    q = {b: networks(c, b, \"mean\") for b in (\"lo\", \"hi\")}\n    print(f\"{NAMES.get(c, c):32s}\", {b: (round(d.p.min(), 3), round(d.p_FDR.min(), 3), int((channels(c, b, 'mean')[3] < 0.05).sum())) for b, d in q.items()})\nq = [networks(c, b, \"mean\", no21).p_FDR.min() for c in (\"a0\", \"b0\") for b in (\"lo\", \"hi\")]\nprint(\"Without sch_021, smallest adjusted p (filter a lo, hi; filter b lo, hi):\", np.round(q, 3))\n''')\n\nC[\"bb\"] = (\"claim:broadband-no-group-difference\", '''\nfor st, nm in ((\"mean\", \"mu(beta_bb)\"), (\"sd\", \"sigma(beta_bb)\")):\n    for c in (\"a0\", \"b0\", \"authors\"):\n        print(f\"\\\\n{nm}, {NAMES[c]}\")\n        print(networks(c, \"bb\", st)[[\"test\", \"HC\", \"SZ\", \"stat\", \"p\", \"p_FDR\"]].round(4).to_string())\nprint(\"\\\\nSmallest unadjusted and adjusted p over networks, and channels significant after FDR over the 55:\")\nfor c in A5 + B5 + CONDS[2:]:\n    q = {st: networks(c, \"bb\", st) for st in (\"mean\", \"sd\")}\n    print(f\"{NAMES.get(c, c):32s}\", {st: (round(d.p.min(), 3), round(d.p_FDR.min(), 3), int((channels(c, 'bb', st)[3] < 0.05).sum())) for st, d in q.items()})\nq = [networks(c, \"bb\", st, no21).p_FDR.min() for c in (\"a0\", \"b0\") for st in (\"mean\", \"sd\")]\nprint(\"Without sch_021, smallest adjusted p (filter a mean, SD; filter b mean, SD):\", np.round(q, 3))\n''')\n\nC[\"sdtable\"] = (\"claim:fig4-da-variability-reduced\", '''\nsig = {c: networks(c, \"hi\", \"sd\") for c in A5 + B5 + CONDS[2:]}\nfor c in CONDS:\n    print(f\"\\\\nsigma(beta_hi), {NAMES[c]}\")\n    print(sig[c][[\"test\", \"HC\", \"SZ\", \"stat\", \"p\", \"p_FDR\", \"sig_code_rule\"]].round(4).to_string())\n\n\ndef by_condition(net, center, value_hc, tol_hc, value_sz, tol_sz):\n    \"\"\"One network under every condition and seed; centre is mean or med, as the paper reports it.\"\"\"\n    rows = []\n    for c, d in sig.items():\n        r = d.loc[net]\n        rows.append([NAMES.get(c, c), r.test, r[\"HC_\" + center], r[\"SZ_\" + center], r.stat, r.p, r.p_FDR, within(r[\"HC_\" + center], value_hc, tol_hc), within(r[\"SZ_\" + center], value_sz, tol_sz)])\n    for c, k, nm in [(c, k, f\"{NAMES[c]}, without {n}\") for c in (\"a0\", \"b0\", \"authors\") for k, n in ((no21, \"sch_021\"), (no2, \"sch_002\"))]:\n        r = networks(c, \"hi\", \"sd\", k).loc[net]\n        rows.append([nm, r.test, r[\"HC_\" + center], r[\"SZ_\" + center], r.stat, r.p, r.p_FDR, within(r[\"HC_\" + center], value_hc, tol_hc), within(r[\"SZ_\" + center], value_sz, tol_sz)])\n    print(pd.DataFrame(rows, columns=[\"condition\", \"test\", \"HC \" + center, \"SZ \" + center, \"stat\", \"p\", \"p_FDR\", \"HC in tol.\", \"SZ in tol.\"]).round(4).to_string(index=False))\n\n\nprint(\"\\\\nDA under every condition (paper: mean 0.1264 against 0.0955, t = 2.7353, p = 0.0082, significant after FDR)\")\nby_condition(\"DA\", \"mean\", 0.1264, 0.0126, 0.0955, 0.0096)\nv = {c: ei.network_measure(S[c][\"hi_noint\"], \"sd\")[:, 2] for c in (\"a0\", \"b0\")}\nprint(\"\\\\nWithout log interpolation, DA:\", {c: tuple(np.round(ei.group_test(x[hc], x[sz])[1:], 4)) for c, x in v.items()})\n\nfig, ax = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True)\nrng = np.random.default_rng(zlib.crc32(b\"racz-2025/fig4-da-variability-reduced\"))  # horizontal jitter only\nfor x, c in zip(ax, (\"a0\", \"b0\", \"authors\")):\n    v = ei.network_measure(S[c][\"hi\"], \"sd\")\n    for g_, off, col, nm in ((hc, -0.18, HC_COLOR, \"HC\"), (sz, 0.18, SZ_COLOR, \"SZ\")):\n        for j in range(6):\n            x.scatter(j + off + rng.uniform(-0.09, 0.09, g_.sum()), v[g_, j], s=10, color=col, alpha=0.6, linewidths=0, label=nm if j == 0 else None)\n            x.plot([j + off - 0.14, j + off + 0.14], [v[g_, j].mean()] * 2, color=\"#191919\", lw=2)\n    x.set_xticks(range(6), NETS)\n    x.set_title(NAMES[c], loc=\"left\", fontsize=9)\n    x.set_ylim(0, 0.42)\n    print(f\"{NAMES[c]}: points from {v.min():.3f} to {v.max():.3f}; above the axis: {(v > 0.42).sum()} of {v.size}\")\nax[0].set_ylabel(\"sigma(beta_hi); bar: mean\")\nax[0].legend(frameon=False)\nplt.tight_layout()\nplt.show()\n''')\n\nC[\"vn\"] = (\"claim:fig4-vn-tendency\", '''\nprint(\"VN (paper: mean 0.1299 against 0.1004, t = 2.3317, p = 0.0232, not significant after FDR)\")\nby_condition(\"VN\", \"mean\", 0.1299, 0.013, 0.1004, 0.01)\n''')\nC[\"sm\"] = (\"claim:fig4-sm-tendency\", '''\nprint(\"SM (paper: median 0.0947 against 0.0728, Z = 2.0557, p = 0.0398, not significant after FDR)\")\nby_condition(\"SM\", \"med\", 0.0947, 0.0095, 0.0728, 0.0073)\nprint(\"\\\\nMann-Whitney test under every seed:\")\nfor c in A5 + B5:\n    v = ei.network_measure(S[c][\"hi\"], \"sd\")[:, 1]\n    t = ei.group_test(v[hc], v[sz], force=\"MWU\")\n    print(f\"  {c}: z = {t[3]:.3f}, p = {t[4]:.4f}\")\n''')\nC[\"rest\"] = (\"claim:fig4-val-fp-dmn-not-significant\", '''\nfor net, cen, *e in ((\"VAL\", \"med\", 0.1047, 0.0105, 0.0864, 0.0086), (\"FP\", \"mean\", 0.1297, 0.013, 0.1064, 0.0106), (\"DMN\", \"mean\", 0.1398, 0.014, 0.1134, 0.0113)):\n    print(f\"\\\\n{net} (paper: {'median' if cen == 'med' else 'mean'} {e[0]} against {e[2]})\")\n    by_condition(net, cen, *e)\n''')\n\nC[\"topo4\"] = (\"claim:fig4-topography\", '''\nLF = {\"without FC\": np.isin(ei.CH, \"FP1 AF3 F7 F5 F3\".split()), \"with FC\": np.isin(ei.CH, \"FP1 AF3 F7 F5 F3 FC5 FC3 FC1\".split())}\nmaps = {}\nfor c in A5 + B5 + CONDS[2:]:\n    h, s_, p, q = channels(c, \"hi\", \"sd\")\n    d = h - s_\n    maps[c] = (h, s_)\n    po, lf = [], []\n    for k, L_ in LF.items():\n        rest = ~(PO | L_)\n        po.append(d[PO].mean() > d[rest].mean())\n        lf.append(d[L_].mean() > d[rest].mean())\n    maj = (d > 0).sum() > 27.5\n    v = \"reproduced\" if maj and all(po) and all(lf) else \"partially\" if maj and all(po) != all(lf) else \"not reproduced\"\n    t = \" \".join(f\"[{k}: left frontal {d[L_].mean():.4f}, neither {d[~(PO | L_)].mean():.4f}]\" for k, L_ in LF.items())\n    print(f\"{NAMES.get(c, c):32s} {v:15s} HC above SZ at {(d > 0).sum()} of 55; difference parieto-occipital {d[PO].mean():.4f} {t}; channels p < 0.05: {(p < 0.05).sum()}, after FDR: {(q < 0.05).sum()}\")\nfig, ax = plt.subplots(2, 3, figsize=(9, 5.6))\nfor j, c in enumerate((\"a0\", \"b0\", \"authors\")):\n    for i, nm in enumerate((\"HC\", \"SZ\")):\n        m = scalp(ax[i, j], maps[c][i], 0.22, None, f\"{nm}, {NAMES[c]}\", vmin=0.06)\nfig.colorbar(m, ax=ax, shrink=0.6, label=\"sigma(beta_hi)\")\nlim = np.concatenate([np.concatenate(maps[c]) for c in (\"a0\", \"b0\", \"authors\")])\nprint(f\"Colour scale 0.06 to 0.22; values drawn {lim.min():.3f} to {lim.max():.3f}\")\nplt.show()\n''')\n\nC[\"s1\"] = (\"claim:figs1-low-range-variability-no-difference\", '''\nfor c in (\"a0\", \"b0\", \"authors\"):\n    print(f\"\\\\nsigma(beta_lo), {NAMES[c]}\")\n    print(networks(c, \"lo\", \"sd\")[[\"test\", \"HC\", \"SZ\", \"stat\", \"p\", \"p_FDR\"]].round(4).to_string())\nprint(\"\\\\nSmallest unadjusted and adjusted p over networks, and channels significant after FDR over the 55:\")\nfor c in A5 + B5 + CONDS[2:]:\n    d = networks(c, \"lo\", \"sd\")\n    print(f\"{NAMES.get(c, c):32s}\", round(d.p.min(), 3), round(d.p_FDR.min(), 3), int((channels(c, \"lo\", \"sd\")[3] < 0.05).sum()))\nprint(\"Without sch_021, smallest adjusted p (filters a, b):\", [round(networks(c, \"lo\", \"sd\", no21).p_FDR.min(), 3) for c in (\"a0\", \"b0\")])\n''')\n\nC[\"panss\"] = (\"claim:fig5-da-variability-panss-positive\", '''\ns = [p for p in sample if is_sz(p)]\nZ = pd.DataFrame({\"age\": demo.age[s].astype(float), \"sex\": (demo.sex[s] == \"m\").astype(float), \"edu\": demo.edu_years[s].astype(float), \"dur\": demo.years_scz[s].astype(float), \"cpz\": dose[s]})\nfilled = Z.fillna(Z.mean())\ntheirs = code_cor.loc[s, [\"age\", \"sex\", \"edu_years\", \"duration\", \"CPZ\"]].astype(float)\npos = panss[\"SUM(p)\"][s].astype(float).values\nprint(\"Positive scores equal the authors' table:\", bool((pos == code_cor.POS[s].values).all()))\n\n\ndef residual(y, X):\n    X = np.column_stack([np.ones(len(y)), X])\n    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]\n\n\ndef corr(cond, X, keep=None):\n    da = ei.network_measure(S[cond][\"hi\"], \"sd\")[sz, 2]\n    k = ~np.isnan(np.asarray(X, float)).any(1) if keep is None else keep\n    e, p = residual(da[k], np.asarray(X, float)[k]), residual(pos[k], np.asarray(X, float)[k])\n    a, b = ss.spearmanr(e, p), ss.pearsonr(e, p)\n    rule = \"Spearman\" if ei.not_normal(e) or ei.not_normal(p) else \"Pearson\"\n    return [int(k.sum()), a.statistic, a.pvalue, b.statistic, b.pvalue, rule], e, p\n\n\nrows = []\ndrop = np.array([p != \"sch_021\" for p in s])\nfor c in A5 + B5 + CONDS[2:]:\n    rows.append([NAMES.get(c, c), \"dataset, missing filled with the mean\", *corr(c, filled)[0]])\nfor c in (\"a0\", \"b0\", \"authors\", \"mix_fir\"):\n    rows.append([NAMES[c], \"dataset, complete cases\", *corr(c, Z)[0]])\n    rows.append([NAMES[c], \"authors' table (CPZ rows shifted)\", *corr(c, theirs)[0]])\n    rows.append([NAMES[c], \"dataset, filled, without sch_021\", *corr(c, filled, drop)[0]])\nprint(\"Paper: Spearman r = -0.3989, p = 0.0298, n = 30; tolerance 0.0399\")\nprint(pd.DataFrame(rows, columns=[\"slopes\", \"confounders\", \"n\", \"Spearman r\", \"p\", \"Pearson r\", \"p_\", \"code rule selects\"]).round(4).to_string(index=False))\n\nfig, ax = plt.subplots(1, 3, figsize=(10, 3), sharey=True)\nfor x, (c, X, nm) in zip(ax, ((\"a0\", filled, \"raw, filter (a)\"), (\"b0\", filled, \"raw, filter (b)\"), (\"authors\", theirs, \"authors' EEG and table\"))):\n    _, e, p = corr(c, X)\n    x.scatter(e, p, s=22, color=SZ_COLOR, linewidths=0)\n    x.set_title(nm, loc=\"left\", fontsize=9)\n    x.set_xlabel(\"adjusted sigma(beta_hi), DA\")\n    print(f\"{nm}: x {e.min():.3f} to {e.max():.3f}, y {p.min():.1f} to {p.max():.1f}, all inside the axes\")\nax[0].set_ylabel(\"adjusted positive PANSS\")\nplt.tight_layout()\nplt.show()\nprint(f\"{(time.time() - t_start) / 60:.1f} min since the start\")\n''')\n"
}
```

```
10 of 61 participants after 6.9 min
20 of 61 participants after 13.6 min
30 of 61 participants after 19.7 min
40 of 61 participants after 25.8 min
50 of 61 participants after 32.9 min
60 of 61 participants after 39.1 min
Sun Dec 27 09:21:11 UTC 2026
```

```
File created successfully at: /tmp/claude-1001/cells.py (file state is current in your context — no need to Read it back)
```

**Agent**

The full run finished in 40 minutes, inside the 60-minute limit. Now I'll run all the notebook cells against those cached results.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='entries/racz-2025/ei_slopes.py'; s=open(p).read()
s=s.replace('''    def epoch(self, pid''','''    def positions(self, pid):
        """Electrode positions (mm) from the .rs3 file: x to the left, y to the back, z up."""
        r = self.member(f"{pid}_ec.rs3").decode("utf-8-sig")
        t = re.search(r"SENSORS START_LIST.*?\\n(.*?)SENSORS END_LIST", r, re.S)[1].split()
        return dict(zip(self.labels(pid), np.array(t, float).reshape(-1, 3)))

    def epoch(self, pid''',1); open(p,'w').write(s)
c=open('/tmp/claude-1001/cells.py').read()
c=c.replace("import time\nimport warnings\nimport zlib\n","import re\nimport time\nimport warnings\nimport zlib\nfrom concurrent.futures import ThreadPoolExecutor\n",1).replace("from concurrent.futures import ThreadPoolExecutor\nwith Thr","with Thr").replace("import ei_slopes as ei\n","from scipy.signal import butter, sosfreqz\n\nimport ei_slopes as ei\n",1).replace("from scipy.signal import butter, sosfreqz\nf = np","f = np").replace("import re\nPO, CE","PO, CE")
# scalp projection: front is -y, left is +x
c=c.replace('''az, r_ = np.arctan2(-P[:, 1], -P[:, 0]), np.arccos(''','''az, r_ = np.arctan2(-P[:, 1], -P[:, 0]), np.arccos(''')
open('/tmp/claude-1001/cells.py','w').write(c)
E
cat > $TMPDIR/ex.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025'); sys.path.insert(0,os.environ['TMPDIR'])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from cells import C; import ei_slopes as ei
R=pickle.load(open(os.environ['TMPDIR']+'/full.pkl','rb')); ei.run_all=lambda *a,**k:R
n=[0]
def show(): n[0]+=1; plt.savefig(f"{os.environ['TMPDIR']}/fig{n[0]}.png",dpi=80,bbox_inches='tight'); plt.close('all')
plt.show=show; G={}
for k,(tag,src) in C.items():
    print(f'\n######## {k}'); exec(compile(src,k,'exec'),G)
E
timeout 200 python $TMPDIR/ex.py > $TMPDIR/ex.log 2>&1; tail -3 $TMPDIR/ex.log; wc $TMPDIR/ex.log; head -c 24000 $TMPDIR/ex.log
```

```
raw, filter (b): x -0.064 to 0.085, y -8.3 to 13.7, all inside the axes
authors' EEG and table: x -0.056 to 0.069, y -8.4 to 13.5, all inside the axes
1.1 min since the start
  693  6935 54819 /tmp/claude-1001/ex.log

######## setup

######## load
schizophrenia_EI_dynamics_table.xlsx MD5 c50c01d570bf969c3fc2f7760de7ba5d (record: c50c01d570bf969c3fc2f7760de7ba5d)
EEG recordings in the zip: 77 (38 SZ, 39 HC). Paper: 38 SZ and 39 HC enrolled.
Participants in the workbook: 50 SZ and 41 HC codes
Final sample in the authors' list: 30 SZ, 31 HC (paper: 30 and 31); all have EEG: True; all in the workbook: True
Epoch lengths (s): [30]

Header values over all recordings:
n_channels   fs format order unit
        69 1000  FLOAT  SAMP   uV
File size equals samples x channels x 4 bytes in 77 of 77
Duration (s): median 121.6, 109.7 to 304.2; over 150 s: {'sch_033': 303.6, 'sch_034': 300.6, 'sch_036': 304.2, 'sch_122': 302.5, 'sch_132': 227.2} (Methods: two minutes)
Recording dates: 2016-11-10 19:28:38 to 2018-06-04 14:53:30 (Methods: May 2016 to July 2018)
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/######## sdtable/,$p' $TMPDIR/ex.log | cut -c1-330 | head -c 29500
```

```
######## sdtable

sigma(beta_hi), raw, filter (a)
    test      HC      SZ    stat       p   p_FDR  sig_code_rule
net                                                            
VN   MWU  0.1273  0.1020  2.1856  0.0288  0.0865          False
SM   MWU  0.1090  0.0846  1.6662  0.0957  0.1913          False
DA     t  0.1300  0.1008  2.2842  0.0260  0.0865          False
VAL  MWU  0.1177  0.0904  1.3921  0.1639  0.2458          False
FP   MWU  0.1320  0.1050  1.1325  0.2574  0.3089          False
DMN    t  0.1481  0.1341  0.9292  0.3566  0.3566          False

sigma(beta_hi), raw, filter (b)
    test      HC      SZ    stat       p   p_FDR  sig_code_rule
net                                                            
VN     t  0.1386  0.1069  2.3499  0.0221  0.0914          False
SM   MWU  0.1038  0.0849  1.3777  0.1683  0.3366          False
DA     t  0.1287  0.1010  2.2173  0.0305  0.0914          False
VAL  MWU  0.1057  0.0871  0.9305  0.3521  0.3521          False
FP   MWU  0.1295  0.1029  1.0459  0.2956  0.3521          False
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/######## bb/,/######## sdtable/p' $TMPDIR/ex.log | tail -32; sed -n '/######## topo4/,$p' $TMPDIR/ex.log | cut -c1-400; ls $TMPDIR/fig*.png
```

```
VAL  MWU  0.0686  0.0803 -0.5266  0.5985  0.8231
FP   MWU  0.0895  0.0786  0.4400  0.6599  0.8231
DMN  MWU  0.1050  0.0817  0.2236  0.8231  0.8231

sigma(beta_bb), authors' preprocessed
    test      HC      SZ    stat       p   p_FDR
net                                             
VN     t  0.0824  0.0804  0.2359  0.8144  0.9423
SM     t  0.0827  0.0816  0.1153  0.9086  0.9423
DA   MWU  0.0699  0.0673 -0.5121  0.6086  0.9423
VAL    t  0.0747  0.0740  0.0727  0.9423  0.9423
FP   MWU  0.0779  0.0663  0.5121  0.6086  0.9423
DMN    t  0.0877  0.0866  0.1091  0.9135  0.9423

Smallest unadjusted and adjusted p over networks, and channels significant after FDR over the 55:
raw, filter (a)                  {'mean': (np.float64(0.614), np.float64(0.943), 0), 'sd': (np.float64(0.549), np.float64(0.925), 0)}
a1                               {'mean': (np.float64(0.647), np.float64(0.915), 0), 'sd': (np.float64(0.402), np.float64(0.983), 0)}
a2                               {'mean': (np.float64(0.714), np.float64(0.942), 0), 'sd': (np.float64(0.53), np.float64(0.96), 0)}
a3                               {'mean': (np.float64(0.651), np.float64(0.922), 0), 'sd': (np.float64(0.445), np.float64(0.994), 0)}
a4                               {'mean': (np.float64(0.634), np.float64(0.934), 0), 'sd': (np.float64(0.446), np.float64(0.983), 0)}
[... 117 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; python - <<'E'
p='/tmp/claude-1001/cells.py'; c=open(p).read()
c=c.replace('''         "mix_fir": "raw,''','''         "mix_fir": "raw,''')
c=c.replace('''own ICA"}
S = {''','''own ICA"}
NAMES.update({f"{k}{i}": f"raw, filter ({k}), seed + {i}000" for k in "ab" for i in range(1, 5)})
S = {''')
c=c.replace("{b: (round(d.p.min(), 3), round(d.p_FDR.min(), 3), int(","{b: (round(float(d.p.min()), 3), round(float(d.p_FDR.min()), 3), int(").replace("{st: (round(d.p.min(), 3), round(d.p_FDR.min(), 3), int(","{st: (round(float(d.p.min()), 3), round(float(d.p_FDR.min()), 3), int(")
c=c.replace("[round(networks(c, \"lo\", \"sd\", no21).p_FDR.min(), 3)","[round(float(networks(c, \"lo\", \"sd\", no21).p_FDR.min()), 3)")
c=c.replace("{c: tuple(np.round(ei.group_test(x[hc], x[sz])[1:], 4)) for","{c: [round(float(q), 4) for q in ei.group_test(x[hc], x[sz])[1:]] for")
c=c.replace("maps[c][i], 0.22,","maps[c][i], 0.20,").replace("vmin=0.06)","vmin=0.10)").replace("Colour scale 0.06 to 0.22","Colour scale 0.10 to 0.20")
c=c.replace(":32s}",":34s}")
open(p,'w').write(c)
E
cat > $TMPDIR/build.py <<'E'
import sys,yaml,nbformat as nf,textwrap; sys.path.insert(0,'/tmp/claude-1001')
from cells import C
cl={c['id']:c for c in yaml.safe_load(open('claims/racz-2025.yaml'))['claims']}
nb=nf.v4.new_notebook(metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}); k=[0]
def md(t): c=nf.v4.new_markdown_cell(t.strip()); c['id']=f'c{k[0]:03d}'; k[0]+=1; nb.cells.append(c)
def code(n):
    tag,s=C[n]; c=nf.v4.new_code_cell(s.strip()); c['id']=f'c{k[0]:03d}'; k[0]+=1
    if tag: c.metadata['tags']=tag.split()
    nb.cells.append(c)
def claim(*ids): md('\n\n'.join(f"## {i}\n\n> {' '.join(cl[i]['statement'].split())}" for i in ids))
OUT=yaml.safe_load(open('/tmp/claude-1001/outcomes.yaml'))
md("""
# Reproducing Racz et al. (2025) from Zenodo 14808296

**Paper.** Racz FS, Farkas K, Becske M, Molnar H, Fodor Z, Mukli P, Csukly G (2025). Reduced temporal
variability of cortical excitation/inhibition ratio in schizophrenia. *Schizophrenia* 11, 20.
[doi:10.1038/s41537-025-00568-3](https://doi.org/10.1038/s41537-025-00568-3). The claims file was written from the
published open access article (Europe PMC, PMC11836122) with its supplement.

**Dataset.** [Zenodo 14808296](https://zenodo.org/records/14808296), doi:10.5281/zenodo.14808296, pinned because the
paper's Data availability statement cites this record. It is also the only version of the deposit. Files read:
`schizophrenia_EI_dynamics_table.xlsx` (MD5 c50c01d570bf969c3fc2f7760de7ba5d, checked below) and
`sch_resting_64ch_ec.zip` (MD5 in the record 72ee823927bf2de20faa298664e9d160), which is read in place and only in
part, so its MD5 is not checked. Recordings read whole are checked against the CRC-32 the zip stores.

**Outside inputs.** From the paper's code repository, `samuelracz/schizophrenia_EI_variability` at commit c8acc84:
the list of the 61 participants and their 30 s epochs, the authors' preprocessed EEG, and their demographics table.
From `irenne/MARA` at commit 24e3671: the training data and head model of MARA, the artifact classifier the paper uses.

**What decides an outcome.** The dataset's raw EEG, preprocessed as the Methods say. The Methods' "4th order zero-phase
Butterworth" has two readings and both are run: (a) a 4th order design run forward and backward, (b) a 2nd order design run
forward and backward. Results from the authors' preprocessed EEG and from the authors' own filters or component choice are
shown beside them as variants, to tell a difference in preprocessing from a difference in the finding.

**Random draws.** The ICA starts and visits samples at random. All claims share one ICA per participant and filter, so its
seed is taken from the claim about the ICA, `racz-2025/methods-rejected-components`, with four more seeds (plus 1000 to 4000).

SZ is schizophrenia, HC healthy control. beta_lo, beta_hi and beta_bb are the slopes over 1 to 4, 20 to 45 and 1 to 45 Hz,
mu their mean and sigma their standard deviation over 12 windows. Networks: VN visual, SM somatomotor, DA dorsal attention,
VAL ventral attention and limbic, FP frontoparietal, DMN default mode.

| Claim | Data | Status |
|---|---|---|
"""+'\n'.join(f'| {i} | dataset | tested |' for i in cl))
code('setup'); md("## Data check\n\nWhat the record holds, against the paper's description."); code('load')
md("""The record has the raw EEG of all 38 patients and 39 controls the paper enrolled, and every participant of the final sample.
The workbook has more codes (50 and 41) than there are recordings. No file says who is a patient, which 61 participants were analyzed or which
30 s were used: the group follows from the code number, and the rest is in the paper's code repository. Five recordings last
227 to 304 s, where the Methods say two minutes.""")
md("### Two recordings are deposited twice"); code('dup')
md("""`sch_002` and `sch_021` hold the same bytes, and so do `sch_108` and `sch_110`, although the workbook describes four different people. The
first pair matters for the paper: both patients are in its final sample, with epochs that overlap by 29 of 30 s, and the authors'
preprocessed epochs of the two are the same signal (median correlation 0.882 after separate ICA cleaning, against 0.008 for
another patient). So the sample of 30 patients holds 29 distinct recordings. The files do not say which participant a
shared recording belongs to. The claims are tested on the paper's sample of 30, and again without `sch_021` and without `sch_002`.""")
md("### Channels"); code('chan')
md("""The Methods list AF7, AF8 and AFz among the electrodes removed as noisy. The files have no such electrodes. The nine channels
that separate the files from the 55 analyzed ones are F1, F2, FCZ, TP7, TP8, M1, M2, CB1 and CB2.""")
md("### Medication of sch_027, missing values and dates"); code('fill'); code('miss')
md("""Every dose in the row of `sch_027` is the dose of `sch_001` plus one, which is what dragging a cell down in a spreadsheet does. That these are not
real prescriptions is consistent with the data, not proven; a dose of 151 or 901 mg is unusual and the sheet of current medication lists only
Rivotril. In the final sample one patient has no years in education and one no CPZ dose.""")
md("""## Slopes of every participant

Per participant: the 30 s epoch is streamed, brought to 256 Hz, filtered, cleaned with ICA and MARA, re-referenced, cut into 12 windows
of 8 s and passed through IRASA (`ei_slopes.py` gives the source of every parameter). This takes most of the notebook's time.""")
code('run'); code('epochcheck')
md("""ICA cleaning and re-referencing are linear mixtures of channels, so the authors' preprocessed epoch must be a linear mixture of the raw one. It is, for all
61 participants, which ties each raw file and its epoch to the one the paper analyzed.""")
md("### Which filter the authors' preprocessed EEG went through"); code('filter')
md("""The authors' preprocessed EEG did not go through the filter the Methods describe. It keeps nearly all power between 0.2 and 0.5 Hz, where a 0.5 Hz Butterworth
high-pass removes most of it, and it is flat to 99 Hz and falls to half near 110 Hz, where the 100 Hz Butterworth low-pass is at a quarter
or less from 100 Hz up. The upper side and the notches are those of the EEGLAB FIR filters in the template `script_00`, whose comments say the article used the Butterworth filter in their
place. The variant "authors' filter" uses these FIR filters and no high-pass.

This matters for the slopes: IRASA at 45 Hz with a factor of 2.6 uses power at 117 Hz, so the low-pass reaches beta_hi, and the
high-pass reaches beta_lo.""")
md("## Measures and tests"); code('measures')
R=lambda i: md('**Result: '+OUT[i][0]+'.** '+' '.join(OUT[i][1].split()))
claim('table1-groups-matched'); code('groups'); R('table1-groups-matched')
claim('table1-clinical-characteristics'); code('clinical'); R('table1-clinical-characteristics')
md("### The CPZ doses in the paper's analysis table are shifted by one row"); code('cpz')
md("""For the five patients of the sample between `sch_026` and `sch_031` the authors' table carries the dose of the previous participant (for `sch_029` the two are equal, so
nothing changes). The dataset's own dose sheet agrees with its drug columns (`sch_025`, Leponex 450 and Amitrex 400, has the 1019 that the authors'
table gives to `sch_026`, who takes Olanzapin 7.5), so the shift is in the authors' table. It enters Table 1 and the regression behind Figure 5.""")
claim('methods-rejected-components'); code('rejected'); R('methods-rejected-components')
claim('fig3-bimodality-hc','fig3-bimodality-sz'); code('bim'); R('fig3-bimodality-hc'); R('fig3-bimodality-sz')
claim('fig1-representative-slopes'); code('fig1'); R('fig1-representative-slopes')
claim('fig3-bimodality-topography'); code('topo3'); R('fig3-bimodality-topography')
claim('mean-slopes-no-group-difference'); code('means'); R('mean-slopes-no-group-difference')
claim('broadband-no-group-difference'); code('bb'); R('broadband-no-group-difference')
claim('fig4-da-variability-reduced'); code('sdtable'); R('fig4-da-variability-reduced')
claim('fig4-vn-tendency'); code('vn'); R('fig4-vn-tendency')
claim('fig4-sm-tendency'); code('sm'); R('fig4-sm-tendency')
claim('fig4-val-fp-dmn-not-significant'); code('rest'); R('fig4-val-fp-dmn-not-significant')
claim('fig4-topography'); code('topo4'); R('fig4-topography')
claim('figs1-low-range-variability-no-difference'); code('s1'); R('figs1-low-range-variability-no-difference')
claim('fig5-da-variability-panss-positive'); code('panss'); R('fig5-da-variability-panss-positive')
md("""
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome | From the authors' preprocessed EEG |
|---|---|---|
"""+'\n'.join(f'| {i} | {OUT[i][0]} | {OUT[i][2]} |' for i in cl)+"""

**What decides the differences.** With the authors' preprocessed EEG the port of the analysis gives the paper's numbers for every test. The dataset's raw EEG gives
them closely as well once the authors' own filters and component removal are applied (DA 0.1271 against 0.0959, adjusted p = 0.0476; 34 and 31 bimodal channels). With the Methods'
Butterworth filter and a new ICA, the reduction of sigma(beta_hi) in SZ keeps its direction and size but does not pass FDR, and its unadjusted p
depends on the ICA seed; and all 55 channels are bimodal.

**How the analysis differs from the paper's.** It is a Python port of the MATLAB code. The ICA is a port of EEGLAB's extended Infomax with stated seeds, and MARA is a port that uses the
plugin's own training data. The filter order is run in both readings. Missing values in the regression of Figure 5 are filled with the mean, as in the authors' table. Regions of the scalp maps are read from the electrode names.

**What was found about the dataset.** Two pairs of participants share one recording (`sch_002` and `sch_021`, `sch_108` and `sch_110`). The medication row of `sch_027` looks like a
spreadsheet fill of `sch_001`. One year of education and one CPZ dose are missing in the final sample, and six habit entries are stored as dates. AF7, AF8 and AFz, named in the Methods, are not in the files.
Nothing in the record says which participants and epochs the paper used.

**What was found about the paper.** Its preprocessed EEG did not go through the stated Butterworth filter. Its CPZ doses are shifted by one row for the patients `sch_026` to `sch_031`. The numbers of removed components it prints are not those of
its preprocessed files (27.59 on average, not 26.55). Its 30 patients include one recording twice.
""")
nf.validate(nb); nf.write(nb,'entries/racz-2025/reproduce_racz_2025.ipynb')
E
cat > $TMPDIR/outcomes.yaml <<'E'
table1-groups-matched: [reproduced, "None of the three differs. Sex is 11 F and 19 M against 13 F and 18 M (p = 0.6737), mean age 33.07 against 33.06 years (p = 0.9993), and median education 16 against 16 years (p = 0.2643 on the 29 patients with a value). With the 17 years the authors' table has for `sch_046` the paper's z = 1.0439 and p = 0.2965 come out.", not applicable]
table1-clinical-characteristics: [reproduced, "All six means are within 10%. Duration and the four PANSS scores equal the paper's to its last digit. The CPZ dose is 410.5 over the 29 patients with a value, against 394.16; the next cell shows why it differs.", not applicable]
methods-rejected-components: [partially reproduced, "The groups do not differ (t-test p = 0.51 with filter (a) and 0.71 with (b), and 0.51 or more under all five seeds), but MARA removes fewer components than the paper says, 18.8 on average with either filter (HC 19.6 and SZ 18.0 with (a)) against 26.55, and all three means are out of tolerance. With the authors' filters the same port removes 28.1 (HC 26.9, SZ 29.3), so the gap goes with the filter; in that variant 33 of 61 ICA runs reached the step limit. The authors' preprocessed files show 27.59 removed (HC 26.68, SZ 28.53, p = 0.349), which is not the printed 26.55, 24.94 and 28.37 either.", "partially (27.59, HC 26.68, SZ 28.53)"]
fig3-bimodality-hc: [partially reproduced, "HC. The high range is steeper than the low range, but at all 55 channels under both filter readings and all seeds, not at 36, so the count is out of tolerance. The authors' preprocessed EEG gives 36. The filter makes the difference: with the authors' component removal kept, the Butterworth filter gives 55 and the authors' filters give 34. With the authors' filters and a new ICA no channel is significant, so the count also depends on the components removed.", "reproduced (36)"]
fig3-bimodality-sz: [partially reproduced, "SZ. As in HC, all 55 channels are significant under both filter readings and all seeds, not 35. The authors' preprocessed EEG gives 35, and 29 without the duplicated recording of `sch_021`. With the authors' component removal the Butterworth filter gives 55 and the authors' filters give 31.", "reproduced (35)"]
fig1-representative-slopes: [not reproduced, "The high range is significantly steeper at F5 as well as at P3 in both groups (all adjusted p below 0.0001) under both filter readings and all seeds, so the pattern does not hold, and none of the eight slopes is within 10%. With filter (a), F5 in HC has 0.747 and 1.502 where the figure prints 1.26 and 1.32. The authors' preprocessed EEG gives the pattern and all eight slopes, and the raw EEG with the authors' filters and components gives the pattern and seven of eight.", reproduced]
fig3-bimodality-topography: [not reproduced, "Every channel is significant, so the fraction of significant channels is 1.00 in every region and cannot be higher in one. The size of the difference does follow the paper in both groups and under both readings of the regions: with filter (a) it is 1.36 parieto-occipital and 1.33 central against 1.11 and 1.16 temporal-frontal in HC, and 1.30 and 1.20 against 0.97 and 1.03 in SZ. The authors' preprocessed EEG meets the whole criterion.", reproduced]
mean-slopes-no-group-difference: [reproduced, "No network differs in mu(beta_lo) or mu(beta_hi). The smallest adjusted p is 0.377 with filter (a) and 0.396 with filter (b), and it is 0.36 or more under all seeds. No single channel differs after FDR either. The authors' preprocessed EEG agrees (smallest adjusted p 0.239), and so does the sample without `sch_021`.", reproduced]
broadband-no-group-difference: [reproduced, "No network differs in mu(beta_bb) or sigma(beta_bb). The smallest adjusted p is 0.925 with filter (a) and 0.823 with (b), and the smallest unadjusted p is 0.549 and 0.546. Over all seeds the smallest unadjusted p is 0.223. No channel differs after FDR.", reproduced]
fig4-da-variability-reduced: [partially reproduced, "sigma(beta_hi) in DA is lower in SZ, and both means are within tolerance (0.1300 against 0.1008 with filter (a), 0.1287 against 0.1010 with (b)), but only the unadjusted p is below 0.05 (0.0260 and 0.0305; adjusted 0.0865 and 0.0914). The outcome depends on the ICA seed: the unadjusted p is 0.026 to 0.096 over the five seeds with (a) and 0.031 to 0.114 with (b), and above 0.05 in three of the ten runs, which would be not reproduced; the adjusted p is never below 0.05. The means stay within tolerance in all ten. The authors' preprocessed EEG gives the paper's result exactly (0.1264 against 0.0955, t = 2.7353, adjusted p = 0.0493), and the raw EEG gives it with the authors' component removal under either filter (adjusted p 0.0261 and 0.0476). Dropping one of the two patients who share a recording strengthens the difference in the authors' data (adjusted p 0.0321 and 0.0242).", reproduced]
fig4-vn-tendency: [reproduced, "In VN sigma(beta_hi) is lower in SZ with an unadjusted p of 0.0288 with filter (a) and 0.0221 with (b), adjusted 0.0865 and 0.0914, and both means are within tolerance (0.1368 against 0.1074, 0.1386 against 0.1069). With (a) the normality test selects the Mann-Whitney test, where the paper reports a t-test. One of the ten seed runs (filter (a), plus 2000) has p = 0.0772, which would be not reproduced.", reproduced]
fig4-sm-tendency: [not reproduced, "In SM the median of sigma(beta_hi) is lower in SZ (0.1090 against 0.0846 with filter (a), 0.1038 against 0.0849 with (b)), but the unadjusted p is 0.0957 and 0.1683, and it is above 0.05 in all ten seed runs. The authors' preprocessed EEG gives the paper's medians and p = 0.0398.", reproduced]
fig4-val-fp-dmn-not-significant: [partially reproduced, "SZ is lower and not significant in VAL, FP and DMN under both filter readings and all seeds (smallest unadjusted p 0.1175). Not all values are within tolerance: the DMN mean in SZ is 0.1341 with (a) and 0.1277 with (b) against 0.1134, and it is out in all ten runs; with (a) the VAL median in HC (0.1177) and the FP mean in SZ (0.1194) are out too.", reproduced]
fig4-topography: [partially reproduced, "With filter (a), sigma(beta_hi) is higher in HC at 51 of 55 channels, and the difference is largest over the parieto-occipital channels (0.0296 against 0.0204 and 0.0200 over the channels in neither region). The left frontal channels do not stand out (0.0176 without the FC channels, 0.0200 with them). With filter (b) they do, narrowly (0.0174 against 0.0162, 0.0190 against 0.0156), which would be reproduced. Reading (a) is adopted. The left frontal part is not stable: over the seeds it holds in two of five runs with (a) and three of five with (b), while the majority of channels and the parieto-occipital part hold in all ten. The authors' preprocessed EEG shows both regions.", reproduced]
figs1-low-range-variability-no-difference: [reproduced, "No network differs in sigma(beta_lo). The smallest adjusted p is 0.563 with filter (a) and 0.903 with (b), and 0.449 or more under all seeds. No channel differs after FDR. The authors' preprocessed EEG agrees (smallest adjusted p 0.891).", reproduced]
fig5-da-variability-panss-positive: [not reproduced, "The correlation is negative but weaker and not significant, Spearman r = -0.2445 (p = 0.1929) with filter (a) and -0.1933 (p = 0.3060) with (b), and -0.1933 to -0.2445 over all ten seed runs. Complete cases and the authors' table of confounders give the same outcome. The authors' preprocessed EEG with their table gives the paper's r = -0.3989 (p = 0.0290); with the dataset's CPZ doses in place of the shifted ones it is -0.4154 (p = 0.0225), so the row shift does not carry the finding. The raw EEG with the authors' component removal gives -0.3851 and -0.4305. The choice of components decides this result.", reproduced]
E
python $TMPDIR/build.py
cat > entries/racz-2025/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numba
numpy
openpyxl
pandas
requests
scipy
statsmodels
E
cat > entries/racz-2025/entry.yaml <<'E'
schema_version: 1
name: racz-2025
type: reproduction
title: Temporal variability of EEG spectral slopes in schizophrenia (Racz et al. 2025)
description: Tests the findings of Racz et al. (2025) on Zenodo 14808296, the raw eyes-closed EEG and
  clinical data of 38 patients with schizophrenia and 39 controls. It preprocesses the raw EEG (ICA and
  MARA), estimates low- and high-range spectral slopes with IRASA in 12 sliding windows, and compares their
  mean and variability between groups. The authors' preprocessed EEG is analyzed beside it, to tell a
  difference in preprocessing from a difference in the finding.
license: Apache-2.0
notebooks:
- path: reproduce_racz_2025.ipynb
  title: Reproducing Racz et al. (2025) from Zenodo 14808296
  runtime_minutes: 45
helpers:
- ei_slopes.py
related:
- id: zenodo:14808296/14808296
  relation: uses_data
- id: doi:10.1038/s41537-025-00568-3
  relation: reproduces
E
python tools/entry.py lock entries/racz-2025 2>&1 | tail -3; (python $TMPDIR/ex.py > $TMPDIR/ex2.log 2>&1; tail -1 $TMPDIR/ex2.log; grep -c "np.float" $TMPDIR/ex2.log); uv pip list 2>/dev/null | grep -iE "^(numpy|numba|scipy|statsmodels) "; grep -E "^(numpy|numba|scipy|statsmodels)==" entries/racz-2025/requirements.lock.txt; python tools/entry.py check entries/racz-2025; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/build.py", line 1, in <module>
    import sys,yaml,nbformat as nf,textwrap; sys.path.insert(0,'/tmp/claude-1001')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'yaml'
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
1.6 min since the start
0
numba                     0.68.1
numpy                     2.5.5
scipy                     1.18.1
statsmodels               0.15.0
grep: entries/racz-2025/requirements.lock.txt: No such file or directory
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Sun Dec 27 09:25:43 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/ve/bin/activate; uv pip install -q pyyaml 2>&1|tail -1; python $TMPDIR/build.py && deactivate; python tools/entry.py lock entries/racz-2025 2>&1 | tail -3; grep -E "^(numpy|numba|scipy|statsmodels|pandas)==" entries/racz-2025/requirements.lock.txt; python tools/entry.py check entries/racz-2025; git status --short | head; cat entries/racz-2025/entry.yaml | grep python; grep -nE "—|–|rather" entries/racz-2025/*; ls -a entries/racz-2025
```

```
wrote racz-2025/requirements.lock.txt (Python 3.13, with hashes)
numba==0.68.1 \
numpy==2.5.5 \
pandas==3.1.2 \
scipy==1.18.1 \
statsmodels==0.15.0 \
0 error(s)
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
python: "3.13"
grep: entries/racz-2025/__pycache__: Is a directory
.
[... 7 more lines not kept]
```

**Agent**

The check passes. Now the clean-environment run, which streams everything from Zenodo and should take about 45 minutes. I'll write the attempt record and README at the same time.

**Agent calls Bash**

```bash
timeout 5000 python tools/entry.py run entries/racz-2025 2>&1 | tail -15; date -u; ls executed/racz-2025
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,re
T='/tmp/claude-1001/'
OUT=yaml.safe_load(open(T+'outcomes.yaml'))
cl=[c['id'] for c in yaml.safe_load(open('claims/racz-2025.yaml'))['claims']]
FILTER="The Methods' 4th order zero-phase Butterworth filter has two readings, and both are run, (a) a 4th order design forward and backward and (b) a 2nd order design forward and backward. Measured values are those of (a)."
PORT="Python port of the MATLAB analysis. ICA is a port of EEGLAB's extended Infomax with its default constants. MARA is a port of MARA.m that uses the plugin's own training data and head model. The IRASA port gives the paper's network statistics to the printed digits on the authors' preprocessed EEG."
SEED="The paper gives no ICA seed. One seed, that of the claim methods-rejected-components, serves all claims, with four more as the protocol asks."
RES="Resampling to 256 Hz, notch length and edge padding follow the defaults of the EEGLAB functions that script_00_preproc_ec_mara.m calls (pop_resample, pop_eegfiltnew)."
EP="Participants and 30 s epochs are from miscellaneous/fnames_times_ec.mat of the paper's code, as the claims file says; the dataset does not give them."
DUP="The 30 patients include sch_002 and sch_021, whose files hold one recording. The result without either is shown."
eeg=[FILTER,PORT,SEED,RES,EP,DUP]
dev={i:list(eeg) for i in cl}
dev['table1-groups-matched']=["Participants are from the list in the paper's code, as the claims file says.","sch_046 has no years in education in the dataset, so education is tested on 29 patients. The authors' table with a value for it is a variant."]
dev['table1-clinical-characteristics']=["Participants are from the list in the paper's code, as the claims file says.","sch_050 has no CPZ dose in the dataset, so its mean is over 29 patients. The authors' table fills it with the mean of the others."]
dev['fig1-representative-slopes'].append("Assumed, as the criterion says, that roughly equal means not significant by the test of Figure 3. The paper gives no threshold for the phrase.")
dev['fig3-bimodality-topography'].append("Assumed, as the criterion says, that the regions are those of the 10-10 electrode names, compared by their fraction of significant channels and their average difference. The paper reads the maps by eye. Both readings of the temporal-frontal region are run.")
dev['fig4-topography'].append("Assumed, as the criterion says, that the regions are those of the 10-10 electrode names, compared by their average difference with the channels in neither region, and that generally reduced means at more than half of the channels.")
dev['fig4-topography'].append("Assumed reading (a) of the filter order, as the two readings give different outcomes. The Methods say '4th order zero-phase Butterworth filter', and the order given to a Butterworth design that is then run forward and backward is the usual meaning in MATLAB practice. With (b) the outcome would be reproduced.")
dev['fig4-vn-tendency'].append("The normality test selects the Mann-Whitney test with reading (a), where the paper reports a t-test. The means are compared with the paper's means.")
dev['fig5-da-variability-panss-positive'].append("The dataset lacks years in education for sch_046 and the CPZ dose of sch_050. They are filled with the mean of the other patients, as the authors' table does (sheet SZ_correlation_analysis of miscellaneous/demographics_table.xlsx). Complete cases and the authors' table are variants with the same outcome.")
dev['fig5-da-variability-panss-positive'].append("CPZ doses are the dataset's, not those of the authors' table, which are shifted by one row for sch_026 to sch_031.")
meas={'table1-groups-matched':[11,13,33.07,33.06,16,16],'table1-clinical-characteristics':[8.17,410.52,60.63,30.10,15.90,14.63],'methods-rejected-components':[18.82,19.61,18.00],
'fig1-representative-slopes':[.747,1.502,.406,2.531,.704,1.696,.334,2.173],'fig3-bimodality-hc':55,'fig3-bimodality-sz':55,'fig4-da-variability-reduced':[.1300,.1008],'fig4-vn-tendency':[.1368,.1074],
'fig4-sm-tendency':[.1090,.0846],'fig4-val-fp-dmn-not-significant':[.1177,.0904,.1383,.1194,.1481,.1341],'fig5-da-variability-panss-positive':-.2445}
extra={
'table1-clinical-characteristics':"Standard deviations are 8.57, 404.27, 17.74, 9.05, 5.70 and 5.12 (paper 8.57, 346.01, 17.74, 9.05, 5.70 and 5.12).",
'methods-rejected-components':"Range of the mean over the five seeds, all participants, 18.64 to 18.84 with (a) and 18.62 to 18.84 with (b). The port's counts correlate with those read from the authors' files (r = 0.87 with (a)). Question for the authors, which filters and ICA run gave the printed counts.",
'fig3-bimodality-hc':"Question for the authors, which filters the published result used (see the findings).",
'fig3-bimodality-sz':"Question for the authors, which filters the published result used (see the findings).",
'fig1-representative-slopes':"Question for the authors, what makes two slopes roughly equal.",
'fig3-bimodality-topography':"Question for the authors, which channels form each region. The outcome is the same under both readings.",
'fig4-topography':"Questions for the authors, which channels form the left frontal cluster, and which filter order is meant.",
'fig4-da-variability-reduced':"DA is also the only network the paper's data have as significant; with the raw EEG no network is significant after adjustment.",
'fig4-sm-tendency':"Range over the seeds, median HC 0.1017 to 0.1105 and SZ 0.0805 to 0.0860, Mann-Whitney p 0.0957 to 0.1917. In one run (filter (b), plus 2000) the normality test selects a t-test (p = 0.0734).",
'fig4-vn-tendency':"Range over the ten seed runs, mean HC 0.1341 to 0.1386 and SZ 0.1063 to 0.1089.",
'fig4-val-fp-dmn-not-significant':"Range over the ten seed runs, DMN mean in SZ 0.1270 to 0.1350.",
}
out=[]
for i in cl:
    o,n,_=OUT[i]; d={'claim':i,'outcome':o.replace(' ','_'),'notebook':'reproduce_racz_2025.ipynb','output':'claim:'+i}
    if i in meas: d['measured']=meas[i]
    n=' '.join(n.split()).replace('`','').replace(': ',', ')
    n=n.replace("; the next cell shows why it differs","; the authors' table has five doses that differ (see the findings)")
    if i in extra: n+=' '+extra[i]
    d['notes']=n
    if i in('fig1-representative-slopes','fig3-bimodality-topography','fig4-topography'): d['assumed']=True
    if i in('fig4-da-variability-reduced','fig4-vn-tendency','fig4-topography'): d['seed_sensitive']=True
    d['deviations']=[x.replace(': ',', ') for x in dev[i]]; out.append(d)
NB='reproduce_racz_2025.ipynb'
def f(kind,st,**k): return {'kind':kind,**({'about':k.pop('about')} if 'about' in k else {}),'statement':st,**k}
F=[
f('metadata_error',"Two recordings are each deposited under two participants. sch_002_ec.dat and sch_021_ec.dat are byte-identical, with the same start time in the header (2016-12-02 14:25:01), and so are sch_108_ec.dat and sch_110_ec.dat (2017-01-24 18:41:04), while the workbook describes four different people. The record therefore holds 75 distinct recordings and not 77, and one participant of each pair has another person's EEG. Both sch_002 and sch_021 are in the paper's final sample, with 30 s epochs that overlap by 29 s, so its 30 patients have 29 distinct recordings.",severity='critical',notebook=NB,output='finding-duplicate-recordings'),
f('metadata_error',"In the sheet pharmacotheraphy the doses of sch_027 are those of sch_001 plus one (Risperidon 7 and 6, Xeplion 151 and 150, Valproate 901 and 900), the pattern of a spreadsheet cell dragged down. Its CPZ equivalent of 1606 follows from them. The current medication sheet lists only Rivotril for sch_027. That the doses are a fill error is consistent with the data, not proven.",severity='major',notebook=NB,output='finding-sch027-medication'),
f('data_missing',"Two values are missing for patients of the paper's final sample, the years in education of sch_046 and the CPZ equivalent dose of sch_050.",severity='minor',notebook=NB,output='finding-missing-values'),
f('metadata_error',"Six entries of coffee and cigarette use in the sheet current_medication are calendar dates (such as 2016-01-02), apparently ranges such as 1-2 that the spreadsheet converted.",severity='minor',notebook=NB,output='finding-missing-values'),
f('metadata_error',"The Methods name AF7, AF8 and AFz among the electrodes removed as noisy, but no recording has them. The electrode files list FCZ, CB1 and CB2, which the paper does not mention. The 55 analyzed channels are all present.",severity='minor',notebook=NB,output='finding-channel-labels'),
f('metadata_insufficient',"The record has no README or data dictionary. Nothing in it says which code numbers are patients, which 61 participants the paper analyzed, or which 30 s of each recording were used. These are only in the paper's code repository. Five recordings last 227 to 304 s, where the Methods say two minutes, without a note.",severity='minor'),
f('code_mismatch',"The authors' preprocessed EEG, from which the paper's statistics follow to the printed digits, did not go through the 0.5 to 100 Hz 4th order Butterworth filter of the Methods. Its power gain is 0.95 at 0.2 Hz and 1.0 at 0.5 Hz, and it stays near 1 to 99 Hz and falls to half near 110 Hz, as with the FIR low-pass of script_00_preproc_ec_mara.m, whose comments say the article used the Butterworth filter in its place. The filter changes the results. With the same component removal, 55 channels are bimodal in each group with the Butterworth filter, and 34 and 31 with the filters of the files.",notebook=NB,output='finding-authors-filter'),
f('code_mismatch',"The CPZ doses in the table the paper's analysis code reads (miscellaneous/demographics_table.xlsx) are shifted by one row against the dataset for sch_026 to sch_031. Each patient of the sample in that range has the previous participant's dose (sch_026 has the 1019 of sch_025). The table is used for Table 1 and as a confounder in Figure 5. With the dataset's doses the correlation of Figure 5 from the authors' preprocessed EEG is -0.4154 (p = 0.0225) in place of -0.3989.",notebook=NB,output='finding-cpz-shift'),
f('code_mismatch',"The same table has values the dataset lacks. The CPZ dose of sch_050 is the mean of the other 29, and the years in education of sch_046 are 17 in one sheet and 14.91 in another. The paper mentions neither.",notebook=NB,output='finding-cpz-shift'),
f('code_mismatch',"The rank of the authors' preprocessed epochs shows how many components were removed from each, 27.59 on average (SD 7.66), 26.68 in HC and 28.53 in SZ. The Methods give 26.55 (SD 10.16), 24.94 and 28.37.",notebook=NB,output='claim:methods-rejected-components'),
f('methods_unavailable',"Questions for the authors. Which filters produced the published results, the Butterworth filter of the Methods or the FIR filters the preprocessed files show, and was any high-pass applied. If the Butterworth filter, is 4th order the order of the design or of the forward and backward passes together. The ICA seed is not given, and the significance of the DA result and its correlation with PANSS depend on which components are removed.",notebook=NB,output='claim:fig4-da-variability-reduced'),
f('methods_unavailable',"Questions for the authors. Which channels form the parieto-occipital, central, temporal-frontal and left frontal regions of the Results, and by what measure is a difference most prominent there. When are two slopes roughly equal (Figure 1). The outcomes of three claims rest on assumptions about these.",notebook=NB,output='claim:fig4-topography'),
]
rec={'schema_version':3,'id':'racz-2025-01','datasets':[{'archive':'zenodo','id':'14808296','version':'14808296','doi':'10.5281/zenodo.14808296','relation':'primary'}],
'paper':'doi:10.1038/s41537-025-00568-3','date':'2026-12-27','entry':'racz-2025',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52076048736'}},
'inputs':[{'what':"From the paper's code, the list of the 61 participants and their 30 s epochs (miscellaneous/fnames_times_ec.mat), the authors' preprocessed EEG (data_ec_mara_avg_256Hz), used only for variants and checks, and their demographics table (miscellaneous/demographics_table.xlsx), used only for variants.",'source':'https://github.com/samuelracz/schizophrenia_EI_variability at commit c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e'},
{'what':"The training data and head model of MARA (fv_training_MARA.mat, inv_matrix_icbm152.mat), the artifact classifier the Methods name.",'source':'https://github.com/irenne/MARA at commit 24e36719362bf24c7bb09f063bbca7523fb5f404'}],
'outcomes':out,'findings':F}
class D(yaml.SafeDumper): pass
D.add_representer(str,lambda d,s: d.represent_scalar('tag:yaml.org,2002:str',s,style=None))
open('attempts/racz-2025-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,width=110,allow_unicode=True))
lab={'table1-groups-matched':'The groups match in age, sex and education','table1-clinical-characteristics':'Clinical characteristics of the patients','methods-rejected-components':'MARA removes about 27 components, no group difference','fig1-representative-slopes':'Low and high slopes equal at F5, not at P3','fig3-bimodality-hc':'High range steeper at 36 of 55 channels, HC','fig3-bimodality-sz':'High range steeper at 35 of 55 channels, SZ','fig3-bimodality-topography':'Bimodality strongest over parieto-occipital and central regions','mean-slopes-no-group-difference':'Mean slopes do not differ between groups','broadband-no-group-difference':'Broadband slope does not differ','fig4-da-variability-reduced':'Variability of the high-range slope lower in SZ, dorsal attention network','fig4-vn-tendency':'Same tendency in the visual network','fig4-sm-tendency':'Same tendency in the somatomotor network','fig4-val-fp-dmn-not-significant':'Lower but not significant in the other three networks','fig4-topography':'Reduction clearest over parieto-occipital and left frontal channels','figs1-low-range-variability-no-difference':'Variability of the low-range slope does not differ','fig5-da-variability-panss-positive':'Variability correlates negatively with positive PANSS'}
open('entries/racz-2025/README.md','w').write("""# Racz et al. (2025) from Zenodo 14808296

Tests the findings of [Racz et al. (2025)](https://doi.org/10.1038/s41537-025-00568-3) on the raw EEG and clinical
data they deposited as [ZENODO:14808296](https://zenodo.org/records/14808296), 38 patients with schizophrenia (SZ) and
39 healthy controls (HC).

| Claim | From the raw EEG | From the authors' preprocessed EEG |
|---|---|---|
"""+'\n'.join(f"| {lab[i]} | {OUT[i][0].capitalize()} | {OUT[i][2].capitalize()} |" for i in cl)+"""

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The outcomes are those of the raw EEG, preprocessed as the Methods say. The authors' preprocessed EEG, from their code
repository, gives the paper's statistics to the printed digits. It did not go through the filter the Methods describe, and
that and the choice of ICA components account for the differences.

Two pairs of participants share one recording (`sch_002` and `sch_021`, `sch_108` and `sch_110`). Use one of each.

Checks made and passed: header values against file sizes in all 77 recordings, sampling rate and units, epochs inside their
recordings, each raw epoch against the authors' preprocessed epoch, PANSS sums against their items, and the counts of enrolled and
analyzed participants.

- `reproduce_racz_2025.ipynb`: the analysis. It takes about 45 minutes, most of it ICA under ten combinations of filter reading and seed.
- `ei_slopes.py`: reading the recordings in place, preprocessing with ICA and MARA, IRASA and the statistics. Other
  notebooks on this dataset can import it.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/racz-2025-01.yaml`](../../attempts/racz-2025-01.yaml).
""")
E
. $TMPDIR/ve/bin/activate; python $TMPDIR/rec.py; deactivate; python3 -m json.tool schemas/attempt.schema.json >/dev/null; python tools/entry.py check entries/racz-2025; grep -nE "—|–|\brather\b" attempts/racz-2025-01.yaml entries/racz-2025/README.md entries/racz-2025/ei_slopes.py; head -60 attempts/racz-2025-01.yaml
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

```
0 error(s)
schema_version: 3
id: racz-2025-01
datasets:
- archive: zenodo
  id: '14808296'
  version: '14808296'
  doi: 10.5281/zenodo.14808296
  relation: primary
paper: doi:10.1038/s41537-025-00568-3
date: '2026-12-27'
entry: racz-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 41 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
The user (the workflow) asked me to be the **author** of a reproduction attempt in the reproduction registry (cwd ` branch `attempt/racz-2025`), following `docs/protocol.md` (version `pilot-20`) exactly: Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Target: Racz et al. 2025, doi:10.1038/s41537-025-00568-3, on ZENODO:14808296 (only version, DOI 10.5281/zenodo.14808296). Requirements and constraints (user's own):
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion." Take missing method details from the paper, citing the passage.
- Do not read `docs/pilot-notes.md` or other attempts (only the fouke-2025 entry/claims/attempt for format).
- Stream data with fsspec/zipfile/pandas; "Do not download whole files to disk." Pin the version and say why in the notebook header.
- "Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`". "Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version stated in docs/protocol.md (`pilot-20`); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52076048736". Date 2026-12-27.
- Prose plain: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": " (colon space).
- Never choose a claim's method silently; where paper leaves it open run every reading, adopt best-supported as stated assumption (`assumed: true`) or block; add `methods_unavailable` finding asking the authors. Ask a reader only if the claims file misreads the paper (none found, so no questions file is needed).
- Run every command in the foreground; time a subset before long ones.
- Time: run started 07:38 UTC, stopped at 12:38 UTC; at 11:53 UTC stop analysing and finish. Check `date -u`.
- **Final message**: a concise report with (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader (none); (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

System-level constraints still applying: private info about the user/project not sent to outside services; use they/them where pronouns are unstated; don't touch/stage/delete sandbox placeholder files (`.bashrc`, `.mcp.json`, `.vscode` etc. showing in `git status`); use `$TMPDIR` (/tmp/claude-1001) for temp files; no `dangerouslyDisableSandbox` unless a sandbox failure is evidenced. System messages repeatedly asked: make slow commands finish sooner, run independent parts in parallel in one tool call, aim check scripts at about a minute unless longer is needed for reliability, never skip checks or overload the machine; also keep the user updated with findings as I go.

## 2. Key Technical Concepts
IRASA (h 1.1 to 2.6), spectral slopes beta_lo/hi/bb, 12 sliding windows, extended Infomax ICA (EEGLAB runica port in numba), MARA (LDA on 6 features, plugin's training data), Lilliefors-gated t/MWU tests, BH FDR, two Butterworth readings (a: butter(4) filtfilt; b: butter(2) filtfilt), variants: `authors` (their preprocessed EDF), `mix_a`/`mix_fir` (raw + authors' channel mixture), `fir0` (authors' FIR filters, no high-pass, own ICA). ICA seed = crc32(b"racz-2025/methods-rejected-components") + 0,1000..4000 for a and b; one seed for fir.

## 3. Files and Code Sections
- `entries/racz-2025/ei_slopes.py` (created): helper; loading (`Archive` with one ranged request per recording, `member`, `header`, `labels`, `positions`, `epoch`; `read_tables`, `read_epoch_list`, `read_author_edf`), `filter_epoch(x, "a"|"b"|"fir")`, `runica`, `Mara`, `cleaner`, `irasa`, `slope`, `window_slopes`, `removed_from_rank`, `explained`, `mixture`, `gain`, `participant`, `run_all` (parent threads read, 4 fork processes compute), `group_test`, `paired_test`, `fdr`, `fdr_code`, `network_measure`.
- `entries/racz-2025/reproduce_racz_2025.ipynb` (generated by `$TMPDIR/build.py` from `$TMPDIR/cells.py` + `$TMPDIR/outcomes.yaml`; edit those and re-run `. $TMPDIR/ve/bin/activate; python $TMPDIR/build.py; deactivate`). Cell tags: `sanity`, `finding-duplicate-recordings`, `finding-channel-labels`, `finding-sch027-medication`, `finding-missing-values`, `finding-authors-filter`, `finding-cpz-shift`, and `claim:<id>` for each claim (fig3-bimodality-hc and -sz share one cell with both tags).
- `entries/racz-2025/entry.yaml` (python "3.13" added by lock; runtime_minutes 45), `requirements.in`, `requirements.lock.txt` (locked OK).
- `$TMPDIR/ex.py` runs all cells on cached full results `$TMPDIR/full.pkl` (about 1.5 min); outputs `$TMPDIR/ex.log`, `ex2.log`, fig1..5.png.
- STILL TO WRITE: `entries/racz-2025/README.md` (table of outcomes, the mandatory sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.", which data checks were made, files) and `attempts/racz-2025-01.yaml`.
- `entries/racz-2025/__pycache__` exists (from my dev runs; mine, can be removed).
- Nothing that I did not create was modified (no existing repo file changed).

Attempt record format (from fouke-2025-01): `schema_version: 3`, `id`, `datasets: [{archive: zenodo, id: "14808296", version: "14808296", doi: 10.5281/zenodo.14808296, relation: primary}]`, `paper: doi:10.1038/s41537-025-00568-3`, `date: 2026-12-27`, `entry: racz-2025`, `provenance` {kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, `inputs: [{what, source}]`, `outcomes: [{claim, outcome, notebook, output, measured, notes, deviations, assumed, seed_sensitive}]`, `findings: [{kind, about, statement, severity (data findings), notebook, output}]`. Check schemas/attempt.schema.json for provenance and types. Inputs: code repo samuelracz/schizophrenia_EI_variability at c8acc84f7ae4f00ec48b9f9df54ae05dbd317e3e (epoch list, preprocessed EEG, demographics table); irenne/MARA at 24e36719362bf24c7bb09f063bbca7523fb5f404 (fv_training_MARA.mat, inv_matrix_icbm152.mat).

### Outcomes decided (measured = filter (a), claim seed)
1. table1-groups-matched: reproduced; [11,13,33.07,33.06,16,16]; edu p 0.2643 (n 29), sex p 0.6737, age p 0.9993.
2. table1-clinical-characteristics: reproduced; [8.167,410.5,60.63,30.1,15.9,14.63] (CPZ n 29).
3. methods-rejected-components: partially_reproduced; [18.82,19.61,18.00]; b 18.79/19.23/18.33; p .51/.71; authors' files by rank 27.59/26.68/28.53 (SD 7.66, p .349); fir 28.08/26.87/29.33 (33 of 61 ICA hit 512 steps); seeds all 18.62 to 18.84.
4. fig1-representative-slopes: not_reproduced, assumed: true (Fig 3 test used for legend); order F5 lo/hi HC, P3 lo/hi HC, then SZ: [0.747,1.502,0.406,2.531,0.704,1.696,0.334,2.173]; authors' EEG gives all.
5. fig3-bimodality-hc: partially_reproduced; 55 (authors' EEG 36; mix_a 55; mix_fir 34; fir0 0).
6. fig3-bimodality-sz: partially_reproduced; 55 (authors' 35, 29 without sch_021; mix_fir 31; fir0 0).
7. fig3-bimodality-topography: not_reproduced, assumed: true (all fractions 1.00; differences follow the paper).
8. mean-slopes-no-group-difference: reproduced (smallest adj p .377 a, .396 b, ≥.36 all seeds).
9. broadband-no-group-difference: reproduced (.925 a, .823 b).
10. fig4-da-variability-reduced: partially_reproduced, seed_sensitive: true; [0.1300,0.1008]; p .0260/adj .0865 (a), .0305/.0914 (b); seeds a p .0260,.0680,.0957,.0371,.0476; b .0305,.0358,.1142,.0494,.0482; authors' EEG exact (t 2.7353, adj .0493); mix_a adj .0261, mix_fir .0476; without sch_021/002 in authors' data adj .0321/.0242.
11. fig4-vn-tendency: reproduced, seed_sensitive: true; [0.1368,0.1074]; p .0288/.0221; seeds a .0288,.0384,.0772,.0310,.0475; b .0221,.0300,.0315,.0489,.0493.
12. fig4-sm-tendency: not_reproduced; [0.1090,0.0846]; p .0957/.1683; seeds a p .0957 to .1917, b (MWU) .1046 to .1774.
13. fig4-val-fp-dmn-not-significant: partially_reproduced; [0.1177,0.0904,0.1383,0.1194,0.1481,0.1341]; DMN SZ out of tolerance in all ten runs.
14. fig4-topography: partially_reproduced, assumed: true (regions; and filter reading (a) adopted since b gives reproduced: plain reading of "4th order" design with filtfilt), seed_sensitive: true (left frontal holds 2/5 a, 3/5 b).
15. figs1-low-range-variability-no-difference: reproduced (.563 a, .903 b, ≥.449).
16. fig5-da-variability-panss-positive: not_reproduced; r -0.2445 p .1929 (a), -0.1933 p .3060 (b); seeds -0.1933 to -0.2445; authors' EEG+table -0.3989 p .0290; with dataset CPZ -0.4154.
(See `$TMPDIR/outcomes.yaml` for full notes texts, reusable in the record.)

Common deviations: Python port of MATLAB; both filter readings run; extended Infomax port with stated seeds (paper gives no seed), one seed shared by claims; MARA port with SciPy least squares; EEGLAB default FIR for resampling and notches; Lilliefors p from statsmodels table; missing edu (sch_046) and CPZ (sch_050) filled with mean as in authors' table (Fig 5), complete cases also run; sample includes the duplicate recording, tested also without it.

### Findings to record
Data: (1) critical, metadata_error: sch_002/sch_021 and sch_108/sch_110 hold byte-identical recordings (output finding-duplicate-recordings; dates suggest sch_002's, 2016-12-02 14:25:01; both of first pair in final sample; authors' epochs r 0.882). (2) major: sch_027 medication row equals sch_001 plus one (7/151/901, CPZ 1606), fill artifact likely, not proven (finding-sch027-medication). (3) minor data_missing: edu sch_046 and CPZ sch_050 (finding-missing-values). (4) minor: six habit entries stored as dates (finding-missing-values). (5) minor: AF7, AF8, AFz not in files; the nine dropped are F1 F2 FCZ TP7 TP8 M1 M2 CB1 CB2 (finding-channel-labels). (6) minor selection_undocumented/metadata_insufficient, about data: no README, group labels, list of 61 participants or epochs in the record; workbook has 50+41 codes for 77 recordings; five recordings 227 to 304 s against "two minutes".
Paper: (7) code_mismatch: authors' preprocessed EEG not made with stated 0.5 to 100 Hz Butterworth; FIR low-pass (half power near 110 Hz), no effective 0.5 Hz high-pass (finding-authors-filter). (8) paper_inconsistency/code_mismatch: removed components 27.59 not 26.55. (9) code_mismatch: CPZ shifted one row for sch_026 to sch_031 in authors' table (finding-cpz-shift). (10) code_mismatch: sch_046 education 17 vs 14.91, sch_050 CPZ mean-imputed 394.16, not stated in paper. (11) 30 patients include one recording twice (29 distinct). (12) methods_unavailable: question on filter order/actual filter/ICA seed. (13) methods_unavailable: regions and test for the Figure 1, 3, 4 pattern/topography statements.

## 4. Errors and fixes
- Zenodo 429 with many 1 MB range requests: one ranged request per recording, retry, only the prefix up to the epoch end. (Deviation from suggested block_size for the recordings.)
- FIR resampling too slow: polyphase with aligned grid + oaconvolve; verified identical (diff 0.0).
- Infomax slow: optimized (fast moments, float32 kurtosis, cheaper product order), bias term added.
- fsspec in forked workers risk: reads moved to parent.
- `yaml` missing in dev venv: installed pyyaml there; tools/entry.py runs with system python (deactivate first).

## 5. Problem Solving / checks run and results
- IRASA port on authors' EDF: matches every network statistic in the paper to 4 decimals (pass). Optimized IRASA vs direct: ≤5e-7; projection vs direct ≤1e-6 (pass).
- Infomax port vs MNE: median matched component r 0.997 (pass; done before the bias term was added and the optimization, so not re-run after).
- MARA port vs authors' counts: r 0.83 to 0.89 (pass), training error 0.086.
- Raw epochs vs authors' epochs: R² 1 to 45 Hz median 0.9948, min 0.9555; all epochs matched (pass).
- Header checks: 77 of 77 sizes, 1000 Hz, uV; workbook MD5 matches (pass).
- Dev full compute run: 40 min from locally cached epochs (no streaming). All notebook cells executed on cached results without error (ex2.log, no np.float64 prints).
- `python tools/entry.py lock`: OK. `python tools/entry.py check entries/racz-2025`: **0 errors** (09:26 UTC or so; attempt record and README not yet written). grep for em dash/"rather" in entry files: none.
- NOT yet run: `tools/entry.py all` (real execution, streaming; expected about 45 min, limit 60).

## 6. All user messages
- The initial task prompt (summarized in section 1, constraints quoted there).
- The dataviz skill content delivered in a user turn (chart guidance: palette HC blue `#257de0`, SZ orange `#f47230`; already applied).
- This summary request.
(System reminders about slow commands and the task tools were system messages, not user messages.)

## 7. Pending Tasks
1. Write `entries/racz-2025/README.md` before the run (so the entry hash does not change afterwards) and optionally view fig5/fig4 rendering after scale change (0.10 to 0.20).
2. Remove `entries/racz-2025/__pycache__` (mine).
3. Run `python tools/entry.py all entries/racz-2025` (foreground, timeout up to 7200000 ms); then read the executed copy in `executed/racz-2025/` and confirm numbers match `outcomes.yaml`/conclusions; fix runtime_minutes if far off only if worthwhile (edits force a re-run).
4. Write `attempts/racz-2025-01.yaml`; run `python tools/entry.py check entries/racz-2025` again (also `tools/claims_check.py` or schema validation if relevant).
5. `python tools/entry.py handover entries/racz-2025`.
6. Final report. Protocol points to list: shared ICA seed across claims vs per-claim seed rule; block_size 2**20 vs Zenodo rate limit; full MD5 of a partly read zip not checkable (CRC used); no rule for a count claim whose effect holds but count is out of tolerance (used partial, by analogy with other criteria); how to handle exact reproduction from authors' preprocessed data beside raw failure; duplicate "count each recording once" vs criterion's fixed sample of 30 (both shown); severity for unproven fill artifact; readings a/b giving different outcomes for fig4-topography; "aim under ten minutes" vs five seeds times two readings (about 45 min).

## 8. Current Work
Just built the notebook, locked the environment and passed `check` with 0 errors at about 09:26 UTC. The execution from a clean environment has not started.

## 9. Optional Next Step
Write the README, delete my `__pycache__`, then run `python tools/entry.py all entries/racz-2025`; per the user: "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`", then write `attempts/racz-2025-01.yaml` (can be drafted in parallel with the run), re-check, and "then run `python tools/entry.py handover entries/<name>` (step 6)", and give the final report.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/11428048-84bb-4600-b57d-35bbe72b6547.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The clean run hit the one-hour limit. I'm checking how far it got and whether anything is still running.

**Agent calls Bash**

```bash
date -u; nproc; free -g | head -2; uptime; ps aux --sort=-%cpu | head -8 | cut -c1-150; ls -la executed/racz-2025 entries/racz-2025 2>&1; git status --short | head -20
```

```
Sun Dec 27 10:27:09 UTC 2026
4
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           6          14
 10:27:09 up  2:50,  0 users,  load average: 6.37, 14.83, 16.75
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 25.0  0.0  10624  6292 ?        S    10:27   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/sna
runner         9  0.0  0.0   9964  4136 ?        R    10:27   0:00 ps aux --sort=-%cpu
runner        10  0.0  0.0  17600  7528 ?        S    10:27   0:00 head -8
runner        11  0.0  0.0  17540  7588 ?        S    10:27   0:00 cut -c1-150
entries/racz-2025:
total 284
drwxr-xr-x   3 runner runner   4096 Dec 27 10:26 .
drwxr-xr-x 619 runner runner  20480 Dec 27 07:45 ..
-rw-r--r--   1 runner runner   3068 Dec 27 10:26 README.md
drwxr-xr-x   2 runner runner   4096 Dec 27 09:21 __pycache__
-rw-r--r--   1 runner runner  27459 Dec 27 09:21 ei_slopes.py
-rw-r--r--   1 runner runner    929 Dec 27 09:25 entry.yaml
-rw-r--r--   1 runner runner  67063 Dec 27 09:25 reproduce_racz_2025.ipynb
-rw-r--r--   1 runner runner     81 Dec 27 09:24 requirements.in
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "timeout\|def run\|def cmd_\|nbclient\|nbconvert\|papermill\|TMP\|cache" tools/entry.py | head -50; grep -n -i "minutes\|time limit\|hour" docs/protocol.md | head -30
```

```
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
121:@functools.cache
132:@functools.cache
140:@functools.cache
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
781:                              args.timeout, args.max_minutes)
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
207:**Time.** An author run is stopped five hours after it starts, and whatever
311:     within the time limit. Say what was tried. For an outside input that is
430:  Aim for under ten minutes, and keep every notebook under sixty in your own
```

**Agent calls Bash**

```bash
grep -n "def \|Pool\|Thread\|NUM_THREADS\|progress\|print(" entries/racz-2025/ei_slopes.py; grep -n "run_all" -B3 -A25 $TMPDIR/cells.py | head -90
```

```
25:for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
80:def _retry(fn, n=8):
90:def fetch(url):
94:def md5(b):
98:def read_tables():
110:    def __init__(self):
115:    def member(self, name, n_bytes=None):
132:    def header(self, pid):
143:    def labels(self, pid):
148:    def positions(self, pid):
154:    def epoch(self, pid, start, stop, labels, n_channels=69, fs=1000):
160:def read_epoch_list():
165:def read_author_edf(pid):
182:def _pad_fir(x, b, up=1, down=1):
197:def _resample_fir(up, down):
205:def _notch_fir(lo, hi, fs):
211:def filter_epoch(x, reading="a"):
229:def _moments(P):
240:def _infomax(X, seed, lrate, block, nochange, maxsteps, annealdeg, anneal, pdfsize):
303:def runica(y, seed):
[... 56 more lines not kept]
```

**Agent**

The load average was about 16 on 4 cores, so the run may have been fighting itself with too many BLAS threads. I'll check the import order and the time rule before re-running.

**Agent calls Bash**

```bash
sed -n 200,216p docs/protocol.md; sed -n 422,440p docs/protocol.md; sed -n 15,40p entries/racz-2025/ei_slopes.py; sed -n 505,556p entries/racz-2025/ei_slopes.py; grep -n "import" $TMPDIR/cells.py | head -30; cat entries/racz-2025/entry.yaml; sed -n 633,735p tools/entry.py
```

```
The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la $TMPDIR/*.py $TMPDIR/*.log $TMPDIR/*.pkl; grep -ln "run_all\|participant(" $TMPDIR/*.py; sed -n 225,312p entries/racz-2025/ei_slopes.py
```

```
-rw-r--r-- 1 runner runner     6224 Dec 27 08:21 /tmp/claude-1001/H.pkl
-rw-r--r-- 1 runner runner      736 Dec 27 08:02 /tmp/claude-1001/al.py
-rw-r--r-- 1 runner runner 20960383 Dec 27 07:50 /tmp/claude-1001/auth.pkl
-rw-r--r-- 1 runner runner    10753 Dec 27 09:24 /tmp/claude-1001/build.py
-rw-r--r-- 1 runner runner    31982 Dec 27 09:24 /tmp/claude-1001/cells.py
-rw-r--r-- 1 runner runner      616 Dec 27 08:08 /tmp/claude-1001/chk.py
-rw-r--r-- 1 runner runner     2290 Dec 27 07:45 /tmp/claude-1001/cmp.py
-rw-r--r-- 1 runner runner     1642 Dec 27 08:36 /tmp/claude-1001/dec.py
-rw-r--r-- 1 runner runner  9899321 Dec 27 08:35 /tmp/claude-1001/dev.pkl
-rw-r--r-- 1 runner runner      733 Dec 27 08:41 /tmp/claude-1001/dev.py
-rw-r--r-- 1 runner runner     1091 Dec 27 08:18 /tmp/claude-1001/eq.py
-rw-r--r-- 1 runner runner     2004 Dec 27 08:36 /tmp/claude-1001/ev.py
-rw-r--r-- 1 runner runner    54819 Dec 27 09:22 /tmp/claude-1001/ex.log
-rw-r--r-- 1 runner runner      542 Dec 27 09:21 /tmp/claude-1001/ex.py
-rw-r--r-- 1 runner runner    53523 Dec 27 09:25 /tmp/claude-1001/ex2.log
-rw-r--r-- 1 runner runner     1204 Dec 27 08:05 /tmp/claude-1001/fir.py
-rw-r--r-- 1 runner runner      551 Dec 27 07:43 /tmp/claude-1001/ft.py
-rw-r--r-- 1 runner runner      383 Dec 27 07:44 /tmp/claude-1001/ft2.py
-rw-r--r-- 1 runner runner 35167748 Dec 27 09:21 /tmp/claude-1001/full.pkl
-rw-r--r-- 1 runner runner      969 Dec 27 08:09 /tmp/claude-1001/full.py
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/full.py; sed -n 1,30p $TMPDIR/cells.py
cat > $TMPDIR/thr.py <<'E'
import os,sys
if sys.argv[1]=="env":
    for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np, time
sys.path.insert(0,'entries/racz-2025'); sys.dont_write_bytecode=True
import ei_slopes as ei, multiprocessing as mp
y=np.random.default_rng(1).laplace(size=(55,7680)); y=np.random.default_rng(2).standard_normal((55,55))@y
S=np.ascontiguousarray(y.T/ y.std())
ei._infomax(S[:2000,:4],0,1e-4,20,1e-7,2,60.,.98,500)
def w(i): ei._infomax(S,i,1.6e-4,45,1e-12,60,60.,.98,6000)
t=time.time()
with mp.get_context("fork").Pool(4) as p: p.map(w,range(4))
print(sys.argv[1],"60 steps x4:",round(time.time()-t,1),"s")
E
. $TMPDIR/ve/bin/activate; python $TMPDIR/thr.py env; timeout 200 python $TMPDIR/thr.py none; deactivate
```

```
import sys,os; sys.path.insert(0,os.environ['TMPDIR'])
from fir import *
def h(i):
    ar=Archive(); hd=ar.header(i); s,e=read_epoch_list()[i]
    x=np.frombuffer(ar.member(i+'_ec.dat'),'<f4').reshape(-1,69)[:,[hd['labels'].index(c) for c in CH]].T.astype(float)
    a=ir.edf(open(f'{T}/edf/{i}.edf','rb').read())[1][:,:7680]; out=[i]
    m=6600; hp=firwin(m+1,.25,window='hamming',pass_zero=False,fs=1000); y=E._pad_fir(x,hp)[:,s*1000:e*1000]; out.append(('FIR hp full',r2(a,fir(y,False))))
    for n in (2,4): 
        y=sosfiltfilt(butter(n,.5,'high',fs=1000,output='sos'),x-x.mean(1,keepdims=True),axis=1)[:,s*1000:e*1000]; out.append((f'butter{n} hp full',r2(a,fir(y,False))))
    z=x-x.mean(1,keepdims=True); z=z[:,s*1000:e*1000]; out.append(('none',r2(a,fir(z,False)))); 
    d=detrend(z,axis=1); out.append(('detrend',r2(a,fir(d,False)))); return out
if __name__=='__main__':
    for r in pool_map(h,[(i,) for i in ('sch_021','sch_039','sch_103')],3): print(r)
"""Code cells of the notebook, as (tag, source)."""
C = {}
C["setup"] = ("", '''
import re
import time
import warnings
import zlib
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/dev.py $TMPDIR/ex.py; sed -n 78,180p entries/racz-2025/ei_slopes.py
```

```
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025'); sys.path.insert(0,os.environ['TMPDIR'])
from ei_slopes import *; import ei_slopes as E; import zlib
from pp import rawep; import ir
T=os.environ['TMPDIR']; seed=zlib.crc32(b"racz-2025/methods-rejected-components")
E.read_author_edf=lambda p: ir.edf(open(f'{T}/edf/{p}.edf','rb').read())[1][:,:7680]
class A:
    def epoch(self,p,a,b,l): return rawep(p)
ep={p:(0,0) for p in sorted(f[:7] for f in os.listdir(T+'/raw'))}
R=E.run_all(A(),None,ep,{"a":[seed+1000*i for i in range(5)],"b":[seed+1000*i for i in range(5)],"fir":[seed]},open(T+"/code/fv_training_MARA.mat",'rb').read(),open(T+'/code/inv_matrix_icbm152.mat','rb').read())
pickle.dump(R,open(T+'/full.pkl','wb'))
import sys,os,pickle; sys.path.insert(0,'entries/racz-2025'); sys.path.insert(0,os.environ['TMPDIR'])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from cells import C; import ei_slopes as ei
R=pickle.load(open(os.environ['TMPDIR']+'/full.pkl','rb')); ei.run_all=lambda *a,**k:R
n=[0]
def show(): n[0]+=1; plt.savefig(f"{os.environ['TMPDIR']}/fig{n[0]}.png",dpi=80,bbox_inches='tight'); plt.close('all')
plt.show=show; G={}
for k,(tag,src) in C.items():
    print(f'\n######## {k}'); exec(compile(src,k,'exec'),G)

[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/thr2.py <<'E'
import os,sys
if sys.argv[1]=="env":
    for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np, time, pickle
sys.path.insert(0,'entries/racz-2025'); sys.dont_write_bytecode=True
import ei_slopes as ei, multiprocessing as mp
rng=np.random.default_rng(1)
y=rng.standard_normal((55,55))@rng.laplace(size=(55,7680))
P=[np.linalg.qr(rng.standard_normal((55,55)))[0] for _ in range(6)]
x=rng.standard_normal((55,55))@rng.laplace(size=(55,30000))
def w(i):
    o=[]
    for f in (lambda: ei._pad_fir(x,ei._resample_fir(32,125),32,125), lambda: ei.window_slopes(y,P), lambda: ei.window_slopes(y), lambda: ei.explained(y,y), lambda: ei.filter_epoch(y,"a"), lambda: ei.gain(y,y)):
        t=time.time(); f(); o.append(round(time.time()-t,2))
    return o
t=time.time()
with mp.get_context("fork").Pool(4) as p: r=p.map(w,range(4))
print(sys.argv[1],"wall",round(time.time()-t,1),"resample, window6, window1, explained, filter, gain:",r[0],os.getloadavg()[0])
E
. $TMPDIR/ve/bin/activate; timeout 400 python $TMPDIR/thr2.py env; timeout 400 python $TMPDIR/thr2.py none
python - <<'E'
import sys,time; sys.path.insert(0,'entries/racz-2025'); sys.dont_write_bytecode=True
import ei_slopes as ei, os
from concurrent.futures import ThreadPoolExecutor
t=time.time(); A=ei.Archive(); print('open',round(time.time()-t,1))
L=ei.read_epoch_list(); ids=list(L)[:3] if isinstance(L,dict) else None; print(ids)
def g(p):
    t=time.time(); A.member(p+'_ec.dat', 4*69*1000*120); return p,round(time.time()-t,1)
if ids:
    t=time.time()
    with ThreadPoolExecutor(3) as th: print(list(th.map(g,ids)), 'wall',round(time.time()-t,1))
E
deactivate
```

```
env wall 23.0 resample, window6, window1, explained, filter, gain: [0.05, 15.82, 6.97, 0.03, 0.02, 0.08] 3.45068359375
open 7.9
['sch_002', 'sch_003', 'sch_004']
[('sch_002', 32.0), ('sch_003', 7.1), ('sch_004', 31.0)] wall 32.0
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
s=s.replace('''C["setup"] = ("", \'\'\'
import re
''','''C["setup"] = ("", \'\'\'
import os

# one thread per process, set before NumPy loads: the helper runs four processes
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")

import re
''',1); open(p,'w').write(s)
E
. $TMPDIR/ve/bin/activate; python $TMPDIR/build.py; deactivate
rm -r entries/racz-2025/__pycache__
python3 -c "
import json;n=json.load(open('entries/racz-2025/reproduce_racz_2025.ipynb'));print(''.join([c for c in n['cells'] if c['cell_type']=='code'][0]['source'])[:400])"
cat entries/racz-2025/README.md; python tools/entry.py check entries/racz-2025; ls tools; date -u
```

```
import os

# one thread per process, set before NumPy loads: the helper runs four processes
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")

import re
import time
import warnings
import zlib
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as ss

from scipy.signal impor
# Racz et al. (2025) from Zenodo 14808296

Tests the findings of [Racz et al. (2025)](https://doi.org/10.1038/s41537-025-00568-3) on the raw EEG and clinical
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/Partially (27.59, hc 26.68, sz 28.53)/Partially reproduced (27.59, HC 26.68, SZ 28.53)/' entries/racz-2025/README.md
python3 - <<'E'
p='entries/racz-2025/README.md'; s=open(p).read()
a="""It did not go through the filter the Methods describe, and
that and the choice of ICA components account for the differences."""
assert a in s
s=s.replace(a,"""It did not go through the filter the Methods describe. The
results depend on the filter and on which ICA components are removed, and the notebook shows the effect of each."""); open(p,'w').write(s)
E
date -u; PYTHONDONTWRITEBYTECODE=1 timeout 4500 python tools/entry.py all entries/racz-2025 2>&1 | tail -15; date -u; ls -la executed/racz-2025
```

**Agent calls Bash**

```bash
sleep 5; . $TMPDIR/ve/bin/activate; python - <<'E'
import yaml,json
r=yaml.safe_load(open('attempts/racz-2025-01.yaml')); s=json.load(open('schemas/attempt.schema.json'))
try:
    import jsonschema; print([ (list(e.path),e.message[:200]) for e in jsonschema.Draft202012Validator(s).iter_errors(r)])
except ImportError: print('no jsonschema')
for o in r['outcomes']: print(o['claim'],'|',o['outcome'],o.get('assumed'),o.get('seed_sensitive'),o.get('measured'),'\n  ',o['notes'])
E
deactivate; grep -n "attempts" tools/entry.py | head
```

```
Sun Dec 27 10:36:22 UTC 2026
Installed kernelspec registry-racz-2025 in executed/racz-2025/.venv/share/jupyter/kernels/registry-racz-2025
0 error(s)
pass  reproduce_racz_2025.ipynb  (2524 s)
Sun Dec 27 11:18:36 UTC 2026
total 684
drwxr-xr-x 3 runner runner   4096 Dec 27 11:18 .
drwxr-xr-x 3 runner runner   4096 Dec 27 09:26 ..
-rw-r--r-- 1 runner runner    313 Dec 27 11:18 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 27 10:36 .venv
-rw-r--r-- 1 runner runner 676006 Dec 27 11:18 reproduce_racz_2025.ipynb
-rw-r--r-- 1 runner runner    167 Dec 27 11:18 result.json
```

```
[]
table1-groups-matched | reproduced None None [11, 13, 33.07, 33.06, 16, 16] 
   None of the three differs. Sex is 11 F and 19 M against 13 F and 18 M (p = 0.6737), mean age 33.07 against 33.06 years (p = 0.9993), and median education 16 against 16 years (p = 0.2643 on the 29 patients with a value). With the 17 years the authors' table has for sch_046 the paper's z = 1.0439 and p = 0.2965 come out.
table1-clinical-characteristics | reproduced None None [8.17, 410.52, 60.63, 30.1, 15.9, 14.63] 
   All six means are within 10%. Duration and the four PANSS scores equal the paper's to its last digit. The CPZ dose is 410.5 over the 29 patients with a value, against 394.16; the authors' table has five doses that differ (see the findings). Standard deviations are 8.57, 404.27, 17.74, 9.05, 5.70 and 5.12 (paper 8.57, 346.01, 17.74, 9.05, 5.70 and 5.12).
methods-rejected-components | partially_reproduced None None [18.82, 19.61, 18.0] 
   The groups do not differ (t-test p = 0.51 with filter (a) and 0.71 with (b), and 0.51 or more under all five seeds), but MARA removes fewer components than the paper says, 18.8 on average with either filter (HC 19.6 and SZ 18.0 with (a)) against 26.55, and all three means are out of tolerance. With the authors' filters the same port removes 28.1 (HC 26.9, SZ 29.3), so the gap goes with the filter; in that variant 33 of 61 ICA runs reached the step limit. The authors' preprocessed files show 27.59 removed (HC 26.68, SZ 28.53, p = 0.349), which is not the printed 26.55, 24.94 and 28.37 either. Range of the mean over the five seeds, all participants, 18.64 to 18.84 with (a) and 18.62 to 18.84 with (b). The port's counts correlate with those read from the authors' files (r = 0.87 with (a)). Question for the authors, which filters and ICA run gave the printed counts.
fig1-representative-slopes | not_reproduced True None [0.747, 1.502, 0.406, 2.531, 0.704, 1.696, 0.334, 2.173] 
   The high range is significantly steeper at F5 as well as at P3 i
[... 30 more lines not kept]
```

**Agent**

The clean run passed in 42 minutes. Next I'm comparing its outputs with the cached run that the written conclusions came from, and running the final check and the handover.

**Agent calls Bash**

```bash
cat > $TMPDIR/diff.py <<'E'
import json,re,os
n=json.load(open('executed/racz-2025/reproduce_racz_2025.ipynb'))
ex=[]
for c in n['cells']:
    if c['cell_type']!='code': continue
    for o in c['outputs']:
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        if o['output_type']=='error': print('ERROR',o)
        if o.get('name')=='stderr': print('STDERR',''.join(t)[:500])
        ex+= [l.rstrip() for l in ''.join(t).splitlines() if l.strip()]
old=[l.rstrip() for l in open(os.environ['TMPDIR']+'/ex2.log') if l.strip() and not l.startswith('####')]
S,O=set(ex),set(old)
print(len(ex),'lines; new only:'); [print('+',l[:230]) for l in ex if l not in O]
print('old only:'); [print('-',l[:230]) for l in old if l not in S]
E
python3 $TMPDIR/diff.py
```

```
613 lines; new only:
+ 10 of 61 participants after 7.1 min
+ 20 of 61 participants after 13.7 min
+ 30 of 61 participants after 19.5 min
+ 40 of 61 participants after 25.7 min
+ 50 of 61 participants after 33.1 min
+ 60 of 61 participants after 39.2 min
+ analyzed 61 participants, 41.8 min since the start
+ <Figure size 900x280 with 2 Axes>
+ <Figure size 900x560 with 7 Axes>
+ <Figure size 1000x320 with 3 Axes>
+ <Figure size 900x560 with 7 Axes>
+ <Figure size 1000x300 with 3 Axes>
+ 42.0 min since the start
old only:
- analyzed 61 participants, 1.4 min since the start
- 1.6 min since the start
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/racz-2025 && python tools/entry.py handover entries/racz-2025; ls -la executed/racz-2025/handover; git status --short | grep -v '^?? \.'; ls -la scripts entries/racz-2025; git check-ignore executed; date -u
```

```
0 error(s)
wrote executed/racz-2025/handover
total 720
drwxr-xr-x 2 runner runner   4096 Dec 27 11:19 .
drwxr-xr-x 4 runner runner   4096 Dec 27 11:18 ..
-rw-r--r-- 1 runner runner  27459 Dec 27 11:18 ei_slopes.py
-rw-r--r-- 1 runner runner  31585 Dec 27 11:19 racz-2025.yaml
-rw-r--r-- 1 runner runner 663693 Dec 27 11:18 reproduce_racz_2025.ipynb
?? attempts/racz-2025-01.yaml
?? entries/racz-2025/
?? scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 27 07:36 scripts

entries/racz-2025:
total 280
drwxr-xr-x   2 runner runner   4096 Dec 27 10:36 .
drwxr-xr-x 619 runner runner  20480 Dec 27 07:45 ..
-rw-r--r--   1 runner runner   3125 Dec 27 10:36 README.md
-rw-r--r--   1 runner runner  27459 Dec 27 09:21 ei_slopes.py
-rw-r--r--   1 runner runner    929 Dec 27 09:25 entry.yaml
[... 5 more lines not kept]
```

**Agent**

Every number from the clean run matches the cached one; only the timing lines differ. Last, a look at the two figures I rescaled just before the run.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
n=json.load(open('executed/racz-2025/reproduce_racz_2025.ipynb'));k=0
for c in n['cells']:
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        if 'image/png' in d:
            k+=1; open(f"{os.environ['TMPDIR']}/run{k}.png",'wb').write(base64.b64decode(d['image/png']))
print(k)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4.png"
}
```

```
5
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig5.png"
}
```

Result: no output.

**Agent**

The Racz et al. 2025 reproduction attempt is finished: from the raw EEG, 6 of the 16 claims are reproduced, 6 partially and 4 not. The entry ran in a clean environment, `check` gives 0 errors, and the handover is written. Nothing is committed.

## 1. Outcomes

Measured values use filter reading (a), a 4th order Butterworth design run forward and backward. Reading (b) is a 2nd order design run the same way. HC are controls and SZ are patients.

| Claim | Outcome | Main evidence |
|---|---|---|
| `table1-groups-matched` | Reproduced | No group difference; education p = 0.264 (n = 29 patients) |
| `table1-clinical-characteristics` | Reproduced | All six means are within 10%; CPZ 410.5 against 394.16 |
| `methods-rejected-components` | Partially reproduced | No group difference, but 18.8 components removed against 26.55 |
| `fig1-representative-slopes` | Not reproduced (assumed) | The high range is steeper at F5 too |
| `fig3-bimodality-hc` | Partially reproduced | 55 channels against 36 |
| `fig3-bimodality-sz` | Partially reproduced | 55 channels against 35 |
| `fig3-bimodality-topography` | Not reproduced (assumed) | Every channel is significant, so no region stands out |
| `mean-slopes-no-group-difference` | Reproduced | Smallest adjusted p = 0.377 |
| `broadband-no-group-difference` | Reproduced | Smallest adjusted p = 0.925 |
| `fig4-da-variability-reduced` | Partially reproduced (seed sensitive) | 0.1300 against 0.1008; p = 0.026, adjusted 0.087 |
| `fig4-vn-tendency` | Reproduced (seed sensitive) | 0.1368 against 0.1074; p = 0.029 |
| `fig4-sm-tendency` | Not reproduced | p = 0.096; above 0.05 in all ten seed runs |
| `fig4-val-fp-dmn-not-significant` | Partially reproduced | Pattern holds; the SZ mean in DMN is out of tolerance |
| `fig4-topography` | Partially reproduced (assumed, seed sensitive) | Parieto-occipital holds, left frontal does not |
| `figs1-low-range-variability-no-difference` | Reproduced | Smallest adjusted p = 0.563 |
| `fig5-da-variability-panss-positive` | Not reproduced | r = -0.245, p = 0.193, against r = -0.399 |

**The authors' own preprocessed EEG gives the paper's EEG statistics to the printed digits.** The exception is the number of removed components. The gaps above therefore come from preprocessing, meaning the filter and which ICA components are removed.

## 2. Findings, assumptions and questions

**Dataset**
- **Duplicate recordings (critical):** `sch_002` and `sch_021` hold byte-identical recordings, and so do `sch_108` and `sch_110`. The first pair are both in the paper's sample, so its 30 patients have 29 distinct recordings.
- **Suspect medication row (major):** the doses of `sch_027` are those of `sch_001` plus one, probably a spreadsheet fill error. This is not proven.
- **Minor:**
  - Education is missing for `sch_046` and the CPZ dose for `sch_050`.
  - Six coffee and cigarette entries are stored as dates.
  - AF7, AF8 and AFz are named in the Methods but are in no recording.
  - The record has no README, group labels, participant list or epoch list.

**Paper and code**
- The authors' preprocessed files did not go through the Butterworth filter the Methods describe.
- Those files show 27.59 components removed on average, where the paper prints 26.55.
- CPZ doses in the authors' table are shifted by one row for `sch_026` to `sch_031`. Correcting this does not remove the Figure 5 result in their data (r = -0.415).
- Their table fills the two missing values, which the paper does not mention.

**Assumptions**
- "Roughly equal" slopes (Figure 1) means not significant by the Figure 3 test.
- Scalp regions follow the electrode names.
- Filter reading (a) is adopted for `fig4-topography`; reading (b) would give "reproduced".

**Questions for the authors**
- Which filters produced the published results, and was there a high-pass?
- Does "4th order" mean the design, or both passes together?
- What was the ICA seed?
- Which channels form each region, and how was "most prominent" judged?
- When are two slopes "roughly equal"?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear or missing something

1. **Seeds:** the rule is one seed per claim, but one ICA serves most claims. I used the seed of `methods-rejected-components` for all, plus four more.
2. **Streaming:** the suggested 1 MB blocks triggered Zenodo's rate limit (error 429). I used one ranged request per recording.
3. **Checksums:** a zip that is only partly read cannot be checked against its MD5. I used the CRC for files read whole; the partly read recordings had no checksum, only the comparison with the authors' epochs.
4. **Count claims:** there is no rule for when the effect holds but the count is out of tolerance. I recorded these as partially reproduced.
5. **Authors' preprocessed data:** the protocol does not say how to weigh an exact match from their files against a failure from raw data. The outcome is the raw result, with theirs shown beside it.
6. **Duplicates:** counting each recording once conflicts with a criterion fixed at 30 patients. I kept the 30 and also show the result without either duplicate.
7. **Unproven errors:** no severity is defined for a likely but unproven data error. I used major and said it is unproven.
8. **Split readings:** there is no rule for when two readings give different outcomes and neither is clearly better supported. I adopted (a) as a stated assumption.
9. **Runtime:** "under ten minutes" is not compatible with five ICA seeds and two filter readings on 61 recordings.

## 4. Runtime and failures

- **Final run:** 42 minutes, against 45 declared. All its numbers match those in the conclusions.
- **Failed first run:** it was cut off at one hour. NumPy loaded before the one-thread setting took effect, so the four worker processes overloaded the CPUs. I fixed this at the top of the notebook.
- **ICA check:** I compared my ICA port with MNE's (median r = 0.997) before its last changes, a bias term and speed-ups, and did not repeat the comparison.
- **ICA step limit:** in the variant with the authors' filters, 33 of 61 ICA runs hit the step limit, so its component counts are less certain.

The entry is in `entries/racz-2025/`, the record is `attempts/racz-2025-01.yaml`, and the handover is in `executed/racz-2025/handover/`.

## End of run

79 turns, 217 minutes, $9.33 at API prices, result: success.
