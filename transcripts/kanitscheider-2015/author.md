# kanitscheider-2015 · author · run 49022561721

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (72.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/b0y8t3f3m.txt

Preview (first 2KB):
Sat Dec 12 20:35:11 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/b0y8t3f3m.txt"
}
```

```
1	Sat Dec 12 20:35:11 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1022 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/kanitscheider-2015.yaml; cat papers/datasets/kanitscheider-2015.yaml; ls questions | grep kanit; ls entries | grep kanit; ls attempts | grep kanit
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/bf1rknetg.txt

Preview (first 2KB):
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s001.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s002.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s003.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s004.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s005.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s006.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s007.pdf
10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s008.pdf
10.1371-journal.pcbi.1004218.txt
infe-1.data-description.txt
# Claims for Kanitscheider, Coen-Cagli, Kohn & Pouget (2015), "Measuring Fisher Information
# Accurately in Correlated Neural Populations", PLoS Comput Biol 11(6) e1004218, on CRCNS infe-1.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-12, protocol as stated in docs/protocol.md (pilot-20).
#
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/bf1rknetg.txt"
}
```

```
1	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s001.pdf
2	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s002.pdf
3	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s003.pdf
4	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s004.pdf
5	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s005.pdf
6	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s006.pdf
7	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s007.pdf
8	10.1371-journal.pcbi.1004218.supp-pcbi.1004218.s008.pdf
9	10.1371-journal.pcbi.1004218.txt
10	infe-1.data-description.txt
11	# Claims for Kanitscheider, Coen-Cagli, Kohn & Pouget (2015), "Measuring Fisher Information
12	# Accurately in Correlated Neural Populations", PLoS Comput Biol 11(6) e1004218, on CRCNS infe-1.
13	#
14	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
15	# 2026-12-12, protocol as stated in docs/protocol.md (pilot-20).
16	#
17	# Text read: the version of record (PMC4451760, open access, Europe PMC full-text XML), main text,
18	# Materials and Methods sections 1 to 9, figure legends, and the supplement: S1 Text (synthetic
19	# tuning curve model) and the legends of S1 to S7 Fig (pcbi.1004218.s001 to s008). The flattened
20	# text in paper/ drops the display equations; they were read from the same Europe PMC XML (Eqs 1
[... 591 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/crcns.md; ls docs docs/archives; wc -c README.md docs/design.md
```

```
# CRCNS

- **Datasets.** A CRCNS data set, identified by its short name (`ret-1`,
  `hc-3`), with a DOI of its own (`10.6080/...`). The registry's list is
  `targets/crcns.json`, written by hand; for now it holds one data set, to test
  the pipeline beyond DANDI.
- **Versions.** CRCNS data sets are not versioned. Record the version as
  `unversioned`, with the data set's DOI under `dataset: doi`, and give in the
  notebook header the MD5 sums from the data set's `checksums.md5` for the
  files read, so a later change is detectable.
- **Reading.** The files are in the public S3 bucket `crcnsarchive` (region
  us-west-2), under `<id>/`, readable without an account at
  `https://crcnsarchive.s3-us-west-2.amazonaws.com/<id>/<file>`; list a data
  set with `?list-type=2&prefix=<id>/` on the bucket's address. The site
  crcns.org asks for a login to download; the bucket does not. Most data sets
  are zip files of MATLAB or other files: open the zip in place with
  `fsspec.open(url, block_size=2**20).open()` and Python's `zipfile`, which
  read only the parts needed over range requests (`remfile` lacks what
  `zipfile` needs to read a member), and load members in memory
  (`scipy.io.loadmat`, or `h5py` for MATLAB 7.3 files). Do not download whole
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -150; cat paper/infe-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=infe-1/" | python3 -c "
import sys,re
t=sys.stdin.read()
for k,s,m in re.findall(r'<Key>(.*?)</Key>.*?<LastModified>(.*?)</LastModified>.*?<Size>(.*?)</Size>',t): print(k,s,m)
" ; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=infe-1/" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://crcnsarchive.s3-us-west-2.amazonaws.com/infe-1; curl -s $B/checksums.md5; curl -s $B/filelist.txt; python3 -c "import fsspec,scipy,numpy,aiohttp;print('ok')"; which uv
```

```
9e3caf2037e790bb05ae43a92d723090  BCFisher_Release_1.zip
221cd4cd9db093add001ae7234c2e20f  docs/crcns_infe-1_description.docx
f46a1ecda700642614a9171cf21d6f23  docs/crcns_infe-1_description.pdf
d968b80fc50ef721567eea298d3a9d73  filelist.txt
669ac9c57f410dd3979fef6abef79e05  V1data.mat
# CRCNS.org 'infe-1' dataset files
# To use this for fetching files, comment out files that are
# not needed by putting a '#' as the first character on the line (default mode)
# or put a '+' as the first character to specifiy files to be fetched (+ mode).
# mode='default' (change to '+' for + mode).
 BCFisher_Release_1.zip	6674914 (6.3 MB)
 docs/crcns_infe-1_description.docx	20403 (19.9 KB)
 docs/crcns_infe-1_description.pdf	70782 (69.1 KB)
 V1data.mat	73055 (71.3 KB)
 checksums.md5	286
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec,scipy,numpy,aiohttp;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fsspec'
[... 2 more lines not kept]
```

**Agent**

Let me set up a scratch environment and look inside the files.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q ev && . ev/bin/activate && uv pip install -q fsspec aiohttp requests scipy numpy h5py matplotlib && python -c "
import fsspec,zipfile,io,scipy.io as sio
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/infe-1/'
with fsspec.open(B+'V1data.mat',block_size=2**20) as f: d=sio.loadmat(io.BytesIO(f.read()))
for k,v in d.items(): print(k, getattr(v,'shape',v) if not k.startswith('__') else v)
f=fsspec.open(B+'BCFisher_Release_1.zip',block_size=2**20).open()
z=zipfile.ZipFile(f)
for i in z.infolist(): print(i.filename,i.file_size)
"
```

```
__header__ b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Thu Jan 29 10:56:58 2015'
__version__ 1.0
__globals__ []
V1data_ORI0_NOISE0 (900, 51)
V1data_ORI1_NOISE0 (900, 51)
V1data_ORI2_NOISE0 (900, 51)
V1data_ORI0_NOISE1 (900, 51)
V1data_ORI1_NOISE1 (900, 51)
V1data_ORI2_NOISE1 (900, 51)
ORI0 (1, 1)
ORI1 (1, 1)
ORI2 (1, 1)
BCFisher_Release_1/ 0
BCFisher_Release_1/BCFisher.m 1954
__MACOSX/ 0
__MACOSX/BCFisher_Release_1/ 0
__MACOSX/BCFisher_Release_1/._BCFisher.m 197
BCFisher_Release_1/BCFisherCross.m 2757
__MACOSX/BCFisher_Release_1/._BCFisherCross.m 197
BCFisher_Release_1/BCFisherDiag.m 3247
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && python -c "
import fsspec,zipfile
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/infe-1/'
z=zipfile.ZipFile(fsspec.open(B+'BCFisher_Release_1.zip',block_size=2**20).open())
for n in z.namelist():
  if n.endswith(('.m','.txt')) and not n.startswith('__'):
    print('=====',n); print(z.read(n).decode('latin1'))
"
```

```
<persisted-output>
Output too large (47.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/buswi5lzz.txt

Preview (first 2KB):
===== BCFisher_Release_1/BCFisher.m
function [FI varFI FInaive] = BCFisher(D1,D2,ds)
%% [FI varFI FInaive] = BCFisher(D1,D2,ds)
% Estimate Fisher Information (radians^-2) in a fine discrmination task.
%
% Inputs:
%
% D1 and D2 are data matrices (trials x neurons) under the two
% conditions s=-ds/2, s=+ds/2. D1 and D2 must have the same size
% ds is in radians
%
% Outputs:
%
% FI, Fisher Information (radians^-2)
% varFI, variance of the estimator of Fisher Information
% FInaive, Fisher Information without bias correction (radians^-2)
[... 49 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/buswi5lzz.txt",
 "offset": 60
}
```

```
File content (26716 tokens) exceeds maximum allowed tokens (25000). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/buswi5lzz.txt",
 "offset": 60,
 "limit": 560
}
```

```
60	varFI =  (2*FI^2)/(2*T-N-5) * (1 + 4*(2*T-3)/(T*FI*ds^2) + 4*N*(2*T-3)/(T*FI*ds^2)^2); % variance of FI bias corrected estimator
61	
62	
63	===== BCFisher_Release_1/BCFisherCross.m
64	function [FIE VARE BIASE] = BCFisherCross(D1,D2,E1,E2,ds)
65	%% [FIE VARE BIASE varFIE] = BCFisherCross(D1,D2,E1,E2,ds)
66	% Estimate Fisher Information (radians^-2) in a fine discrmination task,
67	% assuming suboptimal decoder, i.e. optimized to response
68	% statistics of population D and tested on population E.
69	%
70	% Inputs: 
71	%
72	% D1 (E1) and D2 (E2) are data matrices (trials x neurons) under the two
73	% conditions s=-ds/2, s=+ds/2.
74	% ds is in radians
75	%  
76	% Outputs:
77	%
78	% FIE, Fisher Information (radians^-2)
79	% VARE, decoder variance on test data: wD*SigmaE*wD'
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/buswi5lzz.txt",
 "offset": 620,
 "limit": 700
}
```

```
620	    
621	    % Estimate Fisher Information
622	    biasTR = (nanmean(DTR2)-nanmean(DTR1))*w/ds;
623	    varTR = w'*(nancov(DTR1)+nancov(DTR2))*w/2;
624	    FITR(k) = biasTR^2/(varTR*(nsTR1+nsTR2-2)/(nsTR1+nsTR2-4)) - 2/(0.5*(nsTR1+nsTR2)*ds^2); %*** 2014.04 RCC FI bias correction
625	    
626	    biasVAL = (nanmean(DVAL2)-nanmean(DVAL1))*w/ds;
627	    varVAL = w'*(nancov(DVAL1)+nancov(DVAL2))*w/2;
628	    FIVAL(k) = biasVAL^2/(varVAL*(nsVAL1+nsVAL2-2)/(nsVAL1+nsVAL2-4)) - 2/(0.5*(nsVAL1+nsVAL2)*ds^2); %*** 2014.04 RCC FI bias correction
629	    
630	    biasVAL_E = (nanmean(EVAL2)-nanmean(EVAL1))*w/ds;
631	    varVAL_E = w'*(nancov(EVAL1)+nancov(EVAL2))*w/2;
632	    FIVAL_E(k) = biasVAL_E^2/(varVAL_E*(nsEVAL1+nsEVAL2-2)/(nsEVAL1+nsEVAL2-4)) - 2/(0.5*(nsEVAL1+nsEVAL2)*ds^2); %*** 2014.04 RCC FI bias correction
633	end
634	
635	if AVG % average results across cross-validation splits
636	    FIVAL=nanmean(FIVAL);
637	    FITR=nanmean(FITR);
638	    FIVAL_E = nanmean(FIVAL_E);
639	end
[... 680 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; wc -c paper/*.txt; grep -n -i "table 2\|Methods\|^[0-9]\.\|section" paper/10.1371-journal.pcbi.1004218.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1004218.txt",
 "offset": 167,
 "limit": 270
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && python -c "
import fsspec,zipfile,io,scipy.io as sio,numpy as np
B='https://crcnsarchive.s3-us-west-2.amazonaws.com/infe-1/'
z=zipfile.ZipFile(fsspec.open(B+'BCFisher_Release_1.zip',block_size=2**20).open())
print(z.getinfo('BCFisher_Release_1/ModelData.mat'))
raw=z.read('BCFisher_Release_1/ModelData.mat'); print(raw[:120])
try:
  d=sio.loadmat(io.BytesIO(raw))
  for k,v in d.items():
    if not k.startswith('__'): print(k,v.shape,v.dtype, v.ravel()[:5])
except Exception as e: print('ERR',e)
with fsspec.open(B+'V1data.mat') as f: v=sio.loadmat(io.BytesIO(f.read()))
for k in ['ORI0','ORI1','ORI2']: print(k, v[k], np.degrees(v[k]))
for k in sorted(v):
  if k.startswith('V1'):
    a=v[k]; print(k,a.dtype,a.min(),a.max(),np.allclose(a,np.round(a)),a.mean().round(3), np.isnan(a).sum(), (a.sum(1)==0).sum())
"
```

```
<ZipInfo filename='BCFisher_Release_1/ModelData.mat' compress_type=deflate filemode='-rwxr-xr-x' external_attr=0x4000 file_size=6646064 compress_size=6648057>
b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Thu Mar 05 03:38:34 2015                                        \x00\x00\x00\x00'
resp (50, 2, 100000) uint8 [2 3 6 2 4]
FI_TRUE (1, 1) float64 [213.65510107]
FI_TRUE_SHUF (1, 1) float64 [284.65889486]
FI_TRUE_DIAG (1, 1) float64 [212.77041721]
ORI0 [[-0.12217305]] [[-7.]]
ORI1 [[0]] [[0.]]
ORI2 [[0.2443461]] [[14.]]
V1data_ORI0_NOISE0 uint8 0 37 True 0.77 0 3
V1data_ORI0_NOISE1 uint8 0 41 True 2.214 0 0
V1data_ORI1_NOISE0 uint8 0 33 True 0.631 0 4
V1data_ORI1_NOISE1 uint8 0 52 True 2.127 0 0
V1data_ORI2_NOISE0 uint8 0 28 True 0.591 0 4
V1data_ORI2_NOISE1 uint8 0 46 True 2.1 0 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; echo; head -120 attempts/fouke-2025-01.yaml
```

```
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 120,400p attempts/fouke-2025-01.yaml | grep -v "^    " | head -80; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -60; ls schemas
```

```
deviations:
  - The DC static block is the code's window, but the code's filter on DC `vel` cannot be
- claim: fig1d-dc-faster-oblique
  outcome: reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1d-dc-faster-oblique
  notes: Under reading (b), motion at 90 degrees or more, DC are significantly faster than ZF for
  deviations:
  - The legend's "oblique" can be read two ways; the claim is reproduced under one of them (b)
- claim: fig1g-follow-direction
  outcome: partially_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1g-follow-direction
  notes: ZF turn with the motion; the rightward minus leftward difference is positive in 23 of 25
  deviations:
  - The paper gives no test for following the direction; the per-fish rightward minus leftward
- claim: fig1h-zf-higher-angular-acceleration
  outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1319,1500p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/80b8cf86-2c33-49b8-a6db-954effa743a4/tool-results/buswi5lzz.txt
```

```
%% start first iteration kind of here, with xi = 0 -> lam_xi = 1/8
lam_xi = ones(N, 1) / 8;
E_a = ones(D, 1) * a0 / b0;
invV = diag(E_a) + 2 * X' * bsxfun(@times, X, lam_xi);
V = inv(invV);
w = V * t_w;
bn = b0 + 0.5 * (w .^ 2 + diag(V));
L_last = - N * log(2) ...
         + 0.5 * (w' * invV * w - logdet(invV)) ...
         - sum((b0 * an) ./ bn) - sum(an * log(bn)) + D_gammaln_an_an;


%% update xi, bn, (V, w) iteratively
for i = 1:max_iter
    % update xi by EM-algorithm
    xi = sqrt(sum(X .* (X * (V + w * w')), 2));
    lam_xi = lam(xi);

    % update posterior parameters of a based on xi
    bn = b0 + 0.5 * (w .^ 2 + diag(V));
[... 121 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/kanitscheider-2015/fisherinfo.py",
 "content": "\"\"\"Loading CRCNS infe-1 and the estimators of Kanitscheider, Coen-Cagli, Kohn & Pouget (2015).\n\nThe data set (doi:10.6080/K0PK0D3B) holds two MATLAB files, read here in place from the public\nS3 bucket crcnsarchive over range requests (docs/archives/crcns.md):\n\n- ``infe-1/V1data.mat``: spike counts of the macaque V1 population, one 900 x 51 (trials x units)\n  uint8 array per condition, ``V1data_ORI{0,1,2}_NOISE{0,1}``, and the orientations ``ORI0``,\n  ``ORI1``, ``ORI2`` in radians (-7, 0 and 14 deg).\n- ``infe-1/BCFisher_Release_1.zip``: the authors' MATLAB code and ``ModelData.mat``, the synthetic\n  responses ``resp`` (50 neurons x 2 orientations x 100,000 trials, uint8) of the model of Methods\n  section 8, and the ground truths ``FI_TRUE``, ``FI_TRUE_SHUF`` and ``FI_TRUE_DIAG``.\n\nWhere each parameter comes from:\n\n- ``bc_fisher``: Eq 2 of the paper; the code's BCFisher.m (pinv of the pooled unbiased\n  covariance, the same correction) is followed line by line.\n- ``bc_shuffle``: Eq 6, as BCFisherShuf.m, which also drops neurons with zero variance in the\n  sample (the code's comment: \"remove neurons with 0 variance (eg due to no spikes)\").\n- ``bc_diag``: Eq 29, as BCFisherDiag.m, including its shuffle of the training copy by a\n  circular shift of neuron n by k + n trials with k random (a random draw: seeded by the caller).\n- ``early_stopping``: Methods section 2 (\"We split the data in three sets (training, test, and\n  validation) of approximately equal size ... until the test set error ... starts to increase\").\n  The details the Methods leave open are taken from EarlyStopping.m: fractions 1/3, 1/3 and the\n  rest, split separately per stimulus; training-set mean removed from all sets; regression\n  target +-dtheta/2; step size 1/(10 * largest eigenvalue of the training second moment); at most\n  10,000 iterations; stop when -grad_TR . grad_TE is no longer negative; information on each set\n  with the code's correction, I = b^2 / (v (n-2)/(n-4)) - 2/(0.5 n dtheta^2). The Methods say\n  \"We initialize the weights randomly\"; the code starts from zero. ``w0_scale`` = 0 follows the\n  code; a positive value draws the start from N(0, (w0_scale * |w_ls| / sqrt(N))^2), with w_ls\n  the least-squares weights of the training set (an assumption, used only as a variant).\n  ``n_splits`` = 20 is the code's NR (\"cross-validation splits\"); results are the mean over\n  splits, as the code's AVG = 1.\n- ``early_stopping_shufdiag``: as EarlyStoppingShufDiag.m: every set shuffled across trials per\n  neuron, validation on shuffled (I_shuffle) and on the original validation trials (I_diag).\n- ``fi_to_pc``: FI2Pcorrect.m, PC = Phi(0.5 dtheta / sd) with sd = 1/sqrt(I), so PC =\n  Phi(dtheta sqrt(I) / 2) with dtheta in radians (reading (a) of the claims file).\n- ``mse``: as the code's figures, (mean - truth)^2 + var over experiments (var with n - 1).\n\nRandom draws (subsamples, splits, shuffles) all take a numpy Generator from the caller, seeded\nfrom the claim (protocol, \"Take every random seed from the claim\").\n\"\"\"\nimport io\nimport zipfile\n\nimport numpy as np\nfrom scipy.stats import norm\n\nBUCKET = \"https://crcnsarchive.s3-us-west-2.amazonaws.com/infe-1/\"\nV1_FILE = \"V1data.mat\"\nZIP_FILE = \"BCFisher_Release_1.zip\"\nMODEL_MEMBER = \"BCFisher_Release_1/ModelData.mat\"\n\n\ndef _open(name):\n    import fsspec\n\n    return fsspec.open(BUCKET + name, block_size=2**20).open()\n\n\ndef load_v1():\n    \"\"\"Return (counts, ori): counts[(ori_index, noise)] is a float (900, n_units) array.\"\"\"\n    import scipy.io as sio\n\n    with _open(V1_FILE) as f:\n        d = sio.loadmat(io.BytesIO(f.read()))\n    counts = {(o, s): d[f\"V1data_ORI{o}_NOISE{s}\"].astype(float) for o in range(3) for s in range(2)}\n    ori = np.array([float(d[f\"ORI{o}\"].squeeze()) for o in range(3)])\n    return counts, ori\n\n\ndef load_model():\n    \"\"\"Return (resp, truths): resp is uint8 (2, 100000, 50) (orientation, trial, neuron).\"\"\"\n    import scipy.io as sio\n\n    with _open(ZIP_FILE) as f:\n        z = zipfile.ZipFile(f)\n        d = sio.loadmat(io.BytesIO(z.read(MODEL_MEMBER)))\n    resp = np.ascontiguousarray(np.transpose(d[\"resp\"], (1, 2, 0)))\n    truths = {k: float(d[k].squeeze()) for k in (\"FI_TRUE\", \"FI_TRUE_SHUF\", \"FI_TRUE_DIAG\")}\n    return resp, truths\n\n\ndef zip_listing():\n    with _open(ZIP_FILE) as f:\n        z = zipfile.ZipFile(f)\n        return [(i.filename, i.file_size) for i in z.infolist()]\n\n\n# ---------------------------------------------------------------- direct estimators\n\n\ndef bc_fisher(D1, D2, ds):\n    \"\"\"Eq 2 (BCFisher.m). D1, D2: (..., T, N). Returns (FI_bc, var_FI_bc (Eq 19), FI_naive).\"\"\"\n    T, N = D1.shape[-2:]\n    S = 0.5 * (_cov(D1) + _cov(D2))\n    fp = (D1.mean(-2) - D2.mean(-2)) / ds\n    naive = np.einsum(\"...i,...ij,...j->...\", fp, np.linalg.pinv(S, hermitian=True), fp)\n    fi = naive * (2 * T - 2 - N - 1) / (2 * T - 2) - 2 * N / (T * ds**2)\n    var = (2 * fi**2) / (2 * T - N - 5) * (\n        1 + 4 * (2 * T - 3) / (T * fi * ds**2) + 4 * N * (2 * T - 3) / (T * fi * ds**2) ** 2\n    )\n    return fi, var, naive\n\n\ndef bc_shuffle(D1, D2, ds):\n    \"\"\"Eq 6 (BCFisherShuf.m). Neurons with zero variance are dropped, as in the code.\"\"\"\n    T = D1.shape[-2]\n    v = 0.5 * (D1.var(-2, ddof=1) + D2.var(-2, ddof=1))\n    fp2 = (D1.mean(-2) - D2.mean(-2)) ** 2 / ds**2\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        f1 = fp2 / v\n    ok = np.isfinite(f1)\n    n = ok.sum(-1)\n    naive = np.where(ok, f1, 0).sum(-1)\n    return naive * (T - 2) / (T - 1) - 2 * n / (T * ds**2), naive\n\n\ndef bc_diag(D1, D2, ds, rng):\n    \"\"\"Eq 29 (BCFisherDiag.m) for one experiment, D1, D2: (T, N).\"\"\"\n    T, N = D1.shape\n    E1, E2 = D1, D2\n    if T > N:\n        k = rng.integers(0, T - N)  # randi(T-N,1)-1\n        A1 = np.empty_like(D1)\n        A2 = np.empty_like(D2)\n        for n in range(N):  # MATLAB D1(:,n) = E1([k+n:T 1:k+n-1], n), n from 1\n            idx = np.roll(np.arange(T), -(k + n))\n            A1[:, n] = E1[idx, n]\n            A2[:, n] = E2[idx, n]\n    else:\n        A1 = np.column_stack([rng.permutation(D1[:, n]) for n in range(N)])\n        A2 = np.column_stack([rng.permutation(D2[:, n]) for n in range(N)])\n    mupD = (A1.mean(0) - A2.mean(0)) / ds\n    mupE = (E1.mean(0) - E2.mean(0)) / ds\n    CD = 0.5 * (np.cov(A1, rowvar=False) + np.cov(A2, rowvar=False))\n    CE = 0.5 * (np.cov(E1, rowvar=False) + np.cov(E2, rowvar=False))\n    einv = np.linalg.pinv(CD, hermitian=True)\n    inv = einv * (2 * T - 2 - N - 1) / (2 * T - 2)\n    FID = mupD @ inv @ mupD - 2 * N / (T * ds**2)\n    c = 2 * (T - 1) / (2 * T - 2 - N - 1)\n    d = (2 * T - N - 2) * (2 * T - N - 5)\n    tr = np.trace(CE @ inv)\n    a = ((2 * c**2) / (T * ds**2)) * (tr * (1 + ((2 * T - N - 1) + N * (2 * T - N - 3)) / d))\n    b = FID * tr * (c**2) * (2 * T - N - 3) / d\n    varnum = (mupD @ einv @ CE @ einv @ mupD - a - b) / (c**2 * (1 + (2 * T - N - 1) / d))\n    return (mupD @ inv @ mupE - 2 * N / (T * ds**2)) ** 2 / varnum\n\n\ndef _cov(D):\n    Dc = D - D.mean(-2, keepdims=True)\n    return np.einsum(\"...ti,...tj->...ij\", Dc, Dc) / (D.shape[-2] - 1)\n\n\n# ---------------------------------------------------------------- decoders\n\n\ndef _split(T, rng):\n    ntr = int(np.floor(T / 3))\n    nte = int(np.floor(T / 3))\n    p = rng.permutation(T)\n    return p[:ntr], p[ntr : ntr + nte], p[ntr + nte :]\n\n\ndef _fi_on(X1, X2, w, ds):\n    \"\"\"The code's decoder information on a set: b^2/(v (n-2)/(n-4)) - 2/(0.5 n ds^2).\"\"\"\n    n = X1.shape[-2] + X2.shape[-2]\n    bias = np.einsum(\"...i,...i->...\", X2.mean(-2) - X1.mean(-2), w) / ds\n    var = 0.5 * (\n        np.einsum(\"...i,...ij,...j->...\", w, _cov(X1), w) + np.einsum(\"...i,...ij,...j->...\", w, _cov(X2), w)\n    )\n    return bias**2 / (var * (n - 2) / (n - 4)) - 2 / (0.5 * n * ds**2)\n\n\ndef _gd(COVTR, mupTR, M2TE, mupTE, w0, maxiters=10000):\n    \"\"\"Batched gradient descent with the code's stopping rule. Shapes (B,N,N), (B,N).\"\"\"\n    lam = np.linalg.eigvalsh(COVTR)[:, -1]\n    dt = (1 / 10 / lam)[:, None]\n    w = w0.copy()\n    g = np.einsum(\"bij,bj->bi\", COVTR, w) - mupTR\n    active = np.arange(w.shape[0])\n    iters = np.zeros(w.shape[0], int)\n    for _ in range(maxiters):\n        if active.size == 0:\n            break\n        wa = w[active] - dt[active] * g[active]\n        w[active] = wa\n        iters[active] += 1\n        ga = np.einsum(\"bij,bj->bi\", COVTR[active], wa) - mupTR[active]\n        g[active] = ga\n        gte = np.einsum(\"bij,bj->bi\", M2TE[active], wa) - mupTE[active]\n        dEdt = -np.einsum(\"bi,bi->b\", ga, gte)\n        active = active[dEdt < 0]\n    return w, iters\n\n\ndef early_stopping(D1, D2, ds, rng, n_splits=20, w0_scale=0.0, shuffle=False, rng_init=None):\n    \"\"\"Early-stopping decoder (EarlyStopping.m; EarlyStoppingShufDiag.m when shuffle=True).\n\n    D1, D2: (B, T, N) batches of experiments. Returns a dict of (B, n_splits) arrays: 'val',\n    'tr' and, with shuffle, 'diag' (trained on shuffled data, tested on the original\n    validation trials), plus 'iters'.\n    \"\"\"\n    B, T, N = D1.shape\n    S = B * n_splits\n    sets = {k: [] for k in (\"TR1\", \"TE1\", \"VAL1\", \"TR2\", \"TE2\", \"VAL2\", \"E1\", \"E2\")}\n    for b in range(B):\n        for _ in range(n_splits):\n            for X, s in ((D1[b], \"1\"), (D2[b], \"2\")):\n                tr, te, va = _split(T, rng)\n                A = {\"TR\": X[tr], \"TE\": X[te], \"VAL\": X[va]}\n                if shuffle:\n                    sets[\"E\" + s].append(A[\"VAL\"])\n                    for key in A:\n                        Y = A[key]\n                        idx = np.argsort(rng.random(Y.shape), axis=0)\n                        A[key] = np.take_along_axis(Y, idx, axis=0)\n                for key in A:\n                    sets[key + s].append(A[key])\n    arr = {k: np.stack(v) for k, v in sets.items() if v}\n    ntr = arr[\"TR1\"].shape[1]\n    muTR = (arr[\"TR1\"].sum(1) + arr[\"TR2\"].sum(1)) / (2 * ntr)\n    for k in arr:\n        arr[k] = arr[k] - muTR[:, None, :]\n    mupTR = (arr[\"TR2\"].sum(1) - arr[\"TR1\"].sum(1)) / (2 * ntr) * ds / 2\n    nte = arr[\"TE1\"].shape[1]\n    mupTE = (arr[\"TE2\"].sum(1) - arr[\"TE1\"].sum(1)) / (2 * nte) * ds / 2\n    COVTR = (np.einsum(\"bti,btj->bij\", arr[\"TR1\"], arr[\"TR1\"]) + np.einsum(\"bti,btj->bij\", arr[\"TR2\"], arr[\"TR2\"])) / (2 * ntr)\n    M2TE = (np.einsum(\"bti,btj->bij\", arr[\"TE1\"], arr[\"TE1\"]) + np.einsum(\"bti,btj->bij\", arr[\"TE2\"], arr[\"TE2\"])) / (2 * ntr)\n    w0 = np.zeros((S, N))\n    if w0_scale > 0:\n        wls = np.linalg.solve(COVTR + 1e-12 * np.eye(N), mupTR[..., None])[..., 0]\n        sc = w0_scale * np.linalg.norm(wls, axis=1, keepdims=True) / np.sqrt(N)\n        w0 = (rng_init or rng).standard_normal((S, N)) * sc\n    w, iters = _gd(COVTR, mupTR, M2TE, mupTE, w0)\n    out = {\n        \"tr\": _fi_on(arr[\"TR1\"], arr[\"TR2\"], w, ds),\n        \"val\": _fi_on(arr[\"VAL1\"], arr[\"VAL2\"], w, ds),\n        \"iters\": iters,\n    }\n    if shuffle:\n        out[\"diag\"] = _fi_on(arr[\"E1\"], arr[\"E2\"], w, ds)\n    return {k: v.reshape(B, n_splits) for k, v in out.items()}\n\n\n# ---------------------------------------------------------------- summaries\n\n\ndef fi_to_pc(fi, ds):\n    \"\"\"FI2Pcorrect.m: PC = Phi(0.5 ds / sd), sd = 1/sqrt(FI); ds and FI in radians.\"\"\"\n    return norm.cdf(0.5 * ds * np.sqrt(fi))\n\n\ndef fi_to_pc_2ifc(fi, ds):\n    \"\"\"Reading (b) of the claims file: PC = Phi(ds sqrt(FI) / sqrt(2)).\"\"\"\n    return norm.cdf(ds * np.sqrt(fi) / np.sqrt(2))\n\n\ndef mse(est, truth, axis=-1):\n    est = np.asarray(est, float)\n    return (np.nanmean(est, axis) - truth) ** 2 + np.nanvar(est, axis, ddof=1)\n\n\ndef subsample_pairs(n_total, T, n_sub, rng):\n    \"\"\"Index arrays (n_sub, T) of trials drawn without replacement, the same rows used for both\n    stimuli, as the code's ``indtmp = randperm(N); D1 = ...(indtmp(1:NVAL))``.\"\"\"\n    return np.stack([rng.permutation(n_total)[:T] for _ in range(n_sub)])\n"
}
```

```
File created successfully at: entries/kanitscheider-2015/fisherinfo.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && cat > t1.py <<'EOF'
import sys,time,resource,numpy as np
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
c,ori=fi.load_v1()
ds=ori[1]-ori[0]
rng=np.random.default_rng(1)
for T in [50,150,900]:
    idx=fi.subsample_pairs(900,T,100,rng)
    D1=c[(0,0)][idx]; D2=c[(1,0)][idx]
    t=time.time(); bc=fi.bc_fisher(D1,D2,ds)[0]; t1=time.time()-t
    t=time.time(); r=fi.early_stopping(D1,D2,ds,rng); t2=time.time()-t
    t=time.time(); r2=fi.early_stopping(D1,D2,ds,rng,shuffle=True); t3=time.time()-t
    print(T, bc.mean().round(1), r['tr'].mean().round(1), r['val'].mean().round(1), 'iters',np.percentile(r['iters'],[50,99,100]), 'shuf',r2['tr'].mean().round(1),r2['val'].mean().round(1),r2['diag'].mean().round(1), r2['iters'].max(), 'times',round(t1,2),round(t2,1),round(t3,1))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python t1.py
```

```
50 95.2 233.9 65.1 iters [  122.    1304.48 10000.  ] shuf 209.4 51.3 38.2 5079 times 0.07 3.2 2.4
150 141.6 191.9 103.9 iters [ 267.   2563.22 8296.  ] shuf 147.1 75.4 60.6 5627 times 0.1 7.7 5.6
900 145.8 157.1 131.1 iters [ 1214.    6753.44 10000.  ] shuf 122.3 99.5 77.1 10000 times 0.43 30.4 29.5
4.433028 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/kanitscheider-2015 && python3 - <<'EOF'
import re
s=open('fisherinfo.py').read()
s=s.replace('''    g = np.einsum("bij,bj->bi", COVTR, w) - mupTR''','''    g = (COVTR @ w[..., None])[..., 0] - mupTR''')
s=s.replace('''        ga = np.einsum("bij,bj->bi", COVTR[active], wa) - mupTR[active]
        g[active] = ga
        gte = np.einsum("bij,bj->bi", M2TE[active], wa) - mupTE[active]''','''        if active.size < C.shape[0]:
            C, mT, mE = C[keep], mT[keep], mE[keep]
        both = (C @ wa[..., None])[..., 0]
        ga = both[:, :N] - mT
        g[active] = ga
        gte = both[:, N:] - mE''')
s=s.replace('''    active = np.arange(w.shape[0])
    iters''','''    N = w.shape[1]
    C = np.concatenate([COVTR, M2TE], axis=1)  # (B, 2N, N): both gradients in one product
    mT, mE = mupTR, mupTE
    keep = np.ones(w.shape[0], bool)
    active = np.arange(w.shape[0])
    iters''')
s=s.replace('''        active = active[dEdt < 0]''','''        keep = dEdt < 0
        active = active[keep]''')
open('fisherinfo.py','w').write(s)
EOF
grep -n "def _gd" -A32 fisherinfo.py
```

```
174:def _gd(COVTR, mupTR, M2TE, mupTE, w0, maxiters=10000):
175-    """Batched gradient descent with the code's stopping rule. Shapes (B,N,N), (B,N)."""
176-    lam = np.linalg.eigvalsh(COVTR)[:, -1]
177-    dt = (1 / 10 / lam)[:, None]
178-    w = w0.copy()
179-    g = (COVTR @ w[..., None])[..., 0] - mupTR
180-    N = w.shape[1]
181-    C = np.concatenate([COVTR, M2TE], axis=1)  # (B, 2N, N): both gradients in one product
182-    mT, mE = mupTR, mupTE
183-    keep = np.ones(w.shape[0], bool)
184-    active = np.arange(w.shape[0])
185-    iters = np.zeros(w.shape[0], int)
186-    for _ in range(maxiters):
187-        if active.size == 0:
188-            break
189-        wa = w[active] - dt[active] * g[active]
190-        w[active] = wa
191-        iters[active] += 1
192-        if active.size < C.shape[0]:
193-            C, mT, mE = C[keep], mT[keep], mE[keep]
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
s=open('fisherinfo.py').read()
s=s.replace('''def early_stopping(D1, D2, ds, rng, n_splits=20, w0_scale=0.0, shuffle=False, rng_init=None):
    """''','''def early_stopping(D1, D2, ds, rng, n_splits=20, w0_scale=0.0, shuffle=False, rng_init=None,
                   max_values=2e7):
    """Run ``_early_stopping`` in chunks of experiments, to hold at most about ``max_values``
    trial values per set in memory (a standard choice that does not change results)."""
    B, T, N = D1.shape
    step = max(1, int(max_values // (n_splits * T * N)))
    parts = [
        _early_stopping(D1[i : i + step], D2[i : i + step], ds, rng, n_splits, w0_scale, shuffle, rng_init)
        for i in range(0, B, step)
    ]
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def _early_stopping(D1, D2, ds, rng, n_splits=20, w0_scale=0.0, shuffle=False, rng_init=None):
    """''')
open('fisherinfo.py','w').write(s)
EOF
cd $TMPDIR && . ev/bin/activate && cat > t2.py <<'EOF'
import sys,time,resource,numpy as np
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
c,ori=fi.load_v1()
ds=ori[1]-ori[0]
rng=np.random.default_rng(1)
for T in [900]:
    idx=fi.subsample_pairs(900,T,100,rng)
    D1=c[(0,0)][idx]; D2=c[(1,0)][idx]
    t=time.time(); r=fi.early_stopping(D1,D2,ds,rng); t2=time.time()-t
    print(T, r['tr'].mean().round(1), r['val'].mean().round(1), t2)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
t=time.time(); resp,tr=fi.load_model(); print('load',time.time()-t, tr, resp.shape, resp.mean())
ds=7*np.pi/180
for T in [250,4000]:
    idx=fi.subsample_pairs(100000,T,10,rng)
    D1=resp[0][idx].astype(float); D2=resp[1][idx].astype(float)
    t=time.time(); r=fi.early_stopping(D1,D2,ds,rng); t2=time.time()-t
    print(T, fi.bc_fisher(D1,D2,ds)[0].mean(), r['tr'].mean().round(1), r['val'].mean().round(1), np.percentile(r['iters'],[50,100]), t2)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
EOF
python t2.py
```

```
900 156.9 131.3 18.112365007400513
0.89738 GB
load 1.5737698078155518 {'FI_TRUE': 213.65510106889477, 'FI_TRUE_SHUF': 284.6588948598146, 'FI_TRUE_DIAG': 212.7704172115054} (2, 100000, 50) 11.1955628
250 218.66328840089417 277.9 172.7 [ 33.5 183. ] 0.32889747619628906
4000 216.88558749068028 223.6 209.8 [  284. 10000.] 5.344831943511963
0.89738 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n 53,75p paper/10.1371-journal.pcbi.1004218.txt; sed -n 105,121p paper/10.1371-journal.pcbi.1004218.txt; sed -n 135,140p paper/10.1371-journal.pcbi.1004218.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Helper works and timings are known (V1 decoder ≈ 35 s per condition per seed, model ≈ 4 min per decoder per seed). Adding the per-seed run functions next.

**Agent calls Bash**

```bash
cat >> entries/kanitscheider-2015/fisherinfo.py <<'EOF'


# ---------------------------------------------------------------- whole runs, one per seed

V1_GRID = [50, 75, 100, 150, 300, 600, 900]  # main_CompareEstimators_V1Data.m, NT
V1_NSUB = 100  # NP, "subsampling trials"; Fig 6 legend "subsampled 100 times"
V1_CONDITIONS = {  # (orientation index A, orientation index B, noise); Fig 6 panel
    "7deg_nonoise": (0, 1, 0),  # top-left (DORI row [1 2], s = 1)
    "7deg_noise": (0, 1, 1),  # top-right
    "21deg_nonoise": (0, 2, 0),  # bottom-left (DORI row [1 3])
    "21deg_noise": (0, 2, 1),  # bottom-right
}
MODEL_GRID = [50, 100, 250, 500, 1000, 2500, 4000]  # main_CompareEstimators_ModelData.m, NT
MODEL_NEXP = 200  # NP, "for each T we ran 200 experiments" (Methods section 8)
MODEL_DS = 7 * np.pi / 180  # ORI = [-7 0]*pi/180


def _estimate(D1, D2, ds, rng, rng_diag, decoders=True):
    """All estimators on a batch of experiments (B, T, N)."""
    bc, var, naive = bc_fisher(D1, D2, ds)
    shuf, _ = bc_shuffle(D1, D2, ds)
    diag = np.array([bc_diag(a, b, ds, rng_diag) for a, b in zip(D1, D2)])
    out = {"bc": bc, "bc_var": var, "naive": naive, "bc_shuf": shuf, "bc_diag": diag}
    if decoders:
        es = early_stopping(D1, D2, ds, rng)
        sd = early_stopping(D1, D2, ds, rng, shuffle=True)
        out.update({
            "dec_val_splits": es["val"], "dec_tr_splits": es["tr"], "dec_iters": es["iters"],
            "dec_val": es["val"].mean(1), "dec_tr": es["tr"].mean(1),
            "shuf_val": sd["val"].mean(1), "shuf_tr": sd["tr"].mean(1), "diag_val": sd["diag"].mean(1),
            "sd_iters": sd["iters"],
        })
    return out


def run_v1(seed, conditions=None, grid=V1_GRID, nsub=V1_NSUB, decoders=True):
    """Fig 6 / S4 / S5 analysis for one seed: res[cond][T][estimator] = array (nsub,).

    One generator draws the subsamples and the decoder splits; a second (seed + 1) draws the
    circular shifts of bc_diag (protocol, "a second generator ... adds 1")."""
    counts, ori = load_v1()
    rng = np.random.default_rng(seed)
    rng_diag = np.random.default_rng(seed + 1)
    res = {}
    for name, (a, b, s) in (conditions or V1_CONDITIONS).items():
        ds = ori[b] - ori[a]
        X1, X2 = counts[(a, s)], counts[(b, s)]
        res[name] = {}
        for T in grid:
            idx = subsample_pairs(X1.shape[0], T, nsub, rng)
            res[name][T] = _estimate(X1[idx], X2[idx], ds, rng, rng_diag, decoders)
    return res


def run_model(seed, grid=MODEL_GRID, nexp=MODEL_NEXP, decoders=True):
    """Figs 1, 2A, 4, 5 analysis for one seed: res[T][estimator] = array (nexp,)."""
    resp, _ = load_model()
    rng = np.random.default_rng(seed)
    rng_diag = np.random.default_rng(seed + 1)
    res = {}
    for T in grid:
        idx = subsample_pairs(resp.shape[1], T, nexp, rng)
        res[T] = _estimate(resp[0][idx].astype(float), resp[1][idx].astype(float), MODEL_DS, rng,
                           rng_diag, decoders)
    return res
EOF
cd $TMPDIR && . ev/bin/activate && cat > t3.py <<'EOF'
import sys,time,resource,numpy as np,pickle,zlib
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
t=time.time()
r=fi.run_v1(zlib.crc32(b"kanitscheider-2015/fig6-decoder-gap-all-conditions"))
print('time',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(r,open('v1.pkl','wb'))
for c in r:
  for T in r[c]:
    x=r[c][T]; print(c,T,*[f"{k}={np.mean(x[k]):.1f}" for k in ['bc','naive','dec_tr','dec_val','bc_shuf','shuf_tr','shuf_val','bc_diag','diag_val']])
EOF
python t3.py
```

```
time 456.0454070568085 1.202448
7deg_nonoise 50 bc=98.8 naive=501.6 dec_tr=247.1 dec_val=68.5 bc_shuf=116.5 shuf_tr=215.0 shuf_val=55.9 bc_diag=-94.8 diag_val=43.5
7deg_nonoise 75 bc=125.8 naive=334.4 dec_tr=214.4 dec_val=81.2 bc_shuf=110.3 shuf_tr=176.8 shuf_val=63.1 bc_diag=64.2 diag_val=47.8
7deg_nonoise 100 bc=135.9 naive=277.0 dec_tr=206.0 dec_val=88.0 bc_shuf=110.5 shuf_tr=160.7 shuf_val=69.3 bc_diag=73.3 diag_val=53.6
7deg_nonoise 150 bc=146.8 naive=233.0 dec_tr=197.3 dec_val=109.3 bc_shuf=113.7 shuf_tr=149.6 shuf_val=77.9 bc_diag=81.0 diag_val=63.0
7deg_nonoise 300 bc=144.0 naive=182.7 dec_tr=170.3 dec_val=117.3 bc_shuf=111.6 shuf_tr=131.2 shuf_val=87.3 bc_diag=82.1 diag_val=70.1
7deg_nonoise 600 bc=145.2 naive=163.7 dec_tr=159.4 dec_val=127.5 bc_shuf=113.9 shuf_tr=125.9 shuf_val=96.4 bc_diag=83.5 diag_val=73.9
7deg_nonoise 900 bc=145.8 naive=158.0 dec_tr=157.3 dec_val=131.2 bc_shuf=113.4 shuf_tr=122.1 shuf_val=99.6 bc_diag=84.0 diag_val=77.5
7deg_noise 50 bc=17.7 naive=328.8 dec_tr=113.8 dec_val=0.1 bc_shuf=19.1 shuf_tr=137.6 shuf_val=2.7 bc_diag=0.4 diag_val=0.8
7deg_noise 75 bc=21.6 naive=173.8 dec_tr=77.8 dec_val=1.4 bc_shuf=19.7 shuf_tr=95.6 shuf_val=3.6 bc_diag=-88.0 diag_val=1.4
7deg_noise 100 bc=20.6 naive=120.7 dec_tr=64.3 dec_val=2.0 bc_shuf=21.2 shuf_tr=78.2 shuf_val=4.8 bc_diag=10.4 diag_val=2.5
7deg_noise 150 bc=19.5 naive=78.9 dec_tr=48.5 dec_val=2.8 bc_shuf=21.0 shuf_tr=59.9 shuf_val=4.8 bc_diag=32.4 diag_val=2.8
7deg_noise 300 bc=20.0 naive=46.9 dec_tr=36.8 dec_val=4.9 bc_shuf=21.1 shuf_tr=42.9 shuf_val=7.5 bc_diag=10.4 diag_val=4.7
7deg_noise 600 bc=19.4 naive=32.2 dec_tr=30.6 dec_val=7.9 bc_shuf=20.5 shuf_tr=33.1 shuf_val=10.4 bc_diag=11.3 diag_val=6.5
7deg_noise 900 bc=20.1 naive=28.5 dec_tr=29.3 dec_val=10.4 bc_shuf=21.1 shuf_tr=29.7 shuf_val=13.0 bc_diag=11.5 diag_val=8.0
21deg_nonoise 50 bc=52.7 naive=144.7 dec_tr=89.1 dec_val=43.2 bc_shuf=54.3 shuf_tr=87.4 shuf_val=34.9 bc_diag=35.1 diag_val=31.0
21deg_nonoise 75 bc=59.4 naive=107.2 de
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && cat > t4.py <<'EOF'
import sys,time,resource,numpy as np,pickle,zlib
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
t=time.time()
r=fi.run_model(zlib.crc32(b"kanitscheider-2015/fig1b-decoder-underestimates"))
print('time',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(r,open('model.pkl','wb'))
_,tr=fi.load_model(); print(tr)
for T in r:
    x=r[T]; print(T,*[f"{k}={np.mean(x[k]):.1f}/{np.std(x[k],ddof=1):.1f}" for k in ['bc','naive','dec_tr','dec_val','bc_shuf','shuf_tr','shuf_val','bc_diag','diag_val']])
EOF
python t4.py
```

```
time 609.8608863353729 1.740228
{'FI_TRUE': 213.65510106889477, 'FI_TRUE_SHUF': 284.6588948598146, 'FI_TRUE_DIAG': 212.7704172115054}
50 bc=220.0/97.3 naive=738.1/203.0 dec_tr=674.3/193.8 dec_val=117.3/43.4 bc_shuf=289.9/74.3 shuf_tr=895.0/272.2 shuf_val=140.1/49.8 bc_diag=259.0/819.0 diag_val=119.5/43.0
100 bc=217.7/48.4 naive=383.5/65.3 dec_tr=390.3/72.0 dec_val=143.8/36.5 bc_shuf=287.3/51.1 shuf_tr=503.6/85.4 shuf_val=176.5/42.6 bc_diag=227.3/55.4 diag_val=146.9/36.7
250 bc=213.4/25.9 naive=267.6/28.9 dec_tr=275.2/30.7 dec_val=165.2/22.0 bc_shuf=284.9/28.1 shuf_tr=368.5/36.3 shuf_val=209.1/26.4 bc_diag=216.0/26.8 diag_val=169.3/22.1
500 bc=214.1/17.1 naive=239.7/18.0 dec_tr=246.9/19.4 dec_val=180.4/16.1 bc_shuf=285.9/19.4 shuf_tr=333.5/24.5 shuf_val=237.3/18.8 bc_diag=214.1/16.9 diag_val=186.9/16.6
1000 bc=214.4/12.1 naive=226.9/12.4 dec_tr=234.1/14.0 dec_val=191.9/11.6 bc_shuf=286.3/13.7 shuf_tr=314.8/15.7 shuf_val=255.5/13.5 bc_diag=214.3/12.3 diag_val=196.6/11.6
2500 bc=215.5/8.3 naive=220.5/8.3 dec_tr=225.9/8.7 dec_val=204.0/8.8 bc_shuf=287.2/9.1 shuf_tr=300.3/10.1 shuf_val=273.0/9.4 bc_diag=215.0/8.2 diag_val=207.0/8.5
4000 bc=215.2/6.3 naive=218.2/6.4 dec_tr=222.3/6.5 dec_val=207.3/6.6 bc_shuf=287.2/7.2 shuf_tr=295.8/8.0 shuf_val=277.3/8.0 bc_diag=214.5/6.3 diag_val=208.9/6.8
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && cat > t5.py <<'EOF'
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"
import sys,time,pickle,zlib
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
from concurrent.futures import ProcessPoolExecutor
sv=zlib.crc32(b"kanitscheider-2015/fig6-decoder-gap-all-conditions")
sm=zlib.crc32(b"kanitscheider-2015/fig1b-decoder-underestimates")
t=time.time()
with ProcessPoolExecutor(4) as ex:
    fm={d:ex.submit(fi.run_model,sm+d) for d in (1000,2000,3000,4000)}
    fv={d:ex.submit(fi.run_v1,sv+d) for d in (1000,2000,3000,4000)}
    pickle.dump({d:f.result() for d,f in fv.items()},open('v1_seeds.pkl','wb'))
    pickle.dump({d:f.result() for d,f in fm.items()},open('model_seeds.pkl','wb'))
print(time.time()-t)
EOF
python t5.py
```

```
1873.1105463504791
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cat schemas/attempt.schema.json | python3 -c "import json,sys; d=json.load(sys.stdin); print(json.dumps(d,indent=0)[:6000])"
```

```
Sat Dec 12 21:31:33 UTC 2026
{
"$schema": "https://json-schema.org/draft/2020-12/schema",
"title": "One attempt at reproducing the claims of a target",
"description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
"type": "object",
"additionalProperties": false,
"required": [
"schema_version",
"id",
"datasets",
"paper",
"date",
"provenance",
"outcomes"
],
"properties": {
"schema_version": {
"const": 3
},
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb && cat > $TMPDIR/nb/common.py <<'EOF'
import nbformat as nbf
def build(cells, path):
    nb = nbf.v4.new_notebook()
    out = []
    for kind, src, *tags in cells:
        c = nbf.v4.new_markdown_cell(src) if kind == "md" else nbf.v4.new_code_cell(src)
        if tags:
            c.metadata["tags"] = list(tags)
        out.append(c)
    nb.cells = out
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nbf.write(nb, path)

def dev_run(cells, replace):
    """Execute code cells in one namespace; cells whose first tag is in `replace` are swapped."""
    ns = {}
    for kind, src, *tags in cells:
        if kind != "code":
            continue
        if tags and tags[0] in replace:
            src = replace[tags[0]]
        print(f"----- [{','.join(tags)}]")
        exec(compile(src, "<cell>", "exec"), ns)
    return ns
EOF
. $TMPDIR/ev/bin/activate && uv pip install -q nbformat pyyaml jsonschema && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/v1.py <<'PYEOF'
import sys; sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from common import build, dev_run
C = []
md = lambda s, *t: C.append(("md", s, *t))
code = lambda s, *t: C.append(("code", s, *t))

md("""# Kanitscheider, Coen-Cagli, Kohn & Pouget (2015) on CRCNS infe-1: the V1 data

Paper: Kanitscheider I, Coen-Cagli R, Kohn A, Pouget A (2015), "Measuring Fisher Information Accurately in
Correlated Neural Populations", PLoS Comput Biol 11(6): e1004218, doi:10.1371/journal.pcbi.1004218.
The claims file (`claims/kanitscheider-2015.yaml`) was written from the version of record (PMC4451760) with
its supplement (S1 Text, S1 to S7 Fig).

Dataset: CRCNS infe-1, doi:10.6080/K0PK0D3B, read anonymously from the public S3 bucket `crcnsarchive`
(`infe-1/V1data.mat`, `infe-1/BCFisher_Release_1.zip`), streamed with fsspec; nothing is written to disk.

Version. CRCNS data sets are not versioned (docs/archives/crcns.md), so the version is recorded as
`unversioned`. There is one published copy of infe-1 (description version 0.7, March 20, 2015), which is the
data set the paper's Data Availability statement cites; it is the one read. The MD5 sums from the data set's
`checksums.md5`, printed below, identify the files read: `V1data.mat` 669ac9c57f410dd3979fef6abef79e05 and
`BCFisher_Release_1.zip` 9e3caf2037e790bb05ae43a92d723090.

This notebook tests the claims on the recorded V1 population (Fig 6, S4 Fig, S5 Fig, Fig 7C). The claims on the
deposited synthetic data (Figs 1, 2A, 4, 5, 7A) are in `model_data.ipynb`.

| Claim | Here |
|---|---|
| fig6-decoder-gap-7deg | tested |
| fig6-bc-100-trials-7deg | tested |
| fig6-asymptote-between-bounds | tested |
| fig6-decoder-gap-all-conditions | tested |
| fig6-bc-50-150-trials | tested |
| fig6-firing-rates | tested |
| fig6-percent-correct | tested |
| s4-mse-cortical | tested |
| s5-shuffle-diag-cortical | tested |
| fig7c-50ms-low-counts | blocked, data missing (only 250 ms counts are deposited) |
| fig7c-50ms-bc-biased | blocked, data missing |
| fig7c-100ms-unbiased-2n | blocked, data missing |

Method details not in the claims file are taken from the authors' deposited code
(`main_CompareEstimators_V1Data.m` and the functions it calls, in `BCFisher_Release_1.zip`); each is cited in
`fisherinfo.py`.""")

code("""import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import io, time, zlib, resource, zipfile
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import fsspec
import scipy.io as sio
import fisherinfo as fi

PAPER = "kanitscheider-2015"
def seed_of(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
OFFSETS = [0, 1000, 2000, 3000, 4000]
T0 = time.time()""")

md("""## Data check

The bucket's listing, the checksums, the zip's members and every variable of `V1data.mat`.""")

code("""import re, urllib.request
listing = urllib.request.urlopen("https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=infe-1/").read().decode()
for key, size in re.findall(r"<Key>(.*?)</Key>.*?<Size>(.*?)</Size>", listing):
    print(f"{key:60s} {size:>9s} bytes")
print(urllib.request.urlopen(fi.BUCKET + "checksums.md5").read().decode())
for name, size in fi.zip_listing():
    if not name.startswith("__MACOSX"):
        print(f"  zip member {name:60s} {size:>9d}")
with fsspec.open(fi.BUCKET + fi.V1_FILE) as f:
    raw = sio.loadmat(io.BytesIO(f.read()))
print("V1data.mat header:", raw["__header__"])
for k, v in raw.items():
    if not k.startswith("__"):
        print(f"  {k:22s} shape {v.shape} dtype {v.dtype} min {v.min():.4f} max {v.max():.4f}")""")

code("""counts, ori = fi.load_v1()
print("orientations (deg):", np.round(np.degrees(ori), 3), "-> 7 deg pair ORI0 vs ORI1, 21 deg pair ORI0 vs ORI2")
n_units = {k: v.shape[1] for k, v in counts.items()}
n_trials = {k: v.shape[0] for k, v in counts.items()}
print("units per condition:", set(n_units.values()), " trials per condition:", set(n_trials.values()))
print("all values are non-negative integers:", all(np.all(v >= 0) and np.all(v == np.round(v)) for v in counts.values()))
print()
print(f"{'condition':18s} {'mean count/unit':>16s} {'min':>4s} {'max':>4s} {'silent trials':>14s} {'units never firing':>19s}")
for (o, s), X in sorted(counts.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    print(f"ORI{o} ({np.degrees(ori[o]):+5.1f}) noise{s}  {X.mean():16.3f} {X.min():4.0f} {X.max():4.0f} "
          f"{int((X.sum(1) == 0).sum()):14d} {int((X.sum(0) == 0).sum()):19d}")
# duplicate checks: identical condition arrays, identical unit columns, identical trial rows across conditions
keys = sorted(counts)
same_cond = [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:] if np.array_equal(counts[a], counts[b])]
print("\\nidentical condition arrays:", same_cond)
dup_units = []
for k, X in counts.items():
    for i in range(X.shape[1]):
        for j in range(i + 1, X.shape[1]):
            if np.array_equal(X[:, i], X[:, j]):
                dup_units.append((k, i, j))
print("identical unit columns within a condition:", dup_units)
allX = np.concatenate([counts[k] for k in keys])
rows, inv, cnt = np.unique(allX, axis=0, return_inverse=True, return_counts=True)
nz = allX.sum(1) > 3
print("repeated trial rows (more than 3 spikes) over all 5400 trials:", int(sum(c > 1 for r, c in zip(rows, cnt) if r.sum() > 3)))
# correlation of each unit's mean response profile across the two noise levels (same units?)
m0 = np.stack([counts[(o, 0)].mean(0) for o in range(3)]); m1 = np.stack([counts[(o, 1)].mean(0) for o in range(3)])
r_units = np.corrcoef(m0.mean(0), m1.mean(0))[0, 1]
print(f"correlation over units of mean count, no noise vs noise: r = {r_units:.3f}")""", "sanity")

md("""The stimulus contrast check. The files hold one spike count per unit and trial, with no spike times or trial
times, so a common clock between responses and stimuli cannot be established. What can be shown is that the
counts carry the stimulus labels: the bias-corrected information (Eq 2) between two orientations, on all
900 trials, against the same estimator after the trials of the two orientations are pooled and split at random
(20 times; a standard check, its generator seeded from the name of this check).""")

code("""rng_chk = np.random.default_rng(zlib.crc32(b"kanitscheider-2015/data-check"))
for name, (a, b, s) in fi.V1_CONDITIONS.items():
    ds = ori[b] - ori[a]
    X1, X2 = counts[(a, s)], counts[(b, s)]
    fi_true, var, _ = fi.bc_fisher(X1, X2, ds)
    pool = np.concatenate([X1, X2])
    null = []
    for _ in range(20):
        p = rng_chk.permutation(len(pool))
        null.append(fi.bc_fisher(pool[p[:900]], pool[p[900:]], ds)[0])
    print(f"{name:14s} BC = {fi_true:7.2f} rad^-2 (Eq 19 sd {np.sqrt(var):5.2f}); labels shuffled: mean {np.mean(null):6.2f}, "
          f"range {np.min(null):6.2f} to {np.max(null):6.2f}")""", "sanity")

md("""### Problems in the data

51 units, where the paper reports 52 (Results, "spike count responses were recorded from 52 units"; Fig 6
legend, "N = 52").""")
code("""X = fi.load_v1()[0][(0, 0)]
print("V1data_ORI0_NOISE0 shape (trials, units):", X.shape, "; paper: 52 units, 900 trials")""", "finding-51-units")

md("""Only one count per unit and trial is deposited, with no spike times and no count window stated. Fig 7C
uses windows of 250, 200, 100 and 50 ms; only one window can be in the file, and the paper says the 250 ms
panel of Fig 7C is the Fig 6 analysis.""")
code("""print(sorted(k for k in sio.whosmat(io.BytesIO(fsspec.open(fi.BUCKET + fi.V1_FILE).open().read()))))
print([n for n, _ in fi.zip_listing() if n.endswith('.mat')])""", "finding-only-one-window")

md("""The paper gives 0.07% of trials with no spike in any neuron for the 250 ms window in the Fig 6 top-left
condition; the deposited counts have more silent trials under any of the claim's denominators.""")
code("""c = fi.load_v1()[0]
silent = {k: int((v.sum(1) == 0).sum()) for k, v in c.items()}
print("silent trials per condition:", silent)
a = silent[(0, 0)] + silent[(1, 0)]
b = a + silent[(2, 0)]
tot = sum(silent.values())
print(f"(a) 7 deg pair, no noise: {a}/1800 = {100*a/1800:.3f}%; (b) three no-noise stimuli: {b}/2700 = {100*b/2700:.3f}%; "
      f"(c) all conditions: {tot}/5400 = {100*tot/5400:.3f}%; paper: 0.07%")""", "finding-silent-trials")

md("""## The estimates

`fi.run_v1` computes, for each of the four Fig 6 conditions and each T on the grid 50, 75, 100, 150, 300, 600
and 900 trials per stimulus, on 100 subsamples of T trials drawn without replacement (at T = 900 all trials, so
the 100 differ only in the decoder's splits): the bias-corrected estimate (Eq 2), the naive estimate, Eq 6
(I_shuffle), Eq 29 (I_diag), the early-stopping decoder (training and validation, each the mean of 20 random
splits, as the code's NR = 20) and the decoder trained on shuffled data (I_shuffle training and validation,
I_diag on the original validation trials).

Seeds. The same subsamples and decoder runs serve all the Fig 6, S4 and S5 claims, so they are drawn once, from
the seed of `fig6-decoder-gap-all-conditions` (the claim that spans all four conditions), and again under that
seed plus 1000, 2000, 3000 and 4000. The five runs are made in parallel, one process each.""")

code("""SEED_V1 = seed_of("fig6-decoder-gap-all-conditions")
t = time.time()
with ProcessPoolExecutor(4) as ex:
    futs = {d: ex.submit(fi.run_v1, SEED_V1 + d) for d in OFFSETS}
    R = {d: f.result() for d, f in futs.items()}
print(f"5 seeds in {time.time() - t:.0f} s; seed {SEED_V1}")
res = R[0]
GRID = fi.V1_GRID
CONDS = list(fi.V1_CONDITIONS)""", "run")

code("""def m(r, cond, key):
    return np.array([np.mean(r[cond][T][key]) for T in GRID])

def dec900(r, cond, reading):
    x = r[cond][900]
    if reading == "single":  # one split of one run
        return x["dec_tr_splits"][0, 0], x["dec_val_splits"][0, 0]
    return np.mean(x["dec_tr"]), np.mean(x["dec_val"])  # mean of the 100 runs (each 20 splits)

def asym(r, cond, reading, dec="mean100"):
    if reading == "a":
        return np.mean(r[cond][900]["bc"])
    tr, va = dec900(r, cond, dec)
    return 0.5 * (tr + va)

def first_within(r, cond, a, rule):
    bc = m(r, cond, "bc")
    ok = np.abs(bc - a) <= 0.1 * abs(a)
    for i, T in enumerate(GRID):
        if (rule == "a" and ok[i]) or (rule == "b" and ok[i:].all()):
            return T
    return None

for cond in CONDS:
    print(cond)
    for key in ["bc", "naive", "dec_tr", "dec_val", "bc_shuf", "shuf_tr", "shuf_val", "bc_diag", "diag_val"]:
        print(f"  {key:9s}", " ".join(f"{v:8.2f}" for v in m(res, cond, key)))
print("columns: T =", GRID, "(means over the 100 subsamples, rad^-2)")
iters = np.concatenate([res[c][T]["dec_iters"].ravel() for c in CONDS for T in GRID])
print(f"decoder iterations over all {iters.size} fits: median {np.median(iters):.0f}, "
      f"{(iters == 10000).sum()} reached the 10,000 cap (the code's maxiters); fits failed: "
      f"{sum(int(np.isnan(res[c][T]['dec_val']).sum()) for c in CONDS for T in GRID)}")""")

# ---------------- claims
md("""## fig6-decoder-gap-7deg

> In V1 data (7 deg, no noise, 52 units), the decoder's training and validation information diverge at small
> numbers of trials, and at all 900 trials the gap between them is still 18% of the asymptotic value.

Criterion: training mean above validation mean at every T, the gap shrinking from T = 50 to 900, and the T = 900
gap over the asymptote within 18 +- 1.8% under one combination of the asymptote (a: BC at 900; b: mean of the
decoder's bounds at 900) and the T = 900 decoder (one run of one split; mean of the 100 runs). Partially
reproduced when it diverges and the gap is in 9 to 95%.""")

code("""def eval_gap7(r, cond="7deg_nonoise", verbose=False):
    tr, va = m(r, cond, "dec_tr"), m(r, cond, "dec_val")
    diverge = bool(np.all(tr > va)); shrink = bool(tr[0] - va[0] > tr[-1] - va[-1])
    combos = {}
    for a in "ab":
        for dec in ["single", "mean100"]:
            t9, v9 = dec900(r, cond, dec)
            combos[(a, dec)] = 100 * (t9 - v9) / asym(r, cond, a, dec)
    match = [k for k, g in combos.items() if 16.2 <= g <= 19.8]
    if diverge and shrink and match:
        out = "reproduced"
    elif diverge and any(9 <= g <= 95 for g in combos.values()):
        out = "partially_reproduced"
    else:
        out = "not_reproduced"
    if verbose:
        print("gap (train - validation) by T:", np.round(tr - va, 2))
        print("train > validation at every T:", diverge, "; gap at 50 > gap at 900:", shrink)
        for k, g in combos.items():
            print(f"  asymptote ({k[0]}), T = 900 decoder {k[1]:8s}: gap = {g:6.2f}% of asymptote")
        print("matching combinations:", match)
    return out, (combos[match[0]] if match else combos[("a", "mean100")]), combos

out, meas, _ = eval_gap7(res, verbose=True)
x = res["7deg_nonoise"][900]
g_split = 100 * (x["dec_tr_splits"] - x["dec_val_splits"]).ravel() / np.mean(x["bc"])
print(f"single splits at T = 900 (2000 of them): gap/BC from {g_split.min():.1f}% to {g_split.max():.1f}%, "
      f"median {np.median(g_split):.1f}%, {np.mean((g_split >= 16.2) & (g_split <= 19.8)) * 100:.0f}% of splits within 16.2 to 19.8%")
print("outcome under the claim's seed:", out, f"measured {meas:.2f}%")
for d in OFFSETS:
    o, mm, cb = eval_gap7(R[d])
    print(f"  seed +{d}: {o}, gap (a, mean100) {cb[('a','mean100')]:.2f}%, (a, single) {cb[('a','single')]:.2f}%, "
          f"(b, mean100) {cb[('b','mean100')]:.2f}%")""", "claim:fig6-decoder-gap-7deg")

md("""Variant: the Methods say "We initialize the weights randomly", the code starts from zero. The decoder is run
again at T = 50 and 900 in this condition with a random start drawn from N(0, s^2), s = k |w_ls| / sqrt(N) for k =
0.1 and 1, w_ls the least-squares weights of the training set (an assumption on the scale, which the paper does
not give). Seeds from this claim.""")
code("""rng_v = np.random.default_rng(seed_of("fig6-decoder-gap-7deg"))
rng_i = np.random.default_rng(seed_of("fig6-decoder-gap-7deg") + 1)
X1, X2 = counts[(0, 0)], counts[(1, 0)]
ds7 = ori[1] - ori[0]
bc900 = fi.bc_fisher(X1, X2, ds7)[0]
for k in [0.0, 0.1, 1.0]:
    row = []
    for T, nsub in [(50, 100), (900, 10)]:
        idx = fi.subsample_pairs(900, T, nsub, rng_v)
        e = fi.early_stopping(X1[idx], X2[idx], ds7, rng_v, w0_scale=k, rng_init=rng_i)
        row.append((T, e["tr"].mean(), e["val"].mean()))
    print(f"start scale k = {k}: " + "; ".join(f"T = {T}: train {a:.1f}, validation {b:.1f}" for T, a, b in row)
          + f"; T = 900 gap / BC = {100 * (row[1][1] - row[1][2]) / bc900:.1f}%")""", "claim:fig6-decoder-gap-7deg")
md("**Result: ...**", "conclusion")

md("""## fig6-bc-100-trials-7deg

> In the same V1 condition, the bias-corrected estimate is within 10% of its asymptotic value with as few as 100
> trials.

Criterion: the smallest grid T at which the mean BC over 100 subsamples is within 10% of the asymptote is 100,
under one reading of the asymptote and of "within 10%" (a: at that T; b: at that T and every larger T); partially
reproduced at 75 or 150.""")
code("""def readings_first(r, cond):
    out = {}
    for a, dec in [("a", "-"), ("b", "single"), ("b", "mean100")]:
        A = asym(r, cond, a, "mean100" if dec == "-" else dec)
        for rule in "ab":
            out[(a, dec, rule)] = (first_within(r, cond, A, rule), A)
    return out

def eval_bc100(r):
    rd = readings_first(r, "7deg_nonoise")
    Ts = [v[0] for v in rd.values()]
    if 100 in Ts: o = "reproduced"
    elif 75 in Ts or 150 in Ts: o = "partially_reproduced"
    else: o = "not_reproduced"
    meas = next((v[0] for v in rd.values() if v[0] == 100), Ts[0])
    return o, meas, rd

o, meas, rd = eval_bc100(res)
bc = m(res, "7deg_nonoise", "bc")
for k, (T, A) in rd.items():
    print(f"asymptote ({k[0]}, decoder {k[1]}) = {A:.2f}; within-10% rule ({k[2]}): first T = {T}; "
          f"BC/asymptote by T: {np.round(bc / A, 3)}")
print("outcome:", o, "; measured", meas)
for d in OFFSETS:
    oo, mm, rr = eval_bc100(R[d])
    print(f"  seed +{d}: {oo}; first T per reading {[v[0] for v in rr.values()]}; mean BC at 75 and 100: "
          f"{m(R[d], '7deg_nonoise', 'bc')[1:3].round(1)}")""", "claim:fig6-bc-100-trials-7deg")
md("**Result: ...**", "conclusion")

md("""## fig6-asymptote-between-bounds

> The asymptotic value of the bias-corrected estimate lies between the decoder's training and validation bounds.

Criterion: for 7 deg without noise, the BC estimate at T = 900 strictly between the decoder's validation and
training values at T = 900, under one reading of the T = 900 decoder; the other three conditions reported.""")
code("""def eval_between(r, cond="7deg_nonoise"):
    b = np.mean(r[cond][900]["bc"])
    res_ = {}
    for dec in ["single", "mean100"]:
        t9, v9 = dec900(r, cond, dec)
        res_[dec] = (v9, b, t9, bool(v9 < b < t9))
    return ("reproduced" if any(v[3] for v in res_.values()) else "not_reproduced"), res_

for cond in CONDS:
    o, rr = eval_between(res, cond)
    for dec, (v9, b, t9, ok) in rr.items():
        print(f"{cond:14s} decoder {dec:8s}: validation {v9:7.2f} < BC {b:7.2f} < training {t9:7.2f}: {ok}")
x = res["7deg_nonoise"][900]
inside = np.mean((x["dec_val_splits"] < np.mean(x["bc"])) & (np.mean(x["bc"]) < x["dec_tr_splits"]))
print(f"7 deg no noise, share of the 2000 single splits with BC strictly between: {100 * inside:.1f}%")
print("outcome (7 deg, no noise):", eval_between(res)[0])
for d in OFFSETS:
    print(f"  seed +{d}:", {c: eval_between(R[d], c)[0] for c in CONDS})""", "claim:fig6-asymptote-between-bounds")
md("**Result: ...**", "conclusion")

md("""## fig6-decoder-gap-all-conditions

> Across the four V1 conditions (7 or 21 deg, with or without pixel noise), the gap between the decoder's training
> and validation values at 900 trials stays between 9% and 95% of the asymptotic value.

Criterion: all four gaps (training minus validation over the asymptote, T = 900) in 8.1% to 104.5% under one
combination of readings; smallest and largest reported against 9% and 95%.""")
code("""def eval_gapall(r):
    combos = {}
    for a in "ab":
        for dec in ["single", "mean100"]:
            combos[(a, dec)] = {c: 100 * np.subtract(*dec900(r, c, dec)) / asym(r, c, a, dec) for c in CONDS}
    match = [k for k, g in combos.items() if all(8.1 <= v <= 104.5 for v in g.values())]
    o = "reproduced" if match else "not_reproduced"
    g = combos[match[0]] if match else combos[("a", "mean100")]
    return o, [min(g.values()), max(g.values())], combos, match

o, meas, combos, match = eval_gapall(res)
for k, g in combos.items():
    print(f"asymptote ({k[0]}), decoder {k[1]:8s}: " + ", ".join(f"{c} {v:6.2f}%" for c, v in g.items()))
print("combinations with all four in 8.1 to 104.5%:", match)
print("outcome:", o, "; smallest and largest gap:", np.round(meas, 2), "(paper 9 and 95)")
for d in OFFSETS:
    oo, mm, cb, mt = eval_gapall(R[d])
    print(f"  seed +{d}: {oo}; (a, mean100) min {min(cb[('a','mean100')].values()):.2f}%, max {max(cb[('a','mean100')].values()):.2f}%; matching {mt}")""",
     "claim:fig6-decoder-gap-all-conditions")
md("**Result: ...**", "conclusion")

md("""## fig6-bc-50-150-trials

> In all four V1 conditions the bias-corrected estimate reaches within 10% of its asymptotic value with 50 to 150
> trials.

Criterion: per condition the smallest grid T at which the mean BC is within 10% of the asymptote; all four in 45
to 165 (50, 75, 100 or 150) under one combination of readings; not reproduced when any needs 300 or more.""")
code("""def eval_bc50(r):
    per = {c: readings_first(r, c) for c in CONDS}
    keys = list(per[CONDS[0]])
    tab = {k: {c: per[c][k][0] for c in CONDS} for k in keys}
    match = [k for k, v in tab.items() if all(t is not None and 45 <= t <= 165 for t in v.values())]
    if match:
        o = "reproduced"; Ts = list(tab[match[0]].values())
    else:
        Ts = list(tab[keys[0]].values())
        o = "not_reproduced" if all(any(t is None or t >= 300 for t in v.values()) for v in tab.values()) else "not_reproduced"
    return o, [min(t for t in Ts if t), max(t for t in Ts if t)], tab, match

o, meas, tab, match = eval_bc50(res)
for k, v in tab.items():
    print(f"asymptote ({k[0]}, decoder {k[1]}), rule ({k[2]}): " + ", ".join(f"{c} {t}" for c, t in v.items()))
for c in CONDS:
    print(f"  {c:14s} mean BC / BC(900) by T: {np.round(m(res, c, 'bc') / np.mean(res[c][900]['bc']), 3)}")
print("matching combinations:", match)
print("outcome:", o, "; smallest and largest T:", meas)
for d in OFFSETS:
    oo, mm, tb, mt = eval_bc50(R[d])
    print(f"  seed +{d}: {oo}; reading (a,-,a): {list(tb[('a','-','a')].values())}; matching {len(mt)} of {len(tb)}")""",
     "claim:fig6-bc-50-150-trials")
md("**Result: ...**", "conclusion")

md("""## fig6-firing-rates

> Population-average spike counts in the four V1 conditions are 0.7 (7 deg, no noise), 0.7 (21 deg, no noise),
> 2.2 (7 deg, noise) and 2.1 (21 deg, noise) spikes per trial.

Criterion: mean count per neuron per trial over all units and 900 trials, over the two stimuli of the panel
(a) or per stimulus (b); all four within 10% under one reading.""")
code("""expected = {"7deg_nonoise": 0.7, "21deg_nonoise": 0.7, "7deg_noise": 2.2, "21deg_noise": 2.1}
ok_a, ok_b, meas_fr = True, True, []
for c, e in expected.items():
    a, b, s = fi.V1_CONDITIONS[c]
    ra = np.mean(np.concatenate([counts[(a, s)], counts[(b, s)]]))
    rb = [counts[(a, s)].mean(), counts[(b, s)].mean()]
    wa = abs(ra - e) <= 0.1 * e + 1e-12; wb = all(abs(v - e) <= 0.1 * e + 1e-12 for v in rb)
    ok_a &= wa; ok_b &= wb; meas_fr.append(ra)
    print(f"{c:14s} expected {e}: (a) both stimuli {ra:.3f} [{'in' if wa else 'OUT'}]; (b) per stimulus "
          f"{rb[0]:.3f}, {rb[1]:.3f} [{'in' if wb else 'OUT'}]  (tolerance {0.1*e:.2f})")
print("all within under (a):", ok_a, "; under (b):", ok_b)
print("outcome:", "reproduced" if (ok_a or ok_b) else "not_reproduced", "; measured (a):", np.round(meas_fr, 3))""",
     "claim:fig6-firing-rates")
md("**Result: ...**", "conclusion")

md("""## fig6-percent-correct

> Converting the bias-corrected estimate at 900 trials to percent correct gives 77% (7 deg, no noise) and 61% (7 deg,
> noise) and 92% (21 deg, no noise) and 70% (21 deg, noise).

The deposited `FI2Pcorrect.m` settles the conversion: PC = Phi(0.5 ds sqrt(I)), reading (a). Reading (b) is shown
as a variant.""")
code("""exp_pc = {"7deg_nonoise": 77, "7deg_noise": 61, "21deg_nonoise": 92, "21deg_noise": 70}
pcs = {}
for c, e in exp_pc.items():
    a, b, s = fi.V1_CONDITIONS[c]
    ds = ori[b] - ori[a]
    I = fi.bc_fisher(counts[(a, s)], counts[(b, s)], ds)[0]
    pa, pb = 100 * fi.fi_to_pc(I, ds), 100 * fi.fi_to_pc_2ifc(I, ds)
    pcs[c] = (pa, pb)
    print(f"{c:14s} BC(900) = {I:7.2f} rad^-2, ds = {np.degrees(ds):.0f} deg: (a) {pa:5.1f}%  (b) {pb:5.1f}%  expected {e} +- {0.1*e:.1f}")
ok = {r: all(abs(pcs[c][i] - e) <= 0.1 * e for c, e in exp_pc.items()) for i, r in enumerate("ab")}
order = {r: all(pcs[f"21deg_{n}"][i] > pcs[f"7deg_{n}"][i] for n in ["nonoise", "noise"]) for i, r in enumerate("ab")}
print("all four within tolerance:", ok, "; 21 deg above 7 deg at both noise levels:", order)
print("outcome:", "reproduced" if any(ok[r] and order[r] for r in "ab") else "not_reproduced")""",
     "claim:fig6-percent-correct")
md("**Result: ...**", "conclusion")

md("""## s4-mse-cortical

> Taking the mean of the decoder's two bounds at 900 trials as ground truth, the bias-corrected estimator has a
> lower mean squared error than the decoder in most V1 conditions.

Ground truth per condition: the mean of the decoder's mean training and mean validation values at T = 900 (the
code's `FIASYMPT`). MSE over the 100 subsamples, (mean - truth)^2 + variance, as the code. Readings: (a) per
condition, BC lower at most of T = 50 to 600, a majority of conditions; (b) all condition and T pairs (the full
grid, and 50 to 600 shown too).""")
code("""def eval_s4(r, verbose=False):
    win = {}
    for c in CONDS:
        truth = 0.5 * (np.mean(r[c][900]["dec_tr"]) + np.mean(r[c][900]["dec_val"]))
        mb = np.array([fi.mse(r[c][T]["bc"], truth) for T in GRID])
        md_ = np.array([fi.mse(r[c][T]["dec_val"], truth) for T in GRID])
        win[c] = mb < md_
        if verbose:
            print(f"{c:14s} truth {truth:7.2f}; MSE BC {np.array2string(mb, precision=1)}; MSE decoder {np.array2string(md_, precision=1)}")
    cond_major = {c: int(w[:6].sum()) > 3 for c, w in win.items()}
    na = sum(cond_major.values())
    pairs_all = sum(int(w.sum()) for w in win.values()); pairs_6 = sum(int(w[:6].sum()) for w in win.values())
    o = "reproduced" if (na > 2 or pairs_all > 14 or pairs_6 > 12) else "not_reproduced"
    return o, (na, pairs_all, pairs_6), win
o, (na, pa_, p6), win = eval_s4(res, True)
for c, w in win.items():
    print(f"  {c:14s} BC lower at T = {[T for T, x in zip(GRID, w) if x]}")
print(f"(a) conditions where BC is lower at most of T = 50..600: {na} of 4; (b) pairs, full grid: {pa_} of 28, T = 50..600: {p6} of 24")
print("outcome:", o)
for d in OFFSETS:
    print(f"  seed +{d}:", eval_s4(R[d])[:2])""", "claim:s4-mse-cortical")
md("**Result: ...**", "conclusion")

md("""## s5-shuffle-diag-cortical

> In the V1 data, the direct and decoder-based estimates of I_shuffle and I_diag compare as in the simulations of
> Figs 4 and 5, where the direct estimator was the more reliable.

Readings of the conditions: (a) 7 deg no noise, (b) all four. Tests: (i) the direct estimator has the lower MSE at
every grid T at or above 150, with ground truth as in S4 Fig; (ii) the mean BC of each quantity is within 10% of
its T = 900 value at T = 150 while the decoder's training and validation values differ by more than 10% of that
value at T = 150.

Two details are open and are choices made here. For I_shuffle the S4 ground truth is the mean of the shuffled
decoder's training and validation values at T = 900. The I_diag decoder has no training value of its own (it is
trained on shuffled data); its ground truth is taken as its validation value at T = 900 (assumption, the only
decoder value for I_diag), with the BC value at T = 900 shown as the other reading. In (ii), the I_diag
decoder's "training value" is its training-set information on the shuffled data, the only training value it
has.""")
code("""S5T = [150, 300, 600, 900]
def eval_s5(r, verbose=False):
    rows = {}
    for c in CONDS:
        g = lambda k: np.array([np.mean(r[c][T][k]) for T in GRID])
        tr_s = 0.5 * (np.mean(r[c][900]["shuf_tr"]) + np.mean(r[c][900]["shuf_val"]))
        tr_d = {"dec": np.mean(r[c][900]["diag_val"]), "bc": np.mean(r[c][900]["bc_diag"])}
        i_sh = all(fi.mse(r[c][T]["bc_shuf"], tr_s) < fi.mse(r[c][T]["shuf_val"], tr_s) for T in S5T)
        i_dg = {k: all(fi.mse(r[c][T]["bc_diag"], v) < fi.mse(r[c][T]["diag_val"], v) for T in S5T) for k, v in tr_d.items()}
        b900s, b900d = np.mean(r[c][900]["bc_shuf"]), np.mean(r[c][900]["bc_diag"])
        x = r[c][150]
        ii_sh = abs(np.mean(x["bc_shuf"]) - b900s) <= 0.1 * abs(b900s) and abs(np.mean(x["shuf_tr"]) - np.mean(x["shuf_val"])) > 0.1 * abs(b900s)
        ii_dg = abs(np.mean(x["bc_diag"]) - b900d) <= 0.1 * abs(b900d) and abs(np.mean(x["shuf_tr"]) - np.mean(x["diag_val"])) > 0.1 * abs(b900d)
        rows[c] = dict(i_sh=i_sh, i_dg=i_dg["dec"], i_dg_bc=i_dg["bc"], ii_sh=bool(ii_sh), ii_dg=bool(ii_dg))
        if verbose:
            print(f"{c}: I_shuffle truth {tr_s:.2f}; I_diag truth decoder {tr_d['dec']:.2f}, BC {tr_d['bc']:.2f}")
            for T in S5T:
                y = r[c][T]
                print(f"   T={T:3d} MSE shuf BC {fi.mse(y['bc_shuf'], tr_s):9.2f} dec {fi.mse(y['shuf_val'], tr_s):9.2f} | "
                      f"diag BC {fi.mse(y['bc_diag'], tr_d['dec']):9.2f} dec {fi.mse(y['diag_val'], tr_d['dec']):9.2f} (truth = decoder)"
                      f" | BC {fi.mse(y['bc_diag'], tr_d['bc']):9.2f} dec {fi.mse(y['diag_val'], tr_d['bc']):9.2f} (truth = BC)")
            print(f"   T=150: BC shuf {np.mean(x['bc_shuf']):.2f} vs T=900 {b900s:.2f}; BC diag {np.mean(x['bc_diag']):.2f} vs {b900d:.2f}; "
                  f"decoder shuf train {np.mean(x['shuf_tr']):.2f}, val {np.mean(x['shuf_val']):.2f}, diag val {np.mean(x['diag_val']):.2f}")
            print("   ", rows[c])
    def holds(cs):
        return {"(i)": all(rows[c]["i_sh"] and rows[c]["i_dg"] for c in cs),
                "(i), I_diag truth = BC": all(rows[c]["i_sh"] and rows[c]["i_dg_bc"] for c in cs),
                "(ii)": all(rows[c]["ii_sh"] and rows[c]["ii_dg"] for c in cs)}
    hold = {"(a) 7 deg no noise": holds(["7deg_nonoise"]), "(b) all four": holds(CONDS)}
    main = [h["(i)"] or h["(ii)"] for h in hold.values()]
    return ("reproduced" if any(main) else "not_reproduced"), hold
o, hold = eval_s5(res, True)
for k, v in hold.items():
    print(k, v)
print("outcome (I_diag truth = decoder value, the adopted reading):", o)
for d in OFFSETS:
    print(f"  seed +{d}:", eval_s5(R[d]))""", "claim:s5-shuffle-diag-cortical")
md("**Result: ...**", "conclusion")

md("""## Fig 7C claims (blocked)

fig7c-50ms-low-counts, fig7c-50ms-bc-biased and fig7c-100ms-unbiased-2n need spike counts in 50 and 100 ms windows.
The data set holds one count per unit and trial (cell `finding-only-one-window`), which the paper's code treats as
the Fig 6 counts, and no spike times, so these windows cannot be formed. For the 250 ms part of
fig7c-50ms-low-counts, the deposited counts give 0.70 spikes per neuron per trial in this condition and the
silent-trial shares printed in cell `finding-silent-trials`, against 0.07% in the paper.""")

md("## Summary\n\n**Result: ...**", "summary")
md("""How the analysis differs from the paper's: Python re-implementations of the deposited MATLAB functions, run with
numpy's generator in place of MATLAB's `rng(p)`; 51 units (as deposited) where the paper reports 52.""", "summary")

if __name__ == "__main__":
    import pickle, os
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        T = os.environ["TMPDIR"]
        rep = {"run": f"""import pickle
R = {{0: pickle.load(open('{T}/v1.pkl','rb'))}}
R.update(pickle.load(open('{T}/v1_seeds.pkl','rb')))
res = R[0]; GRID = fi.V1_GRID; CONDS = list(fi.V1_CONDITIONS)"""}
        sys.path.insert(0, "entries/kanitscheider-2015")
        dev_run(C, rep)
    else:
        build(C, sys.argv[1])
PYEOF
cd $TMPDIR && . ev/bin/activate && python nb/v1.py dev 2>&1 | tail -150
```

```
shuf_val      1.83     2.04     2.99     3.05     4.50     5.53     6.18
  bc_diag       4.12     6.95     6.86     6.26     5.88     5.87     5.88
  diag_val      1.30     1.41     2.21     2.27     3.18     3.76     4.25
columns: T = [50, 75, 100, 150, 300, 600, 900] (means over the 100 subsamples, rad^-2)
decoder iterations over all 56000 fits: median 156, 101 reached the 10,000 cap (the code's maxiters); fits failed: 0
----- [claim:fig6-decoder-gap-7deg]
gap (train - validation) by T: [178.58 133.19 117.93  87.99  52.98  31.95  26.11]
train > validation at every T: True ; gap at 50 > gap at 900: True
  asymptote (a), T = 900 decoder single  : gap =   9.86% of asymptote
  asymptote (a), T = 900 decoder mean100 : gap =  17.90% of asymptote
  asymptote (b), T = 900 decoder single  : gap =   9.25% of asymptote
  asymptote (b), T = 900 decoder mean100 : gap =  18.10% of asymptote
matching combinations: [('a', 'mean100'), ('b', 'mean100')]
single splits at T = 900 (2000 of them): gap/BC from -51.8% to 69.8%, median 18.0%, 9% of splits within 16.2 to 19.8%
outcome under the claim's seed: reproduced measured 17.90%
  seed +0: reproduced, gap (a, mean100) 17.90%, (a, single) 9.86%, (b, mean100) 18.10%
  seed +1000: reproduced, gap (a, mean100) 17.66%, (a, single) 18.63%, (b, mean100) 17.90%
  seed +2000: reproduced, gap (a, mean100) 17.77%, (a, single) 6.94%, (b, mean100) 17.97%
  seed +3000: reproduced, gap (a, mean100) 17.97%, (a, single) 21.44%, (b, mean100) 18.18%
  seed +4000: reproduced, gap (a, mean100) 17.38%, (a, single) 23.40%, (b, mean100) 17.56%
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && python nb/v1.py dev 2>&1 | head -75
```

```
----- []
----- []
infe-1/                                                              0 bytes
infe-1/BCFisher_Release_1.zip                                  6674914 bytes
infe-1/V1data.mat                                                73055 bytes
infe-1/checksums.md5                                               286 bytes
infe-1/docs/                                                         0 bytes
infe-1/docs/crcns_infe-1_description.docx                        20403 bytes
infe-1/docs/crcns_infe-1_description.pdf                         70782 bytes
infe-1/filelist.txt                                                492 bytes
9e3caf2037e790bb05ae43a92d723090  BCFisher_Release_1.zip
221cd4cd9db093add001ae7234c2e20f  docs/crcns_infe-1_description.docx
f46a1ecda700642614a9171cf21d6f23  docs/crcns_infe-1_description.pdf
d968b80fc50ef721567eea298d3a9d73  filelist.txt
669ac9c57f410dd3979fef6abef79e05  V1data.mat

  zip member BCFisher_Release_1/                                                  0
  zip member BCFisher_Release_1/BCFisher.m                                     1954
  zip member BCFisher_Release_1/BCFisherCross.m                                2757
  zip member BCFisher_Release_1/BCFisherDiag.m                                 3247
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . ev/bin/activate && python -c "
import sys; sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi, numpy as np
c,_=fi.load_v1(); keys=sorted(c); X=np.concatenate([c[k] for k in keys])
rows,cnt=np.unique(X,axis=0,return_counts=True)
rep=[(int(r.sum()),int((r>0).sum()),int(n)) for r,n in zip(rows,cnt) if n>1 and r.sum()>3]
print(rep)
"
```

```
[(4, 1, 4), (5, 2, 2), (6, 2, 4), (6, 1, 2), (7, 1, 2), (4, 2, 2), (7, 2, 2), (6, 3, 2), (5, 2, 2), (6, 3, 2), (5, 4, 2), (4, 3, 2), (5, 3, 3), (4, 2, 2)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python3 - <<'EOF'
s=open('nb/v1.py').read()
s=s.replace('''print("repeated trial rows (more than 3 spikes) over all 5400 trials:", int(sum(c > 1 for r, c in zip(rows, cnt) if r.sum() > 3)))''','''rep = [(int((r > 0).sum()), int(c)) for r, c in zip(rows, cnt) if c > 1 and r.sum() > 3]
print(f"trial rows with more than 3 spikes that occur more than once over all 5400 trials: {len(rep)}; "
      f"units active in them: at most {max(u for u, _ in rep)} of 51 (sparse rows, consistent with chance)")''')
s=s.replace('''        Ts = list(tab[keys[0]].values())
        o = "not_reproduced" if all(any(t is None or t >= 300 for t in v.values()) for v in tab.values()) else "not_reproduced"''','''        Ts = list(tab[keys[0]].values())
        o = "not_reproduced"''')
open('nb/v1.py','w').write(s)
EOF
```

```
Sat Dec 12 21:36:20 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/model.py <<'PYEOF'
import sys; sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from common import build, dev_run
C = []
md = lambda s, *t: C.append(("md", s, *t))
code = lambda s, *t: C.append(("code", s, *t))

md("""# Kanitscheider, Coen-Cagli, Kohn & Pouget (2015) on CRCNS infe-1: the synthetic data

Paper: Kanitscheider I, Coen-Cagli R, Kohn A, Pouget A (2015), "Measuring Fisher Information Accurately in
Correlated Neural Populations", PLoS Comput Biol 11(6): e1004218, doi:10.1371/journal.pcbi.1004218.
The claims file (`claims/kanitscheider-2015.yaml`) was written from the version of record (PMC4451760) with
its supplement (S1 Text, S1 to S7 Fig).

Dataset: CRCNS infe-1, doi:10.6080/K0PK0D3B, `infe-1/BCFisher_Release_1.zip`, member
`BCFisher_Release_1/ModelData.mat`, read in place from the public S3 bucket `crcnsarchive` with fsspec and
zipfile. CRCNS does not version data sets; the one published copy (description version 0.7, March 20, 2015, the
one the paper cites) is read, recorded as `unversioned`, and identified by the MD5 of the zip in
`checksums.md5`, 9e3caf2037e790bb05ae43a92d723090 (printed in `v1_data.ipynb`).

This notebook tests the claims on the deposited synthetic responses of the model of Methods section 8 (N = 50
neurons, two orientations 7 deg apart, tuning amplitude g = 30, 100,000 trials per orientation). The V1 claims
are in `v1_data.ipynb`.

| Claim | Here |
|---|---|
| fig1b-decoder-underestimates | tested |
| fig1c-naive-overestimates | tested |
| fig1d-bc-unbiased | tested |
| fig2a-relative-error-250 | tested |
| fig2a-bc-better-all-t | tested |
| fig4-ishuffle | tested |
| fig5-idiag | tested |
| fig7ab-low-counts-model | tested in part (the g = 30 count); the g = 1 simulation is not deposited |
| fig2bcd-population-size, fig3-crossed-information, s1-variance-formula, s2-ishuffle-population-size, s3-unbiased-other-model, s6-von-mises-poisson | blocked, data missing (simulations not deposited) |
| s7-other-decoders | see its section |

Simulated experiments follow reading (a) of the claims file: each of the 200 experiments per T draws T trials per
orientation without replacement from the 100,000, as the deposited script does (`indtmp = randperm(N);
D1 = resp(:, 1, indtmp(1:NVAL))`). Reading (b), regenerating responses from the model, is not run: it would test
a re-implementation of the model, not the deposited data.""")

code("""import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import time, zlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import fisherinfo as fi

PAPER = "kanitscheider-2015"
def seed_of(claim):
    return zlib.crc32(f"{PAPER}/{claim}".encode())
OFFSETS = [0, 1000, 2000, 3000, 4000]""")

md("## Data check")
code("""resp, truths = fi.load_model()
print("resp (orientation, trial, neuron):", resp.shape, resp.dtype, "min", resp.min(), "max", resp.max())
print("ground truths in the file:", {k: round(v, 3) for k, v in truths.items()})
N = resp.shape[2]; ds = fi.MODEL_DS
print(f"N = {N}; dtheta = {np.degrees(ds):.1f} deg = {ds:.4f} rad (the script's ORI = [-7 0]*pi/180)")
print("mean count per neuron per trial: orientation -7:", resp[0].mean().round(3), " 0:", resp[1].mean().round(3),
      " both:", resp.mean().round(3))
print("neurons with zero variance:", int((resp.reshape(-1, N).std(0) == 0).sum()))
X = resp.reshape(-1, N)
print("identical neuron columns:", sum(np.array_equal(X[:, i], X[:, j]) for i in range(N) for j in range(i + 1, N)),
      "; orientations identical:", np.array_equal(resp[0], resp[1]))
# moments of all 100,000 trials: Eq 1 with sample moments (the bias at T = 100,000 is about 2N/(T ds^2) =
# %.2f rad^-2, negligible)
A, B = resp[0].astype(float), resp[1].astype(float)
dmu = (B.mean(0) - A.mean(0)) / ds
S = 0.5 * (np.cov(A, rowvar=False) + np.cov(B, rowvar=False))
I_all = dmu @ np.linalg.solve(S, dmu)
I_shuf_all = np.sum(dmu ** 2 / np.diag(S))
w = dmu / np.diag(S)
I_diag_all = (w @ dmu) ** 2 / (w @ S @ w)
print(f"from all 100,000 trials: I = {I_all:.2f}, I_shuffle = {I_shuf_all:.2f}, I_diag = {I_diag_all:.2f} rad^-2")
print(f"deposited ground truth: I = {truths['FI_TRUE']:.2f}, I_shuffle = {truths['FI_TRUE_SHUF']:.2f}, I_diag = {truths['FI_TRUE_DIAG']:.2f}")
print(f"bc_fisher on all trials: {fi.bc_fisher(A, B, ds)[0]:.2f}")
TRUTH = {"a": {"I": truths["FI_TRUE"], "shuf": truths["FI_TRUE_SHUF"], "diag": truths["FI_TRUE_DIAG"]},
         "b": {"I": I_all, "shuf": I_shuf_all, "diag": I_diag_all}}
del A, B, X""".replace("%.2f", "0.07"), "sanity")

md("""## The estimates

`fi.run_model` computes, for each T on the grid 50, 100, 250, 500, 1000, 2500 and 4000 (the script's NT) and 200
experiments per T: Eq 2 (BC), the naive estimate (Eq 11), Eq 6 (I_shuffle), Eq 29 (I_diag), the early-stopping
decoder (training and validation, each the mean of 20 splits, the script's NR = 20) and the decoder trained on
shuffled data (I_shuffle on shuffled validation trials, I_diag on the original ones).

Seeds: the same experiments serve all the claims of this notebook, so they are drawn from the seed of
`fig1b-decoder-underestimates`, the first of them, and again under that seed plus 1000, 2000, 3000 and 4000,
in parallel.""")
code("""SEED_M = seed_of("fig1b-decoder-underestimates")
t = time.time()
with ProcessPoolExecutor(4) as ex:
    futs = {d: ex.submit(fi.run_model, SEED_M + d) for d in OFFSETS}
    R = {d: f.result() for d, f in futs.items()}
print(f"5 seeds in {time.time() - t:.0f} s; seed {SEED_M}")
res = R[0]
GRID = fi.MODEL_GRID""", "run")

code("""def m(r, key):
    return np.array([np.mean(r[T][key]) for T in GRID])
def sd(r, key):
    return np.array([np.std(r[T][key], ddof=1) for T in GRID])
def relerr(r, key, truth):
    return np.array([np.sqrt(fi.mse(r[T][key], truth)) / truth for T in GRID])
def loginterp_cross(y, level, grid=GRID):
    \"\"\"First T where y crosses `level` (from below or above), by linear interpolation in log T.\"\"\"
    y = np.asarray(y); s = np.sign(y - level)
    for i in range(len(grid) - 1):
        if s[i] != s[i + 1]:
            f = (level - y[i]) / (y[i + 1] - y[i])
            return float(np.exp(np.log(grid[i]) + f * (np.log(grid[i + 1]) - np.log(grid[i]))))
    return None
for key in ["bc", "naive", "dec_tr", "dec_val", "bc_shuf", "shuf_tr", "shuf_val", "bc_diag", "diag_val"]:
    print(f"{key:9s} mean", " ".join(f"{v:8.2f}" for v in m(res, key)), "| sd", " ".join(f"{v:7.2f}" for v in sd(res, key)))
print("T =", GRID)
it = np.concatenate([res[T]["dec_iters"].ravel() for T in GRID])
print(f"decoder fits {it.size}: median iterations {np.median(it):.0f}, at the 10,000 cap {(it == 10000).sum()}; "
      f"non-finite estimates: {sum(int((~np.isfinite(res[T][k])).sum()) for T in GRID for k in ['bc', 'dec_val', 'bc_diag', 'diag_val'])}")""")

md("""## fig1b-decoder-underestimates

> In the model (N = 50), the early-stopping decoder's validation estimate underestimates the true information
> unless the number of trials is much larger than the number of neurons, needing about 25 times as many trials as
> neurons to reach 90% of the true information.

Criterion: the mean validation estimate below the truth at every T, and the T/N at which it crosses 90% of the
truth (linear interpolation in log T) within 25 +- 2.5; partially reproduced when it underestimates at every T
but the crossing is outside 22.5 to 27.5.""")
code("""def eval_1b(r):
    v = m(r, "dec_val"); I = TRUTH["a"]["I"]
    under = bool(np.all(v < I))
    x = loginterp_cross(v, 0.9 * I)
    ratio = x / N if x else None
    if under and ratio is not None and 22.5 <= ratio <= 27.5: o = "reproduced"
    elif under: o = "partially_reproduced"
    else: o = "not_reproduced"
    return o, ratio, v / I
o, ratio, frac = eval_1b(res)
print("mean validation / truth by T:", np.round(frac, 3))
print(f"crossing of 90%: T = {ratio * N:.0f}, T/N = {ratio:.2f} (expected 25 +- 2.5); outcome {o}")
print("training / truth by T:", np.round(m(res, "dec_tr") / TRUTH["a"]["I"], 3))
for d in OFFSETS:
    oo, rr, _ = eval_1b(R[d]); print(f"  seed +{d}: {oo}, T/N = {rr:.2f}")""", "claim:fig1b-decoder-underestimates")
md("**Result: ...**", "conclusion")

md("""## fig1c-naive-overestimates

> The naive direct estimate (Eq 11, empirical tuning and covariance without bias correction) substantially
> overestimates the true information.

Criterion: the mean naive estimate above the truth at every T and the excess decreasing as T grows; the excess at
T = 50 reported, with Eq 12's expectation ((2T-2)/(2T-N-3) (I + 2N/(T dtheta^2))).""")
code("""def eval_1c(r):
    nv = m(r, "naive"); I = TRUTH["a"]["I"]; ex = nv - I
    ok = bool(np.all(nv > I) and np.all(np.diff(ex) < 0))
    return ("reproduced" if ok else "not_reproduced"), ex
o, ex = eval_1c(res)
I = TRUTH["a"]["I"]
eq12 = np.array([(2 * T - 2) / (2 * T - N - 3) * (I + 2 * N / (T * ds ** 2)) for T in GRID])
print("mean naive:", np.round(m(res, "naive"), 1))
print("Eq 12 expectation:", np.round(eq12, 1))
print("excess over truth:", np.round(ex, 1), f"; at T = 50 the naive mean is {m(res, 'naive')[0] / I:.2f} times the truth")
print("outcome:", o)
for d in OFFSETS:
    print(f"  seed +{d}:", eval_1c(R[d])[0], f"excess at 50: {eval_1c(R[d])[1][0]:.1f}")""", "claim:fig1c-naive-overestimates")
md("**Result: ...**", "conclusion")

md("""## fig1d-bc-unbiased

> The bias-corrected estimator closely approximates the true information, even for small numbers of trials, and
> is on average unbiased; its variance grows as trials decrease.

Criterion: reproduced when the mean BC is within 10% of the truth at every T (reading b) and the SD across
experiments decreases with T; reading (a), within two standard errors, is reported.""")
code("""def eval_1d(r):
    b, s = m(r, "bc"), sd(r, "bc"); I = TRUTH["a"]["I"]
    rb = bool(np.all(np.abs(b - I) <= 0.1 * I)); ra = np.abs(b - I) <= 2 * s / np.sqrt(fi.MODEL_NEXP)
    dec = bool(np.all(np.diff(s) < 0))
    return ("reproduced" if rb and dec else "not_reproduced"), b / I - 1, ra, s
o, bias, ra, s = eval_1d(res)
print("mean BC relative bias by T (%):", np.round(100 * bias, 2))
print("within 2 SE of the truth by T:", ra)
print("SD across experiments by T:", np.round(s, 1))
print("outcome:", o)
for d in OFFSETS:
    oo, bb, rr, ss = eval_1d(R[d]); print(f"  seed +{d}: {oo}; largest |bias| {100 * np.max(np.abs(bb)):.2f}%; within 2 SE at {int(rr.sum())} of 7 T")""",
     "claim:fig1d-bc-unbiased")
md("**Result: ...**", "conclusion")

md("""## fig2a-relative-error-250

> With 250 trials, the bias-corrected estimate has a relative error of 11% against 24% for the decoder, and the
> decoder needs 1000 trials to match the bias-corrected accuracy at 250.

Criterion: relative error sqrt(MSE)/I over the 200 experiments, the decoder's from its validation estimate; the
decoder's matching T by linear interpolation in log T; all three within tolerance (11 +- 1.1%, 24 +- 2.4%,
1000 +- 100).""")
code("""def eval_2a(r):
    I = TRUTH["a"]["I"]
    eb, ed = relerr(r, "bc", I), relerr(r, "dec_val", I)
    b250, d250 = 100 * eb[GRID.index(250)], 100 * ed[GRID.index(250)]
    Tm = loginterp_cross(ed, eb[GRID.index(250)])
    ok = abs(b250 - 11) <= 1.1 and abs(d250 - 24) <= 2.4 and Tm is not None and abs(Tm - 1000) <= 100
    return ("reproduced" if ok else "not_reproduced"), [b250, d250, Tm], eb, ed
o, meas, eb, ed = eval_2a(res)
print("BC relative error by T (%):", np.round(100 * eb, 2))
print("decoder relative error by T (%):", np.round(100 * ed, 2))
print(f"BC at 250: {meas[0]:.2f}% (11 +- 1.1); decoder at 250: {meas[1]:.2f}% (24 +- 2.4); decoder matches at T = {meas[2]:.0f} (1000 +- 100)")
print("outcome:", o)
for d in OFFSETS:
    oo, mm, _, _ = eval_2a(R[d]); print(f"  seed +{d}: {oo}; {mm[0]:.2f}%, {mm[1]:.2f}%, T = {mm[2]:.0f}")""",
     "claim:fig2a-relative-error-250")
md("**Result: ...**", "conclusion")

md("""## fig2a-bc-better-all-t

> For every number of trials above the number of neurons, the direct estimator has a lower error than the decoder.

Criterion: BC MSE below the decoder's validation MSE at every grid T from 100 to 4000.""")
code("""def eval_2b(r):
    I = TRUTH["a"]["I"]
    mb = np.array([fi.mse(r[T]["bc"], I) for T in GRID]); mdv = np.array([fi.mse(r[T]["dec_val"], I) for T in GRID])
    return ("reproduced" if np.all(mb[1:] < mdv[1:]) else "not_reproduced"), mb, mdv
o, mb, mdv = eval_2b(res)
print("MSE BC:     ", np.round(mb, 1)); print("MSE decoder:", np.round(mdv, 1)); print("ratio decoder/BC:", np.round(mdv / mb, 2))
print("outcome:", o)
for d in OFFSETS:
    oo, a_, b_ = eval_2b(R[d]); print(f"  seed +{d}: {oo}; smallest ratio over T = 100..4000: {np.min(b_[1:] / a_[1:]):.2f}")""",
     "claim:fig2a-bc-better-all-t")
md("**Result: ...**", "conclusion")

md("""## fig4-ishuffle

> For I_shuffle (N = 50), the direct estimator is more reliable than decoding for T > N, and below 1000 trials its
> advantage is larger than for I in Fig 2A.

Criterion: Eq 6 MSE below the shuffled decoder's MSE at every grid T from 100 to 4000, and under one reading the
gap for I_shuffle above the gap for I at every grid T below 1000; gap readings (a) ratio of decoder to BC MSE,
(b) difference of relative errors. Truth for I_shuffle: (a) the deposited analytical value, (b) moments of all
100,000 trials.""")
code("""def eval_4(r, verbose=False):
    out = {}
    for tr in "ab":
        I, Is = TRUTH[tr]["I"], TRUTH[tr]["shuf"]
        mbI = np.array([fi.mse(r[T]["bc"], I) for T in GRID]); mdI = np.array([fi.mse(r[T]["dec_val"], I) for T in GRID])
        mbS = np.array([fi.mse(r[T]["bc_shuf"], Is) for T in GRID]); mdS = np.array([fi.mse(r[T]["shuf_val"], Is) for T in GRID])
        better = bool(np.all(mbS[1:] < mdS[1:]))
        low = [i for i, T in enumerate(GRID) if T < 1000]
        gA = (mdS / mbS, mdI / mbI)
        gB = (np.sqrt(mdS) / Is - np.sqrt(mbS) / Is, np.sqrt(mdI) / I - np.sqrt(mbI) / I)
        okA = bool(np.all(gA[0][low] > gA[1][low])); okB = bool(np.all(gB[0][low] > gB[1][low]))
        out[tr] = (better, okA, okB)
        if verbose:
            print(f"truth ({tr}): I_shuffle = {Is:.2f}")
            print("   MSE BC shuf:", np.round(mbS, 1)); print("   MSE dec shuf:", np.round(mdS, 1))
            print("   gap (a) MSE ratio, I_shuffle:", np.round(gA[0], 2), " I:", np.round(gA[1], 2))
            print("   gap (b) rel. error difference (%), I_shuffle:", np.round(100 * gB[0], 2), " I:", np.round(100 * gB[1], 2))
            print(f"   BC lower at every T >= 100: {better}; gap larger below 1000 under (a): {okA}, under (b): {okB}")
    ok = any(b and (ga or gb) for b, ga, gb in out.values())
    return ("reproduced" if ok else "not_reproduced"), out
o, out = eval_4(res, True)
print("outcome:", o)
for d in OFFSETS:
    print(f"  seed +{d}:", eval_4(R[d]))""", "claim:fig4-ishuffle")
md("**Result: ...**", "conclusion")

md("""## fig5-idiag

> For I_diag the direct estimator is more reliable than decoding for T at least 2N, and at T = 1000 its relative
> error (6%) matches those for I (6%) and I_shuffle (5%).

Criterion: Eq 29 MSE below the decoder's (trained on shuffled, tested on original data) at every grid T at or
above 100, and the three BC relative errors at T = 1000 within 6 +- 0.6, 6 +- 0.6 and 5 +- 0.5% under one reading
of the truth.""")
code("""def eval_5(r, verbose=False):
    out = {}
    i1000 = GRID.index(1000)
    for tr in "ab":
        t = TRUTH[tr]
        mb = np.array([fi.mse(r[T]["bc_diag"], t["diag"]) for T in GRID]); mdv = np.array([fi.mse(r[T]["diag_val"], t["diag"]) for T in GRID])
        better = bool(np.all(mb[1:] < mdv[1:]))
        re = [100 * np.sqrt(fi.mse(r[1000][k], t[q])) / t[q] for k, q in [("bc_diag", "diag"), ("bc", "I"), ("bc_shuf", "shuf")]]
        ok = abs(re[0] - 6) <= 0.6 and abs(re[1] - 6) <= 0.6 and abs(re[2] - 5) <= 0.5
        out[tr] = (better, ok, re)
        if verbose:
            print(f"truth ({tr}): I_diag = {t['diag']:.2f}; MSE BC diag {np.round(mb, 1)}; MSE decoder diag {np.round(mdv, 1)}")
            print(f"   BC lower at every T >= 100: {better}; relative errors at T = 1000: I_diag {re[0]:.2f}%, I {re[1]:.2f}%, I_shuffle {re[2]:.2f}%; all within: {ok}")
    okall = [k for k, v in out.items() if v[0] and v[1]]
    return ("reproduced" if okall else "not_reproduced"), out
o, out = eval_5(res, True)
print("outcome:", o)
for d in OFFSETS:
    oo, ou = eval_5(R[d]); print(f"  seed +{d}: {oo};", {k: (v[0], v[1], np.round(v[2], 2).tolist()) for k, v in ou.items()})""",
     "claim:fig5-idiag")
md("**Result: ...**", "conclusion")

md("""## fig7ab-low-counts-model

> With tuning amplitude g = 1 (0.8 spikes per neuron per trial, against 11.3 at g = 30), the direct estimator is
> more reliable than decoding once T is at least 3N.

Only the g = 30 count can be taken from the data set; the g = 1 simulation is not deposited. The criterion makes
this case partially reproduced when the g = 30 count matches (11.3 +- 1.13).""")
code("""g30 = resp.mean()
print(f"mean count per neuron per trial, g = 30 data: {g30:.3f} (expected 11.3 +- 1.13): within {abs(g30 - 11.3) <= 1.13}")
print("g = 1 data in the data set:", any('g1' in k.lower() for k, _ in fi.zip_listing()), "; members:", [k for k, _ in fi.zip_listing() if k.endswith('.mat')])""",
     "claim:fig7ab-low-counts-model")
md("**Result: ...**", "conclusion")

md("""## Simulations that are not deposited

Fig 2B-D (other population sizes), Fig 3 (populations A and B), S1 Fig and S3 Fig (the S1 Text model), S2 Fig (N =
250) and S6 Fig (Von Mises tuning with Poisson noise) use simulations that the data set does not hold: its only
synthetic data are the N = 50, g = 30 responses above (cell `finding-simulations-missing`).""")
code("""print([k for k, _ in fi.zip_listing() if not k.startswith('__MACOSX') and not k.endswith('/')])""", "finding-simulations-missing")

md("## Summary\n\n**Result: ...**", "summary")

if __name__ == "__main__":
    import os
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        T = os.environ["TMPDIR"]
        rep = {"run": f"""import pickle
R = {{0: pickle.load(open('{T}/model.pkl','rb'))}}
R.update(pickle.load(open('{T}/model_seeds.pkl','rb')))
res = R[0]; GRID = fi.MODEL_GRID"""}
        sys.path.insert(0, "entries/kanitscheider-2015")
        dev_run(C, rep)
    else:
        build(C, sys.argv[1])
PYEOF
cd $TMPDIR && . ev/bin/activate && python nb/model.py dev 2>&1 | tail -120
```

```
----- []
----- [sanity]
resp (orientation, trial, neuron): (2, 100000, 50) uint8 min 0 max 76
ground truths in the file: {'FI_TRUE': 213.655, 'FI_TRUE_SHUF': 284.659, 'FI_TRUE_DIAG': 212.77}
N = 50; dtheta = 7.0 deg = 0.1222 rad (the script's ORI = [-7 0]*pi/180)
mean count per neuron per trial: orientation -7: 11.175  0: 11.216  both: 11.196
neurons with zero variance: 0
identical neuron columns: 0 ; orientations identical: False
from all 100,000 trials: I = 215.30, I_shuffle = 287.32, I_diag = 214.44 rad^-2
deposited ground truth: I = 213.66, I_shuffle = 284.66, I_diag = 212.77
bc_fisher on all trials: 215.18
----- [run]
----- []
bc        mean   219.97   217.72   213.39   214.07   214.43   215.52   215.18 | sd   97.35   48.45   25.94   17.06   12.11    8.25    6.32
naive     mean   738.05   383.50   267.60   239.72   226.92   220.45   218.24 | sd  202.98   65.25   28.90   17.98   12.42    8.34    6.36
dec_tr    mean   674.31   390.33   275.17   246.93   234.12   225.91   222.29 | sd  193.80   71.99   30.66   19.39   13.96    8.67    6.53
dec_val   mean   117.32   143.84   165.16   180.44   191.93   204.05   207.28 | sd   43.40   36.53   22.00   16.11   11.63    8.75    6.65
bc_shuf   mean   289.94   287.34   284.87   285.90   286.27   287.23   287.19 | sd   74.26   51.13   28.13   19.42   13.65    9.07    7.19
shuf_tr   mean   894.98   503.60   368.47   333.51   314.83   300.31   295.81 | sd  272.19   85.36   36.32   24.46   15.75   10.10    7.96
shuf_val  mean   140.12   176.47   209.09   237.32   255.50   272.98   277.31 | sd   49.79   42.59   26.39   18.83   13.51    9.35    7.98
[... 91 more lines not kept]
```

**Agent**

Both notebooks give clear results on cached runs. Now timing the two extra decoders of S7 (variational Bayes and ridge LOOCV) to decide whether s7 fits the time left.

**Agent calls Bash**

```bash
cat >> entries/kanitscheider-2015/fisherinfo.py <<'EOF'


# ---------------------------------------------------------------- S7 Fig decoders


def ridge_loocv(D1, D2, ds, lam=0.1):
    """RidgeRegLOOCV.m with lambda = 0.1 (S7 Fig legend): w = (0.5 (C1 + C2) + lam I)^-1 dmu on each
    leave-one-out training set (trial k of each stimulus left out); training information with the
    code's correction, averaged over folds; validation information from the percent correct of the
    left-out trials, FI = (2 norminv(PC) / ds)^2 (Pcorrect2FI.m). The T fold covariances are
    computed exactly by removing one trial's outer product from the full scatter matrix."""
    T, N = D1.shape
    out = []
    folds = {}
    for X in (D1, D2):
        mu = X.mean(0)
        Xc = X - mu
        S = Xc.T @ Xc
        mk = (T * mu - X) / (T - 1)  # (T, N): mean without trial k
        Ck = (S[None] - (T / (T - 1)) * np.einsum("ki,kj->kij", Xc, Xc)) / (T - 2)
        folds[id(X)] = (mk, Ck)
    m1, C1 = folds[id(D1)]
    m2, C2 = folds[id(D2)]
    A = 0.5 * (C1 + C2) + lam * np.eye(N)
    d = m2 - m1
    w = np.linalg.solve(A, d[..., None])[..., 0]
    n = 2 * (T - 1)
    bias = np.einsum("ki,ki->k", d, w) / ds
    var = 0.5 * (np.einsum("ki,kij,kj->k", w, C1, w) + np.einsum("ki,kij,kj->k", w, C2, w))
    fitr = np.mean(bias**2 / (var * (n - 2) / (n - 4)) - 2 / (0.5 * n * ds**2))
    muTR = 0.5 * (m1 + m2)
    p1 = np.einsum("ki,ki->k", D1 - muTR, w)
    p2 = np.einsum("ki,ki->k", D2 - muTR, w)
    pc = (np.mean(p2 > 0) + np.mean(p1 < 0)) / 2
    fival = (2 * norm.ppf(pc) / ds) ** 2
    return fival, fitr


def _vb_logit_ard(X, y, max_iter=1000):
    """vb_logit_fit_ard.m (J. Drugowitsch), returning the posterior mean weights."""
    from scipy.special import gammaln

    a0, b0 = 1e-2, 1e-4
    n, D = X.shape
    an = a0 + 0.5
    D_g = D * (gammaln(an) + an)
    t_w = 0.5 * (X * y[:, None]).sum(0)
    lam_xi = np.full(n, 1 / 8)
    E_a = np.full(D, a0 / b0)
    invV = np.diag(E_a) + 2 * X.T @ (X * lam_xi[:, None])
    V = np.linalg.inv(invV)
    w = V @ t_w
    bn = b0 + 0.5 * (w**2 + np.diag(V))
    L_last = -n * np.log(2) + 0.5 * (w @ invV @ w - np.linalg.slogdet(invV)[1]) - np.sum(b0 * an / bn) - np.sum(an * np.log(bn)) + D_g
    for _ in range(max_iter):
        xi = np.sqrt(np.sum(X * (X @ (V + np.outer(w, w))), 1))
        with np.errstate(divide="ignore", invalid="ignore"):
            lam_xi = np.tanh(xi / 2) / (4 * xi)
        lam_xi[~np.isfinite(lam_xi)] = 1 / 8
        bn = b0 + 0.5 * (w**2 + np.diag(V))
        E_a = an / bn
        invV = np.diag(E_a) + 2 * X.T @ (X * lam_xi[:, None])
        V = np.linalg.inv(invV)
        logdetV = -np.linalg.slogdet(invV)[1]
        w = V @ t_w
        L = (-np.sum(np.log1p(np.exp(-xi))) + np.sum(lam_xi * xi**2) + 0.5 * (w @ invV @ w + logdetV - np.sum(xi))
             - np.sum(b0 * E_a) - np.sum(an * np.log(bn)) + D_g)
        if L_last > L or abs(L_last - L) < abs(0.00001 * L):
            break
        L_last = L
    return w


def vb_logreg(D1, D2, ds, rng, frac_tr=2 / 3, n_splits=20):
    """VBLogReg.m: 2/3 of the trials of each stimulus for training (fracTRVB = 2/3 in the script),
    the rest for validation, n_splits = 20 random splits averaged; information with the code's
    correction on each set."""
    T, N = D1.shape
    ntr = int(np.floor(T * frac_tr))
    tr_, va_ = [], []
    for _ in range(n_splits):
        p1, p2 = rng.permutation(T), rng.permutation(T)
        TR1, VA1, TR2, VA2 = D1[p1[:ntr]], D1[p1[ntr:]], D2[p2[:ntr]], D2[p2[ntr:]]
        mu = (TR1.sum(0) + TR2.sum(0)) / (2 * ntr)
        TR1, TR2, VA1, VA2 = TR1 - mu, TR2 - mu, VA1 - mu, VA2 - mu
        w = _vb_logit_ard(np.vstack([TR1, TR2]), np.r_[-np.ones(ntr), np.ones(ntr)])
        tr_.append(_fi_on(TR1, TR2, w, ds))
        va_.append(_fi_on(VA1, VA2, w, ds))
    return np.mean(va_), np.mean(tr_)
EOF
cd $TMPDIR && . ev/bin/activate && python -c "
import sys,time,numpy as np
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
resp,tr=fi.load_model(); ds=fi.MODEL_DS
rng=np.random.default_rng(0)
for T in [50,250,1000,4000]:
    idx=rng.permutation(100000)[:T]; D1=resp[0][idx].astype(float); D2=resp[1][idx].astype(float)
    t=time.time(); r=fi.ridge_loocv(D1,D2,ds); t1=time.time()-t
    t=time.time(); v=fi.vb_logreg(D1,D2,ds,rng); t2=time.time()-t
    t=time.time(); b=fi.bc_fisher(D1,D2,ds)[0]; t3=time.time()-t
    t=time.time(); e=fi.early_stopping(D1[None],D2[None],ds,rng); t4=time.time()-t
    print(T,'ridge',np.round(r,1),round(t1,3),'vb',np.round(v,1),round(t2,3),'bc',round(b,1),round(t3*1e3,2),'ms','es',round(e['val'].mean(),1),round(t4,3))
"
```

```
50 ridge [ 29.5 475.7] 0.004 vb [ 66.1 488.7] 0.014 bc 94.0 0.83 ms es 103.5 0.017
250 ridge [193.1 275.4] 0.018 vb [165.6 274.9] 0.199 bc 221.8 1.34 ms es 173.5 0.059
1000 ridge [189.  226.5] 0.061 vb [193.7 229.2] 0.27 bc 214.4 3.13 ms es 183.4 0.169
4000 ridge [208.3 213.3] 0.208 vb [208.8 213.1] 0.778 bc 210.4 10.62 ms es 202.8 0.596
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/kanitscheider-2015/fisherinfo.py <<'EOF'


def run_s7(seed, T, nexp=MODEL_NEXP):
    """S7 Fig for one T: BC, early stopping, variational Bayes and ridge LOOCV on the same nexp
    experiments, each timed per experiment (wall clock, one experiment at a time). The generator
    is numpy's default_rng([seed, T]), so that the grid points can run in parallel."""
    resp, _ = load_model()
    rng = np.random.default_rng([seed, T])
    idx = subsample_pairs(resp.shape[1], T, nexp, rng)
    out = {k: np.empty(nexp) for k in ["bc", "es_val", "es_tr", "vb_val", "vb_tr", "rd_val", "rd_tr",
                                       "t_bc", "t_es", "t_vb", "t_rd"]}
    ds = MODEL_DS
    for e in range(nexp):
        D1, D2 = resp[0][idx[e]].astype(float), resp[1][idx[e]].astype(float)
        t = time.perf_counter(); out["bc"][e] = bc_fisher(D1, D2, ds)[0]; out["t_bc"][e] = time.perf_counter() - t
        t = time.perf_counter(); r = early_stopping(D1[None], D2[None], ds, rng); out["t_es"][e] = time.perf_counter() - t
        out["es_val"][e], out["es_tr"][e] = r["val"].mean(), r["tr"].mean()
        t = time.perf_counter(); out["vb_val"][e], out["vb_tr"][e] = vb_logreg(D1, D2, ds, rng); out["t_vb"][e] = time.perf_counter() - t
        t = time.perf_counter(); out["rd_val"][e], out["rd_tr"][e] = ridge_loocv(D1, D2, ds); out["t_rd"][e] = time.perf_counter() - t
    return out
EOF
sed -i 's/^import io$/import io\nimport time/' entries/kanitscheider-2015/fisherinfo.py
cd $TMPDIR && . ev/bin/activate && cat > t6.py <<'EOF'
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys,time,pickle,zlib
sys.path.insert(0,'entries/kanitscheider-2015')
import fisherinfo as fi
from concurrent.futures import ProcessPoolExecutor
s=zlib.crc32(b"kanitscheider-2015/s7-other-decoders")
t=time.time()
with ProcessPoolExecutor(4) as ex:
    f={T:ex.submit(fi.run_s7,s,T) for T in sorted(fi.MODEL_GRID,reverse=True)}
    r={T:f[T].result() for T in fi.MODEL_GRID}
pickle.dump({0:r},open('s7.pkl','wb'))
print(time.time()-t)
EOF
python t6.py; date -u
```

```
394.1571283340454
Sat Dec 12 21:45:27 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/s7.py <<'PYEOF'
import sys; sys.path.insert(0, sys.argv[0].rsplit('/',1)[0])
from common import build, dev_run
C = []
md = lambda s, *t: C.append(("md", s, *t))
code = lambda s, *t: C.append(("code", s, *t))
md("""# Kanitscheider et al. (2015) on CRCNS infe-1: other decoders (S7 Fig)

Paper: doi:10.1371/journal.pcbi.1004218. Dataset: CRCNS infe-1 (doi:10.6080/K0PK0D3B, unversioned; the zip's MD5
9e3caf2037e790bb05ae43a92d723090 is printed in `v1_data.ipynb`), the synthetic responses in
`BCFisher_Release_1/ModelData.mat`, streamed from the public S3 bucket. Claims file: `claims/kanitscheider-2015.yaml`,
from the version of record with its supplement.

| Claim | Here |
|---|---|
| s7-other-decoders | tested |

The three decoders and the estimator are Python ports of the deposited functions: `EarlyStopping.m` (20 splits),
`VBLogReg.m` with `vb_logit_fit_ard.m` (2/3 of the trials for training, 20 splits, as the script's
`fracTRVB = 2/3` and `NR = 20`), `RidgeRegLOOCV.m` with lambda = 0.1 (S7 Fig legend) and `BCFisher.m`. Each runs on the
same 200 experiments per T (T trials per orientation drawn without replacement from the 100,000, as the deposited
script), and each is timed per experiment, one experiment at a time.""")
code("""import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import time, zlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import fisherinfo as fi
SEED = zlib.crc32(b"kanitscheider-2015/s7-other-decoders")
OFFSETS = [0, 1000, 2000, 3000, 4000]
GRID = fi.MODEL_GRID""")
md("""## Data check""")
code("""resp, truths = fi.load_model()
print("resp", resp.shape, resp.dtype, "; ground truth I =", round(truths["FI_TRUE"], 3), "rad^-2; dtheta =", round(np.degrees(fi.MODEL_DS), 2), "deg")
I = truths["FI_TRUE"]
del resp""", "sanity")
md("""## The estimates

Seeds: the claim's seed and that seed plus 1000 to 4000; within a seed each T draws from `default_rng([seed, T])`,
so the 35 seed and T jobs can run in parallel (4 processes). Run times are therefore measured with four processes
sharing the machine; every method is timed under the same load, inside the same process.""")
code("""t = time.time()
with ProcessPoolExecutor(4) as ex:
    futs = {(d, T): ex.submit(fi.run_s7, SEED + d, T) for d in OFFSETS for T in sorted(GRID, reverse=True)}
    R = {d: {T: futs[(d, T)].result() for T in GRID} for d in OFFSETS}
print(f"35 jobs in {time.time() - t:.0f} s")
res = R[0]""", "run")
md("""## s7-other-decoders

> Variational Bayes and L2-regularized leave-one-out decoders are not systematically better than early stopping;
> all three are worse than the bias-corrected estimator and take 1 to 4 orders of magnitude longer to run.

Criterion: every decoder's MSE (validation estimate) above BC's at every grid T; no alternative decoder with a lower
MSE than early stopping at every T; each decoder's run time over BC's in 0.9 to 4.4 orders of magnitude. The run
time ratio is taken as the ratio of the mean time per experiment, over all experiments and T (a choice made
here; the per-T ratios are printed too).""")
code("""METH = {"es": "early stopping", "vb": "variational Bayes", "rd": "ridge LOOCV"}
def eval_s7(r, verbose=False):
    mse = {k: np.array([fi.mse(r[T][f"{k}_val"], I) for T in GRID]) for k in METH}
    mse["bc"] = np.array([fi.mse(r[T]["bc"], I) for T in GRID])
    worse = {k: bool(np.all(mse[k] > mse["bc"])) for k in METH}
    alt_better_all = {k: bool(np.all(mse[k] < mse["es"])) for k in ["vb", "rd"]}
    tm = {k: np.array([np.mean(r[T][f"t_{k}"]) for T in GRID]) for k in ["bc", "es", "vb", "rd"]}
    ratio = {k: float(np.log10(tm[k].mean() / tm["bc"].mean())) for k in METH}
    ok = all(worse.values()) and not any(alt_better_all.values()) and all(0.9 <= v <= 4.4 for v in ratio.values())
    if verbose:
        for k in ["bc", *METH]:
            print(f"{k:3s} mean estimate", np.round([np.mean(r[T][k if k == 'bc' else f'{k}_val']) for T in GRID], 1),
                  " MSE", np.round(mse[k], 1))
        for k in ["es", "vb", "rd"]:
            print(f"{k:3s} training mean", np.round([np.mean(r[T][f'{k}_tr']) for T in GRID], 1))
        print("decoder MSE above BC at every T:", worse)
        print("alternative decoder below early stopping at every T:", alt_better_all,
              "; T where VB beats ES:", [T for T, a, b in zip(GRID, mse['vb'], mse['es']) if a < b],
              "; T where ridge beats ES:", [T for T, a, b in zip(GRID, mse['rd'], mse['es']) if a < b])
        for k in ["bc", *METH]:
            print(f"time per experiment {k:3s} (s):", np.array2string(tm[k], precision=4))
        print("log10 per-T ratio to BC:", {k: np.round(np.log10(tm[k] / tm['bc']), 2).tolist() for k in METH})
        print("log10 ratio of mean times:", {k: round(v, 2) for k, v in ratio.items()})
    rmin, rmax = min(ratio.values()), max(ratio.values())
    return ("reproduced" if ok else "not_reproduced"), [rmin, rmax], worse, alt_better_all
o, meas, worse, alt = eval_s7(res, True)
print("outcome:", o, "; smallest and largest log10 ratio:", np.round(meas, 2))
for d in OFFSETS:
    oo, mm, ww, aa = eval_s7(R[d]); print(f"  seed +{d}: {oo}; ratios {np.round(mm, 2)}; worse than BC {ww}; alt better at every T {aa}")""",
     "claim:s7-other-decoders")
md("**Result: ...**", "conclusion")
md("## Summary\n\n**Result: ...**", "summary")
if __name__ == "__main__":
    import os
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        T = os.environ["TMPDIR"]
        rep = {"run": f"""import pickle
R = pickle.load(open('{T}/s7.pkl','rb')); res = R[0]; OFFSETS = [0]"""}
        sys.path.insert(0, "entries/kanitscheider-2015")
        dev_run(C, rep)
    else:
        build(C, sys.argv[1])
PYEOF
cd $TMPDIR && . ev/bin/activate && python nb/s7.py dev 2>&1 | tail -30
```

```
----- []
----- [sanity]
resp (2, 100000, 50) uint8 ; ground truth I = 213.655 rad^-2; dtheta = 7.0 deg
----- [run]
----- [claim:s7-other-decoders]
bc  mean estimate [220.7 216.3 216.4 216.9 215.2 214.5 214.7]  MSE [8884.7 2207.7  739.   308.9  166.9   63.4   34.8]
es  mean estimate [114.  143.7 168.9 183.  193.4 203.3 207.1]  MSE [11586.8  6046.4  2532.2  1198.5   564.8   170.5    78.1]
vb  mean estimate [121.5 135.9 159.7 183.3 197.7 206.9 209.8]  MSE [10568.8  6828.1  3412.7  1197.1   408.5   110.7    52.2]
rd  mean estimate [ 85.5 131.9 176.1 196.3 203.5 209.9 211.1]  MSE [19088.   8309.6  2230.8   688.1   338.4    99.1    62.4]
es  training mean [686.7 391.  277.6 248.9 234.7 224.6 221.5]
vb  training mean [589.6 383.9 273.5 245.8 229.4 220.6 218.6]
rd  training mean [737.3 378.  269.4 241.9 227.3 219.3 217.6]
decoder MSE above BC at every T: {'es': True, 'vb': True, 'rd': True}
alternative decoder below early stopping at every T: {'vb': False, 'rd': False} ; T where VB beats ES: [50, 500, 1000, 2500, 4000] ; T where ridge beats ES: [250, 500, 1000, 2500, 4000]
time per experiment bc  (s): [0.0009 0.0011 0.0015 0.0024 0.0038 0.0069 0.01  ]
time per experiment es  (s): [0.0213 0.0295 0.0621 0.12   0.238  0.5284 0.7686]
time per experiment vb  (s): [0.026  0.1902 0.2522 0.287  0.4067 0.6801 0.9703]
time per experiment rd  (s): [0.0035 0.0061 0.0149 0.0318 0.0653 0.1423 0.2091]
log10 per-T ratio to BC: {'es': [1.36, 1.44, 1.6, 1.7, 1.8, 1.88, 1.88], 'vb': [1.45, 2.25, 2.21, 2.08, 2.03, 1.99, 1.99], 'rd': [0.58, 0.76, 0.99, 1.13, 1.23, 1.31, 1.32]}
log10 ratio of mean times: {'es': 1.82, 'vb': 2.02, 'rd': 1.25}
[... 3 more lines not kept]
```

**Agent**

Everything has run once in scratch. All 25 claims now have a decision path. Writing the conclusions into the notebooks, then the entry files.

**Agent calls Bash**

```bash
cd $TMPDIR/nb && cat > concl.py <<'PYEOF'
import re, sys
FAIL = ("A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and "
        "the differences from the paper's method.")
V1 = [
"""**Result: reproduced.** The mean training value is above the mean validation value at every T, and the gap falls
from 178.6 rad^-2 at T = 50 to 26.1 at T = 900. At T = 900 the gap is 17.90% of the bias-corrected asymptote with the
mean of the 100 decoder runs (18.10% with the mean of the decoder's bounds as asymptote), inside 18 +- 1.8%. One run
of one split gives 9.86% (9.25%), and single splits range from -51.8% to 69.8%, so only the mean of runs settles the
value. The five seeds give reproduced, with 17.38% to 17.97% for the mean of runs. Starting from random weights, which
the Methods state and the code does not do, changes the gap: 15.5% from zero, 18.6% and 27.6% from random starts of
scale k = 0.1 and 1 (10 runs at T = 900).""",
"""**Result: reproduced, seed sensitive.** Under the claim's seed the mean BC first comes within 10% of the asymptote
at T = 100 (0.932 of it; 0.863 at T = 75) with the asymptote taken as BC at 900 or as the mean of 100 decoder runs,
under both rules for "within"; with one decoder run as asymptote it is T = 150. Under seeds +3000 and +4000 it is
T = 75 under every reading, which the criterion calls partially reproduced.""",
"""**Result: reproduced.** With the mean of the 100 decoder runs, BC at T = 900 (145.82) lies between the validation
(131.21) and training (157.32) values. One run of one split does not bracket it (validation 148.34); 69.7% of the
single splits do. In the other three conditions BC lies between under both readings, and the five seeds agree.""",
"""**Result: reproduced.** Under every combination of readings all four gaps lie in 8.1% to 104.5%: with the BC
asymptote and one decoder run they span 9.12% to 76.18%, and with the mean of 100 runs 8.36% (21 deg, no noise) to
93.74% (7 deg, noise), close to the paper's 9% and 95%. The five seeds give reproduced.""",
"""**Result: reproduced.** With the BC asymptote the mean BC is first within 10% at T = 100 (7 deg, no noise), 75
(7 deg, noise), 75 (21 deg, no noise) and 50 (21 deg, noise), inside 50 to 150; four of the six combinations of
readings put all four conditions in range, and the five seeds give reproduced.""",
"""**Result: reproduced.** Averaged over the two stimuli of each panel (reading a), the counts are 0.701, 0.681, 2.170
and 2.157 spikes per neuron per trial, all within 10% of 0.7, 0.7, 2.2 and 2.1. Per stimulus (reading b) the
no-noise values 0.591 and 0.770 fall outside.""",
"""**Result: reproduced.** With the deposited conversion (`FI2Pcorrect.m`, reading a) the BC estimates at T = 900
give 77.0%, 60.8%, 92.4% and 69.8%, against 77%, 61%, 92% and 70%, and 21 deg is above 7 deg at both noise levels.
Reading (b) gives 85.2%, 65.1%, 97.8% and 76.8%, with the 7 deg no-noise value outside tolerance.""",
"""**Result: reproduced.** With the mean of the decoder's bounds at T = 900 as ground truth, BC has the lower MSE at
every T in three conditions and at T = 150 to 900 in the fourth (7 deg, noise): 3 of 4 conditions under reading (a),
25 of 28 condition and T pairs under reading (b). The five seeds give reproduced.""",
"""**Result: reproduced, resting on assumptions.** For I_shuffle the direct estimator has the lower MSE at every
T >= 150 in all four conditions, and its mean at T = 150 is within 10% of its T = 900 value while the decoder's
bounds differ by more than 10%. For I_diag the direct estimator does not have the lower MSE at every T >= 150 in any
condition when the truth is the decoder's own T = 900 value, nor in the 7 deg conditions when it is the BC value, so
test (i) fails. Test (ii) holds for both quantities in the 7 deg no-noise condition (BC I_diag 81.01 at T = 150
against 83.96 at 900), which is reading (a) of the conditions; over all four conditions it fails in the 7 deg noise
condition (BC I_diag 32.38 against 11.49). Under the five seeds (a) with (ii) holds every time. The outcome rests on
the choices of ground truth and of the I_diag decoder's training value, which the paper does not give.""",
]
V1_SUM = """## Summary

**Result: of the twelve claims in this notebook, nine were tested and all nine are reproduced; the three Fig 7C claims are blocked because the data set holds only the 250 ms counts.**

| Claim | Outcome |
|---|---|
| fig6-decoder-gap-7deg | reproduced (17.90% against 18%) |
| fig6-bc-100-trials-7deg | reproduced, seed sensitive (T = 100; 75 under two of five seeds) |
| fig6-asymptote-between-bounds | reproduced (with the mean of decoder runs) |
| fig6-decoder-gap-all-conditions | reproduced |
| fig6-bc-50-150-trials | reproduced (T = 50 to 100) |
| fig6-firing-rates | reproduced (0.70, 0.68, 2.17, 2.16) |
| fig6-percent-correct | reproduced (77.0, 60.8, 92.4, 69.8%) |
| s4-mse-cortical | reproduced |
| s5-shuffle-diag-cortical | reproduced, resting on assumptions |
| fig7c-50ms-low-counts | blocked, data missing |
| fig7c-50ms-bc-biased | blocked, data missing |
| fig7c-100ms-unbiased-2n | blocked, data missing |

What was found about the data set: the V1 file holds 51 units where the paper reports 52; only one count window is
deposited, with no spike times and no stated window; the 250 ms counts have 0.39% silent trials in the Fig 6
top-left condition, where the paper gives 0.07%. The stimulus labels are carried by the counts (BC information of
8 to 146 rad^-2 against about 0 with labels shuffled); a common clock with stimulus times cannot be checked, since
no times are deposited."""
MODEL = [
"""**Result: partially reproduced.** The mean validation estimate is below the truth at every T (0.549 to 0.970 of
it), but it reaches 90% of the truth at T = 1028, T/N = 20.55, outside 22.5 to 27.5. The five seeds give 18.45 to
20.55, all partially reproduced.""",
"""**Result: reproduced.** The mean naive estimate is above the truth at every T and its excess falls from 524.4
rad^-2 at T = 50 (3.45 times the truth) to 4.6 at T = 4000; Eq 12 predicts 724.9 at T = 50 against 738.1 measured.
The five seeds give reproduced.""",
"""**Result: reproduced.** The mean BC is within 2.96% of the deposited truth at every T and its SD falls from 97.3 to
6.3 rad^-2. It is within two standard errors at 5 of 7 T; at T = 2500 and 4000 it is 0.9% and 0.7% above, and BC on
all 100,000 trials gives 215.18 against the deposited 213.66, consistent with the paper's note that the model's
ground truth is approximate. The five seeds give reproduced.""",
"""**Result: not reproduced.** The decoder's relative error at T = 250 is 24.92% (24 +- 2.4%) and it matches the BC
error at T = 929 (1000 +- 100), but the BC relative error at T = 250 is 12.14%, just outside 11 +- 1.1%. Across the
five seeds it is 12.14% to 12.96%, outside each time.""",
"""**Result: reproduced.** BC has the lower MSE at every T from 100 to 4000, the decoder's MSE being 2.01 to 4.68 times
BC's (1.17 at T = 50). The five seeds give reproduced, with smallest ratios 1.59 to 2.16.""",
"""**Result: reproduced.** Eq 6 has the lower MSE at every T from 100 to 4000, and at every T below 1000 the
decoder-to-BC MSE ratio for I_shuffle (4.22 to 8.10) exceeds that for I (1.17 to 4.68); the difference of relative
errors gives the same. It holds under both truths and all five seeds.""",
"""**Result: reproduced, seed sensitive.** Eq 29 has the lower MSE at every T from 100 to 4000, and at T = 1000 the BC
relative errors are 5.80% (I_diag), 5.68% (I) and 4.83% (I_shuffle), within 6, 6 and 5% +- 10%. Under seed +1000
they are 6.56%, 6.48% and 5.95% under the deposited truth (6.42, 6.37, 5.82% with the truth from all trials),
outside tolerance, so that seed gives not reproduced.""",
"""**Result: partially reproduced.** The deposited g = 30 responses have 11.196 spikes per neuron per trial, within
11.3 +- 1.13. The g = 1 simulation of Fig 7A-B is not in the data set, so the comparison at low counts cannot be
made.""",
]
MODEL_SUM = """## Summary

**Result: of the eight claims in this notebook, five are reproduced (one seed sensitive), two partially reproduced and one not reproduced.**

| Claim | Outcome |
|---|---|
| fig1b-decoder-underestimates | partially reproduced (90% reached at T/N = 20.6, not 25) |
| fig1c-naive-overestimates | reproduced |
| fig1d-bc-unbiased | reproduced |
| fig2a-relative-error-250 | not reproduced (BC error 12.14% against 11 +- 1.1%) |
| fig2a-bc-better-all-t | reproduced |
| fig4-ishuffle | reproduced |
| fig5-idiag | reproduced, seed sensitive |
| fig7ab-low-counts-model | partially reproduced (only the g = 30 count) |
| fig2bcd, fig3, s1, s2, s3, s6 | blocked, data missing |

""" + FAIL + """

How the analysis differs from the paper's: Python ports of the deposited functions, numpy's generator in place of
MATLAB's `rng(p)`, experiments drawn from the deposited 100,000 trials as the deposited script does. What was found
about the data set: only the N = 50, g = 30 simulation is deposited; the simulations behind Fig 2B-D, Fig 3, Fig 7A-B
and S1, S2, S3 and S6 Figs are not."""
S7 = ["""**Result: reproduced.** Under the claim's seed every decoder has a higher MSE than BC at every T; variational
Bayes beats early stopping at 5 of 7 T and ridge LOOCV at 5 of 7, neither at every T; the mean time per experiment is
10^1.82 (early stopping), 10^2.02 (variational Bayes) and 10^1.25 (ridge LOOCV) times BC's, inside 0.9 to 4.4 orders.
These run times are of Python ports on this machine, not of the paper's MATLAB code; the other seeds are printed
above."""]
S7_SUM = """## Summary

**Result: s7-other-decoders is reproduced under the claim's seed (run time ratios 1.25 to 2.02 orders of magnitude).**"""

def fill(path, concl, summ):
    s = open(path).read()
    for c in concl:
        s = s.replace('md("**Result: ...**", "conclusion")', 'md(' + repr(c) + ', "conclusion")', 1)
    assert '"**Result: ...**", "conclusion"' not in s
    s = s.replace('md("## Summary\\n\\n**Result: ...**", "summary")', 'md(' + repr(summ) + ', "summary")', 1)
    assert "Result: ..." not in s, path
    open(path, "w").write(s)
fill("v1.py", V1, V1_SUM)
fill("model.py", MODEL, MODEL_SUM)
fill("s7.py", S7, S7_SUM)
PYEOF
. $TMPDIR/ev/bin/activate && python concl.py && E=entries/kanitscheider-2015 && python v1.py $E/v1_data.ipynb && python model.py $E/model_data.ipynb && python s7.py $E/other_decoders.ipynb && ls $E
```

```
__pycache__
fisherinfo.py
model_data.ipynb
other_decoders.ipynb
v1_data.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
rm -rf entries/kanitscheider-2015/__pycache__; python3 -c "
import json; d=json.load(open('schemas/entry.schema.json')); print(json.dumps(d['properties'],indent=0)[:3000]); print(d.get('required'))"; ls tools; grep -n "kernel\|timeout\|runtime" tools/entry.py | head -30
```

```
{
"schema_version": {
"const": 1
},
"name": {
"description": "Unique across the registry, and the name of the entry's directory.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
"maxLength": 100
},
"type": {
"enum": [
"orientation",
"reproduction",
"analysis"
]
},
"title": {
"type": "string",
"minLength": 1,
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 625,700p tools/entry.py; grep -n "max.minutes" tools/entry.py | head
```

```
for r in stamp["results"]:
            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
                return None
        return stamp
    except (OSError, ValueError, KeyError, TypeError):
        return None


def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
s=open('v1.py').read()
old='''md("""How the analysis differs from the paper's: Python re-implementations'''
new='''md("""A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

How the analysis differs from the paper's: Python re-implementations'''
assert old in s; s=s.replace(old,new); open('v1.py','w').write(s)
EOF
. $TMPDIR/ev/bin/activate && python v1.py entries/kanitscheider-2015/v1_data.ipynb
cd entries/kanitscheider-2015
cat > requirements.in <<'EOF'
aiohttp
fsspec
numpy
requests
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: kanitscheider-2015
type: reproduction
title: Measuring Fisher information in correlated populations (Kanitscheider et al. 2015)
description: Tests the findings of Kanitscheider, Coen-Cagli, Kohn and Pouget (2015) on CRCNS infe-1, which
  holds the spike counts of 51 macaque V1 units to gratings at three orientations with and without pixel noise
  (900 trials each), the synthetic responses of the paper's model (50 neurons, 100,000 trials per orientation)
  and the authors' MATLAB code. It compares the bias-corrected direct estimator of linear Fisher information with
  cross-validated decoders on both data sets (Figs 1, 2A, 4, 5, 6, S4, S5, S7).
license: Apache-2.0
notebooks:
- path: v1_data.ipynb
  title: The V1 recordings (Fig 6, S4 Fig, S5 Fig, Fig 7C)
  runtime_minutes: 20
- path: model_data.ipynb
  title: The deposited synthetic data (Figs 1, 2A, 4, 5, 7A)
  runtime_minutes: 25
- path: other_decoders.ipynb
  title: Variational Bayes and ridge decoders against early stopping (S7 Fig)
  runtime_minutes: 20
helpers:
- fisherinfo.py
related:
- id: crcns:infe-1/unversioned
  relation: uses_data
- id: doi:10.1371/journal.pcbi.1004218
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/kanitscheider-2015 2>&1 | tail -5 && python tools/entry.py check entries/kanitscheider-2015 2>&1 | tail -20
```

```
wrote kanitscheider-2015/requirements.lock.txt (Python 3.13, with hashes)
error: entries/kanitscheider-2015/v1_data.ipynb: neither the notebook nor a helper names version unversioned of dataset infe-1, which entry.yaml pins
error: entries/kanitscheider-2015/model_data.ipynb: neither the notebook nor a helper names version unversioned of dataset infe-1, which entry.yaml pins
error: entries/kanitscheider-2015/other_decoders.ipynb: neither the notebook nor a helper names version unversioned of dataset infe-1, which entry.yaml pins
3 error(s)
```

**Agent calls Bash**

```bash
grep -n "neither the notebook nor a helper" -B25 tools/entry.py | grep -n "def \|version\|in " | head -30
```

```
1:219-    # Datasets are related as <archive>:<id>/<version> (docs/archives/<archive>.md); papers as doi:, entries as entry:.
3:221-            for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))]
5:223-                for r in entry.get("related", []) if not r["id"].startswith(("doi:", "entry:"))}
6:224-    dandisets = [d for d, _, _ in used]
7:225-    versions = {d: v for d, _, v in used}
8:226-    if entry.get("type") in ("orientation", "reproduction"):
11:229-        for d, v in versions.items():
13:231-                report.error(rel / "entry.yaml", f"pin the version of dataset {d}, as {archives[d]}:{d}/<version>")
14:232-    helper_code = "\n".join((entry_dir / h).read_text() for h in helpers if (entry_dir / h).is_file())
16:234-    for name in [n for n in listed if n in present]:
18:236-        nb = nbformat.read(path, as_version=4)
19:237-        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
21:239-        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
24:242-        for dandiset in dandisets:
25:243-            if dandiset not in code and dandiset not in helper_code:
27:245-            version = versions[dandiset]
28:246-            if version and version not in code and version not in helper_code:
29:247:                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
```

**Agent calls Bash**

```bash
cd entries/kanitscheider-2015 && python3 - <<'EOF'
s=open('fisherinfo.py').read()
s=s.replace('BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/infe-1/"','''DATASET = "infe-1"
VERSION = "unversioned"  # CRCNS data sets have no versions (docs/archives/crcns.md); the MD5 sums identify the files
MD5 = {"V1data.mat": "669ac9c57f410dd3979fef6abef79e05", "BCFisher_Release_1.zip": "9e3caf2037e790bb05ae43a92d723090"}
BUCKET = f"https://crcnsarchive.s3-us-west-2.amazonaws.com/{DATASET}/"''')
open('fisherinfo.py','w').write(s)
EOF
cd ../.. && python tools/entry.py check entries/kanitscheider-2015 2>&1 | tail -5; date -u
```

```
0 error(s)
Sat Dec 12 21:47:40 UTC 2026
```

**Agent**

Entry checks pass. Starting the full clean run of the three notebooks (estimated about 70 min).

**Agent calls Bash**

```bash
python tools/entry.py all entries/kanitscheider-2015 2>&1 | tail -30; date -u
```

```
Installed kernelspec registry-kanitscheider-2015 in executed/kanitscheider-2015/.venv/share/jupyter/kernels/registry-kanitscheider-2015
0 error(s)
pass  v1_data.ipynb  (1312 s)
pass  model_data.ipynb  (1699 s)
pass  other_decoders.ipynb  (1628 s)
Sat Dec 12 23:05:15 UTC 2026
```

**Agent**

All three notebooks passed (22, 28 and 27 min). Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
cd executed/kanitscheider-2015 && python3 - <<'EOF'
import nbformat
for nbn in ["v1_data.ipynb","model_data.ipynb","other_decoders.ipynb"]:
    nb=nbformat.read(nbn,4)
    for c in nb.cells:
        if c.cell_type!="code": continue
        tags=c.metadata.get("tags",[])
        txt="".join(o.get("text","") for o in c.get("outputs",[]) if o.get("output_type")=="stream")
        err=[o for o in c.get("outputs",[]) if o.get("output_type")=="error"]
        if nbn=="v1_data.ipynb" and not tags: pass
        if tags and tags[0].startswith(("claim","run","finding")) or err:
            print("=====",nbn,tags); print(txt[-2500:])
EOF
```

```
===== v1_data.ipynb ['finding-51-units']
V1data_ORI0_NOISE0 shape (trials, units): (900, 51) ; paper: 52 units, 900 trials

===== v1_data.ipynb ['finding-only-one-window']
[('ORI0', (1, 1), 'double'), ('ORI1', (1, 1), 'double'), ('ORI2', (1, 1), 'double'), ('V1data_ORI0_NOISE0', (900, 51), 'double'), ('V1data_ORI0_NOISE1', (900, 51), 'double'), ('V1data_ORI1_NOISE0', (900, 51), 'double'), ('V1data_ORI1_NOISE1', (900, 51), 'double'), ('V1data_ORI2_NOISE0', (900, 51), 'double'), ('V1data_ORI2_NOISE1', (900, 51), 'double')]
['BCFisher_Release_1/ModelData.mat', '__MACOSX/BCFisher_Release_1/._ModelData.mat']

===== v1_data.ipynb ['finding-silent-trials']
silent trials per condition: {(0, 0): 3, (0, 1): 0, (1, 0): 4, (1, 1): 0, (2, 0): 4, (2, 1): 0}
(a) 7 deg pair, no noise: 7/1800 = 0.389%; (b) three no-noise stimuli: 11/2700 = 0.407%; (c) all conditions: 11/5400 = 0.204%; paper: 0.07%

===== v1_data.ipynb ['run']
5 seeds in 1245 s; seed 770810550

===== v1_data.ipynb ['claim:fig6-decoder-gap-7deg']
gap (train - validation) by T: [178.58 133.19 117.93  87.99  52.98  31.95  26.11]
train > validation at every T: True ; gap at 50 > gap at 900: True
  asymptote (a), T = 900 decoder single  : gap =   9.86% of asymptote
  asymptote (a), T = 900 decoder mean100 : gap =  17.90% of asymptote
  asymptote (b), T = 900 decoder single  : gap =   9.25% of asymptote
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && sed -n 725,800p tools/entry.py; date -u
```

```
own = [path for path, c in found if dataset_id(c) is None]
    for path in own or [path for path, c in found if dataset_id(c) in dandisets]:
        shutil.copy(path, target / path.name)
    print(f"wrote {target}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
    parser.add_argument("entry", type=Path, nargs="+",
                        help="the entry directory, e.g. entries/000582-sargolini-2006; `check` takes several")
    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
    parser.add_argument("--max-minutes", type=float, default=60,
                        help="a notebook that takes longer than this fails")
    parser.add_argument("--fresh", action="store_true",
                        help="run: execute even when the executed copies were made from the entry as it is now")
    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json; d=json.load(open('schemas/attempt.schema.json'))
o=d['properties']['outcomes']['items']['properties']
for k,v in o.items(): print('OUT',k, json.dumps(v)[:200])
f=d['properties']['findings']['items']
print(json.dumps(f)[:3000])
print([k for k in d['properties']])
print(json.dumps(d['properties']['inputs'])[:800])
"
```

```
OUT claim {"description": "Claim id from the target's claims file.", "type": "string"}
OUT outcome {"enum": ["reproduced", "partially_reproduced", "not_reproduced", "blocked"], "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method
OUT blocked_by {"description": "Required when outcome is blocked.", "enum": ["data_missing", "metadata_insufficient", "methods_underspecified", "data_unreadable", "dataset_missing", "too_large", "not_runnable", "oth
OUT notes {"description": "What differs, or what was missing, stated factually.", "type": "string"}
OUT notebook {"description": "Path of the notebook within the entry.", "type": "string"}
OUT output {"description": "Which output shows the result, e.g. a cell tag.", "type": "string"}
OUT measured {"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items
OUT deviations {"description": "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", "type": "array", "items": {"type": "string", "minLength": 1}}
OUT assumed {"description": "True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/pro
OUT seed_sensitive {"type": "boolean", "description": "True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3)."}
OUT proposed {"description": "A change of outcome found after the last verification round, held until a further round agrees with it.", "type": "object", "additionalProperties": false, "required": ["outcome", "rea
{"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/rec && cat > $TMPDIR/rec/make.py <<'PYEOF'
import yaml
V1, MD, S7 = "v1_data.ipynb", "model_data.ipynb", "other_decoders.ipynb"
SEEDNOTE = ("Seeds as the protocol asks, the claim run's seed and plus 1000 to 4000; the V1 subsamples and decoder "
            "runs are shared by all V1 claims and drawn from the seed of fig6-decoder-gap-all-conditions.")
CODE = ("Method details missing from the claims file are taken from the deposited code (main_CompareEstimators_V1Data.m, "
        "EarlyStopping.m, EarlyStoppingShufDiag.m, BCFisher*.m), ported to Python; numpy's generator replaces MATLAB's rng(p).")
INIT = ("The decoder starts from zero weights, as EarlyStopping.m does; the Methods say the weights are initialized randomly "
        "(section 2). The code is followed, and random starts are shown as a variant for fig6-decoder-gap-7deg.")
UNITS = "51 units, as deposited, where the paper reports 52."
def o(claim, outcome, nb, notes, deviations=None, measured=None, **kw):
    d = {"claim": claim, "outcome": outcome}
    if outcome == "blocked":
        d["blocked_by"] = kw.pop("blocked_by")
    else:
        d["notebook"] = nb
        d["output"] = f"claim:{claim}"
    if measured is not None:
        d["measured"] = measured
    d["notes"] = notes
    if deviations:
        d["deviations"] = deviations
    d.update(kw)
    return d

SIMBLOCK = ("The data set holds one simulation, the N = 50, g = 30 model of Methods section 8 "
            "(ModelData.mat; model_data.ipynb, cell finding-simulations-missing). ")
outcomes = [
o("fig6-decoder-gap-7deg", "reproduced", V1,
  "Training mean above validation mean at every T; the gap falls from 178.6 at T = 50 to 26.1 rad^-2 at T = 900. "
  "At T = 900 the gap is 17.90% of the BC asymptote (reading a) with the mean of the 100 decoder runs, and 18.10% with "
  "the mean of the decoder's bounds as asymptote (b); with one run of one split it is 9.86% (a) and 9.25% (b), and the "
  "2000 single splits range from -51.8% to 69.8% (median 18.0%). Five seeds, mean of runs, 17.38% to 17.97%, all "
  "reproduced. Random starts (the Methods' wording) give 18.6% and 27.6% for start scales 0.1 and 1, against 15.5% "
  "from zero in the same 10-run check.",
  [CODE, INIT, UNITS, SEEDNOTE,
   "Each decoder run is the mean of 20 random splits, the code's NR = 20; at T = 900 the 100 runs differ only in their splits."],
  17.90),
o("fig6-bc-100-trials-7deg", "reproduced", V1,
  "Under the claim's seed the mean BC is first within 10% of the asymptote at T = 100 (0.932 of BC at 900; 0.863 at "
  "T = 75) with the asymptote read as BC at 900 or as the mean of 100 decoder runs, under both rules for within; with "
  "one decoder run as asymptote it is T = 150. Seeds +1000 and +2000 also give 100 under some reading; seeds +3000 and "
  "+4000 give 75 under every reading (mean BC at 75 is 134.0 and 131.6), partially reproduced.",
  [CODE, UNITS, SEEDNOTE], 100, seed_sensitive=True),
o("fig6-asymptote-between-bounds", "reproduced", V1,
  "With the mean of 100 decoder runs, validation 131.21 < BC 145.82 < training 157.32 at T = 900. One run of one split "
  "does not bracket it (validation 148.34), and 69.7% of the 2000 single splits do. BC lies between both readings' "
  "bounds in the other three conditions, under all five seeds.",
  [CODE, UNITS, SEEDNOTE]),
o("fig6-decoder-gap-all-conditions", "reproduced", V1,
  "All four combinations of readings put the four gaps in 8.1% to 104.5%. First listed reading (BC asymptote, one "
  "decoder run) 9.12% to 76.18%; with the mean of 100 runs 8.36% (21 deg, no noise), 17.90% (7 deg, no noise), 52.18% "
  "(21 deg, noise), 93.74% (7 deg, noise). The smallest gap is below the paper's 9% but inside the widened range. All "
  "five seeds reproduced (mean of runs, 8.35% to 95.11%).",
  [CODE, UNITS, SEEDNOTE], [9.12, 76.18]),
o("fig6-bc-50-150-trials", "reproduced", V1,
  "With the BC asymptote the first T within 10% is 100 (7 deg, no noise), 75 (7 deg, noise), 75 (21 deg, no noise) and 50 "
  "(21 deg, noise). Four of six combinations of readings put all four in 45 to 165; with one decoder run as asymptote "
  "the 21 deg noise condition never comes within 10%. All five seeds reproduced (4 to 6 of 6 combinations match).",
  [CODE, UNITS, SEEDNOTE], [50, 100]),
o("fig6-firing-rates", "reproduced", V1,
  "Reading (a), over both stimuli, gives 0.701, 0.681, 2.170 and 2.157 spikes per neuron per trial, all within 10%. "
  "Reading (b), per stimulus, fails in the no-noise panels (0.770 and 0.631; 0.770 and 0.591).",
  [UNITS], [0.701, 0.681, 2.170, 2.157]),
o("fig6-percent-correct", "reproduced", V1,
  "BC at T = 900 is 145.82, 20.09, 60.90 and 8.01 rad^-2; with the deposited conversion FI2Pcorrect.m, PC = "
  "Phi(dtheta sqrt(I)/2) (reading a), 77.0%, 60.8%, 92.4% and 69.8%, and 21 deg is above 7 deg at both noise levels. "
  "Reading (b) gives 85.2%, 65.1%, 97.8% and 76.8%.",
  ["The conversion is taken from the deposited FI2Pcorrect.m (reading a of the claims file); its docstring says dtheta "
   "is in radians while its formula needs degrees, so it was applied with the meaning of its formula.", UNITS],
  [77.0, 60.8, 92.4, 69.8]),
o("s4-mse-cortical", "reproduced", V1,
  "Ground truth is the mean of the decoder's mean training and validation values at T = 900 (the code's FIASYMPT). BC "
  "has the lower MSE at every T in three conditions and at T = 150 to 900 in the 7 deg noise condition. Reading (a) 3 "
  "of 4 conditions, reading (b) 25 of 28 condition and T pairs (21 of 24 for T = 50 to 600). Seeds give 3 or 4 "
  "conditions, all reproduced.",
  [CODE, UNITS, SEEDNOTE]),
o("s5-shuffle-diag-cortical", "reproduced", V1,
  "For I_shuffle, test (i) holds in all four conditions (BC MSE below the shuffled decoder's at T = 150 to 900) and "
  "test (ii) holds in all four. For I_diag, test (i) fails in every condition with the decoder's own T = 900 value as "
  "truth, and in both 7 deg conditions with the BC value as truth; test (ii) holds in three conditions and fails in 7 "
  "deg with noise (BC I_diag 32.38 at T = 150 against 11.49 at 900, a T near N where Eq 29 is unstable). So the claim "
  "holds under reading (a) of the conditions (7 deg, no noise) with test (ii) for both quantities, under all five seeds; "
  "under reading (b) test (ii) holds for seeds +1000, +2000 and +3000 only. Question for the authors (finding "
  "methods_unavailable) on how S5 Fig was compared.",
  [CODE, UNITS, SEEDNOTE,
   "Assumption. The I_diag decoder (trained on shuffled data) has no training value of its own, so its S4-style ground "
   "truth is taken as its validation value at T = 900; the BC value at T = 900 is shown as the other reading. In test "
   "(ii) its training value is its training-set information on the shuffled data. Neither is given by the paper, and "
   "the deposited script's I_diag figure plots I_shuffle variables, so the code does not settle it."],
  assumed=True),
o("fig7c-50ms-low-counts", "blocked", None,
  "Needs 50 ms counts. The data set holds one count per unit and trial and no spike times (v1_data.ipynb, cell "
  "finding-only-one-window). The 250 ms part can be computed: 0.70 spikes per neuron per trial, and silent trials "
  "7/1800 = 0.389% (a), 11/2700 = 0.407% (b), 11/5400 = 0.204% (c), against the paper's 0.07% (cell "
  "finding-silent-trials).", blocked_by="data_missing"),
o("fig7c-50ms-bc-biased", "blocked", None,
  "Needs 50 ms counts, which are not deposited (see fig7c-50ms-low-counts).", blocked_by="data_missing"),
o("fig7c-100ms-unbiased-2n", "blocked", None,
  "Needs 100 ms counts, which are not deposited (see fig7c-50ms-low-counts).", blocked_by="data_missing"),
o("fig1b-decoder-underestimates", "partially_reproduced", MD,
  "The mean validation estimate is below the deposited truth (213.66) at every T, 0.549 to 0.970 of it, but it "
  "crosses 90% at T = 1028, T/N = 20.55, outside 22.5 to 27.5. Five seeds 18.45 to 20.55, all partially reproduced.",
  ["Experiments drawn from the deposited 100,000 trials per orientation (reading a), as the deposited script does; "
   "reading (b), regenerating the model, is not run, since it would test a re-implementation of the model, not the data.",
   CODE, INIT, "Seeds: the claim's seed and plus 1000 to 4000, shared by all claims of model_data.ipynb."],
  20.55),
o("fig1c-naive-overestimates", "reproduced", MD,
  "Mean naive estimate above the truth at every T; the excess falls from 524.4 at T = 50 (3.45 times the truth) to 4.6 "
  "rad^-2 at T = 4000. Eq 12 predicts 724.9 at T = 50 against 738.1 measured. All five seeds reproduced (excess at 50 "
  "between 501.6 and 528.5).",
  ["Experiments drawn from the deposited trials (reading a).", "Seeds shared with fig1b-decoder-underestimates."]),
o("fig1d-bc-unbiased", "reproduced", MD,
  "Mean BC within -0.12% to 2.96% of the deposited truth at every T (reading b); SD falls from 97.3 to 6.3. Within two "
  "standard errors at 5 of 7 T (reading a); at T = 2500 and 4000 the mean is 0.87% and 0.71% above, and BC on all "
  "100,000 trials is 215.18 against the deposited 213.66. Five seeds reproduced, largest bias 1.20% to 4.10%.",
  ["Experiments drawn from the deposited trials (reading a).", "Seeds shared with fig1b-decoder-underestimates."]),
o("fig2a-relative-error-250", "not_reproduced", MD,
  "BC relative error at T = 250 is 12.14% (11 +- 1.1), the decoder's 24.92% (24 +- 2.4), and the decoder matches the BC "
  "error at T = 929 (1000 +- 100). Only the BC error is outside, by 0.04 points under the claim's seed; across seeds it "
  "is 12.14% to 12.96%, the decoder 23.18% to 24.92% and the matching T 796 to 929. The BC error at 250 is almost all "
  "variance (SD 25.9, bias -0.3 rad^-2).",
  ["Experiments drawn from the deposited trials (reading a).", CODE, INIT,
   "Seeds shared with fig1b-decoder-underestimates."],
  [12.14, 24.92, 929]),
o("fig2a-bc-better-all-t", "reproduced", MD,
  "BC MSE below the decoder's at every T from 100 to 4000; the decoder-to-BC MSE ratio is 2.01 to 4.68 (1.17 at T = 50). "
  "Seeds' smallest ratio 1.59 to 2.16, all reproduced.",
  ["Experiments drawn from the deposited trials (reading a).", CODE, INIT]),
o("fig4-ishuffle", "reproduced", MD,
  "Eq 6 has the lower MSE at every T from 100 to 4000, and below 1000 the decoder-to-BC MSE ratio for I_shuffle (4.22 "
  "to 8.10) exceeds that for I (1.17 to 4.68); the relative-error difference reading agrees. Holds with the deposited "
  "truth FI_TRUE_SHUF (284.66) and with moments of all trials (287.32), under all five seeds.",
  ["Experiments drawn from the deposited trials (reading a).", CODE, INIT,
   "The data set deposits the analytical I_shuffle and I_diag truths (FI_TRUE_SHUF, FI_TRUE_DIAG), which the claims "
   "file did not know; they are reading (a) of the truth."]),
o("fig5-idiag", "reproduced", MD,
  "Eq 29 has the lower MSE at every T from 100 to 4000, and at T = 1000 the BC relative errors are 5.80% (I_diag), 5.68% "
  "(I) and 4.83% (I_shuffle) with the deposited truths (5.72, 5.64, 4.77% with moments of all trials). Seed +1000 gives "
  "6.56, 6.48 and 5.95% (6.42, 6.37, 5.82%), outside tolerance; the other seeds reproduce.",
  ["Experiments drawn from the deposited trials (reading a).", CODE, INIT],
  [5.80, 5.68, 4.83], seed_sensitive=True),
o("fig7ab-low-counts-model", "partially_reproduced", MD,
  "The deposited g = 30 responses have 11.196 spikes per neuron per trial, within 11.3 +- 1.13. The g = 1 model of Fig "
  "7A-B is not in the data set, so its count (0.8) and the MSE comparison are not tested; the criterion calls this "
  "case partially reproduced.",
  ["Only the g = 30 count is tested; the g = 1 simulation is not deposited."]),
o("fig2bcd-population-size", "blocked", None,
  SIMBLOCK + "Fig 2B-D needs other population sizes. Regenerating them would test a re-implementation of the model "
  "(Table 2 leaves the log-normal amplitude parameters and the random draws open), not the data set.",
  blocked_by="data_missing"),
o("fig3-crossed-information", "blocked", None,
  SIMBLOCK + "Fig 3 needs populations A and B with different filters; neither is deposited.", blocked_by="data_missing"),
o("s1-variance-formula", "blocked", None,
  SIMBLOCK + "S1 Fig uses the S1 Text model (N = 100, Gaussian responses), not deposited; its tuning parameters are also "
  "open in the claims file.", blocked_by="data_missing"),
o("s2-ishuffle-population-size", "blocked", None,
  SIMBLOCK + "S2 Fig needs N = 250, not deposited.", blocked_by="data_missing"),
o("s3-unbiased-other-model", "blocked", None,
  SIMBLOCK + "S3 Fig uses the S1 Text model, not deposited.", blocked_by="data_missing"),
o("s6-von-mises-poisson", "blocked", None,
  SIMBLOCK + "S6 Fig uses a Von Mises and Poisson model, not deposited.", blocked_by="data_missing"),
o("s7-other-decoders", "reproduced", S7,
  "Every decoder (early stopping, variational Bayes, ridge LOOCV with lambda 0.1) has a higher MSE than BC at every T; "
  "variational Bayes beats early stopping at 5 of 7 T and ridge at 5 of 7, neither at every T. In the executed run the "
  "mean time per experiment is 10^1.86 (early stopping), 10^2.03 (variational Bayes) and 10^1.25 (ridge) times BC's; "
  "the five seeds give 1.24 to 2.03, all reproduced. The paper's range reaches 4 orders; these Python ports span 1.25 "
  "to 2.03. The notebook's conclusion cell quotes 1.82 and 2.02 from the development run; run times vary between runs "
  "and the printed values above are the executed ones.",
  ["Python ports of VBLogReg.m, vb_logit_fit_ard.m and RidgeRegLOOCV.m, timed one experiment at a time with four "
   "processes sharing the machine; the paper timed MATLAB R2012a on one workstation.",
   "The run time ratio is the ratio of mean times per experiment over all T, a choice made here; per-T ratios are printed "
   "(ridge falls below 0.9 orders at T = 50 and 100).",
   "Experiments drawn from the deposited trials, own seed (the claim's), each T from default_rng([seed, T])."],
  [1.25, 2.03]),
]

findings = [
 {"kind": "data_missing", "severity": "major", "notebook": V1, "output": "finding-only-one-window",
  "statement": "The V1 file holds one spike count per unit and trial, with no spike times and no stated count window. "
   "The 50 to 200 ms windows of Fig 7C cannot be formed, so the paper's test of robustness at low counts on the "
   "recordings cannot be repeated."},
 {"kind": "data_missing", "severity": "major", "notebook": MD, "output": "finding-simulations-missing",
  "statement": "The only synthetic data deposited are the N = 50, g = 30 responses of Figs 1, 2A, 4 and 5. The "
   "simulations behind Fig 2B-D, Fig 3, Fig 7A-B and S1, S2, S3 and S6 Figs are not in the data set, though the "
   "paper's Data Availability statement points to it for all relevant data; six claims cannot be tested."},
 {"kind": "data_missing", "severity": "minor", "notebook": V1, "output": "finding-51-units",
  "statement": "The V1 arrays have 51 units, where the paper reports 52 (Results and Fig 6 legend)."},
 {"kind": "other", "about": "data", "severity": "minor", "notebook": V1, "output": "finding-silent-trials",
  "statement": "In the deposited counts 7 of the 1800 trials of the Fig 6 top-left condition (0.39%) have no spike in "
   "any unit, where the paper gives 0.07% for the 250 ms window; no denominator gives 0.07% (0.41% over the no-noise "
   "stimuli, 0.20% over all trials)."},
 {"kind": "metadata_insufficient", "severity": "minor",
  "statement": "Neither the data descriptor nor the file says what V1data.mat holds beyond its shape: the count "
   "window, the trial order, or which orientation offsets ORI0 to ORI2 are (the values, -7, 0 and 14 deg in radians, "
   "match the paper's offsets). The unit of the counts and the window are inferred from the paper."},
 {"kind": "code_mismatch",
  "statement": "EarlyStopping.m and EarlyStoppingShufDiag.m start gradient descent from zero weights, where the "
   "Methods (section 2) say the weights are initialized randomly. The start changes the decoder's T = 900 gap in "
   "the 7 deg V1 condition from 15.5% (zero) to 18.6% and 27.6% (random starts of two scales)."},
 {"kind": "code_mismatch",
  "statement": "FI2Pcorrect.m says its dtheta is in radians, but its formula takes the stimulus SD in degrees, so it "
   "gives the right percent correct only with dtheta in degrees; Pcorrect2FI.m, its inverse, takes radians."},
 {"kind": "code_mismatch",
  "statement": "The I_diag figure section of main_CompareEstimators_V1Data.m (S5 Fig) plots the I_shuffle "
   "variables (FIBCSHUF, FISHUFTR, FISHUF), not FIBCDIAG and FIDIAG, so the deposited code does not draw the I_diag "
   "panels of S5 Fig."},
 {"kind": "methods_unavailable",
  "statement": "Question for the authors. How were the direct and decoder estimates of I_diag compared on the V1 data "
   "(S5 Fig, results analogous to Figs 4 and 5)? The decoder for I_diag has no training value of its own, and the "
   "paper gives no ground truth for the cortical I_shuffle and I_diag. This attempt took the decoder's T = 900 "
   "validation value as the I_diag truth (and showed the BC value); with either, the direct estimator does not have "
   "the lower MSE at every T >= 150 in most conditions, while its mean is within 10% of its T = 900 value by T = 150."},
]

rec = {
 "schema_version": 3, "id": "kanitscheider-2015-01",
 "datasets": [{"archive": "crcns", "id": "infe-1", "version": "unversioned", "doi": "10.6080/K0PK0D3B", "relation": "primary"}],
 "paper": "doi:10.1371/journal.pcbi.1004218", "date": "2026-12-12", "entry": "kanitscheider-2015",
 "provenance": {"kind": "agent", "accountable": {"name": "CatalystNeuro"},
   "agent": {"harness": "Claude Code", "model": "claude-opus-5-5", "protocol": "pilot-20"},
   "runner": {"platform": "GitHub Actions", "url": "https://github.com/encorescience/encore-registry/actions/runs/49022561721"}},
 "outcomes": outcomes, "findings": findings,
}
class D(yaml.SafeDumper): pass
def str_rep(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", data)
D.add_representer(str, str_rep)
open("attempts/kanitscheider-2015-01.yaml", "w").write(
    yaml.dump(rec, Dumper=D, sort_keys=False, width=110, allow_unicode=True))
PYEOF
. $TMPDIR/ev/bin/activate && python $TMPDIR/rec/make.py && grep -n '": \|: .*: ' attempts/kanitscheider-2015-01.yaml | head; grep -c "—" attempts/kanitscheider-2015-01.yaml; grep -n -i "rather" attempts/kanitscheider-2015-01.yaml
```

```
Exit code 1
390:  statement: 'Neither the data descriptor nor the file says what V1data.mat holds beyond its shape: the count window,
0
```

**Agent calls Bash**

```bash
cd $TMPDIR/rec && sed -i 's/holds beyond its shape: the count "/holds beyond its shape. Not given are the count "/' make.py && . $TMPDIR/ev/bin/activate && python make.py && cd  && grep -n ": .*: " attempts/kanitscheider-2015-01.yaml | head -3; python tools/entry.py check entries/kanitscheider-2015 2>&1 | tail -8
```

```
0 error(s)
```

**Agent calls Bash**

```bash
. $TMPDIR/ev/bin/activate && python -c "
import json,yaml,jsonschema
s=json.load(open('schemas/attempt.schema.json')); r=yaml.safe_load(open('attempts/kanitscheider-2015-01.yaml'))
jsonschema.validate(r,s); print('valid', len(r['outcomes']))
c=yaml.safe_load(open('claims/kanitscheider-2015.yaml')); print(set(x['id'] for x in c['claims'])==set(o['claim'] for o in r['outcomes']))
"; grep -rn "attempts/\|record" tools/entry.py | grep -i "def \|attempt" | head -5; date -u
```

```
valid 27
True
88:def dataset_id(record: dict) -> str | None:
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
97:def dataset_ids(record: dict) -> list[str]:
98:    """The identifiers of every dataset an attempt record used."""
126:# Every entry's check reads every claims file and attempt record, so each text is parsed and validated once
Sat Dec 12 23:07:12 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "def entry_hash" -A20 tools/entry.py
```

```
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
616-    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
617-    the run left it, each within the time limit asked for now, and not older than REUSE_DAYS. Else None."""
618-    try:
619-        stamp = json.loads((output_dir / STAMP).read_text())
620-        entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
s=open('s7.py').read()
import re
start=s.index('md(\'**Result: reproduced.** Under the claim')
end=s.index('"conclusion")',start)+len('"conclusion")')
new='''md("""**Result: reproduced.** Under the claim's seed every decoder has a higher MSE than BC at every T; variational
Bayes beats early stopping at 5 of 7 T and ridge LOOCV at 5 of 7, neither at every T; the mean time per experiment of
each decoder is between 10 and 1000 times BC's (the log10 ratios printed above), inside 0.9 to 4.4 orders, where the
paper's range reaches 4 orders. These run times are of Python ports on this machine, not of the paper's MATLAB code,
and change a little from run to run; the other seeds are printed above.""", "conclusion")'''
s=s[:start]+new+s[end:]
s=s.replace("**Result: s7-other-decoders is reproduced under the claim's seed (run time ratios 1.25 to 2.02 orders of magnitude).**",
 "**Result: s7-other-decoders is reproduced under the claim's seed, with run time ratios between one and three orders of magnitude.**")
open('s7.py','w').write(s)
EOF
grep -n "Result" s7.py; . $TMPDIR/ev/bin/activate && python s7.py entries/kanitscheider-2015/other_decoders.ipynb
```

```
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
ValueError: substring not found
87:md("**Result: reproduced.** Under the claim's seed every decoder has a higher MSE than BC at every T; variational\nBayes beats early stopping at 5 of 7 T and ridge LOOCV at 5 of 7, neither at every T; the mean time per experiment is\n10^1.82 (early stopping), 10^2.02 (variational Bayes) and 10^1.25 (ridge LOOCV) times BC's, inside 0.9 to 4.4 orders.\nThese run times are of Python ports on this machine, not of the paper's MATLAB code; the other seeds are printed\nabove.", "conclusion")
88:md("## Summary\n\n**Result: s7-other-decoders is reproduced under the claim's seed (run time ratios 1.25 to 2.02 orders of magnitude).**", "summary")
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb && python3 - <<'EOF'
lines=open('s7.py').read().split('\n')
for i,l in enumerate(lines):
    if l.startswith('md("**Result: reproduced.** Under the claim'):
        lines[i]='''md("""**Result: reproduced.** Under the claim's seed every decoder has a higher MSE than BC at every T; variational
Bayes beats early stopping at 5 of 7 T and ridge LOOCV at 5 of 7, neither at every T; the mean time per experiment of
each decoder is between 10 and 1000 times BC's (the log10 ratios printed above), inside 0.9 to 4.4 orders, where the
paper's range reaches 4 orders. These run times are of Python ports on this machine, not of the paper's MATLAB code,
and change a little from run to run; the other seeds are printed above.""", "conclusion")'''
    if l.startswith('md("## Summary'):
        lines[i]='''md("## Summary\\n\\n**Result: s7-other-decoders is reproduced under the claim's seed, with run time ratios between one and three orders of magnitude.**", "summary")'''
open('s7.py','w').write('\n'.join(lines))
EOF
grep -n "Result" s7.py | cut -c1-150; . $TMPDIR/ev/bin/activate && python s7.py entries/kanitscheider-2015/other_decoders.ipynb && echo built
```

```
87:md("""**Result: reproduced.** Under the claim's seed every decoder has a higher MSE than BC at every T; variational
92:md("## Summary\n\n**Result: s7-other-decoders is reproduced under the claim's seed, with run time ratios between one and three orders of magnitude.
built
Shell cwd was reset to
```

**Agent**

Now the README, then the rerun.

**Agent calls Write**

```json
{
 "file_path": "entries/kanitscheider-2015/README.md",
 "content": "# Kanitscheider, Coen-Cagli, Kohn & Pouget (2015) from CRCNS infe-1\n\nTests the findings of [Kanitscheider et al. (2015)](https://doi.org/10.1371/journal.pcbi.1004218), \"Measuring\nFisher Information Accurately in Correlated Neural Populations\", on\n[CRCNS infe-1](https://doi.org/10.6080/K0PK0D3B). The data set holds the spike counts of 51 macaque V1 units to\ngratings at three orientations, with and without pixel noise (900 trials each), the synthetic responses of the\npaper's model (50 neurons, 100,000 trials per orientation, with the ground-truth information) and the authors'\nMATLAB code. It is read in place from the public S3 bucket `crcnsarchive`; CRCNS does not version data sets, so the\nMD5 sums of the files read are given in the notebooks.\n\n| Claim | Outcome |\n|---|---|\n| Fig 6: decoder gap of 18% at 900 trials (7 deg, no noise) | Reproduced |\n| Fig 6: bias-corrected estimate within 10% with 100 trials | Reproduced (seed sensitive) |\n| Fig 6: asymptote between the decoder's bounds | Reproduced |\n| Fig 6: decoder gap 9% to 95% in all conditions | Reproduced |\n| Fig 6: bias-corrected estimate within 10% with 50 to 150 trials | Reproduced |\n| Fig 6: firing rates 0.7, 0.7, 2.2, 2.1 | Reproduced |\n| Fig 6: percent correct 77, 61, 92, 70% | Reproduced |\n| S4 Fig: lower MSE than the decoder in most conditions | Reproduced |\n| S5 Fig: I_shuffle and I_diag on V1 as in the simulations | Reproduced (rests on assumptions) |\n| Fig 1B: decoder needs 25 times as many trials as neurons for 90% | Partially reproduced (20.6) |\n| Fig 1C: naive estimate overestimates | Reproduced |\n| Fig 1D: bias-corrected estimate unbiased | Reproduced |\n| Fig 2A: relative errors 11% and 24% at 250 trials | Not reproduced (BC 12.14%) |\n| Fig 2A: direct estimator better for T > N | Reproduced |\n| Fig 4: I_shuffle | Reproduced |\n| Fig 5: I_diag | Reproduced (seed sensitive) |\n| Fig 7A-B: low counts in the model | Partially reproduced (only the g = 30 count) |\n| S7 Fig: other decoders | Reproduced |\n| Fig 7C (three claims): shorter count windows | Blocked: data missing |\n| Fig 2B-D, Fig 3, S1, S2, S3, S6 Figs: other simulations | Blocked: data missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the\ndifferences from the paper's method.\n\nThe deposited V1 counts have 51 units where the paper reports 52, only one count window (no spike times), and more\nsilent trials than the paper states. Only one of the paper's simulations is deposited. The attempt record, with the\nreasons and the differences from the paper's method, is\n[`attempts/kanitscheider-2015-01.yaml`](../../attempts/kanitscheider-2015-01.yaml).\n\nChecks made on the data: the bucket listing and checksums; every variable's shape, type and range; counts of\nunits, trials and conditions; the orientation values against the paper's offsets; duplicate conditions, units and\ntrials; that the counts carry the stimulus labels (information with the labels against labels shuffled); the\nmodel data's count, neurons and ground truths against moments of all its trials.\n\n- `v1_data.ipynb`: the V1 claims (Fig 6, S4, S5, Fig 7C). About 22 minutes.\n- `model_data.ipynb`: the claims on the deposited simulation (Figs 1, 2A, 4, 5, 7A). About 28 minutes.\n- `other_decoders.ipynb`: S7 Fig, variational Bayes and ridge decoders against early stopping. About 27 minutes.\n- `fisherinfo.py`: loading the files, and Python ports of the authors' estimators and decoders (Eqs 2, 6, 29,\n  early stopping, variational Bayes, ridge LOOCV), each with where its details come from. Other notebooks on this\n  data set can import it.\n"
}
```

```
File created successfully at: entries/kanitscheider-2015/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 20\n  title: Variational/X/' entries/kanitscheider-2015/entry.yaml && python3 - <<'EOF'
p='entries/kanitscheider-2015/entry.yaml'; s=open(p).read()
s=s.replace("(Fig 6, S4 Fig, S5 Fig, Fig 7C)\n  runtime_minutes: 20","(Fig 6, S4 Fig, S5 Fig, Fig 7C)\n  runtime_minutes: 22")
s=s.replace("(Figs 1, 2A, 4, 5, 7A)\n  runtime_minutes: 25","(Figs 1, 2A, 4, 5, 7A)\n  runtime_minutes: 28")
s=s.replace("(S7 Fig)\n  runtime_minutes: 20","(S7 Fig)\n  runtime_minutes: 27")
open(p,'w').write(s)
EOF
grep runtime entries/kanitscheider-2015/entry.yaml; date -u; python tools/entry.py all entries/kanitscheider-2015 2>&1 | tail -5; date -u
```

```
runtime_minutes: 22
  runtime_minutes: 28
  runtime_minutes: 27
Sat Dec 12 23:07:55 UTC 2026
Installed kernelspec registry-kanitscheider-2015 in executed/kanitscheider-2015/.venv/share/jupyter/kernels/registry-kanitscheider-2015
0 error(s)
pass  v1_data.ipynb  (1341 s)
pass  model_data.ipynb  (1709 s)
pass  other_decoders.ipynb  (1629 s)
Sun Dec 13 00:26:07 UTC 2026
```

**Agent**

Passed again (finished 00:26). Checking the S7 timings and key numbers in the new executed copies, then updating the record.

**Agent calls Bash**

```bash
cd executed/kanitscheider-2015 && python3 - <<'EOF'
import nbformat
for nbn,keys in [("other_decoders.ipynb",["claim:s7"]),("v1_data.ipynb",["claim:fig6-decoder-gap-7deg","claim:fig6-bc-100"]),("model_data.ipynb",["claim:fig2a-relative","claim:fig5"])]:
    nb=nbformat.read(nbn,4)
    for c in nb.cells:
        t=c.metadata.get("tags",[])
        if c.cell_type=="code" and t and any(t[0].startswith(k) for k in keys):
            txt="".join(o.get("text","") for o in c.outputs if o.get("output_type")=="stream")
            print(t[0]); print("\n".join(l for l in txt.splitlines() if any(w in l for w in ["log10","seed +","outcome","matching"])))
EOF
```

```
claim:s7-other-decoders
log10 per-T ratio to BC: {'es': [1.36, 1.45, 1.59, 1.71, 1.78, 1.91, 1.93], 'vb': [1.45, 2.25, 2.2, 2.09, 2.02, 1.99, 1.99], 'rd': [0.57, 0.78, 0.99, 1.14, 1.21, 1.29, 1.31]}
log10 ratio of mean times: {'es': 1.86, 'vb': 2.02, 'rd': 1.25}
outcome: reproduced ; smallest and largest log10 ratio: [1.25 2.02]
  seed +0: reproduced; ratios [1.25 2.02]; worse than BC {'es': True, 'vb': True, 'rd': True}; alt better at every T {'vb': False, 'rd': False}
  seed +1000: reproduced; ratios [1.25 2.02]; worse than BC {'es': True, 'vb': True, 'rd': True}; alt better at every T {'vb': False, 'rd': False}
  seed +2000: reproduced; ratios [1.25 2.02]; worse than BC {'es': True, 'vb': True, 'rd': True}; alt better at every T {'vb': False, 'rd': False}
  seed +3000: reproduced; ratios [1.24 2.02]; worse than BC {'es': True, 'vb': True, 'rd': True}; alt better at every T {'vb': False, 'rd': False}
  seed +4000: reproduced; ratios [1.25 2.02]; worse than BC {'es': True, 'vb': True, 'rd': True}; alt better at every T {'vb': False, 'rd': False}
claim:fig6-decoder-gap-7deg
matching combinations: [('a', 'mean100'), ('b', 'mean100')]
outcome under the claim's seed: reproduced measured 17.90%
  seed +0: reproduced, gap (a, mean100) 17.90%, (a, single) 9.86%, (b, mean100) 18.10%
  seed +1000: reproduced, gap (a, mean100) 17.66%, (a, single) 18.63%, (b, mean100) 17.90%
  seed +2000: reproduced, gap (a, mean100) 17.77%, (a, single) 6.94%, (b, mean100) 17.97%
  seed +3000: reproduced, gap (a, mean100) 17.97%, (a, single) 21.44%, (b, mean100) 18.18%
  seed +4000: reproduced, gap (a, mean100) 17.38%, (a, single) 23.40%, (b, mean100) 17.56%
claim:fig6-decoder-gap-7deg

claim:fig6-bc-100-trials-7deg
[... 20 more lines not kept]
```

**Agent**

Deterministic results are identical; update the S7 notes to the new timings and hand over.

**Agent calls Bash**

```bash
cd  && python3 - <<'EOF'
p='/tmp/x'
import os
f=os.environ['TMPDIR']+'/rec/make.py'; s=open(f).read()
old_start=s.index('"Every decoder (early stopping, variational Bayes')
old_end=s.index('[CODE := None]') if '[CODE := None]' in s else s.index('["Python ports of VBLogReg.m')
new='''"Every decoder (early stopping, variational Bayes, ridge LOOCV with lambda 0.1) has a higher MSE than BC at every T; "
  "variational Bayes beats early stopping at 5 of 7 T and ridge at 5 of 7, neither at every T. The mean time per "
  "experiment is 10^1.86 (early stopping), 10^2.02 (variational Bayes) and 10^1.25 (ridge) times BC's; the five seeds "
  "give 1.24 to 2.02, all reproduced. The paper's range reaches 4 orders; these Python ports span 1.25 to 2.02. Run "
  "times change a little from run to run (an earlier run of the same code gave 1.82 to 1.86 for early stopping).",
  '''
s=s[:old_start]+new+s[old_end:]
s=s.replace("[1.25, 2.03]","[1.25, 2.02]")
open(f,'w').write(s)
EOF
. $TMPDIR/ev/bin/activate && python $TMPDIR/rec/make.py && grep -n "10^1.86" -A3 attempts/kanitscheider-2015-01.yaml | head -5 && python tools/entry.py check entries/kanitscheider-2015 | tail -1 && python tools/entry.py run entries/kanitscheider-2015 | tail -2 && python tools/entry.py handover entries/kanitscheider-2015 | tail -3; ls executed/kanitscheider-2015/handover; date -u
```

```
350:    mean time per experiment is 10^1.86 (early stopping), 10^2.02 (variational Bayes) and 10^1.25 (ridge) times
351-    BC's; the five seeds give 1.24 to 2.02, all reproduced. The paper's range reaches 4 orders; these Python ports
352-    span 1.25 to 2.02. Run times change a little from run to run (an earlier run of the same code gave 1.82 to 1.86
353-    for early stopping).
0 error(s)
pass  other_decoders.ipynb  (1629 s, reused)
reused the executed copies of 2026-12-13 00:26 UTC: nothing the run reads has changed since (hash 74015bd53939). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/kanitscheider-2015/handover
fisherinfo.py
kanitscheider-2015.yaml
model_data.ipynb
other_decoders.ipynb
v1_data.ipynb
Sun Dec 13 00:26:58 UTC 2026
```

**Agent calls Bash**

```bash
git status --short | head; grep -rln "—\|rather" entries/kanitscheider-2015/*.md entries/kanitscheider-2015/*.py entries/kanitscheider-2015/*.ipynb attempts/kanitscheider-2015-01.yaml; ls entries/kanitscheider-2015
```

```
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
README.md
__pycache__
entry.yaml
fisherinfo.py
model_data.ipynb
other_decoders.ipynb
requirements.in
requirements.lock.txt
v1_data.ipynb
```

**Agent calls Bash**

```bash
rm -rf entries/kanitscheider-2015/__pycache__; git status --short | grep -v "^?? \.[a-z]"
```

```
?? attempts/kanitscheider-2015-01.yaml
?? entries/kanitscheider-2015/
?? scripts
```

**Agent**

The attempt on kanitscheider-2015 is written up and handed over: 15 claims reproduced, 3 partially reproduced, 1 not reproduced and 8 blocked. The entry is `entries/kanitscheider-2015/` (three notebooks and a helper, `fisherinfo.py`), the record is `attempts/kanitscheider-2015-01.yaml`, and the verifier's package is in `executed/kanitscheider-2015/handover/`. I made no commits.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig6-decoder-gap-7deg | reproduced (17.90% against 18%) |
| fig6-bc-100-trials-7deg | reproduced, seed sensitive (two of five seeds give 75 trials, not 100) |
| fig6-asymptote-between-bounds | reproduced (with the mean of the 100 decoder runs; a single split does not bracket it) |
| fig6-decoder-gap-all-conditions | reproduced |
| fig6-bc-50-150-trials | reproduced (50 to 100 trials) |
| fig6-firing-rates | reproduced (0.701, 0.681, 2.170, 2.157) |
| fig6-percent-correct | reproduced (77.0, 60.8, 92.4, 69.8%) |
| s4-mse-cortical | reproduced |
| s5-shuffle-diag-cortical | reproduced, rests on an assumption (`assumed: true`) |
| fig1b-decoder-underestimates | partially reproduced (90% reached at 20.6 times as many trials as neurons, not 25) |
| fig1c-naive-overestimates | reproduced |
| fig1d-bc-unbiased | reproduced |
| fig2a-relative-error-250 | not reproduced (bias-corrected error 12.14%, tolerance 11 ± 1.1%) |
| fig2a-bc-better-all-t | reproduced |
| fig4-ishuffle | reproduced |
| fig5-idiag | reproduced, seed sensitive (one seed gives 6.56%) |
| fig7ab-low-counts-model | partially reproduced (only the g = 30 count can be tested) |
| s7-other-decoders | reproduced |
| fig7c-50ms-low-counts, fig7c-50ms-bc-biased, fig7c-100ms-unbiased-2n | blocked, data_missing |
| fig2bcd-population-size, fig3-crossed-information, s1-variance-formula, s2-ishuffle-population-size, s3-unbiased-other-model, s6-von-mises-poisson | blocked, data_missing |

### 2. Dataset, assumptions and questions
**Dataset.** infe-1 holds three things: `V1data.mat` (6 conditions × 900 trials × 51 units), `ModelData.mat` inside the zip (50 neurons × 2 orientations × 100,000 trials, with the ground truths for I, I_shuffle and I_diag), and the authors' MATLAB code. CRCNS does not version data sets, so I pinned the one published copy (`unversioned`, DOI 10.6080/K0PK0D3B) and recorded its MD5 sums in the notebook header. The data descriptor was read first.

**Findings about the data:**
- The 50, 100 and 200 ms count windows of Fig 7C cannot be formed: only one count per unit and trial is deposited, with no spike times (major).
- Only one of the paper's simulations is deposited; those behind Fig 2B-D, 3, 7A-B and S1, S2, S3, S6 are not (major).
- There are 51 units where the paper reports 52 (minor).
- 0.39% of trials have no spike in any unit, against the paper's 0.07% (minor).
- The count window and the meaning of the orientation codes are not documented (minor).

**Findings about the paper's code:**
- `EarlyStopping.m` starts from zero weights, while the Methods say the weights start random. This changes the 7-degree gap from 15.5% to between 18.6% and 27.6%.
- `FI2Pcorrect.m` says its angle is in radians, but its formula needs degrees.
- The I_diag figure section of the V1 script plots the I_shuffle variables.

**Assumption.** For s5, the I_diag decoder has no training value of its own. I took its T = 900 validation value as the ground truth and its shuffled-data training value as its training value.

**Question for the authors.** I recorded one, on how S5 Fig compared the two I_diag estimates. I asked readers nothing.

### 3. Where the protocol was unclear
1. **Shared computations versus per-claim seeds.** One set of decoder runs serves several claims. I seeded the V1 runs from fig6-decoder-gap-all-conditions and the model runs from fig1b, and recorded this as a deviation.
2. **Simulated data that were never deposited.** The protocol does not say whether to regenerate them from the paper's model. I blocked those claims as data_missing, because regenerating would test my re-implementation of the model, not the dataset.
3. **The data-clock check** cannot apply to counts with no times. Instead I showed that the counts carry the stimulus labels, against a label-shuffled control.
4. **Seed-sensitive outcomes.** The protocol asks for the range over five seeds but not how to run them in time. I ran them in parallel, which took up to 28 minutes per notebook.
5. **Ordering trap.** The README changes the hash of the run, so writing it after the run forces a full re-run. I re-ran the entry once to keep everything consistent.
6. **Timing in conclusions.** A conclusion that quotes run times cannot be exactly reproducible. I reworded the S7 conclusion to give the range only.

### 4. Runtime and failures
- **Runtime:** the full entry run takes about 78 minutes: 22, 28 and 27 minutes for the three notebooks, each under the 60-minute limit. Peak memory was about 7 GB with four processes.
- **Runs:** I ran the entry twice, and both passed. Every outcome was the same in both; only the S7 run times changed slightly (log10 ratio 1.82 to 1.86 for early stopping).
- **Failures:** nothing failed.

## End of run

60 turns, 232 minutes, $10.24 at API prices, result: success.
