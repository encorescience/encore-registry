# spisak-2020 · author · run 52914595546

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/by4dc9hc0.txt

Preview (first 2KB):
Thu Dec 31 06:33:32 UTC 2026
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/spisak-2020.yaml; ls -R paper entries attempts claims | head -80; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (77.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bz9p7qy0v.txt

Preview (first 2KB):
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
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/spisak-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Spisak et al. (2020), Nature Communications, "Pain-free resting-state functional brain
2	# connectivity predicts individual pain sensitivity", doi:10.1038/s41467-019-13785-z.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC6954277, JATS flattened), main text,
7	# tables and Methods, and the Supplementary Information PDF (Supplementary Tables 1 to 4, Figures 1 to
8	# 15, Notes 1 and 2). The Peer Review File was only skimmed and is not used. The Source Data file and
9	# the PDF of the main article were not supplied, so the main figures were read through their legends and
10	# the text. Quotes are from the main text. Values found only in the supplement are marked so.
11	#
12	# The dataset was not looked at. Its archive title ("RPN-signature_Study1") and readme say it is the
13	# paper's Study 1, used for model training and internal validation, uploaded again from ds001900, the
14	# accession the paper gives.
15	#
16	# Data the paper used
17	#   Study 1 (Bochum, training sample): 39 healthy volunteers, 35 after exclusions, the sample of the
18	#   paper's reference 8 (Zunhammer et al. 2016); age 26.1 +/- 3.9, 37% female. Philips Achieva X 3 T,
19	#   32 channels. T1 MPRAGE at 1 mm. Resting-state GE EPI, eyes open, TR 2500 ms, TE 35 ms, 40 slices of
20	#   3 mm with 0.3 mm gap, 3 x 3 mm in plane, 200 volumes, 5 dummy scans, 8 min 37 s. QST on the same
[... 1348 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR paper entries claims questions| head -80; cat docs/archives/openneuro.md; nproc; free -g; df -h .
```

```
claims:
total 39564
drwxr-xr-x 23 runner runner  36864 Dec 31 06:20 .
drwxr-xr-x 20 runner runner   4096 Dec 31 06:33 ..
-rw-r--r--  1 runner runner  59868 Dec 31 06:20 abadchi-2020.yaml
-rw-r--r--  1 runner runner  35131 Dec 31 06:20 abramson-2023.yaml
-rw-r--r--  1 runner runner  26653 Dec 31 06:20 adams-2017.yaml
-rw-r--r--  1 runner runner  46806 Dec 31 06:20 aerts-2018.yaml
-rw-r--r--  1 runner runner  48521 Dec 31 06:20 agarwal-2018.yaml
-rw-r--r--  1 runner runner  42705 Dec 31 06:20 aimon-2019.yaml
-rw-r--r--  1 runner runner  40422 Dec 31 06:20 aksenov-2026.yaml
-rw-r--r--  1 runner runner  44238 Dec 31 06:20 alagapan-2016.yaml
-rw-r--r--  1 runner runner  45146 Dec 31 06:20 alasfour-2024.yaml
-rw-r--r--  1 runner runner  51437 Dec 31 06:20 alatorre-cruz-2022.yaml
-rw-r--r--  1 runner runner  56908 Dec 31 06:20 ali-2023.yaml
-rw-r--r--  1 runner runner  55287 Dec 31 06:20 allen-2026.yaml
-rw-r--r--  1 runner runner  43264 Dec 31 06:20 alonso-2020.yaml
-rw-r--r--  1 runner runner  42266 Dec 31 06:20 alvarez-estevez-2022.yaml
-rw-r--r--  1 runner runner  53192 Dec 31 06:20 aminoff-2015.yaml
-rw-r--r--  1 runner runner  16607 Dec 31 06:20 amjad-2025.yaml
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper questions/*spisak* papers papers/datasets/spisak* papers/author-notes entries/fouke-2025; cat papers/datasets/spisak-2020.yaml; cat docs/archives.md | head -60; python tools/entry.py --help; cat README.md | head -150
```

```
ls: cannot access 'questions/*spisak*': No such file or directory
ls: cannot access 'papers/author-notes': No such file or directory
-rw-r--r-- 1 runner runner 282 Dec 31 06:20 papers/datasets/spisak-2020.yaml

entries/fouke-2025:
total 156
drwxr-xr-x   2 runner runner  4096 Dec 31 06:20 .
drwxr-xr-x 760 runner runner 32768 Dec 31 06:20 ..
-rw-r--r--   1 runner runner  2144 Dec 31 06:20 README.md
-rw-r--r--   1 runner runner   907 Dec 31 06:20 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 31 06:20 omr.py
-rw-r--r--   1 runner runner 79403 Dec 31 06:20 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 31 06:20 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 31 06:20 requirements.lock.txt

paper:
total 13248
drwxr-xr-x  2 runner runner     4096 Dec 31 06:33 .
drwxr-xr-x 20 runner runner     4096 Dec 31 06:33 ..
-rw-r--r--  1 runner runner 13151590 Dec 31 06:33 10.1038-s41467-019-13785-z.supp-41467_2019_13785_MOESM1_ESM.pdf
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; cat entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ snapshot(datasetId: \"ds002608\", tag: \"1.0.2\") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }"}' > $TMPDIR/files.json; python3 -c "
import json,os
d=json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']
print(d['description'])
f=d['files'];print(len(f))
for x in f:
  if x['filename'].count('/')==0 or 'sub-001' in x['filename'] or 'sub-01/' in x['filename'] or 'deriv' in x['filename']: print(x['filename'],x['size'],x['id'][:60],x['urls'][:1])
print(sorted({x['filename'].split('/')[0] for x in f}))
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat docs/design.md | head -200; env | grep -i proxy; which uv python3 fsl conda micromamba docker singularity; python3 --version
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
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import json,os,urllib.request
f=json.load(open('files.json'))['data']['snapshot']['files']
for n in ['README','CHANGES','dataset_description.json','T1w.json','task-rest_bold.json']:
    u=[x for x in f if x['filename']==n][0]['urls'][0]; print('##',n); print(urllib.request.urlopen(u).read().decode())
for x in f[:12]+f[-6:]: print(x['filename'],x['size'],x['id'],x['urls'])
print(sum(x['size'] for x in f)/1e9)
print(sorted(x['filename'] for x in f if 'sub' in x['filename']))
E
curl -s "https://api.github.com/repos/spisakt/RPN-signature/git/trees/e000e38214479527674c23ed43be8b067bee8023?recursive=1" -o tree.json -w '%{http_code}\n'; python3 -c "
import json
t=json.load(open('tree.json'));print(t.get('truncated'))
for x in t['tree']:
  if x['type']=='blob': print(x['path'],x['size'])" > tree.txt; wc -l tree.txt; head -400 tree.txt
```

**Agent calls Bash**

```bash
cat paper/10.1038-s41467-019-13785-z.txt | sed -n '1,$p' | cut -c1-6000 | head -c 75000 | tail -c 50000
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results; tail -c +2000 $R/b0nmpvw8u.txt | head -c 15000
```

```
": 2.3,
	"InversionTime": 0.9,
	"PhaseEncodingDirection": "i-",
	"ConversionSoftware": "dcm2niix",
	"ConversionSoftwareVersion": "v1.0.20170411 GCC4.2.1"
}
## task-rest_bold.json
{
	"Manufacturer": "Philips",
	"ProcedureStepDescription": "funktionales_Schadel-MRT",
	"ScanningSequence": "GR_IR",
	"SequenceVariant": "SK_SP_MP",
	"SeriesDescription": "t1_mprage_sag_p2_iso_1.0",
	"BodyPartExamined": "BRAIN",
	"ProtocolName": "t1_mprage_sag_p2_iso_1.0",
	"SequenceName": "_tfl3d1_16ns",
	"ImageType": ["ORIGINAL", "PRIMARY", "M", "ND", "NORM"],
	"AcquisitionDateTime": "2018-06-04T19:31:49.235000",
	"MagneticFieldStrength": 3,
	"FlipAngle": 9,
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results; tail -c +15000 $R/b0nmpvw8u.txt | head -c 15000
```

```
ochum-sample/regional_timeseries/bochum-018_pumi-14.tsv 471129
data/bochum-sample/regional_timeseries/bochum-019_pumi-15.tsv 472165
data/bochum-sample/regional_timeseries/bochum-020_pumi-16.tsv 474435
data/bochum-sample/regional_timeseries/bochum-023_pumi-17.tsv 473447
data/bochum-sample/regional_timeseries/bochum-024_pumi-18.tsv 472164
data/bochum-sample/regional_timeseries/bochum-025_pumi-19.tsv 475745
data/bochum-sample/regional_timeseries/bochum-026_pumi-20.tsv 475190
data/bochum-sample/regional_timeseries/bochum-027_pumi-21.tsv 469187
data/bochum-sample/regional_timeseries/bochum-028_pumi-22.tsv 473494
data/bochum-sample/regional_timeseries/bochum-029_pumi-23.tsv 468946
data/bochum-sample/regional_timeseries/bochum-030_pumi-24.tsv 474548
data/bochum-sample/regional_timeseries/bochum-031_pumi-25.tsv 469887
data/bochum-sample/regional_timeseries/bochum-032_pumi-26.tsv 473897
data/bochum-sample/regional_timeseries/bochum-033_pumi-27.tsv 478485
data/bochum-sample/regional_timeseries/bochum-034_pumi-28.tsv 473409
data/bochum-sample/regional_timeseries/bochum-035_pumi-29.tsv 472100
data/bochum-sample/regional_timeseries/bochum-036_pumi-30.tsv 473141
data/bochum-sample/regional_timeseries/bochum-037_pumi-31.tsv 475690
data/bochum-sample/regional_timeseries/bochum-038_pumi-32.tsv 473232
data/bochum-sample/regional_timeseries/bochum-039_pumi-33.tsv 475372
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1038-s41467-019-13785-z.txt').read()
i=t.find('Methods Participants'); 
print(len(t)); 
import re
i=t.rfind('Study 1 (Bochum'); print(i)
i=[m.start() for m in re.finditer('Participants',t)]; print(i)
E
grep -n -b -i "bet\b\|CompCor\|Philips" paper/*.txt | cut -c1-80; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '960,1300p' paper/*.txt | tr '\n' ' ' | fold -w 4000 -s
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p code; curl -sL https://codeload.github.com/spisakt/PUMI/tar.gz/bea29696aa90e5581f08919e1a2cd9f569284984 | tar xz -C code; B=https://raw.githubusercontent.com/spisakt/RPN-signature/e000e38214479527674c23ed43be8b067bee8023; for f in PAINTeR/connectivity.py PAINTeR/model.py PAINTeR/qst.py PAINTeR/utils.py pipeline/pipeline_PAINTeR.py $(grep '^scripts/.*py ' tree.txt | cut -d' ' -f1); do mkdir -p code/rpn/$(dirname $f); curl -s $B/$f -o code/rpn/$f; done; grep -v 'essen-\|szeged-\|bochum-' tree.txt | tail -60; cat code/rpn/PAINTeR/{connectivity,model,qst,utils}.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat rpn/pipeline/pipeline_PAINTeR.py; find . -name '*.py' | head -60; wc -l rpn/scripts/*
```

Result: the fetched text is not kept.

```
#!/usr/bin/env python
# This is a pipeline doing resting-state fMRI preprocessing as done in the PAINTeR study
# https://github.com/spisakt/PAINTeR
#
# The pipeline performs:
# - a standard anatomical image processing (AnatProc) with:
#   - brain extraction with FSL bet
#   - FSL FAST tissue segmentation
#   - ANTs-based standardisation
#   - etc.
# - BBR-based func2anat registration
# - preprocessing of functional images with (FuncProc_despike_afni):
#   - brain extraction
#   - FSL McFlirt motion correction
#   - despiking with AFNI
#   - temporal filtering (default band: 0.008-0.08)
#   - a "liberal" scrubbing (since despiking has done much of the work already...)
# - picks brain atlas, reorders labels by modules
# - transforms atlas into the native space, masks it with native GM mask and generates regional timeseries
# - computes partial correlation matrix based on the normalised regional timeseries
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; cat AnatProc.py | sed -n '1,400p'; sed -n '/def FuncProc_despike_afni/,/^def /p' FuncProc.py; cat func_preproc/Compcor.py
```

```
import nipype
import nipype.pipeline as pe
import PUMI.anat_preproc.Better as bet
import PUMI.anat_preproc.Faster as fast
import PUMI.anat_preproc.Anat2MNI as anat2mni
import nipype.interfaces.utility as utility
import nipype.interfaces.afni as afni
import nipype.interfaces.fsl as fsl
import nipype.interfaces.ants as ants
import PUMI.utils.globals as globals

def AnatProc(stdreg, SinkTag="anat_preproc", wf_name="anatproc"):
    """
    stdreg: either globals._RegType_.ANTS or globals._RegType_.FSL (do default value to make sure the user has to decide explicitly)


        Performs processing of anatomical images:
        - brain extraction
        - tissue type segmentation
        - spatial standardization (with either FSL or ANTS)
[... 509 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; cat anat_preproc/Func2Anat.py func_preproc/MotionCorrecter.py
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bxwxmvs3h.txt

Preview (first 2KB):
def bbr_workflow(SinkTag="func_preproc", wf_name="func2anat"):


    """
        Modified version of CPAC.registration.registration:

        `source: https://fcp-indi.github.io/docs/developer/_modules/CPAC/registration/registration.html`


        BBR registration of functional image to anat.

        Workflow inputs:
            :param func: One volume of the 4D fMRI (The one which is the closest to the fieldmap recording in time should be chosen- e.g: if fieldmap was recorded after the fMRI the last volume of it should be chosen).
            :param skull: The oriented high res T1w image.
            :param anat_wm_segmentation: WM probability mask in .
            :param anat_csf_segmentation: CSF probability mask in
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; cat func_preproc/NuissanceCorr.py func_preproc/TemporalFiltering.py; grep -v '^#' connectivity/TimeseriesExtractor.py; cat utils/utils_convert.py | head -150
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bu2zwbuv2.txt

Preview (first 2KB):
def nuissremov_workflow(SinkTag="func_preproc", wf_name="nuisance_correction"):
    """
    The script uses the noise information to regress it out from the data.
   Workflow inputs:
        :param in_file: The reoriented an motion corrected functional data.
        :param desing_file: A matrix which contains all the nuissance regressor(motion+compcor noise+...).
        :param filter_all: To regress out all the columns of the desing matrix (default: True)
        :param SinkDir:
        :param SinkTag: The output directory in which the returned images (see workflow outputs) could be found in a subdirectory directory specific for this workflow.

   Workflow outputs:


    :return: nuissremov_workflow


[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/rpn/scripts; for f in process_tables predict process_connectivity train_model bootstrap_learning trace_back_model model_diag; do echo "=== $f"; cat $f.py; done | grep -v '^\s*$'
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bewmrps1q.txt

Preview (first 2KB):
=== process_tables
#!/usr/bin/env python
import pandas as pd
import numpy as np
from PAINTeR import global_vars
from PAINTeR import misc
from PAINTeR import qst
# load tables
df_bochum = pd.read_csv(global_vars._BOCHUM_TABLE_)
df_essen = pd.read_csv(global_vars._ESSEN_TABLE_)
df_szeged = pd.read_csv(global_vars._SZEGED_TABLE_)
# calculate BMI
df_essen['BMI']=misc.bmi(df_essen['height'].values, df_essen['weight'].values)
df_szeged['BMI']=misc.bmi(df_szeged['height'].values, df_szeged['weight'].values)
# calculate mean QST thresholds
df_essen['CPT'] = qst.CPT( df_essen[['qst_cpt_2', 'qst_cpt_3', 'qst_cpt_4', 'qst_cpt_5', 'qst_cpt_6']].values,
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/code/PUMI-*; grep -v '^\s*#' anat_preproc/Func2Anat.py | sed -n '60,330p' | cut -c1-170 | head -c 14000
```

```
Thu Dec 31 06:34:42 UTC 2026


    myonevol = onevol.onevol_workflow()

    linear_reg = pe.MapNode(interface=fsl.FLIRT(),
                            iterfield=['in_file', 'reference'],
                            name='linear_func_to_anat')
    linear_reg.inputs.cost = 'corratio'
    linear_reg.inputs.dof = 6
    linear_reg.inputs.out_matrix_file = "lin_mat"

    wm_bb_mask = pe.MapNode(interface=fsl.ImageMaths(),
                            iterfield=['in_file'],
                            name='wm_bb_mask')
    wm_bb_mask.inputs.op_string = '-thr 0.5 -bin'
    csf_bb_mask = pe.MapNode(interface=fsl.ImageMaths(),
                            iterfield=['in_file'],
                            name='csf_bb_mask')
    csf_bb_mask.inputs.op_string = '-thr 0.5 -bin'
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; sed -n '/def mc_workflow_fsl/,$p' func_preproc/MotionCorrecter.py | grep -v '^\s*$' | sed -n '40,330p' | cut -c1-170| head -c 14000; grep -n "frac\|gradient" utils/globals.py
```

```
if not os.path.exists(SinkDir):
        os.makedirs(SinkDir)
    QCDir = os.path.abspath(globals._SinkDir_ + "/" + globals._QCDir_)
    if not os.path.exists(QCDir):
        os.makedirs(QCDir)
    # Basic interface class generates identity mappings
    inputspec = pe.Node(utility.IdentityInterface(fields=['func',
                                                          'ref_vol',
                                                          'save_plots',
                                                          'stats_imgs']),
                        name='inputspec')
    inputspec.inputs.save_plots = True
    inputspec.inputs.stats_imgs = True
    inputspec.inputs.ref_vol = reference_vol
    # todo_ready: make parametrizable: the reference_vol variable is an argumentum of the mc_workflow
    # extract reference volume
    refvol = pe.MapNode(utility.Function(input_names=['refvol', 'func'],
                                               output_names=['refvol'],
                                               function=getRefVol),
                              iterfield=['func'],
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; sed -n '55,140p' func_preproc/NuissanceCorr.py; grep -n -i "bandpass\|afni\|automask\|despike\|norm" func_preproc/TemporalFiltering.py; sed -n '/def extract_timeseries_nativespace/,$p' connectivity/TimeseriesExtractor.py | head -c 13000; sed -n '/def TsExtractor\|def relabel/,/^def /p' connectivity/TimeseriesExtractor.py | head -90
```

```
#TODO_ready: qc timeseries before and after

    # Generate workflow
    analysisflow = nipype.Workflow(wf_name)
    analysisflow.connect(inputspec, 'in_file', nuisregression, 'in_file')
    analysisflow.connect(inputspec, 'design_file', nuisregression, 'design_file')
    analysisflow.connect(nuisregression, 'out_file', outputspec, 'out_file')
    analysisflow.connect(nuisregression, 'out_file', ds, 'func_nuiss_corrected')
    analysisflow.connect(nuisregression, 'out_file', myqc, 'inputspec.func')

    return analysisflow49:    from nipype.interfaces import afni
82:    # TODO_done: change highpass filter to AFNI implewmentation:
83:    # https://neurostars.org/t/bandpass-filtering-different-outputs-from-fsl-and-nipype-custom-function/824
88:    tmpfilt = pe.MapNode(interface=afni.Bandpass(highpass=highpass_Hz, lowpass=lowpass_Hz),
91:    tmpfilt.inputs.despike = False
def extract_timeseries_nativespace(SinkTag="connectivity", wf_name="extract_timeseries_nativespace", global_signal=True):
    # this workflow transforms atlas back to native space and uses TsExtractor

    import os
    import nipype
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
R=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results; tail -c +2000 $R/bewmrps1q.txt | head -c 26000
```

```
[['qst_wdt_2', 'qst_wdt_3', 'qst_wdt_4', 'qst_wdt_5', 'qst_wdt_6']].values)
df_essen['MDT_log_geom'] = qst.MDT( df_essen[[
    'qst_mdt_2_felt', 'qst_mdt_2_not_felt',
    'qst_mdt_3_felt', 'qst_mdt_3_not_felt',
    'qst_mdt_4_felt', 'qst_mdt_4_not_felt',
    'qst_mdt_5_felt', 'qst_mdt_5_not_felt'
]].values)
df_szeged['CDT_log_mean'] = qst.CDT( df_szeged[['qst_cdt_2', 'qst_cdt_3', 'qst_cdt_4', 'qst_cdt_5', 'qst_cdt_6']].values)
df_szeged['WDT_log_mean'] = qst.WDT( df_szeged[['qst_wdt_2', 'qst_wdt_3', 'qst_wdt_4', 'qst_wdt_5', 'qst_wdt_6']].values)
df_szeged['MDT_log_geom'] = qst.MDT( df_szeged[[
    'qst_mdt_2_felt', 'qst_mdt_2_not_felt',
    'qst_mdt_3_felt', 'qst_mdt_3_not_felt',
    'qst_mdt_4_felt', 'qst_mdt_4_not_felt',
    'qst_mdt_5_felt', 'qst_mdt_5_not_felt'
]].values)
# calculate composite QST pain sensitivity (basedd on bochum sample mean and standard deviation)
print "Mean deviation from original pain sensitivity score:"
print np.mean(df_bochum['mean_QST_pain_sensitivity'] - qst.composite_pain_sensitivity(df_bochum['CPT'].values,
                                                                                      df_bochum['HPT'].values,
                                                                                      df_bochum['MPT_log_geom'].values))
[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; sed -n '1,200p' anat_preproc/Anat2MNI.py | grep -n -A60 "hardcoded_reg\|antsRegistration" | head -150
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PUMI-*; sed -n '/^def TsExtractor/,/^def /p' connectivity/TimeseriesExtractor.py | head -70; grep -n "def \|antsReg\|transforms\|Exec\|cmd" anat_preproc/Anat2MNI.py | head -40; sed -n '/def mist_labels/,/^def [^m]/p' connectivity/TimeseriesExtractor.py | head -40; cat func_preproc/Onevol.py | grep -n "ref\|Ref" | head; grep -n "RefVol" -A6 utils/globals.py; cat docs/protocol.md >/dev/null; (uv venv -q --python 3.13 $TMPDIR/v && . $TMPDIR/v/bin/activate && uv pip install -q antspyx nilearn nibabel pandas numpy scipy scikit-learn matplotlib mlxtend fsspec aiohttp requests jupyter threadpoolctl statsmodels factor_analyzer joblib && uv pip list | grep -i "ants\|nilearn\|scikit-learn\|numpy\|mlxt\|scipy") 2>&1 | tail -20
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://gist.githubusercontent.com/spisakt/0caa7ec4bc18d3ed736d3a4e49da7415/raw | head -80; mkdir -p rd; B=https://raw.githubusercontent.com/spisakt/RPN-signature/e000e38214479527674c23ed43be8b067bee8023; for f in res/predictive_connections.csv data/atlas_relabeled.tsv data/bochum-sample/bochum_sample.csv data/atlas/MIST/Parcel_Information/MIST_122.csv; do echo "== $f"; curl -s $B/$f | head -c 3500; done; for s in Supplementary_Analysis_1 Supplementary_Analysis_2; do curl -s $B/notebooks/$s.html -o $s.html; done
```

```
def TsExtractor(labels, labelmap, func, mask, global_signal=True, pca=False, outfile="reg_timeseries.tsv", outlabelmap="individual_gm_labelmap.nii.gz"):

    import nibabel as nib
    import pandas as pd
    import numpy as np

    func_data = nib.load(func).get_data()
    labelmap_data = nib.load(labelmap).get_data()
    mask_data = nib.load(mask).get_data()

    labelmap_data[mask_data==0] = 0 # background

    outlab=nib.Nifti1Image(labelmap_data, nib.load(labelmap).affine)
    nib.save(outlab, outlabelmap)

    ret=[]

    if global_signal:
        indices = np.argwhere(mask_data > 0)
        X = []
[... 95 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re,html
for s in ('Supplementary_Analysis_1','Supplementary_Analysis_2'):
    t=open(s+'.html').read(); t=t[t.find('<body'):]
    t=re.sub(r'<(style|script)[\s\S]*?</\1>','',t); t=re.sub(r'<img[^>]*>','[IMG]',t); t=html.unescape(re.sub(r'<[^>]+>','',t)); t=re.sub(r'\n\s*\n+','\n',t)
    open(s+'.txt','w').write(t); print(s,len(t))
E
head -c 28000 Supplementary_Analysis_1.txt
```

```
Supplementary_Analysis_1 42580
Supplementary_Analysis_2 7962

Analysis of the rationale beyond using the composite score of (Zunhammer et al., 2016) as a prediction target for the RPN-signature.¶Supplementary Analysis 1 for the paper "Pain-free resting-state functional brain connectivity predicts individual pain sensitivity"¶
Introduction¶In statistics, and particularly, in biomedical research, composite scores are commonly calculated from multiple variables in order to form simple, reliable and valid measures of latent, theoretical constructs (Song et al., 2013, Babbie, 2016).
A common approach is, for instance, to convert each variable to a z-score and then unit-weight the variables (i.e., take a simple sum of z-scores). This represents an equal weighting that controls for the fact that the variables are on different metrics (Bobko et al, 2007).
Such and similar composite scores are frequently used in pain research, as well, e.g. to describe the quality of pain (Victor et al., 2008), intensity of postsurgical (Jensen et al., 2002) and chronic pain (Jensen et al., 1999), disease activity (Haugen et al., 2010), or pain sensitivity (O’Neill, 2014, Starkweather et al., 2016, Zunhammer et al., 2016). The benefit of such scores is in their ability to capture multiple aspects of interest into a single numerical value, which might increase the face and construct validity and sensitivity to change (Haugen et al., 2010). Although these scores are mostly based on well-established and validated measurement protocols like the Quantitative Sensory Testing (QST, Rolke et al., 2006) (Jensen et al., 2002, Jensen et al., 1999, O’Neill, 2014,Starkweather et al., 2016, Zunhammer et al., 2016), the composition of these scores depends on the specific aims of studies.
For instance, the QST-based pain sensitivity score proposed in (Zunhammer et al., 2016) is a unit weighted measure of the z-score transformed pain thresholds assessed in three different sensory modalities, namely heat, col
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +28000 Supplementary_Analysis_1.txt | head -c 20000
```

```
hod used for the Zunhammer-score.
Comparing these "leave-one-modality-out" scores to the RPN-score provides insights into the generalizability of the RPN-signature to combinations of different modalities and potentially, adding a new modality.
In [13]:
# calculate leave-one-modality-out summary scores (analogously to the method used by Zunhammer et al.)
# means and standard deviations from Study1 (Bochum-sample):
# these values are hard-coded into the calculation of the score of (Zunhammer et al., 2016),
# so that its calculation is independent of the data at hand
b_hpt_mean=44.21297
b_hpt_sd=2.799718
b_cpt_mean=14.35385
b_cpt_sd=7.595601
b_mpt_mean=3.617695
b_mpt_sd=0.801178
hpt_scaled=-(df['HPT']-b_hpt_mean)/b_hpt_sd
cpt_scaled=(df['CPT']-b_cpt_mean)/b_cpt_sd
mpt_scaled=-(df['MPT_log_geom']-b_mpt_mean)/b_mpt_sd
df_lomo=df #lomo:leave-one-modality-out
df['HPT_CPT']=(hpt_scaled+cpt_scaled)/2
df['HPT_MPT']=(hpt_scaled+mpt_scaled)/2
df['CPT_MPT']=(cpt_scaled+mpt_scaled)/2
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 25000 Supplementary_Analysis_2.txt; B=https://raw.githubusercontent.com/spisakt/RPN-signature/e000e38214479527674c23ed43be8b067bee8023;curl -s $B/data/essen-sample/essen_sample.csv | head -3;curl -s $B/data/szeged-sample/szeged_sample.csv | head -3; curl -s $B/PAINTeR/global_vars.py | grep -n "essen-005\|essen-045\|excl"
```

```
Stability of the RPN-signature to the regions-of-interest system¶
Initially, we import the required python modules and load the data (composite pain sensitivity, RPN-score, regional timeseries).
In [137]:
# import neccessary modules and load all data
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
            tqdm_base._decr_instances(instance)
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/spisak-2020; cat > entries/spisak-2020/rpn.py <<'E'
"""Tables, authors' processed series, features, model and tests for Spisak et al. (2020).

Where each parameter comes from is said beside it. "criterion" is the criterion of the claim in
claims/spisak-2020.yaml, "Methods" the paper's Methods, "code" the paper's repository, spisakt/RPN-signature at
commit e000e38 (the claims file names it).
"""

import io
import re
import time
import urllib.request
import warnings
import zlib

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.linear_model import ElasticNet
from sklearn.metrics import explained_variance_score
from sklearn.model_selection import LeaveOneOut
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import RobustScaler, StandardScaler

COMMIT = "e000e38214479527674c23ed43be8b067bee8023"
REPO = f"https://raw.githubusercontent.com/spisakt/RPN-signature/{COMMIT}/"

FD_LIMIT = 0.15  # mm, mean FD and scrubbing (Methods, fMRI preprocessing)
SCRUB_LIMIT = 30.0  # % of frames (same)
# normative 95% ranges used in connectivity.py (criterion of study1-motion-exclusions)
NORMS = {"CPT": (0, 27.21), "HPT": (36.33, 49.88), "MPT_log_geom": (2.48, 6.35)}
K_GRID = list(range(10, 201, 5))  # Methods, Predictive model training and validation
L1_GRID = [0.1, 0.5, 0.7, 0.9, 0.95, 0.99, 0.999]
ALPHA_GRID = [0.001, 0.005, 0.01, 0.05, 0.1, 0.5]
PAPER_PARAMS = dict(k=25, l1_ratio=0.999, alpha=0.005)


def seed(claim, add=0):
    """The seed the protocol gives a claim."""
    return zlib.crc32(f"spisak-2020/{claim}".encode()) + add


SEED_STEPS = (0, 1000, 2000, 3000, 4000)


def fetch(url, tries=5):
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def repo_csv(path, **kw):
    return pd.read_csv(io.BytesIO(fetch(REPO + path)), **kw)


# ------------------------------------------------------------------ tables of the authors' repository

def file_lists():
    """The series and FD files of each study, in the order of its table (PAINTeR/global_vars.py)."""
    text = fetch(REPO + "PAINTeR/global_vars.py").decode()
    out = {}
    for study in ("bochum", "essen", "szeged"):
        lines = [l for l in text.splitlines() if not l.strip().startswith("#")]
        paths = re.findall(rf"data/{study}-sample/[\w/+.-]+", "\n".join(lines))
        out[study] = dict(ts=[p for p in paths if "/regional_timeseries/" in p],
                          fd=[p for p in paths if "/framewise_displacement/" in p])
    return out


def load_table(study):
    """The behavioural table of a study; thresholds of Studies 2 and 3 as in scripts/process_tables.py."""
    t = repo_csv(f"data/{study}-sample/{study}_sample.csv", na_values=["NaN", "NA"])
    if study == "bochum":
        return t
    t["BMI"] = t["weight"] / (t["height"] / 100) ** 2

    def cols(name, runs, ends=("",)):
        return t[[f"qst_{name}_{i}{e}" for i in runs for e in ends]].to_numpy(float)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        # CPT and HPT are the means of measurements 2 to 6 (Methods, Measures, QST)
        cpt = cols("cpt", range(2, 7))
        t["CPT"] = np.nanmean(cpt, axis=1)
        t["CPT_code"] = np.nanmean(np.where(cpt < 0, -0.1, cpt), axis=1)  # code: negative readings to -0.1
        t["HPT"] = cols("hpt", range(2, 7)).mean(axis=1)
        # MPT is the log of the geometric mean of five ascending and descending runs (Methods); code uses 2 to 5
        ends = ("_pain", "_no_pain")
        t["MPT_log_geom"] = np.log(cols("mpt", range(1, 6), ends)).mean(axis=1)
        t["MPT_log_geom_code"] = np.log(cols("mpt", range(2, 6), ends)).mean(axis=1)
        ends = ("_felt", "_not_felt")
        t["MDT_log_geom"] = np.log(cols("mdt", range(2, 6), ends)).mean(axis=1)  # code
        t["CDT_log_mean"] = np.log(cols("cdt", range(2, 7)).mean(axis=1))
        t["WDT_log_mean"] = np.log(cols("wdt", range(2, 7)).mean(axis=1))
    return t


def norm_of(table):
    """Mean and population SD of Study 1's thresholds, over everyone in its table (criterion)."""
    return {c: (np.nanmean(table[c]), np.nanstd(table[c])) for c in ("HPT", "CPT", "MPT_log_geom")}


def score(table, norm, code_choice=False):
    """Composite pain sensitivity, the mean of the z-scores of -HPT, CPT and -MPT (Methods)."""
    sfx = "_code" if code_choice and "CPT_code" in table else ""
    z = lambda c, name: (table[c] - norm[name][0]) / norm[name][1]
    return (-z("HPT", "HPT") + z("CPT" + sfx, "CPT") - z("MPT_log_geom" + sfx, "MPT_log_geom")) / 3


def fd_measures(fds):
    """Mean, median and maximum FD and the percentage of frames above 0.15 mm."""
    return pd.DataFrame([dict(meanFD=f.mean(), medianFD=np.median(f), maxFD=f.max(),
                              perc_scrubbed=100 * (f > FD_LIMIT).mean()) for f in fds])


def exclusions(table, code_choice=False):
    """Motion and pain-threshold exclusions (Methods). Returns motion, thresholds and already-excluded flags."""
    motion = (table.meanFD > FD_LIMIT) | (table.perc_scrubbed > SCRUB_LIMIT)
    n = 0
    for c, (lo, hi) in NORMS.items():
        c = c + "_code" if code_choice and c + "_code" in table else c
        n = n + ((table[c] < lo) | (table[c] > hi)).astype(int)
    return motion.to_numpy(), (n >= 2).to_numpy(), (table.Excluded.astype(float) >= 1).to_numpy()


def authors_series(paths):
    """Regional series and FD of the authors' own preprocessing; the FD of frame 1 is 0 (connectivity.py)."""
    def one(ts, fd):
        x = pd.read_csv(io.BytesIO(fetch(REPO + ts)), sep="\t").to_numpy(float)
        f = pd.read_csv(io.BytesIO(fetch(REPO + fd)), sep="\t").to_numpy(float).ravel()
        return x, np.r_[0, f]
    got = Parallel(n_jobs=16, prefer="threads")(delayed(one)(a, b) for a, b in zip(paths["ts"], paths["fd"]))
    return [g[0] for g in got], [g[1] for g in got]


# ------------------------------------------------------------------ features and model

def regions():
    """The 123 signals in the authors' column order: the mean grey matter, then MIST parcels by module."""
    order = repo_csv("data/atlas_relabeled.tsv", sep="\t")[["index", "labels", "modules"]]
    names = repo_csv("data/atlas/MIST/Parcel_Information/MIST_122.csv", sep=";").set_index("roi")["name"]
    r = pd.DataFrame(dict(mist=np.r_[0, order["index"]], label=["mean_GM"] + order["labels"].tolist(),
                          module=["mean_GM"] + order["modules"].tolist()))
    r["name"] = ["mean grey-matter signal"] + [names[i] for i in order["index"]]
    return r


# sym_matrix_to_vec(discard_diagonal=True) reads the lower triangle row by row
PAIRS = np.tril_indices(123, k=-1)


def features(series, fds, scrub=True):
    """Partial correlations of the scrubbed, z-scored series (nilearn defaults, connectivity.py)."""
    from nilearn.connectome import ConnectivityMeasure

    x = [StandardScaler().fit_transform(s[f <= FD_LIMIT] if scrub else s) for s, f in zip(series, fds)]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return ConnectivityMeasure(kind="partial correlation", vectorize=True, discard_diagonal=True,
                                   standardize=False).fit_transform(x)


def make_model(k, l1_ratio, alpha):
    """Robust scaling, the K best features, elastic net with max_iter 100000 (Methods; model.py)."""
    return Pipeline([("scaler", RobustScaler()), ("fsel", SelectKBest(f_regression, k=k)),
                     ("model", ElasticNet(alpha=alpha, l1_ratio=l1_ratio, max_iter=100000))])


def _fold(X, y, train, test, ks, l1s, alphas):
    sc = RobustScaler().fit(X[train])
    a, b = sc.transform(X[train]), sc.transform(X[test])
    f = np.nan_to_num(f_regression(a, y[train])[0], nan=-1)
    best = np.argsort(f, kind="mergesort")[::-1]
    out = np.empty((len(ks), len(l1s), len(alphas), len(test)))
    for i, k in enumerate(ks):
        keep = np.sort(best[:k])
        p, q = np.asfortranarray(a[:, keep]), b[:, keep]
        for j, l1 in enumerate(l1s):
            for m, al in enumerate(alphas):
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    out[i, j, m] = ElasticNet(alpha=al, l1_ratio=l1, max_iter=100000).fit(p, y[train]).predict(q)
    return out


def grid_predictions(X, y, ks=K_GRID, l1s=L1_GRID, alphas=ALPHA_GRID, n_jobs=4, subset=None):
    """Leave-one-out predictions at every grid point, array (K, ratio, alpha, participant).

    The same fits as GridSearchCV over the pipeline; scaling and the feature ranking are done once per fold."""
    idx = np.arange(len(y)) if subset is None else np.asarray(subset)
    X, y = X[idx], np.asarray(y)[idx]
    r = Parallel(n_jobs=n_jobs)(delayed(_fold)(X, y, tr, te, ks, l1s, alphas)
                                for tr, te in LeaveOneOut().split(X))
    return np.concatenate(r, axis=-1)


def best_of(pred, y, ks=K_GRID, l1s=L1_GRID, alphas=ALPHA_GRID):
    mse = ((pred - np.asarray(y)) ** 2).mean(axis=-1)
    i, j, m = np.unravel_index(np.argmin(mse), mse.shape)
    return dict(k=ks[i], l1_ratio=l1s[j], alpha=alphas[m]), mse[i, j, m], mse


def loo_predict(X, y, params):
    y = np.asarray(y)
    p = np.empty(len(y))
    for tr, te in LeaveOneOut().split(X):
        p[te] = make_model(**params).fit(X[tr], y[tr]).predict(X[te])
    return p


def performance(y, p, base=None):
    y, p = np.asarray(y), np.asarray(p)
    mse = ((y - p) ** 2).mean()
    base = y.mean() if base is None else base
    return dict(MSE=mse, EV=100 * (1 - mse / ((y - base) ** 2).mean()),
                EV_sklearn=100 * explained_variance_score(y, p), r=np.corrcoef(y, p)[0, 1], MAE=np.abs(y - p).mean())


def weights(model, regs):
    """The non-zero connections of a fitted model, largest absolute weight first."""
    keep = np.flatnonzero(model["fsel"].get_support())
    c = model["model"].coef_
    a, b = PAIRS[0][keep], PAIRS[1][keep]
    w = pd.DataFrame(dict(feature=keep, a=regs.mist.to_numpy()[a], b=regs.mist.to_numpy()[b],
                          label_a=regs.label.to_numpy()[a], label_b=regs.label.to_numpy()[b], weight=c))
    w = w[w.weight != 0]
    return w.reindex(w.weight.abs().sort_values(ascending=False).index).reset_index(drop=True)


def feature_of(a, b, regs):
    """The feature that joins two MIST regions (0 is the mean grey-matter signal)."""
    pos = {m: i for i, m in enumerate(regs.mist)}
    hi, lo = max(pos[a], pos[b]), min(pos[a], pos[b])
    return hi * (hi - 1) // 2 + lo


# ------------------------------------------------------------------ tests

NEG_MSE = lambda x, y: -((x - y) ** 2).mean(-1)
NEG_MAE = lambda x, y: -np.abs(x - y).mean(-1)


def corr(x, y):
    x, y = x - x.mean(-1, keepdims=True), y - y.mean(-1, keepdims=True)
    return (x * y).sum(-1) / np.sqrt((x**2).sum(-1) * (y**2).sum(-1))


def pooled_permutation(x, y, func, rounds=10000, seed=0):
    """mlxtend's permutation_test, method "approximate", vectorised: pool both samples, shuffle, split again.

    It draws from RandomState(seed) and counts shuffles at or above the observed value, as mlxtend 0.14 does; from
    0.21 on mlxtend adds 1 to the count and the rounds, so its p is never 0. The first form is the paper's (its
    note prints p = 0.0)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rng, both = np.random.RandomState(seed), np.r_[x, y]
    m, ref, n = len(x), func(x, y), 0
    z = both.copy()
    draws = np.empty((rounds, len(both)))
    for i in range(rounds):
        rng.shuffle(z)
        draws[i] = z
    d = func(draws[:, :m], draws[:, m:])
    return float(((d > ref) | np.isclose(d, ref, rtol=1e-12, atol=0)).mean())


def pairing_permutation(x, y, func, rounds=10000, seed=0):
    """The variant that shuffles only which observed value goes with which prediction."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    rng = np.random.default_rng(seed)
    d = func(np.stack([rng.permutation(x) for _ in range(rounds)]), y)
    return float((d >= func(x, y)).mean())


def r2_permutation(v, p, rounds=10000, seed=0):
    """R2 of a linear model of the prediction on one variable, its permutation p and its parametric p."""
    v, p = np.asarray(v, float), np.asarray(p, float)
    ok = np.isfinite(v) & np.isfinite(p)
    v, p = v[ok], p[ok]
    if ok.sum() < 4 or np.std(v) == 0:
        return dict(n=int(ok.sum()), R2=np.nan, p_perm=np.nan, p_param=np.nan)
    rng = np.random.default_rng(seed)
    r2 = corr(v, p) ** 2
    d = corr(np.stack([rng.permutation(p) for _ in range(rounds)]), v[None]) ** 2
    return dict(n=int(ok.sum()), R2=r2, p_perm=(d >= r2 - 1e-12).mean(), p_param=stats.pearsonr(v, p)[1])
E
cat > $TMPDIR/t1.py <<'E'
import sys,time;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,pandas as pd,rpn
fl=rpn.file_lists(); print({k:(len(v['ts']),len(v['fd'])) for k,v in fl.items()})
T={s:rpn.load_table(s) for s in fl}; print({k:v.shape for k,v in T.items()})
norm=rpn.norm_of(T['bochum']);print(norm)
regs=rpn.regions();S={}
t0=time.time()
for s in fl:
    ts,fd=rpn.authors_series(fl[s]); t=pd.concat([T[s].reset_index(drop=True),rpn.fd_measures(fd)],axis=1)
    t['y']=rpn.score(t,norm);t['yc']=rpn.score(t,norm,True)
    m,q,e=rpn.exclusions(t); keep=~(m|q|e); print(s,len(t),'motion',m.sum(),'qst',q.sum(),'pre',e.sum(),'keep',keep.sum(), t.meanFD[keep].mean(), t.perc_scrubbed[keep].mean(), t.y[keep].min(),t.y[keep].max(),np.ptp(np.nanpercentile(t.y[keep],[5,95])),'code',t.yc[keep].min(),t.yc[keep].max(),np.ptp(np.nanpercentile(t.yc[keep],[5,95])), [x.shape for x in ts[:2]])
    m,q,e=rpn.exclusions(t,True); print(' code choice',m.sum(),q.sum(),(~(m|q|e)).sum())
    X=rpn.features([ts[i] for i in np.flatnonzero(keep)],[fd[i] for i in np.flatnonzero(keep)]); S[s]=(t,keep,X,ts,fd)
print('orig score diff',np.abs(T['bochum'].mean_QST_pain_sensitivity-S['bochum'][0].y).max(), time.time()-t0)
import pickle,os;pickle.dump(S,open(os.environ['TMPDIR']+'/S.pkl','wb'))
t,keep,X,_,_=S['bochum'];y=t.y[keep].to_numpy()
p=rpn.loo_predict(X,y,rpn.PAPER_PARAMS);print(rpn.performance(y,p))
M=rpn.make_model(**rpn.PAPER_PARAMS).fit(X,y);print(rpn.weights(M,regs))
for s in('essen','szeged'):
    t,keep,X2,_,_=S[s]
    for c in('y','yc'):
        yy=t[c][keep].to_numpy();ok=np.isfinite(yy);print(s,c,rpn.performance(yy[ok],M.predict(X2)[ok]))
        yy=yy-yy[ok].mean();print('  centred',rpn.performance(yy[ok],M.predict(X2)[ok]))
from threadpoolctl import threadpool_limits
t0=time.time();P=rpn.grid_predictions(X,y);print(rpn.best_of(P,y)[:2],time.time()-t0)
E
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
Exit code 1
Thu Dec 31 06:36:04 UTC 2026
{'bochum': (41, 41), 'essen': (49, 49), 'szeged': (29, 29)}
{'bochum': (41, 59), 'essen': (49, 85), 'szeged': (29, 82)}
{'HPT': (np.float64(44.21297297297297), np.float64(2.761624927920659)), 'CPT': (np.float64(14.353846153846153), np.float64(7.497589566631712)), 'MPT_log_geom': (np.float64(3.6176950923840216), np.float64(0.7908397933084089))}
bochum 41 motion 5 qst 0 pre 2 keep 35 0.07773565173419941 6.9 -1.4711868525183365 1.5473204898404418 2.6227754531433245 code -1.4711868525183365 1.5473204898404418 2.6227754531433245 [(200, 123), (200, 123)]
 code choice 5 0 35
essen 49 motion 8 qst 4 pre 1 keep 37 0.07159404971622106 5.9552656104380235 -1.7857372605022466 1.569037704955227 2.210439085862914 code -1.8222568347165253 1.569037704955227 2.3002536656789063 [(290, 123), (290, 123)]
 code choice 8 4 37
szeged 29 motion 5 qst 2 pre 0 keep 22 0.07924553595225377 7.992424242424241 -1.8087076916572649 0.5132166502891077 1.5938904680477972 code -1.9547859885143783 0.5570401393462414 1.475643823609247 [(190, 123), (198, 123)]
 code choice 5 2 22
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 13, in <module>
    X=rpn.features([ts[i] for i in np.flatnonzero(keep)],[fd[i] for i in np.flatnonzero(keep)]); S[s]=(t,keep,X,ts,fd)
  File "entries/spisak-2020/rpn.py", line 163, in features
    x = [StandardScaler().fit_transform(s[f <= FD_LIMIT] if scrub else s) for s, f in zip(series, fds)]
                                        ~^^^^^^^^^^^^^^^
IndexError: boolean index did not match indexed array along axis 0; size of axis is 198 but size of corresponding boolean axis is 240
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,pandas as pd,rpn
fl=rpn.file_lists();t=rpn.load_table('szeged');ts,fd=rpn.authors_series(fl['szeged'])
r=pd.concat([t[['ID','Excluded','CPT','HPT','MPT_log_geom']],rpn.fd_measures(fd)],axis=1)
r['n_ts']=[len(x) for x in ts];r['n_fd']=[len(f) for f in fd];r['n_low']=[(f<=.15).sum() for f in fd];r['n_low1']=[(f[1:]<=.15).sum() for f in fd]
r['twice']=[len(x)-(np.flatnonzero(f>.15)<len(x)).sum() for x,f in zip(ts,fd)]
r['code%']=100-100*r.twice/r.n_fd
print(r.round(3).to_string())
c=rpn.repo_csv('res/szeged_sample_excl.csv');print(c[['ID','perc_scrubbed','meanFD','mean_QST_pain_sensitivity','prediction']])
b=rpn.repo_csv('res/bochum_sample_excl.csv');print(b[['ID','perc_scrubbed','meanFD','mean_QST_pain_sensitivity','prediction']].describe())
E
$TMPDIR/v/bin/python $TMPDIR/t2.py
```

```
ID  Excluded    CPT    HPT  MPT_log_geom  meanFD  medianFD  maxFD  perc_scrubbed  n_ts  n_fd  n_low  n_low1  twice   code%
0    1         0  -5.80  44.86         4.228   0.154     0.124  0.927         33.750   190   240    159     158    129  46.250
1    2         0   5.66  47.36         4.991   0.138     0.108  1.443         29.583   198   240    169     168    143  40.417
2    3         0  -0.18  43.14         4.159   0.068     0.062  0.859          0.833   238   240    238     237    236   1.667
3    4         0  11.64  46.34         4.436   0.070     0.064  0.705          2.500   238   240    234     233    232   3.333
4    5         0  24.86  43.84         4.228   0.053     0.047  0.499          0.833   238   240    238     237    236   1.667
5    6         0  16.66  41.48         4.228   0.118     0.059  1.618         15.000   215   240    204     203    179  25.417
6    7         0  11.40  47.20         3.604   0.052     0.040  0.514          2.917   235   240    233     232    228   5.000
7    8         0   4.78  41.76         3.812   0.078     0.062  0.585          8.333   230   240    220     219    210  12.500
8    9         0  -1.30  48.30         5.892   0.177     0.116  1.820         38.750   175   240    147     146     97  59.583
9   10         0   1.34  47.62         4.367   0.083     0.065  0.961          5.417   229   240    227     226    216  10.000
10  11         0  -9.28  50.20         4.505   0.057     0.051  0.224          0.833   238   240    238     237    236   1.667
11  12         0  18.80  46.94         3.951   0.114     0.068  0.604         20.833   205   240    190     189    162  32.500
12  13         0   4.10  47.48         5.892   0.130     0.113  0.437         29.167   215   240    170     169    150  37.500
13  14         0   3.82  46.14         2.981   0.086     0.069  0.655          8.750   232   240    219     218    211  12.083
14  15         0  14.72  45.80         5.268   0.095     0.065  1.146         12.500   222   240   
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/rpn.py';s=open(p).read()
s=s.replace('''def fd_measures(fds):
    """Mean, median and maximum FD and the percentage of frames above 0.15 mm."""
    return pd.DataFrame([dict(meanFD=f.mean(), medianFD=np.median(f), maxFD=f.max(),
                              perc_scrubbed=100 * (f > FD_LIMIT).mean()) for f in fds])
''','''def fd_measures(fds, series=None):
    """Mean, median and maximum FD and the percentage of frames above 0.15 mm.

    With `series`, the percentage is the share of FD frames absent from the scrubbed series, as load_timeseries
    in connectivity.py counts it. The two differ only for Study 3, whose deposited series are already shorter
    than their FD."""
    t = pd.DataFrame([dict(meanFD=f.mean(), medianFD=np.median(f), maxFD=f.max(),
                           perc_scrubbed=100 * (f > FD_LIMIT).mean()) for f in fds])
    if series is not None:
        t["perc_scrubbed"] = [100 - 100 * len(drop_frames(s, f)) / len(f) for s, f in zip(series, fds)]
    return t


def drop_frames(series, fd):
    """Drop the frames with FD above 0.15 mm, by position (scrub in connectivity.py).

    The old numpy the authors used ignored positions beyond the end of a shorter series, and so does this."""
    out = np.flatnonzero(fd > FD_LIMIT)
    return np.delete(series, out[out < len(series)], axis=0)
''')
s=s.replace("x = [StandardScaler().fit_transform(s[f <= FD_LIMIT] if scrub else s) for","x = [StandardScaler().fit_transform(drop_frames(s, f) if scrub else s) for")
open(p,'w').write(s)
p='$TMPDIR/t1.py'
E
cd $TMPDIR; sed -i 's/rpn.fd_measures(fd)\]/rpn.fd_measures(fd,ts)]/; s/^    X=rpn.features/    print(np.array(ts[0]).shape)\n    X=rpn.features/' t1.py; cd - >/dev/null; $TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
Exit code 1
{'bochum': (41, 41), 'essen': (49, 49), 'szeged': (29, 29)}
{'bochum': (41, 59), 'essen': (49, 85), 'szeged': (29, 82)}
{'HPT': (np.float64(44.21297297297297), np.float64(2.761624927920659)), 'CPT': (np.float64(14.353846153846153), np.float64(7.497589566631712)), 'MPT_log_geom': (np.float64(3.6176950923840216), np.float64(0.7908397933084089))}
bochum 41 motion 5 qst 0 pre 2 keep 35 0.07773565173419941 6.9 -1.4711868525183365 1.5473204898404418 2.6227754531433245 code -1.4711868525183365 1.5473204898404418 2.6227754531433245 [(200, 123), (200, 123)]
 code choice 5 0 35
(200, 123)
essen 49 motion 8 qst 4 pre 1 keep 37 0.07159404971622106 5.9552656104380235 -1.7857372605022466 1.569037704955227 2.210439085862914 code -1.8222568347165253 1.569037704955227 2.3002536656789063 [(290, 123), (290, 123)]
 code choice 8 4 37
(290, 123)
szeged 29 motion 8 qst 2 pre 0 keep 19 0.07163150606203945 7.938596491228069 -1.3055675526468205 0.5132166502891077 1.3520752743063325 code -1.202931431450281 0.5570401393462414 1.4250762913952335 [(190, 123), (198, 123)]
 code choice 8 2 19
(190, 123)
orig score diff 0.020361542904661745 1.9241769313812256
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 18, in <module>
    p=rpn.loo_predict(X,y,rpn.PAPER_PARAMS);print(rpn.performance(y,p))
  File "entries/spisak-2020/rpn.py", line 229, in loo_predict
    p[te] = make_model(**params).fit(X[tr], y[tr]).predict(X[te])
            ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t3.py <<'E'
import sys;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,pandas as pd,rpn
t=rpn.load_table('bochum');n=rpn.norm_of(t)
c=['ID','Excluded','exclusion_crit','CPT','HPT','MPT_log_geom','mean_QST_pain_sensitivity','Male','day_menses','Glx_mean','GABA_mean','t50']
print(t[c][t[['CPT','HPT','MPT_log_geom']].isna().any(axis=1)|(t.Excluded>0)]); print(t[c].isna().sum())
s1={k:(t[k].mean(),t[k].std()) for k in n}
for nm,N in(('ddof0',n),('ddof1',s1)):
    z=pd.DataFrame({'h':-(t.HPT-N['HPT'][0])/N['HPT'][1],'c':(t.CPT-N['CPT'][0])/N['CPT'][1],'m':-(t.MPT_log_geom-N['MPT_log_geom'][0])/N['MPT_log_geom'][1]})
    print(nm,(z.mean(axis=1,skipna=False)-t.mean_QST_pain_sensitivity).abs().max(),(z.mean(axis=1)-t.mean_QST_pain_sensitivity).abs().max(),(z.fillna(0).mean(axis=1)-t.mean_QST_pain_sensitivity).abs().max())
print(t[['CPT','HPT','MPT_log_geom','mean_QST_pain_sensitivity']].dropna(how='all').to_string())
E
$TMPDIR/v/bin/python $TMPDIR/t3.py
```

```
ID  Excluded exclusion_crit  ...  Glx_mean  GABA_mean    t50
6   10         1   orig_exclude  ...       NaN        NaN    NaN
10  14         1   orig_exclude  ...       NaN        NaN    NaN
28  34         0                 ... -0.839680  -0.247154  45.10
29  35         0                 ...  0.096481   0.402809  45.94

[4 rows x 12 columns]
ID                            0
Excluded                      0
exclusion_crit                0
CPT                           2
HPT                           4
MPT_log_geom                  2
mean_QST_pain_sensitivity     2
Male                          2
day_menses                   29
Glx_mean                      2
GABA_mean                     2
t50                           2
dtype: int64
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/rpn.py';s=open(p).read()
s=s.replace('''    """Composite pain sensitivity, the mean of the z-scores of -HPT, CPT and -MPT (Methods)."""''','''    """Composite pain sensitivity, the mean of the z-scores of -HPT, CPT and -MPT (Methods).

    Two Study 1 participants (34 and 35) have no HPT; their score is the mean of the other two z-scores, as in the
    authors' own score column (mean_QST_pain_sensitivity)."""''')
s=s.replace('''    return (-z("HPT", "HPT") + z("CPT" + sfx, "CPT") - z("MPT_log_geom" + sfx, "MPT_log_geom")) / 3
''','''    parts = [-z("HPT", "HPT"), z("CPT" + sfx, "CPT"), -z("MPT_log_geom" + sfx, "MPT_log_geom")]
    return pd.concat(parts, axis=1).mean(axis=1)
''')
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/t1.py | tail -62
```

```
{'bochum': (41, 41), 'essen': (49, 49), 'szeged': (29, 29)}
{'bochum': (41, 59), 'essen': (49, 85), 'szeged': (29, 82)}
{'HPT': (np.float64(44.21297297297297), np.float64(2.761624927920659)), 'CPT': (np.float64(14.353846153846153), np.float64(7.497589566631712)), 'MPT_log_geom': (np.float64(3.6176950923840216), np.float64(0.7908397933084089))}
bochum 41 motion 5 qst 0 pre 2 keep 35 0.07773565173419941 6.9 -1.4711868525183365 1.5473204898404418 2.604690594346023 code -1.4711868525183365 1.5473204898404418 2.604690594346023 [(200, 123), (200, 123)]
 code choice 5 0 35
(200, 123)
essen 49 motion 8 qst 4 pre 1 keep 37 0.07159404971622106 5.9552656104380235 -1.7857372605022466 1.569037704955227 2.210439085862914 code -1.8222568347165253 1.569037704955227 2.3002536656789063 [(290, 123), (290, 123)]
 code choice 8 4 37
(290, 123)
szeged 29 motion 8 qst 2 pre 0 keep 19 0.07163150606203945 7.938596491228069 -1.3055675526468205 0.5132166502891077 1.3520752743063325 code -1.202931431450281 0.5570401393462414 1.4250762913952335 [(190, 123), (198, 123)]
 code choice 8 2 19
(190, 123)
orig score diff 0.020361542904661745 2.0361745357513428
{'MSE': np.float64(0.32448856769595236), 'EV': np.float64(39.203859315485204), 'EV_sklearn': 39.25447553653834, 'r': np.float64(0.6270667958773407), 'MAE': np.float64(0.4161132168617231)}
    feature    a    b     label_a      label_b    weight
0      4553  119   25     STgyr_p        PUT_p  0.274471
1      1005   75   48          FP         CER5  0.248825
2      4852   28    9    PSMcor_p       CER6_p -0.203829
3      3586   93   62    MOTnet_l   R_CERCR2_a  0.151456
4      6523   51   67   MVISnet_p     MOTnet_m -0.103860
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/spisak-2020/preproc.py <<'E'
"""From the raw images of ds002608 to regional time series, after the Methods of Spisak et al. (2020).

The paper used FSL (bet, fast, flirt BBR, mcflirt), AFNI (despike, bandpass) and ANTs. FSL and AFNI cannot be pinned
in a Python lock file, so each of their steps is replaced by a Python equivalent, named in the function that does it.
"Methods" is the paper's section fMRI preprocessing; "PUMI" is the authors' library, spisakt/PUMI at commit bea2969,
followed where the Methods are silent (thresholds of the tissue masks, order of the steps).
"""

import gzip
import io
import json
import urllib.request

import nibabel as nib
import numpy as np
from scipy import linalg, ndimage, optimize

from rpn import REPO, fetch

DATASET, TAG = "ds002608", "1.0.2"  # doi:10.18112/openneuro.ds002608.v1.0.2
TR = 2.5  # s (Table 4 and the image headers)
BAND = (0.008, 0.08)  # Hz (Methods)
N_COMPCOR = 6  # Methods; the code takes 5, a variant
SLOPE_MM = 2.0  # mm on either side of the white-matter surface, FLIRT's BBR default


def list_files():
    """Files of the pinned snapshot: name, size, id and versioned address."""
    q = f'{{ snapshot(datasetId: "{DATASET}", tag: "{TAG}") {{ files(recursive: true) {{ filename size annexed id urls }} }} }}'
    req = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                 {"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return {f["filename"]: f for f in json.load(r)["data"]["snapshot"]["files"]}


def open_nifti(url):
    """A NIfTI image read into memory, in the closest canonical (RAS) orientation."""
    b = fetch(url)
    b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b
    return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(b))


def standard_images():
    """The MNI152 template, brain, ventricle mask and MIST parcellation kept in the authors' repository."""
    p = dict(head="data/standard/MNI152_T1_2mm.nii.gz", brain="data/standard/MNI152_T1_2mm_brain.nii.gz",
             ventricles="data/standard/MNI152_T1_2mm_VentricleMask.nii.gz",
             atlas="data/atlas/MIST/Parcellations/MIST_122.nii.gz")
    return {k: open_nifti(REPO + v) for k, v in p.items()}


# ------------------------------------------------------------------ geometry

def to_ants(data, affine):
    """An ANTs image (which counts in LPS) from an array and a RAS affine."""
    import ants

    a = np.diag([-1, -1, 1, 1]) @ affine
    sp = np.linalg.norm(a[:3, :3], axis=0)
    return ants.from_numpy(np.ascontiguousarray(data, np.float32), origin=a[:3, 3].tolist(), spacing=sp.tolist(),
                           direction=a[:3, :3] / sp)


def points(affine, ijk):
    return ijk @ affine[:3, :3].T + affine[:3, 3]


def grid(shape):
    return np.stack(np.meshgrid(*map(np.arange, shape), indexing="ij"), -1).reshape(-1, 3).astype(float)


def rigid(p, centre):
    """Matrix of a rigid motion: rotations p[:3] (rad) about `centre`, then translations p[3:] (mm)."""
    (sx, sy, sz), (cx, cy, cz) = np.sin(p[:3]), np.cos(p[:3])
    r = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, -sy], [0, 1, 0], [sy, 0, cy]])
         @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = r, centre + p[3:] - r @ centre
    return m


# ------------------------------------------------------------------ anatomical image

def anatomical(t1, std):
    """Brain extraction, tissue segmentation and registration to MNI152.

    In place of bet, the template's brain mask is carried to the T1 by a first ANTs registration of the whole heads.
    In place of fast, ANTs Atropos with three k-means classes and a Markov prior on the N4-corrected brain.
    The registration (rigid, affine, SyN) is ANTs as in the paper, at 2 mm where the paper used the 1 mm template."""
    import ants

    ref = {k: to_ants(v.get_fdata(dtype=np.float32), v.affine) for k, v in std.items()}
    img = to_ants(t1.get_fdata(dtype=np.float32), t1.affine)
    n4 = ants.n4_bias_field_correction(img, shrink_factor=4)
    low = ants.resample_image(n4, (2, 2, 2), use_voxels=False, interp_type=0)
    first = ants.registration(ref["head"], low, "SyN", random_seed=1, reg_iterations=(40, 20, 0))
    mask = ants.apply_transforms(img, ants.threshold_image(ref["brain"], 1, None), first["invtransforms"],
                                 interpolator="nearestNeighbor")
    mask = ants.iMath(ants.iMath(mask, "MC", 2), "FillHoles")
    mask = ants.threshold_image(mask, 0.5, None)
    n4 = ants.n4_bias_field_correction(img, mask=mask, shrink_factor=4)
    seg = ants.atropos(a=n4 * mask, x=mask, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]")
    order = np.argsort([(n4.numpy() * p.numpy()).sum() / p.numpy().sum() for p in seg["probabilityimages"]])
    csf, gm, wm = (seg["probabilityimages"][i].numpy() for i in order)
    brain_low = ants.resample_image(n4 * mask, (2, 2, 2), use_voxels=False, interp_type=0)
    reg = ants.registration(ref["brain"], brain_low, "SyNCC" if False else "SyN", random_seed=1,
                            reg_iterations=(100, 50, 30), syn_metric="CC", syn_sampling=4)
    back = lambda im: ants.apply_transforms(img, im, reg["invtransforms"], interpolator="nearestNeighbor").numpy()
    m, w = ref["brain"].numpy(), reg["warpedmovout"].numpy()
    both = (m > 0) | (w > 0)
    return dict(affine=t1.affine, brain=(n4 * mask).numpy(), mask=mask.numpy() > 0, csf=csf, gm=gm, wm=wm,
                atlas=np.rint(back(ref["atlas"])).astype(np.int16), ventricles=back(ref["ventricles"]) > 0.5,
                mni_r=np.corrcoef(m[both], w[both])[0, 1])


# ------------------------------------------------------------------ functional series

def realign(data, affine, iters=12):
    """Six-parameter realignment to the middle volume, in place of mcflirt.

    Gauss-Newton least squares on in-brain voxels with one intensity factor, cubic-spline interpolation. Returns
    the resampled series and the parameters: rotations (rad) about the centre of the grid, translations (mm)."""
    nt, shape = data.shape[3], data.shape[:3]
    ref = data[..., nt // 2].astype(np.float32)
    ijk = grid(shape)
    inv = np.linalg.inv(affine)
    centre = points(affine, (np.array(shape) - 1) / 2)
    smooth = ndimage.gaussian_filter(ref, 1)
    inside = ndimage.binary_dilation(smooth > 0.3 * np.percentile(smooth, 98))
    edge = np.zeros(shape, bool)
    edge[2:-2, 2:-2, 1:-1] = True
    use = np.flatnonzero((inside & edge).ravel())
    xyz = points(affine, ijk[use])
    g = np.stack(np.gradient(ndimage.spline_filter(ref, 3, output=np.float32) * 0 + ref), -1).reshape(-1, 3)[use]
    g = g @ inv[:3, :3]  # per mm
    eps, base = 1e-4, rigid(np.zeros(6), centre)
    jac = []
    for k in range(6):
        p = np.zeros(6)
        p[k] = eps
        jac.append((g * ((points(rigid(p, centre), xyz) - points(base, xyz)) / eps)).sum(1))
    r0 = ref.ravel()[use]
    J = np.column_stack(jac + [r0])
    solve = np.linalg.pinv(J)
    pars, out = np.zeros((nt, 6)), np.empty_like(data, dtype=np.float32)
    last = np.zeros(6)

    def sample(coef, m, pts):
        return ndimage.map_coordinates(coef, points(inv @ m, pts).T, order=3, prefilter=False, mode="nearest")

    all_xyz = points(affine, ijk)
    for run in (range(nt // 2, nt), range(nt // 2 - 1, -1, -1)):
        last = np.zeros(6)
        for t in run:
            coef = ndimage.spline_filter(data[..., t].astype(np.float64), 3, mode="nearest").astype(np.float32)
            m, scale = rigid(last, centre), 1.0
            for _ in range(iters):
                d = solve @ (sample(coef, m, xyz) * scale - r0)
                m = m @ np.linalg.inv(rigid(d[:6], centre))
                scale *= 1 - d[6]
                if np.abs(d[:3]).max() < 1e-5 and np.abs(d[3:6]).max() < 1e-3:
                    break
            r = m[:3, :3]
            last = np.r_[np.arctan2(r[1, 2], r[2, 2]), np.arcsin(-r[0, 2]), np.arctan2(r[0, 1], r[0, 0]),
                         m[:3, 3] - centre + r @ centre]
            pars[t] = last
            out[..., t] = sample(coef, m, all_xyz).reshape(shape)
    return out, pars


def power_fd(pars):
    """Framewise displacement (Power), rotations on a 50 mm sphere; 0 for the first frame."""
    d = np.abs(np.diff(pars, axis=0))
    return np.r_[0, 50 * d[:, :3].sum(1) + d[:, 3:].sum(1)]


def despike(x, c1=2.5, c2=4.0, iters=8):
    """AFNI 3dDespike's default method on (frames, voxels).

    An L1 fit (here by reweighted least squares) of a quadratic and NT/30 sine and cosine pairs; residuals beyond c1
    robust SDs are squeezed towards c2."""
    n = len(x)
    t = np.arange(n) / n
    k = np.arange(1, n // 30 + 1)[:, None]
    b = np.vstack([np.ones(n), t - 0.5, (t - 0.5) ** 2, np.sin(2 * np.pi * k * t), np.cos(2 * np.pi * k * t)]).T
    b = np.linalg.qr(b)[0].astype(np.float32)
    out = np.empty_like(x)
    for s in range(0, x.shape[1], 4000):
        y = x[:, s:s + 4000]
        r = y - b @ (b.T @ y)
        for _ in range(iters):
            w = 1 / np.maximum(np.abs(r), 0.05 * np.abs(r).mean(0) + 1e-6)
            a = np.einsum("ti,tv,tj->vij", b, w, b, optimize=True)
            beta = np.linalg.solve(a, np.einsum("ti,tv->vi", b, w * y)[..., None])[..., 0]
            r = y - b @ beta.T
        sd = np.sqrt(np.pi / 2) * np.median(np.abs(r - np.median(r, 0)), 0) + 1e-6
        z = r / sd
        q = np.where(np.abs(z) > c1, np.sign(z) * (c1 + (c2 - c1) * np.tanh((np.abs(z) - c1) / (c2 - c1))), z)
        out[:, s:s + 4000] = y - r + q * sd
    return out


def coregister(mean_func, faff, an):
    """Rigid registration of the EPI to the T1: ANTs mutual information, then boundary-based refinement.

    The second step is the cost of FLIRT's BBR, written here: the contrast across the white-matter surface. Returns
    the matrix from functional to anatomical world coordinates (RAS), and the cost before and after."""
    import ants

    taff = an["affine"]
    f, a = to_ants(mean_func, faff), to_ants(an["brain"], taff)
    reg = ants.registration(a, f, "Rigid", random_seed=1, aff_metric="mattes")
    # the affine file maps fixed points to moving points, in LPS
    tx = ants.read_transform(reg["fwdtransforms"][0])
    corners = np.array([[0, 0, 0], [50, 0, 0], [0, 50, 0], [0, 0, 50.0]])
    lps = np.array([-1, -1, 1])
    moved = np.array([tx.apply_to_point((c * lps).tolist()) for c in corners]) * lps
    a2f = np.eye(4)
    a2f[:3, :3], a2f[:3, 3] = (moved[1:] - moved[0]).T / 50, moved[0]

    wm = an["wm"] > 0.5
    sm = ndimage.gaussian_filter(an["wm"].astype(np.float32), 1)
    edge = np.argwhere(wm & ~ndimage.binary_erosion(wm))
    normal = np.stack([ndimage.map_coordinates(np.gradient(sm, axis=i), edge.T, order=0) for i in range(3)], 1)
    normal = normal @ np.linalg.inv(taff[:3, :3])
    size = np.linalg.norm(normal, axis=1)
    edge, normal = edge[size > 0.05][::5], (normal / np.maximum(size, 1e-9)[:, None])[size > 0.05][::5]
    p = points(taff, edge.astype(float))
    inner, outer = p + SLOPE_MM * normal, p - SLOPE_MM * normal
    img, finv, centre = mean_func.astype(np.float32), np.linalg.inv(faff), p.mean(0)

    def cost(q):
        m = finv @ a2f @ rigid(np.r_[np.deg2rad(q[:3]), q[3:]], centre)
        w = ndimage.map_coordinates(img, points(m, inner).T, order=1, cval=np.nan)
        g = ndimage.map_coordinates(img, points(m, outer).T, order=1, cval=np.nan)
        c = 1 + np.tanh(-0.5 * 100 * (g - w) / (0.5 * (g + w) + 1e-3))
        return np.nanmean(c)

    start = cost(np.zeros(6))
    fit = optimize.minimize(cost, np.zeros(6), method="Powell", options=dict(xtol=0.01, ftol=1e-5, maxiter=20),
                            bounds=[(-6, 6)] * 6)
    m = a2f @ rigid(np.r_[np.deg2rad(fit.x[:3]), fit.x[3:]], centre)
    return np.linalg.inv(m), start, fit.fun, fit.x


def noise_components(x, n):
    """Anatomical CompCor: principal components of the detrended, standardised noise voxels."""
    t = np.linspace(-1, 1, len(x))
    b = np.linalg.qr(np.column_stack([np.ones(len(x)), t]))[0]
    x = x - b @ (b.T @ x)
    sd = x.std(0)
    x = x[:, sd > 1e-3] / sd[sd > 1e-3]
    return linalg.svd(x, full_matrices=False)[0][:, :n]


def friston24(p):
    """Motion, its derivatives and the squares of both (Methods)."""
    d = np.vstack([np.zeros(6), np.diff(p, axis=0)])
    return np.column_stack([p, p**2, d, d**2])


def clean(y, confounds):
    """One general linear model with the confounds and a linear trend, then the 0.008 to 0.08 Hz band.

    The band-pass follows AFNI 3dBandpass: quadratic detrending, then Fourier coefficients outside the band to 0."""
    n = len(y)
    t = np.linspace(-1, 1, n)
    c = (confounds - confounds.mean(0)) / confounds.std(0)
    for d in (np.column_stack([np.ones(n), t, c]), np.column_stack([np.ones(n), t, t**2])):
        q = linalg.orth(d)
        y = y - q @ (q.T @ y)
    f = np.fft.rfftfreq(n, TR)
    s = np.fft.rfft(y, axis=0)
    s[(f < BAND[0]) | (f > BAND[1])] = 0
    return np.fft.irfft(s, n, axis=0)


def subject(func_url, anat_url, std, order, keep_images=False):
    """The 123 cleaned signals of one participant (mean grey matter, then the parcels in `order`), its FD and checks."""
    f = open_nifti(func_url)
    raw = np.asarray(f.dataobj, dtype=np.float32)
    faff, shape = f.affine, raw.shape[:3]
    info = dict(shape=raw.shape, zooms=tuple(float(z) for z in f.header.get_zooms()))
    mc, pars = realign(raw, faff)
    del raw, f
    mean = mc.mean(-1)
    t1 = open_nifti(anat_url)
    info.update(t1_shape=t1.shape, t1_zooms=tuple(float(z) for z in t1.header.get_zooms()[:3]))
    an = anatomical(t1, std)
    f2a, c0, c1, shift = coregister(mean, faff, an)

    # masks to the functional grid by nearest neighbour; thresholds and morphology as in PUMI (Func2Anat.py,
    # Compcor.py): GM 0.1, WM 0.5 eroded in functional space, ventricle CSF 0.8 eroded and dilated
    where = np.rint(points(np.linalg.inv(an["affine"]) @ f2a @ faff, grid(shape))).astype(int)
    ok = ((where >= 0) & (where < an["mask"].shape)).all(1)

    def pull(vol):
        o = np.zeros(len(where), vol.dtype)
        o[ok] = vol[tuple(where[ok].T)]
        return o.reshape(shape)

    cube = np.ones((3, 3, 3))
    vent = ndimage.binary_dilation(ndimage.binary_erosion(an["csf"] * an["ventricles"] > 0.8, cube), cube)
    gm, wm = pull(an["gm"] > 0.1), ndimage.binary_erosion(pull(an["wm"] > 0.5), cube)
    noise = wm | pull(vent)
    atlas = np.where(gm, pull(an["atlas"]), 0)
    brain = (gm | noise) & (mc.std(-1) > 1e-3)
    x = despike(mc[brain].T)
    comps = noise_components(x[:, noise[brain]], N_COMPCOR)
    lab, g = atlas[brain], gm[brain]
    size = np.array([(lab == r).sum() for r in order])
    # every later step is linear, so the regional means are taken first
    y = np.column_stack([x[:, g].mean(1)] + [x[:, lab == r].mean(1) if n else np.zeros(len(x)) for r, n in zip(order, size)])
    fr = friston24(pars)
    info.update(mni_r=an["mni_r"], bbr_start=c0, bbr_end=c1, bbr_shift=shift, gm_voxels=int(gm.sum()), noise_voxels=int(noise.sum()),
                empty=int((size == 0).sum()), smallest=int(size.min()), brain_ml=float(an["mask"].sum() * abs(np.linalg.det(an["affine"][:3, :3])) / 1000),
                gm_wm_epi=float(mean[gm & ~noise].mean() / mean[wm].mean()))
    out = dict(series=clean(y, np.column_stack([comps, fr])), series5=clean(y, np.column_stack([comps[:, :5], fr])),
               fd=power_fd(pars), pars=pars, sizes=size, info=info)
    if keep_images:
        out["images"] = dict(mean=mean, atlas=atlas, gm=gm, noise=noise, an=an, f2a=f2a, faff=faff)
    return out
E
cat > $TMPDIR/p1.py <<'E'
import sys,time,os,pickle;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp,resource
from threadpoolctl import threadpool_limits
s=sys.argv[1];t=time.time()
def lap(m):
    global t;print(s,m,round(time.time()-t,1),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,flush=True);t=time.time()
F=pp.list_files();lap('list')
fu=F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0];au=F[f'sub-{s}/anat/sub-{s}_T1w.nii']['urls'][0]
f=pp.open_nifti(fu);lap('dl func');print(f.shape,f.header.get_zooms(),f.affine.round(2).tolist())
raw=np.asarray(f.dataobj,dtype=np.float32);mc,p=pp.realign(raw,f.affine);lap('realign')
fd=pp.power_fd(p)
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0]
print('FD mine',fd.mean(),(fd>.15).mean(),'theirs',a.mean(),(a>.15).mean(),'r',np.corrcoef(fd,a)[0,1])
m=mc.reshape(-1,200);b=m.mean(1)>m.mean();x=pp.despike(m[b].T);lap(f'despike {b.sum()}');print((np.abs(x-m[b].T)>1e-2).mean())
E
export OMP_NUM_THREADS=1 ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1
for s in 004 005 020; do $TMPDIR/v/bin/python $TMPDIR/p1.py $s > $TMPDIR/p1_$s.log 2>&1 & done; wait; cat $TMPDIR/p1_*.log
```

```
004 list 0.2 169
004 dl func 1.4 772
(80, 80, 40, 200) (np.float32(3.0), np.float32(3.0), np.float32(3.3002605), np.float32(2.5)) [[3.0, -0.07, 0.11, -116.12], [0.05, 2.97, 0.47, -121.63], [-0.11, -0.43, 3.26, 0.43], [0.0, 0.0, 0.0, 1.0]]
004 realign 50.7 1016
FD mine 0.12454351559274944 0.265 theirs 0.09206306708949999 0.09 r 0.8949769984000543
004 despike 52714 3.0 1312
0.047800584285009676
005 list 0.2 169
005 dl func 1.5 772
(80, 80, 40, 200) (np.float32(3.0), np.float32(3.0), np.float32(3.299985), np.float32(2.5)) [[2.99, -0.05, 0.2, -118.36], [0.02, 2.95, 0.6, -114.73], [-0.18, -0.54, 3.24, 15.22], [0.0, 0.0, 0.0, 1.0]]
005 realign 54.0 1018
FD mine 0.19628338848358837 0.495 theirs 0.14122692932199998 0.36 r 0.9663279277875471
005 despike 56517 3.2 1319
0.0523829998053683
020 list 0.3 169
020 dl func 1.3 772
(80, 80, 40, 200) (np.float32(3.0), np.float32(3.0), np.float32(3.2999458), np.float32(2.5)) [[2.98, 0.08, 0.38, -125.73], [-0.15, 2.94, 0.65, -116.55], [-0.32, -0.6, 3.21, 23.09], [0.0, 0.0, 0.0, 1.0]]
020 realign 37.2 1016
FD mine 0.15336533578395264 0.425 theirs 0.11192917537659998 0.26 r 0.9528737977550951
020 despike 54183 3.1 1314
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p2.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
from scipy import ndimage
s=sys.argv[1]
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);raw=np.asarray(f.dataobj,dtype=np.float32)[...,60:140]
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0][61:140]
z=np.array(f.header.get_zooms()[:3])
print(s,'theirs',a.mean().round(4))
for sig in (0,1.7,3.4):
    t=time.time();d=raw if sig==0 else np.stack([ndimage.gaussian_filter(raw[...,i],sig/z) for i in range(80)],-1)
    _,p=pp.realign(d,f.affine);fd=pp.power_fd(p)[1:]
    dp=np.abs(np.diff(p,axis=0)).mean(0)*[50,50,50,1,1,1]
    print(s,sig,fd.mean().round(4),np.corrcoef(fd,a)[0,1].round(3),dp.round(3),round(time.time()-t),flush=True)
E
for s in 004 005 020; do $TMPDIR/v/bin/python $TMPDIR/p2.py $s > $TMPDIR/p2_$s.log 2>&1 & done; wait; cat $TMPDIR/p2_*.log
```

```
004 theirs 0.0877
004 0 0.1271 0.884 [0.023 0.009 0.005 0.006 0.038 0.047] 29
004 1.7 0.1332 0.858 [0.025 0.011 0.006 0.006 0.039 0.048] 31
004 3.4 0.1397 0.814 [0.025 0.014 0.007 0.007 0.038 0.049] 31
005 theirs 0.1098
005 0 0.155 0.967 [0.037 0.016 0.02  0.014 0.03  0.039] 35
005 1.7 0.1662 0.948 [0.041 0.017 0.02  0.014 0.032 0.042] 34
005 3.4 0.1851 0.917 [0.047 0.02  0.021 0.015 0.036 0.045] 28
020 theirs 0.1024
020 0 0.1454 0.963 [0.034 0.016 0.011 0.009 0.018 0.057] 32
020 1.7 0.1467 0.955 [0.033 0.015 0.011 0.009 0.02  0.058] 34
020 3.4 0.1503 0.936 [0.031 0.014 0.012 0.01  0.022 0.061] 28
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p3.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
from scipy import ndimage
s=sys.argv[1]
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);raw=np.asarray(f.dataobj,dtype=np.float32)[...,60:140]
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0][61:140]
_,p=pp.realign(raw,f.affine)
c0=pp.points(f.affine,(np.array(raw.shape[:3])-1)/2)
ref=raw[...,40];sm=ndimage.gaussian_filter(ref,1);w=np.where(sm>.3*np.percentile(sm,98),ref,0)
cog=pp.points(f.affine,np.array(ndimage.center_of_mass(w)));cog2=pp.points(f.affine,np.array(ndimage.center_of_mass(ref)))
print(s,'theirs',a.mean().round(4),'grid centre',c0.round(1),'cog',cog.round(1),cog2.round(1))
def fdc(c):
    q=p.copy()
    for i in range(len(p)):
        m=pp.rigid(p[i],c0); q[i,3:]=m[:3,:3]@c+m[:3,3]-c
    d=np.abs(np.diff(q,axis=0));fd=50*d[:,:3].sum(1)+d[:,3:].sum(1);return fd,(d.mean(0)*[50,50,50,1,1,1]).round(3)
for n,c in(('grid',c0),('cog',cog),('cog all',cog2),*[(f'z{dz}',cog+[0,0,dz]) for dz in(-20,20,40)],*[(f'y{dz}',cog+[0,dz,0]) for dz in(-30,-15,15,30)]):
    fd,d=fdc(c);print(s,n,fd.mean().round(4),np.corrcoef(fd,a)[0,1].round(3),np.polyfit(fd,a,1).round(3),d,flush=True)
E
for s in 004 005 020; do $TMPDIR/v/bin/python $TMPDIR/p3.py $s > $TMPDIR/p3_$s.log 2>&1 & done; wait; cat $TMPDIR/p3_*.log; date -u
```

```
004 theirs 0.0877 grid centre [ 1.7  7.  42.7] cog [ 5.3  6.7 41. ] [ 5.2  7.5 40. ]
004 grid 0.1271 0.884 [0.564 0.016] [0.023 0.009 0.005 0.006 0.038 0.047]
004 cog 0.1266 0.888 [0.572 0.015] [0.023 0.009 0.005 0.006 0.038 0.047]
004 cog all 0.1268 0.888 [0.572 0.015] [0.023 0.009 0.005 0.006 0.037 0.047]
004 z-20 0.1253 0.887 [0.601 0.012] [0.023 0.009 0.005 0.007 0.035 0.047]
004 z20 0.1321 0.865 [0.523 0.019] [0.023 0.009 0.005 0.006 0.043 0.047]
004 z40 0.1412 0.83 [0.461 0.023] [0.023 0.009 0.005 0.009 0.049 0.047]
004 y-30 0.1165 0.893 [0.657 0.011] [0.023 0.009 0.005 0.007 0.038 0.035]
004 y-15 0.1214 0.895 [0.616 0.013] [0.023 0.009 0.005 0.006 0.038 0.041]
004 y15 0.1328 0.877 [0.531 0.017] [0.023 0.009 0.005 0.006 0.038 0.053]
004 y30 0.1395 0.864 [0.493 0.019] [0.023 0.009 0.005 0.006 0.038 0.059]
005 theirs 0.1098 grid centre [ 1.7 14.1 49.8] cog [ 5.3 11.5 48.1] [ 5.3 12.1 47.1]
005 grid 0.155 0.967 [0.644 0.01 ] [0.037 0.016 0.02  0.014 0.03  0.039]
005 cog 0.1512 0.966 [0.673 0.008] [0.037 0.016 0.02  0.013 0.029 0.037]
005 cog all 0.1514 0.966 [0.674 0.008] [0.037 0.016 0.02  0.013 0.029 0.037]
005 z-20 0.1497 0.961 [0.713 0.003] [0.037 0.016 0.02  0.014 0.026 0.037]
005 z20 0.1623 0.96 [0.598 0.013] [0.037 0.016 0.02  0.014 0.039 0.037]
005 z40 0.1783 0.947 [0.526 0.016] [0.037 0.016 0.02  0.017 0.052 0.037]
005 y-30 0.1359 0.908 [0.774 0.005] [0.037 0.016 0.02  0.007 0.029 0.027]
005 y-15 0.1411 0.952 [0.749 0.004] [0.037 0.016 0.02  0.009 0.029 0.031]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p4.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
from scipy import ndimage,optimize
s=sys.argv[1]
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);raw=np.asarray(f.dataobj,dtype=np.float32)[...,80:120]
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0][81:120]
aff=f.affine;inv=np.linalg.inv(aff);z=np.array(f.header.get_zooms()[:3])
_,p0=pp.realign(raw,aff)
# known-motion test of the Gauss-Newton estimator
c0=pp.points(aff,(np.array(raw.shape[:3])-1)/2)
rng=np.random.default_rng(0);v=raw[...,20];co=ndimage.spline_filter(v.astype(float),3);tr=rng.normal(0,1,(6,6))*[.002]*1;tr=np.column_stack([rng.normal(0,.0008,(6,3)),rng.normal(0,.05,(6,3))])
fake=np.stack([v]*3+[ndimage.map_coordinates(co,pp.points(inv@np.linalg.inv(pp.rigid(q,c0)),pp.points(aff,pp.grid(v.shape))).T,order=3,prefilter=False,mode='nearest').reshape(v.shape) for q in tr],-1)
_,pf=pp.realign(fake[...,[3,4,5,0,1,2,6,7,8][:9]] if False else np.concatenate([fake[...,3:6],fake[...,:1],fake[...,6:]],-1),aff)
est=np.delete(pf,3,0);print(s,'known motion recovered, slope',np.polyfit(tr.ravel()*np.tile([50,50,50,1,1,1],6),est.ravel()*np.tile([50,50,50,1,1,1],6),1).round(3))
g=pp.grid((60,60,33))*4;xyz=g+pp.points(aff,np.zeros((1,3)))-[0,0,0]
lo=pp.points(aff,pp.grid(v.shape)).min(0);xyz=pp.grid((62,64,40))*4+lo
for blur in (0,1.7):
    sm=lambda x:ndimage.gaussian_filter(x,blur/z) if blur else x
    r=sm(v);m=ndimage.gaussian_filter(v,1);mask=m>.3*np.percentile(m,98)
    ins=ndimage.map_coordinates(mask.astype(np.float32),pp.points(inv,xyz).T,order=0,cval=0)>.5;P=xyz[ins]
    R=ndimage.map_coordinates(r,pp.points(inv,P).T,order=1);R=(R-R.mean())/R.std()
    t0=time.time();out=[]
    for t in range(40):
        T=sm(raw[...,t])
        def cost(q):
            x=ndimage.map_coordinates(T,pp.points(inv@pp.rigid(q*[.02,.02,.02,1,1,1],c0),P).T,order=1,mode='nearest');return 1-(R*(x-x.mean())).mean()/x.std()
        q=optimize.minimize(cost,(out[-1] if out else p0[t])/[.02,.02,.02,1,1,1],method='Powell',options=dict(xtol=5e-3,ftol=1e-8,maxiter=4)).x
        out.append(q*[.02,.02,.02,1,1,1])
    fd=pp.power_fd(np.array(out))[1:];g0=pp.power_fd(p0)[1:]
    print(s,'blur',blur,'theirs',a.mean().round(4),'GN',g0.mean().round(4),'4mm trilinear',fd.mean().round(4),'r',np.corrcoef(g0,a)[0,1].round(3),np.corrcoef(fd,a)[0,1].round(3),ins.sum(),round(time.time()-t0),flush=True)
E
for s in 004 005 020; do timeout 150 $TMPDIR/v/bin/python $TMPDIR/p4.py $s > $TMPDIR/p4_$s.log 2>&1 & done; wait; cat $TMPDIR/p4_*.log; date -u
```

```
004 known motion recovered, slope [0.999 0.   ]
004 blur 0 theirs 0.0843 GN 0.1169 4mm trilinear 0.0904 r 0.893 0.899 22967 17
004 blur 1.7 theirs 0.0843 GN 0.1169 4mm trilinear 0.1062 r 0.893 0.864 22967 21
005 known motion recovered, slope [1. 0.]
005 blur 0 theirs 0.1324 GN 0.1913 4mm trilinear 0.1477 r 0.963 0.961 25315 29
005 blur 1.7 theirs 0.1324 GN 0.1913 4mm trilinear 0.1758 r 0.963 0.952 25315 22
020 known motion recovered, slope [1. 0.]
020 blur 0 theirs 0.0995 GN 0.144 4mm trilinear 0.1109 r 0.975 0.973 23980 30
020 blur 1.7 theirs 0.0995 GN 0.144 4mm trilinear 0.1262 r 0.975 0.969 23980 17
Thu Dec 31 06:44:54 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/preproc.py';s=open(p).read()
s=s.replace('''def realign(data, affine, iters=12):
    """Six-parameter realignment to the middle volume, in place of mcflirt.
''','''def realign(data, affine, iters=12):
    """Six-parameter realignment to the middle volume, in place of mcflirt's resampling and motion estimates.
''')
s=s.replace("if np.abs(d[:3]).max() < 1e-5 and np.abs(d[3:6]).max() < 1e-3:","if np.abs(d[:3]).max() < 3e-5 and np.abs(d[3:6]).max() < 2e-3:")
s=s.replace("np.gradient(ndimage.spline_filter(ref, 3, output=np.float32) * 0 + ref)","np.gradient(ref)")
s=s.replace('''    all_xyz = points(affine, ijk)
''','''    keep = np.flatnonzero(ndimage.binary_dilation(inside, iterations=3).ravel())
    all_xyz = points(affine, ijk[keep])
''')
s=s.replace("out = np.zeros((nt, 6)), np.empty_like(data, dtype=np.float32)","out = np.zeros((nt, 6)), np.zeros_like(data, dtype=np.float32)")
s=s.replace('''            out[..., t] = sample(coef, m, all_xyz).reshape(shape)
    return out, pars
''','''            v = np.zeros(len(ijk), np.float32)
            v[keep] = sample(coef, m, all_xyz)
            out[..., t] = v.reshape(shape)
    return out, pars


def mcflirt_like(data, affine, start):
    """Motion estimated the way mcflirt does it, for framewise displacement only.

    The paper's limits of 0.15 mm are in units of mcflirt, which maximises the normalised correlation on a 4 mm grid
    with trilinear interpolation. That interpolation pulls the optimum towards whole voxels and makes small motion
    look smaller than the least-squares estimate of `realign`, which recovers a known motion exactly. So the same
    cost is optimised here (Powell), from the least-squares estimate for the first volume and from the previous
    volume after that."""
    nt, shape = data.shape[3], data.shape[:3]
    inv, unit = np.linalg.inv(affine), np.array([0.02, 0.02, 0.02, 1, 1, 1])
    centre = points(affine, (np.array(shape) - 1) / 2)
    ref = data[..., nt // 2].astype(np.float32)
    smooth = ndimage.gaussian_filter(ref, 1)
    corners = points(affine, np.array([[i, j, k] for i in (0, shape[0]) for j in (0, shape[1]) for k in (0, shape[2])], float))
    lo, hi = corners.min(0), corners.max(0)
    xyz = grid(np.ceil((hi - lo) / 4).astype(int)) * 4 + lo
    at = points(inv, xyz).T
    p = xyz[ndimage.map_coordinates((smooth > 0.3 * np.percentile(smooth, 98)).astype(np.float32), at, order=0) > 0.5]
    r = ndimage.map_coordinates(ref, points(inv, p).T, order=1)
    r = (r - r.mean()) / r.std() / len(r)
    out = np.zeros((nt, 6))
    for run in (range(nt // 2 + 1, nt), range(nt // 2 - 1, -1, -1)):
        q = start[run[0]] / unit
        for t in run:
            v = data[..., t].astype(np.float32)

            def cost(q):
                x = ndimage.map_coordinates(v, points(inv @ rigid(q * unit, centre), p).T, order=1, mode="nearest")
                return -(r * x).sum() / x.std()

            q = optimize.minimize(cost, q, method="Powell", options=dict(xtol=5e-3, ftol=1e-8, maxiter=4)).x
            out[t] = q * unit
    return out
''')
s=s.replace('"SyNCC" if False else "SyN"','"SyN"')
s=s.replace('''    mc, pars = realign(raw, faff)
    del raw, f
''','''    mc, pars = realign(raw, faff)
    slow = mcflirt_like(raw, faff, pars)
    del raw, f
''')
s=s.replace("fd=power_fd(pars), pars=pars,","fd=power_fd(slow), fd_ls=power_fd(pars), pars=pars,")
open(p,'w').write(s)
E
cat > $TMPDIR/p5.py <<'E'
import sys,time,os,resource;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
s=sys.argv[1];t=time.time()
def lap(m):
    global t;print(s,m,round(time.time()-t,1),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,flush=True);t=time.time()
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);mean=np.asarray(f.dataobj[...,90:110],dtype=np.float32).mean(-1)
t1=pp.open_nifti(F[f'sub-{s}/anat/sub-{s}_T1w.nii']['urls'][0]);std=pp.standard_images();lap('dl');print(t1.shape,t1.header.get_zooms())
an=pp.anatomical(t1,std);lap('anat')
m,c0,c1,sh=pp.coregister(mean,f.affine,an);lap('coreg');print(s,'bbr',c0,c1,sh.round(2),'mni r',an['mni_r'],'brain ml',an['mask'].sum()*abs(np.linalg.det(t1.affine[:3,:3]))/1000,'gm wm csf',[round(float(an[k].sum())/1000) for k in('gm','wm','csf')])
fig,ax=plt.subplots(2,5,figsize=(20,8));T=t1.get_fdata()
k=[int(x) for x in np.linspace(.2,.8,5)*T.shape[2]]
where=np.linalg.inv(f.affine)@np.linalg.inv(m)@t1.affine
for i in range(5):
    z=np.argwhere(an['mask']).mean(0)[2]+[-40,-20,0,20,40][i]*1;z=int(z)
    ax[0,i].imshow(T[:,:,z].T,origin='lower',cmap='gray');ax[0,i].contour(an['mask'][:,:,z].T,[.5],colors='r',linewidths=.6);ax[0,i].contour((an['wm'][:,:,z]>.5).T,[.5],colors='y',linewidths=.4)
    ax[0,i].contour(an['atlas'][:,:,z].T,[24.5,60.5,90.5],colors='c',linewidths=.4)
    g=np.stack(np.meshgrid(np.arange(T.shape[0]),np.arange(T.shape[1]),[z],indexing='ij'),-1).reshape(-1,3)
    e=pp.ndimage.map_coordinates(mean,pp.points(where,g.astype(float)).T,order=1).reshape(T.shape[:2])
    ax[1,i].imshow(e.T,origin='lower',cmap='gray');ax[1,i].contour((an['wm'][:,:,z]>.5).T,[.5],colors='y',linewidths=.5)
for a in ax.flat:a.axis('off')
plt.tight_layout();plt.savefig(os.environ['TMPDIR']+f'/qc_{s}.png',dpi=60);lap('plot')
E
for s in 004 005 020; do timeout 400 $TMPDIR/v/bin/python $TMPDIR/p5.py $s > $TMPDIR/p5_$s.log 2>&1 & done; wait; cat $TMPDIR/p5_*.log; date -u
```

```
004 dl 2.8 805
005 dl 2.8 805
020 dl 2.8 806
Thu Dec 31 06:52:00 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/p6.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp,ants
t=time.time()
def lap(m):
    global t;print(m,round(time.time()-t,1),flush=True);t=time.time()
F=pp.list_files();t1=pp.open_nifti(F['sub-004/anat/sub-004_T1w.nii']['urls'][0]);std=pp.standard_images();print(t1.shape,t1.header.get_zooms(),t1.affine.round(2));lap('dl')
ref={k:pp.to_ants(v.get_fdata(dtype=np.float32),v.affine) for k,v in std.items()};img=pp.to_ants(t1.get_fdata(dtype=np.float32),t1.affine)
print(img)
low=ants.resample_image(img,(2,2,2),use_voxels=False,interp_type=0);lap('resample');print(low.shape)
if sys.argv[1]=='n4':
    x=ants.n4_bias_field_correction(img,shrink_factor=4,convergence={'iters':[50]*4,'tol':1e-7});lap('n4 full sf4')
if sys.argv[1]=='n4low':
    b=ants.n4_bias_field_correction(low,shrink_factor=2,return_bias_field=True);lap('n4 low')
if sys.argv[1]=='reg':
    r=ants.registration(ref['head'],low,'Affine',random_seed=1);lap('affine')
    r=ants.registration(ref['head'],low,'SyNOnly',initial_transform=r['fwdtransforms'][0],random_seed=1,reg_iterations=(40,20,0));lap('syn')
    r=ants.registration(ref['head'],low,'SyNOnly',initial_transform=r['fwdtransforms'][-1],random_seed=1,reg_iterations=(20,10,3),syn_metric='CC',syn_sampling=2);lap('synCC 3 full it')
E
for s in n4 n4low reg; do OMP_NUM_THREADS=1 ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 timeout 75 $TMPDIR/v/bin/python $TMPDIR/p6.py $s > $TMPDIR/p6_$s.log 2>&1 & done; wait; tail -n 30 $TMPDIR/p6_*.log
```

```
==> /tmp/claude-1001/p6_n4.log <==
(240, 240, 220) (np.float32(0.998941), np.float32(0.998941), np.float32(1.0000153)) [[ 1.0000e+00 -2.0000e-02 -0.0000e+00 -1.1667e+02]
 [ 2.0000e-02  9.9000e-01  1.0000e-01 -1.3269e+02]
 [ 0.0000e+00 -1.0000e-01  1.0000e+00 -9.6970e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]]
dl 1.0
ANTsImage (LPI)
	 Pixel Type : float (float32)
	 Components : 1
	 Dimensions : (240, 240, 220)
	 Spacing    : (0.9989, 0.9989, 1.0)
	 Origin     : (116.6674, 132.6851, -96.9732)
	 Direction  : [-9.997e-01  2.350e-02  3.200e-03 -2.370e-02 -9.950e-01 -9.690e-02
  9.000e-04 -9.700e-02  9.953e-01]

resample 1.0

==> /tmp/claude-1001/p6_n4low.log <==
(240, 240, 220) (np.float32(0.998941), np.float32(0.998941), np.float32(1.0000153)) [[ 1.0000e+00 -2.0000e-02 -0.0000e+00 -1.1667e+02]
 [ 2.0000e-02  9.9000e-01  1.0000e-01 -1.3269e+02]
[... 33 more lines not kept]
```

**Agent**

The slow step is N4 bias correction, along with cross-correlation SyN at full resolution. I'm timing cheaper versions of each step in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/p7.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp,ants
t=time.time()
def lap(m):
    global t;print(m,round(time.time()-t,1),flush=True);t=time.time()
F=pp.list_files();t1=pp.open_nifti(F['sub-004/anat/sub-004_T1w.nii']['urls'][0]);std=pp.standard_images()
ref={k:pp.to_ants(v.get_fdata(dtype=np.float32),v.affine) for k,v in std.items()};img=pp.to_ants(t1.get_fdata(dtype=np.float32),t1.affine)
low=ants.resample_image(img,(2,2,2),use_voxels=False,interp_type=0)
r=ants.registration(ref['head'],low,'Affine',random_seed=1);t=time.time()
mask=ants.apply_transforms(low,ants.threshold_image(ref['brain'],1,None),r['invtransforms'],whichtoinvert=[True],interpolator='nearestNeighbor')
full=ants.resample_image_to_target(mask,img,interp_type='nearestNeighbor');br=low*mask;lap('mask')
m=sys.argv[1]
if m=='n4':
    b=ants.n4_bias_field_correction(low,mask=mask,shrink_factor=4,convergence={'iters':[20]*3,'tol':1e-4},return_bias_field=True);lap('n4 low sf4 20x3');print(b.min(),b.max())
if m=='atropos':
    s=ants.atropos(a=img*full,x=full,i='kmeans[3]',m='[0.1,1x1x1]',c='[5,0]');lap('atropos 5')
if m=='mattes':
    ants.registration(ref['brain'],br,'SyNOnly',initial_transform=r['fwdtransforms'][0],random_seed=1,reg_iterations=(40,20,10));lap('syn mattes 40 20 10')
if m=='cc':
    ants.registration(ref['brain'],br,'SyNOnly',initial_transform=r['fwdtransforms'][0],random_seed=1,reg_iterations=(40,20,0),syn_metric='CC',syn_sampling=2);lap('syn cc 40 20 0')
E
for s in n4 atropos mattes cc; do OMP_NUM_THREADS=1 ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 timeout 80 $TMPDIR/v/bin/python $TMPDIR/p7.py $s > $TMPDIR/p7_$s.log 2>&1 & done; wait; tail -n 4 $TMPDIR/p7_*.log
```

```
==> /tmp/claude-1001/p7_atropos.log <==
mask 0.5
atropos 5 27.8

==> /tmp/claude-1001/p7_cc.log <==
mask 0.5
syn cc 40 20 0 30.1

==> /tmp/claude-1001/p7_mattes.log <==
mask 0.5
syn mattes 40 20 10 33.3

==> /tmp/claude-1001/p7_n4.log <==
mask 0.5
n4 low sf4 20x3 1.1
0.8447344 1.0212886
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/preproc.py';s=open(p).read()
a=s.index("    n4 = ants.n4_bias_field_correction(img, shrink_factor=4)\n");b=s.index("    m, w = ref[\"brain\"].numpy()")
s=s[:a]+'''    low = ants.resample_image(img, (2, 2, 2), use_voxels=False, interp_type=0)
    lin = ants.registration(ref["head"], low, "Affine", random_seed=1)
    first = ants.registration(ref["head"], low, "SyNOnly", initial_transform=lin["fwdtransforms"][0], random_seed=1,
                              reg_iterations=(40, 20, 0))
    box = ants.threshold_image(ref["brain"], 1, None)
    small, mask = (ants.apply_transforms(i, box, first["invtransforms"], interpolator="nearestNeighbor") for i in (low, img))
    bias = ants.n4_bias_field_correction(low, mask=small, shrink_factor=4, return_bias_field=True,
                                         convergence=dict(iters=[20] * 3, tol=1e-4))
    n4 = img / ants.resample_image_to_target(bias, img, interp_type="linear").clip(0.2, 5) if False else img / _up(bias, img)
    seg = ants.atropos(a=n4 * mask, x=mask, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]")
    order = np.argsort([(n4.numpy() * p.numpy()).sum() / p.numpy().sum() for p in seg["probabilityimages"]])
    csf, gm, wm = (seg["probabilityimages"][i].numpy() for i in order)
    reg = ants.registration(ref["brain"], low / bias * small, "SyNOnly", initial_transform=lin["fwdtransforms"][0],
                            random_seed=1, reg_iterations=(40, 20, 10))
    back = lambda im: ants.apply_transforms(img, im, reg["invtransforms"], interpolator="nearestNeighbor").numpy()
'''.replace('ants.resample_image_to_target(bias, img, interp_type="linear").clip(0.2, 5) if False else img / _up(bias, img)','_upsample(bias, img)')+s[b:]
s=s.replace('''def anatomical(t1, std):''','''def _upsample(bias, img):
    """The bias field of the 2 mm image on the grid of the full one, 1 where it is not defined."""
    import ants

    b = ants.resample_image_to_target(bias, img, interp_type="linear")
    v = b.numpy()
    return b.new_image_like(np.where((v > 0.2) & (v < 5), v, 1).astype(np.float32))


def anatomical(t1, std):''')
open(p,'w').write(s)
E
sed -i "s/\[mean\]//" $TMPDIR/p5.py
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OMP_NUM_THREADS=1
for s in 004 005 020 045; do timeout 200 $TMPDIR/v/bin/python $TMPDIR/p5.py $s > $TMPDIR/p5_$s.log 2>&1 & done; wait; cat $TMPDIR/p5_*.log; date -u
```

```
004 dl 2.6 797
(240, 240, 220) (np.float32(0.998941), np.float32(0.998941), np.float32(1.0000153))
004 anat 97.8 2015
004 coreg 62.4 2015
004 bbr 0.5865662 0.36937076 [ 0.69 -0.42  0.11 -0.02 -0.46 -2.62] mni r 0.8468964776486833 brain ml 1474.5784484945318 gm wm csf [596, 568, 314]
004 plot 0.9 2015
005 dl 2.7 797
(240, 240, 220) (np.float32(0.998941), np.float32(0.998941), np.float32(0.99998474))
005 anat 100.2 2044
005 coreg 56.6 2044
005 bbr 0.5342541 0.37908462 [ 1.58 -0.75  0.41  0.08 -0.59 -1.86] mni r 0.8413560897182489 brain ml 1605.4366801715735 gm wm csf [153, 607, 849]
005 plot 0.9 2044
020 dl 2.5 797
(240, 240, 220) (np.float32(0.998941), np.float32(0.99894094), np.float32(1.0000534))
020 anat 99.0 2018
020 coreg 72.4 2018
020 bbr 0.44545317 0.31468594 [ 1.09 -0.32 -0.    0.05 -0.7  -1.74] mni r 0.8496107110100357 brain ml 1506.0715021051565 gm wm csf [639, 579, 291]
020 plot 0.8 2018
045 dl 2.5 797
(240, 240, 220) (np.float32(0.998941), np.float32(0.998941), np.float32(1.0000305))
[... 5 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/qc_004.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/qc_005.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/qc_045.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/preproc.py';s=open(p).read()
s=s.replace('''    seg = ants.atropos(a=n4 * mask,''','''    # bright vessels would otherwise take one of the three classes in some participants
    v = n4.numpy()
    lo, hi = np.percentile(v[mask.numpy() > 0], [0.5, 98.5])
    n4 = n4.new_image_like(np.clip(v, lo, hi))
    seg = ants.atropos(a=n4 * mask,''')
open(p,'w').write(s)
E
cat > $TMPDIR/p8.py <<'E'
import sys,time,os,pickle,resource;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
F=pp.list_files();std=pp.standard_images();order=rpn.regions().mist.to_numpy()[1:];fl=rpn.file_lists()['bochum']
for s in sys.argv[1:]:
    t=time.time()
    o=pp.subject(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0],F[f'sub-{s}/anat/sub-{s}_T1w.nii']['urls'][0],std,order)
    pickle.dump(o,open(os.environ['TMPDIR']+f'/sub_{s}.pkl','wb'))
    ts,fd=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in fl.items()})
    r=np.array([np.corrcoef(o['series'][:,i],ts[0][:,i])[0,1] for i in range(123)]);i=o['info']
    print(s,'t',round(time.time()-t),'mb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,'r GM %.2f median %.2f min %.2f'%(r[0],np.nanmedian(r),np.nanmin(r)),'FD %.3f ls %.3f theirs %.3f r %.2f'%(o['fd'].mean(),o['fd_ls'].mean(),fd[0].mean(),np.corrcoef(o['fd'],fd[0])[0,1]),'scr %.1f %.1f %.1f'%tuple(100*(q>.15).mean() for q in(o['fd'],o['fd_ls'],fd[0])),'bbr %.2f %.2f'%(i['bbr_start'],i['bbr_end']),i['bbr_shift'].round(1),'mni %.2f'%i['mni_r'],'gm',i['gm_voxels'],'noise',i['noise_voxels'],'empty',i['empty'],i['smallest'],'ml',round(i['brain_ml']),'ratio %.2f'%i['gm_wm_epi'],flush=True)
E
for s in 004 005 020 045; do timeout 900 $TMPDIR/v/bin/python $TMPDIR/p8.py $s > $TMPDIR/p8_$s.log 2>&1 & done; wait; cat $TMPDIR/p8_*.log; date -u
```

```
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3065: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
004 t 357 mb 1878 r GM 0.87 median 0.87 min 0.46 FD 0.100 ls 0.124 theirs 0.092 r 0.90 scr 12.5 25.5 9.0 bbr 0.57 0.37 [ 0.8 -0.4  0.1  0.1 -0.2 -2.6] mni 0.85 gm 24832 noise 2398 empty 1 0 ml 1473 ratio 1.14
005 t 366 mb 1892 r GM 0.92 median 0.89 min 0.40 FD 0.155 ls 0.196 theirs 0.141 r 0.97 scr 37.0 49.5 36.0 bbr 0.51 0.37 [ 1.2 -0.2  0.7  0.1 -0.4 -1.8] mni 0.84 gm 27462 noise 2550 empty 0 4 ml 1606 ratio 1.08
020 t 352 mb 1881 r GM 0.82 median 0.86 min 0.39 FD 0.117 ls 0.153 theirs 0.112 r 0.94 scr 24.0 42.5 26.0 bbr 0.44 0.31 [ 0.9 -0.9  0.1  0.  -0.6 -1.6] mni 0.85 gm 25726 noise 3050 empty 0 11 ml 1505 ratio 1.13
045 t 304 mb 1848 r GM 0.66 median 0.84 min 0.35 FD 0.113 ls 0.130 theirs 0.100 r 0.96 scr 22.5 27.0 16.5 bbr 0.85 0.40 [ 1.9  2.7 -0.3 -0.2 -1.8 -4.4] mni 0.83 gm 21360 noise 1539 empty 0 27 ml 1156 ratio 1.05
Thu Dec 31 07:03:54 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/preproc.py';s=open(p).read()
a=s.index("            def cost(q):\n                x = ndimage.map_coordinates(v, points(inv @ rigid(q * unit");b=s.index("            out[t] = q * unit\n")
s=s[:a]+'''            def at_points(q):
                return ndimage.map_coordinates(v, points(inv @ rigid(q * unit, centre), p).T, order=1, mode="nearest")

            for _ in range(8):
                x = at_points(q)
                jac = np.column_stack([(at_points(q + h) - at_points(q - h)) / 0.02 for h in 0.01 * np.eye(6)])
                full = np.column_stack([jac, x, np.ones(len(x))])
                sol = np.linalg.solve(full.T @ full, full.T @ r)
                step = sol[:6] / sol[6]
                q = q + step
                if np.abs(step).max() < 2e-3:
                    break
'''+s[b:]
s=s.replace("    r = (r - r.mean()) / r.std() / len(r)\n","").replace("so the same\n    cost is optimised here (Powell), from","so the same\n    cost is optimised here (Gauss-Newton on that interpolant, with a free scale and offset, which is the same optimum), from")
s=s.replace("cost is optimised here (Powell), from the least-squares estimate for the first volume and from the previous\n    volume after that.","cost is optimised here: Gauss-Newton on that interpolant with a free scale and offset, which has the same optimum,\n    from the least-squares estimate for the first volume and from the previous volume after that.")
s=s.replace("[size > 0.05][::5]","[size > 0.05][::10]").replace("dict(xtol=0.01, ftol=1e-5, maxiter=20)","dict(xtol=0.02, ftol=1e-4, maxiter=6)")
open(p,'w').write(s)
E
cat > $TMPDIR/p9.py <<'E'
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
s=sys.argv[1]
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);raw=np.asarray(f.dataobj,dtype=np.float32)
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0]
t=time.time();_,p=pp.realign(raw,f.affine);print(s,'realign',time.time()-t);t=time.time();q=pp.mcflirt_like(raw,f.affine,p);print('mcl',time.time()-t)
fd=pp.power_fd(q);import pickle;old=pickle.load(open(os.environ['TMPDIR']+f'/sub_{s}.pkl','rb'))['fd']
print('FD new',fd.mean(),(fd>.15).mean(),'powell',old.mean(),(old>.15).mean(),'theirs',a.mean(),(a>.15).mean(),'r',np.corrcoef(fd,a)[0,1],np.corrcoef(old,fd)[0,1])
E
for s in 004 005 020 045; do timeout 150 $TMPDIR/v/bin/python $TMPDIR/p9.py $s > $TMPDIR/p9_$s.log 2>&1 & done; wait; cat $TMPDIR/p9_*.log; date -u
```

```
004 realign 50.74265718460083
mcl 14.50517988204956
FD new 0.09987204150184649 0.135 powell 0.10018805437763706 0.125 theirs 0.09206306708949999 0.09 r 0.9016609124728217 0.9968135762973817
005 realign 46.65482807159424
mcl 19.27579379081726
FD new 0.15415433834924017 0.375 powell 0.15457122337651552 0.37 theirs 0.14122692932199998 0.36 r 0.9724949409210802 0.9996133668153439
020 realign 47.278759479522705
mcl 16.753772735595703
FD new 0.11665678527648543 0.25 powell 0.11658617058305448 0.24 theirs 0.11192917537659998 0.26 r 0.9441246796375289 0.9985670655943099
045 realign 43.81847023963928
mcl 18.35570764541626
FD new 0.11188340219729341 0.225 powell 0.11258409601565254 0.225 theirs 0.100125327755 0.165 r 0.9632350672567384 0.9988599503396268
Thu Dec 31 07:05:23 UTC 2026
```

**Agent calls Bash**

```bash
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OMP_NUM_THREADS=1; rm -f $TMPDIR/sub_*.pkl; (for i in $(seq 4 20) $(seq 23 46); do printf '%03d\n' $i; done) | xargs -P 4 -n 1 timeout 900 $TMPDIR/v/bin/python $TMPDIR/p8.py 2>&1 | grep -v "Warning\|stddev" > $TMPDIR/p8_all.log; cat $TMPDIR/p8_all.log; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t4.py <<'E'
import sys,os,pickle;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,pandas as pd,rpn
S=pickle.load(open(os.environ['TMPDIR']+'/S.pkl','rb'));t,k,X,ts,fd=S['bochum'];y=t.y[k].to_numpy();p=rpn.loo_predict(X,y,rpn.PAPER_PARAMS)
print('medAE',np.median(np.abs(y-p)))
M=rpn.make_model(**rpn.PAPER_PARAMS).fit(X,y)
for s in('essen','szeged'):
    a,kk,X2,_,_=S[s]
    for c in('y','yc'):
        yy=a[c][kk].to_numpy();q=M.predict(X2);print(s,c,'medAE',np.median(np.abs(yy-q)),'centred',np.median(np.abs(yy-yy.mean()-q)))
for f in('mse','r'):
    g={'mse':rpn.NEG_MSE,'r':rpn.corr}[f];print(f,rpn.pooled_permutation(y,p,g),rpn.pairing_permutation(y,p,g))
b=S['bochum'][0][k]
print(b.day_menses.notna().sum(),{v:rpn.r2_permutation(b[v],p) for v in('day_menses','Glx_mean','Glx_overall','tCR_Glx_mean','GABA_mean','t50','medianFD')})
print(S['essen'][0][S['essen'][1]][['Male','day_menses','contrac']].value_counts(dropna=False).head(30)); print(S['szeged'][0].columns.tolist()[:20])
print(S['bochum'][0][['ID','Excluded','Male','edu','alk_per_w','anx_state','anx_trait','ads_k','psq','pcs_catastrophizing']].describe())
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/t4.py
```

```
006 t 198 mb 1913 r GM 0.89 median 0.86 min 0.11 FD 0.064 ls 0.081 theirs 0.061 r 0.78 scr 0.5 2.0 0.0 bbr 0.74 0.41 [ 1.8  1.5  0.7 -0.2 -0.3 -3.5] mni 0.86 gm 22175 noise 2646 empty 1 0 ml 1365 ratio 1.05
004 t 219 mb 1867 r GM 0.87 median 0.87 min 0.43 FD 0.100 ls 0.124 theirs 0.092 r 0.90 scr 13.5 25.5 9.0 bbr 0.56 0.37 [ 0.5 -0.4  0.2  0.1 -0.3 -2.5] mni 0.85 gm 24904 noise 2389 empty 1 0 ml 1474 ratio 1.14
007 t 219 mb 1884 r GM 0.84 median 0.86 min 0.70 FD 0.053 ls 0.064 theirs 0.057 r 0.56 scr 0.0 0.0 0.0 bbr 0.63 0.38 [ 1.   0.3 -0.7  0.  -0.6 -2.6] mni 0.86 gm 25689 noise 2597 empty 0 28 ml 1442 ratio 1.12
005 t 226 mb 1881 r GM 0.91 median 0.89 min 0.29 FD 0.154 ls 0.196 theirs 0.141 r 0.97 scr 37.5 49.5 36.0 bbr 0.50 0.37 [ 1.2  0.1 -0.1  0.1 -0.5 -1.8] mni 0.84 gm 27479 noise 2554 empty 0 5 ml 1606 ratio 1.08
008 t 202 mb 1876 r GM 0.82 median 0.85 min 0.46 FD 0.067 ls 0.085 theirs 0.061 r 0.70 scr 1.5 6.5 1.0 bbr 0.63 0.34 [ 0.7  0.7  0.4  0.1 -1.1 -2.9] mni 0.85 gm 27601 noise 2812 empty 0 11 ml 1561 ratio 1.12
009 t 202 mb 1845 r GM 0.83 median 0.87 min 0.38 FD 0.114 ls 0.139 theirs 0.109 r 0.93 scr 15.0 33.5 16.0 bbr 0.54 0.35 [ 1.4  0.6  0.2 -0.1 -0.9 -2.2] mni 0.85 gm 24203 noise 2040 empty 0 8 ml 1345 ratio 1.11
011 t 212 mb 1846 r GM 0.89 median 0.85 min 0.23 FD 0.144 ls 0.161 theirs 0.120 r 0.99 scr 14.5 14.5 12.0 bbr 0.76 0.40 [ 3.3  0.5 -0.5  0.2 -1.4 -3.3] mni 0.86 gm 21738 noise 2027 empty 0 33 ml 1236 ratio 1.05
010 t 222 mb 1923 r GM 0.81 median 0.82 min 0.16 FD 0.165 ls 0.192 theirs 0.128 r 0.96 scr 30.0 42.0 18.5 bbr 0.49 0.35 [ 1.1  0.   0.1  0.2 -0.5 -2.1] mni 0.85 gm 23986 noise 2866 empty 0 8 ml 1405 ratio 1.08
012 t 217 mb 1876 r GM 0.80 median 0.82 min 0.39 FD 0.095 ls 0.118 theirs 0.083 r 0.87 scr 13.0 21.5 10.5 bbr 0.57 0.32 [ 1.2  0.2 -0.2  0.  -1.2 -2.3] mni 0.82 gm 25053 noise 2595 empty 0 11 ml 1426 ratio 1.09
013 t 214 mb 1858 r GM 0.81 median 0.85 min 0.36 FD 0.109 ls 0.120 theirs 0.097 r 0.99 scr 11.5 12.0 10.0 bbr 0.76 0
[... 32 more lines not kept]
```

```
medAE 0.27452632205512284
essen y medAE 0.585222147606673 centred 0.43401117882254114
essen yc medAE 0.5601572517778085 centred 0.49960640731312167
szeged y medAE 0.48805852782662024 centred 0.30010307109984175
szeged yc medAE 0.4739993233349875 centred 0.2535661115441614
mse 0.0 0.0
r 0.0 0.0
11 {'day_menses': {'n': 11, 'R2': np.float64(0.26189118093744995), 'p_perm': np.float64(0.1006), 'p_param': np.float64(0.10758209848876024)}, 'Glx_mean': {'n': 35, 'R2': np.float64(0.08932449649313236), 'p_perm': np.float64(0.081), 'p_param': np.float64(0.08115063400297547)}, 'Glx_overall': {'n': 32, 'R2': np.float64(0.11317220153272223), 'p_perm': np.float64(0.0589), 'p_param': np.float64(0.05975431634506999)}, 'tCR_Glx_mean': {'n': 35, 'R2': np.float64(0.061537664275968816), 'p_perm': np.float64(0.1548), 'p_param': np.float64(0.15075742673884557)}, 'GABA_mean': {'n': 35, 'R2': np.float64(0.047937485922655204), 'p_perm': np.float64(0.2072), 'p_param': np.float64(0.20635186022460802)}, 't50': {'n': 35, 'R2': np.float64(0.039233964512901474), 'p_perm': np.float64(0.2581), 'p_param': np.float64(0.25402840856896347)}, 'medianFD': {'n': 35, 'R2': np.float64(0.013503952730643858), 'p_perm': np.float64(0.5118), 'p_param': np.float64(0.5061930323427781)}}
Male  day_menses  contrac
1     NaN         NaN        17
0     17.0        0.0         2
      NaN         NaN         2
      17.0        1.0         2
      18.0        1.0         2
      15.0        0.0         2
      9.0         1.0         2
      6.0         0.0         2
                  1.0         2
      13.0        0.0         1
      30.0        0.0         1
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a1.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,pandas as pd,rpn
D=os.environ['TMPDIR'];ids=[*range(4,21),*range(23,47)];O=[pickle.load(open(f'{D}/sub_{i:03d}.pkl','rb')) for i in ids]
t=rpn.load_table('bochum');norm=rpn.norm_of(t);t['y']=rpn.score(t,norm);regs=rpn.regions()
ts,fa=rpn.authors_series(rpn.file_lists()['bochum']);fo=[o['fd'] for o in O]
T={n:pd.concat([t,rpn.fd_measures(f)],axis=1) for n,f in(('own',fo),('ls',[o['fd_ls'] for o in O]),('authors',fa))}
K={}
for n,x in T.items():
    m,q,e=rpn.exclusions(x);K[n]=~(m|q|e);k=K[n];print(n,'motion of 39',(m&~e).sum(),x.ID[m&~e].tolist(),'qst',q.sum(),'keep',k.sum(),'FD',x.meanFD[k].mean().round(4),'scr',x.perc_scrubbed[k].mean().round(2), 'over paper35', x.meanFD[K.get('authors',k)].mean().round(4),x.perc_scrubbed[K.get('authors',k)].mean().round(2))
k=K['authors'];print('own FD on 35',T['own'].meanFD[k].mean(),T['own'].perc_scrubbed[k].mean())
pick=lambda L,k:[L[i] for i in np.flatnonzero(k)]
S6=[o['series'] for o in O];S5=[o['series5'] for o in O]
V={'main':(S6,fo,k),'5comp':(S5,fo,k),'authorsFD':(S6,fa,k),'own34':(S6,fo,K['own']),'noscrub':(S6,None,k),'authors':(ts,fa,k)}
Xa=rpn.features(pick(ts,k),pick(fa,k))
for n,(s,f,kk) in V.items():
    X=rpn.features(pick(s,kk),pick(f or fo,kk),scrub=f is not None);y=t.y[kk].to_numpy();t0=time.time()
    P=rpn.grid_predictions(X,y);b,mse,M=rpn.best_of(P,y);p0=rpn.loo_predict(X,y,rpn.PAPER_PARAMS)
    i=[rpn.K_GRID.index(b['k']),rpn.L1_GRID.index(b['l1_ratio']),rpn.ALPHA_GRID.index(b['alpha'])]
    fm=lambda d:{a:round(float(v),3) for a,v in d.items()}
    print('==',n,len(y),'best',b,fm(rpn.performance(y,P[tuple(i)])),'\n   paper params',fm(rpn.performance(y,p0)),round(time.time()-t0),'s',flush=True)
    if n!='own34': print('   feature r with authors: per person',np.median([np.corrcoef(X[j],Xa[j])[0,1] for j in range(35)]).round(3),' per connection across people',np.median(rpn.corr(X.T,Xa.T)).round(3))
    m=rpn.make_model(**rpn.PAPER_PARAMS).fit(X,y);w=rpn.weights(m,regs);print('   nonzero',len(w));print(w.head(8)[['a','b','label_a','label_b','weight']].to_string())
    pickle.dump((X,y,P),open(f'{D}/v_{n}.pkl','wb'))
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/a1.py; date -u
```

```
own motion of 39 5 [5, 29, 34, 35, 40] qst 0 keep 34 FD 0.0827 scr 8.07 over paper35 0.0827 8.07
ls motion of 39 11 [5, 9, 11, 20, 29, 31, 34, 35, 40, 42, 44] qst 0 keep 28 FD 0.0908 scr 10.11 over paper35 0.0908 10.11
authors motion of 39 4 [5, 29, 34, 40] qst 0 keep 35 FD 0.0777 scr 6.9 over paper35 0.0777 6.9
own FD on 35 0.08432362834493996 8.742857142857142
== main 35 best {'k': 10, 'l1_ratio': 0.999, 'alpha': 0.05} {'MSE': 0.449, 'EV': 15.812, 'EV_sklearn': 16.151, 'r': 0.405, 'MAE': 0.552} 
   paper params {'MSE': 0.62, 'EV': -16.125, 'EV_sklearn': -14.86, 'r': 0.105, 'MAE': 0.586} 68 s
   feature r with authors: per person 0.568  per connection across people 0.507
   nonzero 19
     a    b     label_a    label_b    weight
0   31   13      THAL_d      PUT_a  0.373037
1   98   46     R_IPlob    CER7b_l -0.210613
2   40   79   VVISnet_m     COLsul -0.183690
3  122  120    PSMcor_a  L_VLPFcor  0.152775
4   49   14   FUSgyr_vl     CER9_v  0.144917
5   83   58      DVIS_s  R_MFgyr_a  0.137744
6  107   51  PVISnet_vm  MVISnet_p  0.111303
7   41   65           N     CER9_m  0.088212
== 5comp 35 best {'k': 10, 'l1_ratio': 0.7, 'alpha': 0.5} {'MSE': 0.55, 'EV': -2.975, 'EV_sklearn': -2.817, 'r': -0.103, 'MAE': 0.545} 
   paper params {'MSE': 0.752, 'EV': -40.857, 'EV_sklearn': -40.307, 'r': 0.11, 'MAE': 0.69} 68 s
   feature r with authors: per person 0.562  per connection across people 0.509
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/spisak-2020/rpn.py <<'E'


# ------------------------------------------------------------------ fast features for the simulations

def ledoit_wolf_partial(x):
    """Partial correlations of one participant's z-scored signals (frames, signals), the vector `features` gives.

    The same estimator as nilearn's default (Ledoit-Wolf covariance), written out because the simulations of
    Supplementary Note 2 need it tens of thousands of times."""
    from scipy.linalg import lapack

    n, p = x.shape
    x = x - x.mean(0)
    s = x.T @ x / n
    mu = np.trace(s) / p
    d2 = (s**2).sum() / p - mu**2
    b2 = ((x**2).sum(1) ** 2).sum() / n / n / p - (s**2).sum() / n / p
    k = min(max(b2, 0), d2) / d2 if d2 > 0 else 0
    s = (1 - k) * s
    s.flat[:: p + 1] += k * mu
    c, _ = lapack.dpotrf(s, lower=1)
    inv, _ = lapack.dpotri(c, lower=1)
    d = np.sqrt(np.diag(inv))
    return -inv[PAIRS] / (d[PAIRS[0]] * d[PAIRS[1]])


def zscore(x):
    sd = x.std(0)
    return (x - x.mean(0)) / np.where(sd > 1e-12 * np.abs(x).max(initial=1), sd, 1)


def omega_total(c):
    """McDonald's omega total of three variables from a one-factor least-squares fit, communalities at most 1.

    In place of omega() of the R package psych, which is not run here. Variables are first turned to one direction,
    as psych does."""
    from scipy.optimize import minimize

    s = np.sign(np.linalg.eigh(c)[1][:, -1])
    c = c * np.outer(s, s)
    off = ~np.eye(len(c), dtype=bool)
    fits = [minimize(lambda l: ((np.outer(l, l) - c)[off] ** 2).sum(), np.array(v), bounds=[(-1, 1)] * 3, tol=1e-12)
            for v in ([0.5] * 3, [0.9, 0.5, 0.2], [0.5, 0.9, 0.2])]
    l = min(fits, key=lambda f: f.fun).x
    return 1 - (1 - l**2).sum() / c.sum(), l
E
cat > $TMPDIR/a2.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,pandas as pd,rpn,urllib.request,json
D=os.environ['TMPDIR']
q='{ dataset(id: "ds002608") { snapshots { tag created } } }'
r=urllib.request.urlopen(urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'content-type':'application/json'}));print(r.read().decode()[:600])
S=pickle.load(open(D+'/S.pkl','rb'))
t,k,X,ts,fd=S['bochum'];i=np.flatnonzero(k)[3];x=rpn.zscore(rpn.drop_frames(ts[i],fd[i]));t0=time.time()
for _ in range(200):v=rpn.ledoit_wolf_partial(x)
print('ms',(time.time()-t0)*5,'max diff',np.abs(v-X[3]).max())
z=x.copy();z[:,[5,9]]=0;print(np.isfinite(rpn.ledoit_wolf_partial(z)).all())
ids=[*range(4,21),*range(23,47)];O=[pickle.load(open(f'{D}/sub_{j:03d}.pkl','rb')) for j in ids]
b=np.array([o['info']['brain_ml'] for o in O]);m=t.Male.to_numpy(float);print('brain male/female',b[m==1].mean(),b[m==0].mean(),(b[m==1][:,None]>b[m==0]).mean(),(m==1).sum(),(m==0).sum())
P=pd.concat([S[s][0][S[s][1]][['HPT','CPT','MPT_log_geom','y']] for s in S]).dropna();print(len(P))
for c in ([],):
    print(P.corr().round(3));print(rpn.omega_total(P[['HPT','CPT','MPT_log_geom']].corr().to_numpy()))
Q=pd.concat([S[s][0][S[s][1]].rename(columns={'CPT_code':'c','MPT_log_geom_code':'m'}).assign(c=lambda d:d.get('c',d.CPT),m=lambda d:d.get('m',d.MPT_log_geom))[['HPT','c','m','yc']] for s in S]).dropna();print(Q.corr().round(3),rpn.omega_total(Q[['HPT','c','m']].corr().to_numpy()))
for n in('main','authors'):
    X,y,G=pickle.load(open(f'{D}/v_{n}.pkl','rb'));print(n,rpn.best_of(G[:, -1:, :],y,l1s=[.999])[:2]);b,_,_=rpn.best_of(G,y);p=G[rpn.K_GRID.index(b['k']),rpn.L1_GRID.index(b['l1_ratio']),rpn.ALPHA_GRID.index(b['alpha'])]
    print(' p mse',rpn.pooled_permutation(y,p,rpn.NEG_MSE),'r',rpn.pooled_permutation(y,p,rpn.corr),'pair',rpn.pairing_permutation(y,p,rpn.NEG_MSE),rpn.pairing_permutation(y,p,rpn.corr))
A=pickle.load(open(f'{D}/v_authors.pkl','rb'));B=pickle.load(open(f'{D}/v_main.pkl','rb'))
MA=rpn.make_model(**rpn.PAPER_PARAMS).fit(A[0],A[1]);MB=rpn.make_model(**rpn.PAPER_PARAMS).fit(B[0],B[1])
print('authors model on mine',np.corrcoef(MA.predict(B[0]),A[1])[0,1],'mine on authors features',np.corrcoef(MB.predict(A[0]),A[1])[0,1])
for s in('essen','szeged'):print(s,'my model',rpn.performance(S[s][0].y[S[s][1]],MB.predict(S[s][2])))
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/a2.py
```

**Agent calls Bash**

```bash
ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*'): print(f)
E
cat schemas/attempt*.json | head -c 9000; cat schemas/claims*.json | head -c 5000; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
for c in n['cells'][:9]: print('---',c['cell_type'],c['metadata']);print(''.join(c['source'])[:1800])
print(n['metadata'])
E
```

```
{"data":{"dataset":{"snapshots":[{"tag":"1.0.0","created":"2020-03-05T08:38:17.000Z"},{"tag":"1.0.1","created":"2020-03-06T22:00:59.000Z"},{"tag":"1.0.2","created":"2022-07-22T08:33:11.000Z"}]}},"extensions":{"openneuro":{"version":"5.14.0"}}}

ms 0.4115569591522217 max diff 8.881784197001252e-15
True
brain male/female 1490.4871433020317 1278.585715751066 0.94 25 14
90
                HPT    CPT  MPT_log_geom      y
HPT           1.000 -0.504         0.194 -0.783
CPT          -0.504  1.000        -0.067  0.710
MPT_log_geom  0.194 -0.067         1.000 -0.633
y            -0.783  0.710        -0.633  1.000
(np.float64(0.620985590601524), array([1.        , 0.49984777, 0.1819773 ]))
       HPT      c      m     yc
HPT  1.000 -0.506  0.193 -0.780
c   -0.506  1.000 -0.067  0.706
m    0.193 -0.067  1.000 -0.639
yc  -0.780  0.706 -0.639  1.000 (np.float64(0.6215813942825795), array([1.        , 0.50206219, 0.18087491]))
main ({'k': 10, 'l1_ratio': 0.999, 'alpha': 0.05}, np.float64(0.44933933373101026))
 p mse 0.0277 r 0.0093 pair 0.0058 0.0058
authors ({'k': 15, 'l1_ratio': 0.999, 'alpha': 0.001}, np.float64(0.3164961822122815))
[... 4 more lines not kept]
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
schemas/paper-match.schema.json
schemas/entry.schema.json
schemas/record.schema.json
schemas/attempt.schema.json
schemas/claims.schema.json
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
[... 579 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 6500 attempts/fouke-2025-01.yaml; grep -n "kind: link" -B3 -A22 claims/fouke-2025.yaml | head -60; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(''.join(n['cells'][-1]['source'])[:3000])
E
```

```
the protocol's
      length, and the files hold code-20 blocks of 0.2 to 787.3 min.
    response: The notes and the notebook now give the protocol's 4 hours and the observed 0.2 to 787.3
      min.
  - claim: fig1d-dc-no-modulation
    agrees: true
    outcome: not_reproduced
    reason: The criterion is met, 3 of 36 DC pairs significant, and the paper code's printed Tukey
      output finds the same three pairs. All three come from one DC-sub-2 static trial at 106.5 mm/s
      over 14.6 s in a 100 mm dish, almost certainly a tracking artefact. A reader should take the
      outcome as a property of the paper's test on this data, not as evidence that DC modulate their
      speed. "Two at 0.0" sits next to "no fish median is exactly 0" and should say "near 0". The
      Summary and the finding on `dist` read as if `dist` caused the fast trials to pass, while the
      check from positions passes the same trials and the cause is the 0 to 35 s window. Cell 17
      gives one exception to the short motion phases where there are two (DC-sub-2 forward_backward,
      7.3 s at 132.1 mm/s, and DC-sub-2 static).
    response: Outcome kept. The conclusion and the notes now say "near 0", call the DC-sub-2 static
      value a likely tracking artefact, and say the outcome is a property of the paper's test on this
      data, not evidence that DC modulate speed. The trial-measures text lists both long trials and
      names the 0 to 35 s window as the reason they pass; the Summary bullet and the `dist` finding
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/spisak-2020/rpn.py <<'E'


def linear_form(model):
    """A fitted pipeline as features, weights and offset on the raw features."""
    keep = np.flatnonzero(model["fsel"].get_support())
    c, sc = model["model"].coef_, model["scaler"]
    nz = c != 0
    f, w = keep[nz], c[nz] / sc.scale_[keep[nz]]
    return f, w, model["model"].intercept_ - (w * sc.center_[f]).sum()


def bootstrap_weights(X, y, model, n, seed):
    """Weights of the pre-selected features over bootstrap samples; scaling and elastic net refitted."""
    keep = np.flatnonzero(model["fsel"].get_support())
    x, m = X[:, keep], model["model"]
    rng = np.random.default_rng(seed)
    out = np.empty((n, len(keep)))
    for i in range(n):
        b = rng.integers(0, len(y), len(y))
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            out[i] = ElasticNet(alpha=m.alpha, l1_ratio=m.l1_ratio, max_iter=100000).fit(
                RobustScaler().fit_transform(x[b]), y[b]).coef_
    return out


def learning_curve(X, y, params, sizes, draws, seed):
    """Median over folds, then over draws, of the training and test squared error (model.py, learning_curve)."""
    rng = np.random.default_rng(seed)
    rows = []
    for n in sizes:
        tr, te = [], []
        for _ in range(draws):
            i = rng.permutation(len(y))[:n]
            a, b = [], []
            for f, g in LeaveOneOut().split(i):
                m = make_model(**params).fit(X[i[f]], y[i[f]])
                a.append(((m.predict(X[i[f]]) - y[i[f]]) ** 2).mean())
                b.append(((m.predict(X[i[g]]) - y[i[g]]) ** 2).mean())
            tr.append(np.median(a))
            te.append(np.median(b))
        rows.append((n, np.median(tr), np.median(te)))
    return pd.DataFrame(rows, columns=["n", "train", "test"])


def noisy_series_r(series, y, form, weight, reps, seed):
    """Correlation of predicted and observed scores with noise added to every regional series, per repetition."""
    f, w, b = form
    rng = np.random.default_rng(seed)
    out = np.empty(reps)
    for k in range(reps):
        p = [ledoit_wolf_partial(zscore(s + weight * rng.normal(s.mean(0), s.std(0), s.shape)))[f] @ w + b for s in series]
        out[k] = np.corrcoef(p, y)[0, 1]
    return out


def dropped_regions_r(series, y, form, nodes, count, reps, seed):
    """The same with `count` of the model's regions set to zero."""
    f, w, b = form
    rng = np.random.default_rng(seed)
    out = np.empty(reps)
    for k in range(reps):
        gone = rng.choice(nodes, count, replace=False)
        p = []
        for s in series:
            z = zscore(s)
            z[:, gone] = 0
            p.append(ledoit_wolf_partial(z)[f] @ w + b)
        out[k] = np.corrcoef(p, y)[0, 1] if np.std(p) > 1e-12 else np.nan
    return out
E
python3 - <<'E'
p='entries/spisak-2020/preproc.py';s=open(p).read()
s=s.replace('''def subject(func_url, anat_url, std, order, keep_images=False):''','''def subject(func_url, anat_url, std, order):''')
a=s.index("    if keep_images:")
s=s[:a]+'''    k = int(np.argwhere(gm).mean(0)[2]) + 4
    out["slice"] = dict(epi=mean[:, :, k], atlas=atlas[:, :, k], wm=pull(an["wm"] > 0.5)[:, :, k])
    return out


def run_all(ids, order, n_jobs=4):
    """`subject` for every participant, a few at a time (about 2 GB of memory each)."""
    from joblib import Parallel, delayed

    files, std = list_files(), standard_images()
    url = lambda i, kind: files[f"sub-{i:03d}/" + ("func/sub-%03d_task-rest_bold.nii" if kind == "f" else "anat/sub-%03d_T1w.nii") % i]["urls"][0]
    return Parallel(n_jobs=n_jobs, batch_size=1, pre_dispatch=n_jobs)(
        delayed(subject)(url(i, "f"), url(i, "a"), std, order) for i in ids)
'''
open(p,'w').write(s)
E
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat as nbf, os, re, sys, yaml
cells=[]
R=yaml.safe_load(open(os.environ['TMPDIR']+'/results.yaml')) if os.path.exists(os.environ['TMPDIR']+'/results.yaml') else {}
def md(t): cells.append(nbf.v4.new_markdown_cell(t.strip()))
def code(t,*tags): cells.append(nbf.v4.new_code_cell(t.strip(),metadata={'tags':list(tags)} if tags else {}))
C={c['id']:c for c in yaml.safe_load(open('claims/spisak-2020.yaml'))['claims']}
def claim(i,text=''):
    c=C[i]; md(f"### `{i}`\n\n> {' '.join(c['statement'].split())}\n\nSource: {' '.join(c['source'].split())}.\n\n{text}")
def result(i): md(R.get(i,f'**Result: TODO {i}.**'))
exec(open(os.environ['TMPDIR']+'/cells.py').read())
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,'entries/spisak-2020/reproduce_spisak_2020.ipynb')
PYEOF
cat > $TMPDIR/cells.py <<'PYEOF'
md(R.get('header','# header TODO'))
code('''
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[v] = "1"  # one thread per process; the work is spread over 4 processes

import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.preprocessing import RobustScaler

import preproc
import rpn

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
started = time.time()
clock = lambda what: print(f"[{what}: {(time.time() - started) / 60:.1f} min since the start]")
fmt = lambda d: "  ".join(f"{k} {v:.3f}" for k, v in d.items())

files = preproc.list_files()  # OpenNeuro ds002608, snapshot 1.0.2
regs = rpn.regions()
bold = sorted(f for f in files if f.endswith("_bold.nii"))
ids = [int(f[4:7]) for f in bold]
print(len(files), "files;", len(ids), "participants:", ids)
''')
md('''
## Data check

The images are read and preprocessed first, because most checks need them. `preproc.py` says how each step stands in
for the paper's. This cell takes about 35 minutes, the largest part of the run.
''')
code('''
subjects = preproc.run_all(ids, regs.mist.to_numpy()[1:])
clock("images read and preprocessed")
''')
code('''
ids_in_files = [f["id"] for n, f in files.items() if n.endswith(".nii")]
info = pd.DataFrame([dict(id=i, **{k: s["info"][k] for k in ("shape", "zooms", "t1_shape", "brain_ml", "gm_voxels", "noise_voxels",
                     "empty", "smallest", "mni_r", "bbr_start", "bbr_end", "gm_wm_epi")}) for i, s in zip(ids, subjects)])
print("EPI shapes:", info["shape"].value_counts().to_dict())
print("EPI voxel (mm) and TR (s):", info.zooms.map(lambda z: tuple(round(v, 1) for v in z)).value_counts().to_dict())
print("T1 shapes:", info.t1_shape.value_counts().to_dict())
print("Distinct image checksums:", len(set(ids_in_files)), "of", len(ids_in_files), "images")
g = np.corrcoef(np.array([s["series"][:, 0] for s in subjects]))
print("Largest correlation of the grey-matter signal between two participants: %.2f" % (g - np.eye(len(g))).max())
print()
print(info.drop(columns=["shape", "zooms", "t1_shape"]).round(2).to_string(index=False))
print("\\nFile ids (git-annex keys, which hold the MD5) of the images read:")
for i in ids:
    print(f"sub-{i:03d}", *(files[f"sub-{i:03d}/{p}"]["id"].split("--")[1][:32] for p in (f"func/sub-{i:03d}_task-rest_bold.nii", f"anat/sub-{i:03d}_T1w.nii")))
''','sanity')
code('''
fig, axes = plt.subplots(3, 14, figsize=(16, 4))
for ax in axes.flat:
    ax.axis("off")
for ax, i, s in zip(axes.flat, ids, subjects):
    ax.imshow(s["slice"]["epi"].T, origin="lower", cmap="gray")
    ax.contour(s["slice"]["wm"].T, [0.5], colors="gold", linewidths=0.4)
    ax.set_title(f"{i:03d}", fontsize=7)
fig.suptitle("Mean EPI of each participant, one slice, with the white-matter border of the T1 after registration")
plt.show()
''')
md(R.get('datacheck','TODO datacheck'))
code('''
import json

for name in ("task-rest_bold.json", "T1w.json"):
    j = json.loads(rpn.fetch(files[name]["urls"][0]))
    print(name, {k: j.get(k) for k in ("Manufacturer", "SeriesDescription", "SequenceName", "RepetitionTime", "EchoTime", "InversionTime", "FlipAngle", "SliceTiming")})
print("Paper, Table 4, Study 1 (Philips): T1 TR 8500 ms, TE 3.9 ms; EPI TR 2500 ms, TE 35 ms, flip 90, interleaved slices.")
print("Paper, Table 4, Study 2 (Siemens): T1 TR 2300 ms, TE 2.07 ms.")
''','finding-sidecars')
code('''
print("Files that are not images:", sorted(f for f in files if not f.endswith(".nii")))
print("participants.tsv present:", "participants.tsv" in files, "; any other table:", any(f.endswith((".tsv", ".csv")) for f in files))
''','finding-no-phenotype')
code('''
people = pd.DataFrame(dict(folder=sorted({f.split("/")[0] for f in files if f.startswith("sub-")})))
print(len(people), "participants with images; the paper has 39 recruited and 35 analysed (Supplementary Table 2)")
''','finding-participant-count')
md('''
### Tables and processed series of the authors' repository

The pain thresholds, the score and the other measures are not in the dataset. They come from the tables in the
authors' repository at the commit the claims file names, joined by participant number. The repository's own regional
series and FD of the same people are read too, as a check of the preprocessing here and for Studies 2 and 3.
''')
code('''
lists = rpn.file_lists()
studies = {}
norm = rpn.norm_of(rpn.load_table("bochum"))
for s in ("bochum", "essen", "szeged"):
    ts, fd = rpn.authors_series(lists[s])
    t = pd.concat([rpn.load_table(s), rpn.fd_measures(fd, ts)], axis=1)
    t["score"], t["score_code"] = rpn.score(t, norm), rpn.score(t, norm, code_choice=True)
    motion, thresholds, before = rpn.exclusions(t)
    kept = ~(motion | thresholds | before)
    studies[s] = dict(table=t, ts=ts, fd=fd, kept=kept)
    studies[s]["X"] = rpn.features([ts[i] for i in np.flatnonzero(kept)], [fd[i] for i in np.flatnonzero(kept)])
    print(f"{s}: {len(t)} rows, {before.sum()} excluded beforehand, motion {(motion & ~before).sum()}, thresholds {(thresholds & ~before).sum()}, kept {kept.sum()}")
study1 = studies["bochum"]["table"]
assert study1.ID.tolist() == ids  # rows, images and series are in one order
print("\\nStudy 1 mean and SD (ddof 0) of the thresholds:", {k: tuple(round(float(x), 4) for x in v) for k, v in norm.items()})
print("The same with ddof 1:", {k: round(float(study1[k].std()), 6) for k in norm}, "(the SDs Supplementary Note 1 prints)")
print("Largest difference of the score computed here from the authors' score column: %.3f" % (study1.score - study1.mean_QST_pain_sensitivity).abs().max())
print("\\nParticipants excluded beforehand:", study1.ID[study1.Excluded == 1].tolist(), study1.exclusion_crit[study1.Excluded == 1].tolist())
print("Participants without HPT who have a score:", study1.ID[study1.HPT.isna() & study1.score.notna()].tolist())
print(study1[["CPT", "HPT", "MPT_log_geom", "score", "Age", "BMI"]].describe().loc[["count", "min", "50%", "max"]].round(2).to_string())
''','sanity')
code('''
t = pd.DataFrame(dict(frames_fd=[len(f) for f in studies["szeged"]["fd"]], frames_series=[len(x) for x in studies["szeged"]["ts"]],
                      low_fd=[int((f <= rpn.FD_LIMIT).sum()) for f in studies["szeged"]["fd"]]))
t["left_after_code"] = [len(rpn.drop_frames(x, f)) for x, f in zip(studies["szeged"]["ts"], studies["szeged"]["fd"])]
print("Study 3 series shorter than their FD:", int((t.frames_series < t.frames_fd).sum()), "of", len(t))
print("Excluded for motion, percentage scrubbed from FD alone: ", int(((100 - 100 * t.low_fd / t.frames_fd > 30) | (studies["szeged"]["table"].meanFD > 0.15)).sum()))
print("Excluded for motion, percentage scrubbed as the code counts it:", int(((100 - 100 * t.left_after_code / t.frames_fd > 30) | (studies["szeged"]["table"].meanFD > 0.15)).sum()))
print(t.head(10).to_string())
''','finding-study3-scrubbed-twice')
md('''
### Link between the images and the authors' files

The next section tests the link that every claim on Study 1 rests on.
''')
claim('study1-images-link')
code('''
own = [s["series"] for s in subjects]
fd_own, fd_ls, fd_auth = [s["fd"] for s in subjects], [s["fd_ls"] for s in subjects], studies["bochum"]["fd"]
ts_auth = studies["bochum"]["ts"]
z = lambda x: (x - x.mean(0)) / (x.std(0) + 1e-12)
sim_fd = np.array([[np.corrcoef(a[1:], b[1:])[0, 1] for b in fd_auth] for a in fd_own])
sim_ts = np.array([[(z(a) * z(b)).mean() for b in ts_auth] for a in own])
match = pd.DataFrame(dict(id=ids, fd_r=np.diag(sim_fd), fd_next=[np.delete(sim_fd[i], i).max() for i in range(len(ids))],
                          series_r=np.diag(sim_ts), series_next=[np.delete(sim_ts[i], i).max() for i in range(len(ids))],
                          median_region_r=[np.median(rpn.corr(a.T, b.T)) for a, b in zip(own, ts_auth)],
                          gm_r=[np.corrcoef(a[:, 0], b[:, 0])[0, 1] for a, b in zip(own, ts_auth)],
                          fd_here=[f.mean() for f in fd_own], fd_least_squares=[f.mean() for f in fd_ls], fd_authors=[f.mean() for f in fd_auth]))
print(match.round(3).to_string(index=False))
best_ts, best_fd = sim_ts.argmax(1) == np.arange(len(ids)), sim_fd.argmax(1) == np.arange(len(ids))
print(f"\\nBest match is the file with the same number: series {best_ts.sum()}, FD {best_fd.sum()}, of {len(ids)}")
print("Median over participants of the median correlation per region: %.2f; mean grey matter %.2f; FD %.2f" % (match.median_region_r.median(), match.gm_r.median(), match.fd_r.median()))
print("Mean FD here / authors': %.2f (mcflirt-like) and %.2f (least squares)" % (match.fd_here.mean() / match.fd_authors.mean(), match.fd_least_squares.mean() / match.fd_authors.mean()))
sex, vol = study1.Male.to_numpy(float), info.brain_ml.to_numpy()
u = stats.mannwhitneyu(vol[sex == 1], vol[sex == 0])
print("Table against images: brain volume of %d men %.0f ml and %d women %.0f ml, P(man > woman) = %.2f, p = %.1e" % (
      (sex == 1).sum(), vol[sex == 1].mean(), (sex == 0).sum(), vol[sex == 0].mean(), u.statistic / (sex == 1).sum() / (sex == 0).sum(), u.pvalue))
''','claim:study1-images-link')
result('study1-images-link')
md('## Study 1')
claim('study1-motion-exclusions',R.get('t-motion',''))
code('''
tables = {}
rows = []
for name, fd in (("mcflirt-like (main)", fd_own), ("least squares", fd_ls), ("authors' mcflirt", fd_auth)):
    t = pd.concat([study1.drop(columns=["meanFD", "medianFD", "maxFD", "perc_scrubbed"]), rpn.fd_measures(fd)], axis=1)
    motion, thresholds, before = rpn.exclusions(t)
    k = ~(motion | thresholds | before)
    tables[name] = t.assign(kept=k)
    rows.append(dict(FD=name, of=int((~before).sum()), motion=int((motion & ~before).sum()), who=t.ID[motion & ~before].tolist(),
                     thresholds=int((thresholds & ~before).sum()), kept=int(k.sum()), meanFD=t.meanFD[k].mean(), scrubbed=t.perc_scrubbed[k].mean()))
print(pd.DataFrame(rows).round(3).to_string(index=False))
main_table = tables["mcflirt-like (main)"]
kept = studies["bochum"]["kept"]  # the paper's 35, by the authors' own FD
print("\\nOver the paper's 35 participants, FD computed here: mean %.4f mm, scrubbed %.2f %%" % (main_table.meanFD[kept].mean(), main_table.perc_scrubbed[kept].mean()))
near = main_table[(main_table.perc_scrubbed > 20) | (main_table.meanFD > 0.13)][["ID", "Excluded", "meanFD", "perc_scrubbed"]].copy()
near["meanFD_authors"], near["scrubbed_authors"] = study1.meanFD[near.index], study1.perc_scrubbed[near.index]
print("\\nParticipants near a limit:\\n" + near.round(3).to_string(index=False))
''','claim:study1-motion-exclusions')
result('study1-motion-exclusions')
claim('study1-pain-sensitivity-range')
code('''
def spread(s):
    s = s.dropna()
    return dict(lowest=s.min(), highest=s.max(), robust=np.ptp(np.percentile(s, [5, 95])), mean=s.mean(), n=len(s))

b = study1[kept]
norm35 = rpn.norm_of(b)
norm1 = {k: (v[0], study1[k].std()) for k, v in norm.items()}
complete = b[b.HPT.notna()]
own34 = study1[main_table.kept]
print(pd.DataFrame({"main, all of the table, ddof 0": spread(b.score), "ddof 1 (the authors' score column)": spread(rpn.score(b, norm1)),
                    "the 35 give mean and SD": spread(rpn.score(b, norm35)), "without the participant who has no HPT": spread(complete.score),
                    "kept by the FD computed here": spread(own34.score)}).T.round(3).to_string())
''','claim:study1-pain-sensitivity-range')
result('study1-pain-sensitivity-range')
md(R.get('t-main','TODO main'))
code('''
pick = lambda x, k: [x[i] for i in np.flatnonzero(k)]
own5, k34 = [s["series5"] for s in subjects], main_table.kept.to_numpy()
y = study1.score[kept].to_numpy()
sets = {
    "main": (rpn.features(pick(own, kept), pick(fd_own, kept)), y),
    "authors' series": (studies["bochum"]["X"], y),
    "5 CompCor components": (rpn.features(pick(own5, kept), pick(fd_own, kept)), y),
    "authors' FD for scrubbing": (rpn.features(pick(own, kept), pick(fd_auth, kept)), y),
    "kept by the FD here (n = %d)" % k34.sum(): (rpn.features(pick(own, k34), pick(fd_own, k34)), study1.score[k34].to_numpy()),
}
X = sets["main"][0]
Xa = sets["authors' series"][0]
print("Features per participant:", X.shape[1], "; participants:", X.shape[0])
print("Agreement of the features with those of the authors' series: per participant r = %.2f (median); per connection across participants r = %.2f (median)" % (
      np.median(rpn.corr(X, Xa)), np.median(rpn.corr(X.T, Xa.T))))
grids = {k: rpn.grid_predictions(*v) for k, v in sets.items()}
clock("grid searches")
''')
claim('study1-optimal-hyperparameters')
code('''
short = [20, 25, 30, 35, 40, 45, 50, 60, 70, 80]
at = lambda p: (rpn.K_GRID.index(p["k"]), rpn.L1_GRID.index(p["l1_ratio"]), rpn.ALPHA_GRID.index(p["alpha"]))
rows, chosen = [], {}
for name, (x, yy) in sets.items():
    p = grids[name]
    best, mse, table = rpn.best_of(p, yy)
    chosen[name] = best
    q = p[[rpn.K_GRID.index(k) for k in short]][:, [6]]
    b2, m2, _ = rpn.best_of(q, yy, ks=short, l1s=[0.999])
    rows.append({"features": name, "grid": "Methods", **best, "MSE": mse, "MSE at paper's values": table[at(rpn.PAPER_PARAMS)]})
    rows.append({"features": name, "grid": "code's short grid", **b2, "MSE": m2, "MSE at paper's values": table[at(rpn.PAPER_PARAMS)]})
for name in ("main", "authors' series"):  # the code's commented grid has a ratio of 1 where the Methods have 0.1
    x, yy = sets[name]
    one = rpn.grid_predictions(x, yy, l1s=[1.0])
    q, l1s = np.concatenate([one, grids[name][:, 1:]], axis=1), [1.0] + rpn.L1_GRID[1:]
    b3, m3, _ = rpn.best_of(q, yy, l1s=l1s)
    rows.append({"features": name, "grid": "code's exhaustive grid", **b3, "MSE": m3, "MSE at paper's values": rows[0]["MSE at paper's values"] if name == "main" else rows[2]["MSE at paper's values"]})
print(pd.DataFrame(rows).round(4).to_string(index=False))
print("\\nMSE of predicting the mean of the 35: %.3f" % y.var())
for name in ("main", "authors' series"):
    mse = ((grids[name] - y) ** 2).mean(-1)
    print(f"\\n{name}: the ten best of {mse.size} grid points")
    for i in np.argsort(mse.ravel())[:10]:
        a, b_, c = np.unravel_index(i, mse.shape)
        print("  K %3d  ratio %.3f  alpha %.3f  MSE %.4f" % (rpn.K_GRID[a], rpn.L1_GRID[b_], rpn.ALPHA_GRID[c], mse[a, b_, c]))
''','claim:study1-optimal-hyperparameters')
result('study1-optimal-hyperparameters')
claim('fig2b-internal-validation')
code('''
SEEDS0 = (0, 1000, 2000, 3000, 4000)  # the criterion fixes seed 0 (the paper's); the other four show how much it matters

def tested(yy, p, seeds=SEEDS0):
    d = rpn.performance(yy, p)
    d["medianAE"] = np.median(np.abs(yy - p))
    for name, f in (("p_MSE", rpn.NEG_MSE), ("p_MAE", rpn.NEG_MAE), ("p_r", rpn.corr)):
        ps = [rpn.pooled_permutation(yy, p, f, seed=s) for s in seeds]
        d[name], d[name + "_range"] = ps[0], f"{min(ps):.4f}-{max(ps):.4f}"
    d["p_MSE_pairing"], d["p_r_pairing"] = (rpn.pairing_permutation(yy, p, f, seed=rpn.seed("fig2b-internal-validation")) for f in (rpn.NEG_MSE, rpn.corr))
    return d

rows, left_out = {}, {}
for name, (x, yy) in sets.items():
    left_out[name] = grids[name][at(chosen[name])]
    rows[name + ", own grid search"] = tested(yy, left_out[name])
    rows[name + ", paper's values"] = tested(yy, grids[name][at(rpn.PAPER_PARAMS)])

def nested(x, yy):
    """The choice of hyperparameters inside the loop, on the code's short grid."""
    def one(i):
        tr = np.delete(np.arange(len(yy)), i)
        p = rpn.grid_predictions(x[tr], yy[tr], ks=short, l1s=[0.999], n_jobs=1)
        return rpn.make_model(**rpn.best_of(p, yy[tr], ks=short, l1s=[0.999])[0]).fit(x[tr], yy[tr]).predict(x[[i]])[0]
    return np.array(Parallel(n_jobs=4)(delayed(one)(i) for i in range(len(yy))))

for name in ("main", "authors' series"):
    rows[name + ", nested search (short grid)"] = tested(sets[name][1], nested(*sets[name]))
table = pd.DataFrame(rows).T
print(table[["MSE", "EV", "EV_sklearn", "r", "MAE", "medianAE"]].astype(float).round(3).to_string())
print()
print(table[[c for c in table if c.startswith("p_")]].to_string())
clock("internal validation")

fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
for ax, name in zip(axes, ("main", "authors' series")):
    ax.scatter(y, left_out[name], s=18)
    ax.plot([-1.6, 1.7], [-1.6, 1.7], "k--", lw=1)
    ax.set(xlabel="observed score", title=f"{name}: r = {np.corrcoef(y, left_out[name])[0, 1]:.2f}")
axes[0].set_ylabel("left-out prediction")
plt.show()
print("Range of the observed scores %.2f to %.2f; of the predictions %s" % (y.min(), y.max(), {n: (round(left_out[n].min(), 2), round(left_out[n].max(), 2)) for n in ("main", "authors' series")}))
''','claim:fig2b-internal-validation')
result('fig2b-internal-validation')
claim('fig2a-learning-curve')
code('''
sizes = [20, 22, 24, 26, 28, 30, 32, 34, 35]
jobs = [("main", chosen["main"], rpn.seed("fig2a-learning-curve", s)) for s in rpn.SEED_STEPS]
jobs += [("main", rpn.PAPER_PARAMS, rpn.seed("fig2a-learning-curve")), ("authors' series", rpn.PAPER_PARAMS, rpn.seed("fig2a-learning-curve"))]
curves = Parallel(n_jobs=4)(delayed(rpn.learning_curve)(sets[n][0], y, p, sizes, 10, s) for n, p, s in jobs)
print("Main, hyperparameters", chosen["main"])
print(curves[0].assign(gap=curves[0].test - curves[0].train).round(4).to_string(index=False))
rows = []
for (n, p, s), c in zip(jobs, curves):
    gap = (c.test - c.train).to_numpy()
    rows.append(dict(features=n, params="paper's" if p == rpn.PAPER_PARAMS else "own grid", seed=s, test20=c.test.iloc[0], test35=c.test.iloc[-1], gap20=gap[0], gap35=gap[-1],
                     test_lower=c.test.iloc[-1] < c.test.iloc[0], gap_smaller=gap[-1] < gap[0]))
print()
print(pd.DataFrame(rows).round(4).to_string(index=False))
clock("learning curves")
''','claim:fig2a-learning-curve')
result('fig2a-learning-curve')
md('## The predictive network')
claim('rpn-21-connections')
code('''
fitted = {n: rpn.make_model(**rpn.PAPER_PARAMS).fit(*sets[n]) for n in sets}
net = {n: rpn.weights(m, regs) for n, m in fitted.items()}
for n in sets:
    own_fit = rpn.weights(rpn.make_model(**chosen[n]).fit(*sets[n]), regs)
    print(f"{n}: {len(net[n])} non-zero of {sets[n][0].shape[1]} at the paper's values; {len(own_fit)} at its own grid search's values")
names = regs.set_index("mist")["name"]
for n in ("main", "authors' series"):
    print("\\n" + n)
    print(net[n].assign(name_a=net[n].a.map(names), name_b=net[n].b.map(names)).drop(columns=["feature", "label_a", "label_b"]).round(4).to_string(index=False))
both = set(net["main"].feature) & set(net["authors' series"].feature)
sel = [set(np.flatnonzero(fitted[n]["fsel"].get_support())) for n in ("main", "authors' series")]
print(f"\\nConnections in both networks: {len(both)}; among the 25 pre-selected features: {len(sel[0] & sel[1])}")
print("Score of the 35 predicted by the model fitted to the authors' series from the features here: r = %.2f with the observed score (the same people it was fitted to)" % np.corrcoef(fitted["authors' series"].predict(X), y)[0, 1])
''','claim:rpn-21-connections')
result('rpn-21-connections')
claim('rpn-four-strongest-connections')
code('''
paper_four = {(119, 25): 0.270, (75, 48): 0.245, (9, 28): -0.200, (62, 93): 0.150}
rows = []
for (a, b_), w in paper_four.items():
    f = rpn.feature_of(a, b_, regs)
    row = {"pair": f"{regs.set_index('mist').label[a]} ({a}) - {regs.set_index('mist').label[b_]} ({b_})", "paper": w}
    for n in ("main", "authors' series", "5 CompCor components", "authors' FD for scrubbing"):
        k = net[n].index[net[n].feature == f]
        row[n] = f"{net[n].weight[k[0]]:+.3f}, rank {k[0] + 1}" if len(k) else "absent"
    row["r with score, here"], row["r, authors' series"] = np.corrcoef(X[:, f], y)[0, 1], np.corrcoef(Xa[:, f], y)[0, 1]
    row["r of the feature, here with authors'"] = np.corrcoef(X[:, f], Xa[:, f])[0, 1]
    rank = (np.abs(rpn.corr(X.T, y[None])) > abs(row["r with score, here"])).sum() + 1
    row["rank here of 7503"] = int(rank)
    rows.append(row)
print(pd.DataFrame(rows).round(2).T.to_string())
''','claim:rpn-four-strongest-connections')
result('rpn-four-strongest-connections')
claim('rpn-four-strongest-half-of-variance')
code('''
rows = {}
for n in ("main", "authors' series"):
    x, m = sets[n][0], fitted[n]
    full = m.predict(x)
    top = net[n].iloc[:4]
    A = np.column_stack([np.ones(len(x)), x[:, top.feature]])
    fit = A @ np.linalg.lstsq(A, full, rcond=None)[0]
    part = m["scaler"].transform(x)[:, top.feature] @ top.weight
    rows[n] = {"(a) R2 of a regression on the four": 1 - ((full - fit) ** 2).sum() / ((full - full.mean()) ** 2).sum(),
               "(b) squared r with their weighted sum": np.corrcoef(full, part)[0, 1] ** 2,
               "(c) share of the absolute weights": top.weight.abs().sum() / net[n].weight.abs().sum()}
print(pd.DataFrame(rows).round(3).to_string())
print("Table 2 gives 0.49 for (c). The band is 0.45 to 0.55.")
''','claim:rpn-four-strongest-half-of-variance')
result('rpn-four-strongest-half-of-variance')
claim('rpn-global-signal')
code('''
f = rpn.feature_of(114, 0, regs)
for n in sets:
    w = net[n]
    gm = w[(w.a == 0) | (w.b == 0)]
    print(f"{n}: weight with L IPL (114) {w.weight[w.feature == f].sum():+.3f}; connections of the mean grey matter: {[(int(max(a, b_)), round(v, 3)) for a, b_, v in zip(gm.a, gm.b, gm.weight)]}")
print("r of this feature with the score: here %.2f, authors' series %.2f" % (np.corrcoef(X[:, f], y)[0, 1], np.corrcoef(Xa[:, f], y)[0, 1]))
''','claim:rpn-global-signal')
result('rpn-global-signal')
claim('supp-table4-bootstrap-weights')
code('''
def boot(n, seed):
    m = fitted[n]
    w = rpn.bootstrap_weights(sets[n][0], sets[n][1], m, 10000, seed)
    c = m["model"].coef_
    keep = c != 0
    w, c = w[:, keep], c[keep]
    p = np.array([1 - (np.sign(v[v != 0]) == np.sign(k)).mean() for v, k in zip(w.T, c)])
    ci = np.array([np.percentile(v[v != 0], [2.5, 97.5]) for v in w.T])
    return pd.DataFrame(dict(feature=np.flatnonzero(m["fsel"].get_support())[keep], weight=c, low=ci[:, 0], high=ci[:, 1], p=p))

jobs = [("main", rpn.seed("supp-table4-bootstrap-weights", s)) for s in rpn.SEED_STEPS] + [("authors' series", rpn.seed("supp-table4-bootstrap-weights"))]
res = Parallel(n_jobs=4)(delayed(boot)(*j) for j in jobs)
for (n, s), r in zip(jobs, res):
    r = r.reindex(r.weight.abs().sort_values(ascending=False).index).reset_index(drop=True)
    below = (r.p < 0.05).to_numpy()
    print(f"{n}, seed {s}: {below.sum()} of {len(r)} with p < 0.05; ranks by weight without: {(np.flatnonzero(~below) + 1).tolist()}")
for k in (0, 5):
    r = res[k]
    print("\\n" + jobs[k][0] + "\\n" + r.reindex(r.weight.abs().sort_values(ascending=False).index).drop(columns="feature").round(4).to_string(index=False))
clock("bootstrap")
''','claim:supp-table4-bootstrap-weights')
result('supp-table4-bootstrap-weights')
claim('rpn-links-per-node')
code('''
for n in sets:
    w = net[n]
    nodes = set(w.a) | set(w.b)
    print("%s: %d connections, %d nodes: %.3f links per node; without the mean grey matter as a node: %.3f" % (n, len(w), len(nodes), 2 * len(w) / len(nodes), (2 * len(w) - ((w.a == 0) | (w.b == 0)).sum()) / len(nodes - {0})))
''','claim:rpn-links-per-node')
result('rpn-links-per-node')
claim('fig3-key-nodes')
code('''
print("MIST names that hold THAL, HAB or INSULA:", {int(i): v for i, v in names.items() if any(s in v.upper() for s in ("THAL", "HAB", "INSULA"))})
print("Table 2 gives index 36 to pThal/Hb; its MIST name is", names[36])
key = {"PO/SII": [119], "posterior putamen": [25], "SI": [102, 116], "habenula": [36], "pgACC": [115], "anterior insula": [12], "dlPFC": [58, 105]}
posterior = [int(i) for i, v in names.items() if "POSTERIOR_INSULA" in v.upper()]
rows = {}
for n in sets:
    nodes = set(net[n].a) | set(net[n].b)
    rows[n] = {**{k: ", ".join(str(i) for i in v if i in nodes) or "-" for k, v in key.items()}, "found": sum(any(i in nodes for i in v) for v in key.values()),
               "posterior insula": ", ".join(str(i) for i in posterior if i in nodes) or "-"}
print(pd.DataFrame(rows).T.to_string())
# how many of the seven a random network of the same size would touch
rng = np.random.default_rng(rpn.seed("fig3-key-nodes"))
hits = []
mist = regs.mist.to_numpy()
for _ in range(5000):
    f = rng.choice(X.shape[1], len(net["main"]), replace=False)
    nodes = set(mist[rpn.PAIRS[0][f]]) | set(mist[rpn.PAIRS[1][f]])
    hits.append(sum(any(i in nodes for i in v) for v in key.values()))
print("Random networks of the same number of connections: mean %.1f of seven, 95th percentile %d" % (np.mean(hits), np.percentile(hits, 95)))
''','claim:fig3-key-nodes')
result('fig3-key-nodes')
md('## Confounders in Study 1')
claim('table1-study1-no-confounds')
code('''
common = {"median FD": "medianFD", "maximum FD": "maxFD", "% scrubbed": "perc_scrubbed", "age": "Age", "sex": "Male", "BMI": "BMI", "days since menses": "day_menses",
          "alcohol": "alk_per_w", "education": "edu", "PCS": "pcs_catastrophizing", "PSQ": "psq", "ADS-K": "ads_k", "STAI state": "anx_state", "STAI trait": "anx_trait",
          "CDT": "CDT_log_mean", "WDT": "WDT_log_mean"}
first = {**common, "T50": "t50", "GABA": "GABA_mean", "GLX": "Glx_mean"}
other = {**common, "systolic BP, MRI": "BP_MRI_sys", "diastolic BP, MRI": "BP_MRI_dias", "MRI to QST delay": "MRI_QST_dif", "PSQI": "PSQI", "PSQ20": "PSQ20",
         "MDT": "MDT_log_geom", "systolic BP, QST": "BP_QST_sys", "diastolic BP, QST": "BP_QST_dias"}

def confounders(table, pred, variables, claim, steps=rpn.SEED_STEPS):
    rows = []
    for label, col in {"mean FD (beside)": "meanFD", **variables}.items():
        if col not in table or table[col].notna().sum() == 0:
            rows.append({"variable": label, "n": 0})
            continue
        r = [rpn.r2_permutation(table[col], pred, seed=rpn.seed(claim, s)) for s in steps]
        rows.append({"variable": label, **r[0], "p_low": min(q["p_perm"] for q in r), "p_high": max(q["p_perm"] for q in r)})
    return pd.DataFrame(rows).set_index("variable")

conf1 = {}
for n, t in (("main", main_table[kept]), ("authors' series", study1[kept])):
    conf1[n] = confounders(t, left_out[n], first, "table1-study1-no-confounds")
    c = conf1[n].drop("mean FD (beside)")
    print(f"{n}: significant at 0.05: {c.index[c.p_perm < 0.05].tolist()}; parametric test: {c.index[c.p_param < 0.05].tolist()}; not in the table: {c.index[c.n == 0].tolist()}")
    print(conf1[n].round(3).to_string() + "\\n")
c = confounders(study1[kept], rpn.loo_predict(Xa, y, rpn.PAPER_PARAMS), first, "table1-study1-no-confounds", steps=(0,)).drop("mean FD (beside)")
print("authors' series at the paper's hyperparameters: significant", c.index[c.p_perm < 0.05].tolist())
print(c[["n", "R2", "p_perm"]].round(3).T.to_string())
c2 = confounders(main_table[kept], grids["main"][at(rpn.PAPER_PARAMS)], first, "table1-study1-no-confounds", steps=(0,)).drop("mean FD (beside)")
print("main at the paper's hyperparameters: significant", c2.index[c2.p_perm < 0.05].tolist())
''','claim:table1-study1-no-confounds')
result('table1-study1-no-confounds')
claim('table1-study1-largest-effects')
code('''
print("Column on contraceptives in the Study 1 table:", "contrac" in study1, "(so reading (b) cannot be run)")
rows = {n: {"menses R2": t.R2["days since menses"], "menses n": t.n["days since menses"], "menses p": t.p_perm["days since menses"], "GLX R2": t.R2["GLX"], "GLX p": t.p_perm["GLX"]}
        for n, t in {**conf1, "authors' series, paper's values": c, "main, paper's values": c2}.items()}
print(pd.DataFrame(rows).T.round(4).to_string())
''','claim:table1-study1-largest-effects')
result('table1-study1-largest-effects')
md(R.get('t-external','## Studies 2 and 3\n\nTODO'))
claim('studies23-pain-sensitivity-range')
code('''
rows = {}
for s, label in (("essen", "Study 2"), ("szeged", "Study 3")):
    t, k = studies[s]["table"], studies[s]["kept"]
    rows[label + ", Methods (main)"] = spread(t.score[k])
    rows[label + ", code's choice of runs and readings"] = spread(t.score_code[k])
k22 = ~((studies["szeged"]["table"].meanFD > 0.15) | (np.array([100 * (f > 0.15).mean() for f in studies["szeged"]["fd"]]) > 30) | rpn.exclusions(studies["szeged"]["table"])[1]).to_numpy()
rows["Study 3, scrubbed share from FD alone"] = spread(studies["szeged"]["table"].score[k22])
print(pd.DataFrame(rows).T.round(3).to_string())
print("Paper: -1.82, 1.57, 2.3 and -1.2, 0.55, 1.43")
''','claim:studies23-pain-sensitivity-range')
result('studies23-pain-sensitivity-range')
claim('fig2c-external-validation-study2')
code('''
def external(s, model, score="score", centre=False):
    d = studies[s]
    yy = d["table"][score][d["kept"]].to_numpy()
    yy = yy - yy.mean() if centre else yy
    r = tested(yy, model.predict(d["X"]))
    r["EV about Study 1 mean"] = rpn.performance(yy, model.predict(d["X"]), base=y.mean())["EV"]
    return r

show = ["MSE", "EV_sklearn", "EV", "EV about Study 1 mean", "r", "MAE", "medianAE", "p_MSE", "p_MSE_range", "p_r", "p_r_range"]
a, m = fitted["authors' series"], fitted["main"]
rows = {"main: model of the authors' series": external("essen", a), "the same, code's thresholds": external("essen", a, "score_code"),
        "model of the images": external("essen", m)}
print(pd.DataFrame(rows)[list(rows)].loc[show].to_string())
''','claim:fig2c-external-validation-study2')
result('fig2c-external-validation-study2')
claim('fig2d-external-validation-study3')
code('''
rows = {"(a) as in the Methods": external("szeged", a), "(b) centred on Study 3": external("szeged", a, centre=True),
        "(a) code's thresholds": external("szeged", a, "score_code"), "(b) code's thresholds": external("szeged", a, "score_code", True), "(b) model of the images": external("szeged", m, centre=True)}
for c_ in rows.values():
    for k_ in ("MSE", "EV_sklearn", "EV", "EV about Study 1 mean", "r", "MAE", "medianAE"):
        c_[k_] = round(c_[k_], 3)
print(pd.DataFrame(rows).loc[show].to_string())
d = studies["szeged"]
x22 = rpn.features(pick(d["ts"], k22), pick(d["fd"], k22), scrub=False)
yy = d["table"].score[k22].to_numpy()
r22 = tested(yy - yy.mean(), a.predict(x22))
print(f"\\nSeries as deposited, not scrubbed a second time, exclusions from FD alone (n = {k22.sum()}), centred: " + "  ".join(f"{k_} {r22[k_]:.3f}" for k_ in ("MSE", "EV_sklearn", "r", "p_MSE", "p_r")))
''','claim:fig2d-external-validation-study3')
result('fig2d-external-validation-study3')
claim('table1-study2-no-confounds')
code('''
conf = {}
for s, cl in (("essen", "table1-study2-no-confounds"), ("szeged", "table1-study3-no-confounds")):
    t = studies[s]["table"][studies[s]["kept"]]
    conf[s] = confounders(t, a.predict(studies[s]["X"]), other, cl)
c_ = conf["essen"].drop("mean FD (beside)")
print("significant at 0.05:", c_.index[c_.p_perm < 0.05].tolist(), "; parametric:", c_.index[c_.p_param < 0.05].tolist(), "; not in the table:", c_.index[c_.n == 0].tolist())
print(conf["essen"].round(3).to_string())
v = confounders(studies["essen"]["table"][studies["essen"]["kept"]], m.predict(studies["essen"]["X"]), other, "table1-study2-no-confounds", steps=(0,)).drop("mean FD (beside)")
print("Variant, model of the images: significant", v.index[v.p_perm < 0.05].tolist())
''','claim:table1-study2-no-confounds')
result('table1-study2-no-confounds')
claim('table1-study3-no-confounds')
code('''
c_ = conf["szeged"].drop("mean FD (beside)")
print("significant at 0.05:", c_.index[c_.p_perm < 0.05].tolist(), "; parametric:", c_.index[c_.p_param < 0.05].tolist(), "; not in the table:", c_.index[c_.n == 0].tolist())
print(conf["szeged"].round(3).to_string())
v = confounders(studies["szeged"]["table"][studies["szeged"]["kept"]], m.predict(studies["szeged"]["X"]), other, "table1-study3-no-confounds", steps=(0,)).drop("mean FD (beside)")
print("Variant, model of the images: significant", v.index[v.p_perm < 0.05].tolist())
''','claim:table1-study3-no-confounds')
result('table1-study3-no-confounds')
claim('table1-studies23-largest-effects')
code('''
t2 = studies["essen"]["table"][studies["essen"]["kept"]]
free = (t2.contrac == 0).to_numpy()
p2 = a.predict(studies["essen"]["X"])
b2 = rpn.r2_permutation(t2.day_menses[free], p2[free], seed=rpn.seed("table1-studies23-largest-effects"))
print("sex, Study 2: %.3f (paper 0.081)" % conf["essen"].R2["sex"])
print("menses, Study 2: (a) all women %.3f, n = %d; (b) without contraceptives %.3f, n = %d (paper 0.11)" % (conf["essen"].R2["days since menses"], conf["essen"].n["days since menses"], b2["R2"], b2["n"]))
print("menses, Study 3: %.3f, n = %d (paper 0.33); contraceptive column in its table: %s" % (conf["szeged"].R2["days since menses"], conf["szeged"].n["days since menses"], "contrac" in studies["szeged"]["table"]))
print("MRI to QST delay, Study 2: %.3f (paper 0.099)" % conf["essen"].R2["MRI to QST delay"])
print("p:", {k: round(float(conf["essen"].p_perm[k]), 3) for k in ("sex", "days since menses", "MRI to QST delay")}, round(float(conf["szeged"].p_perm["days since menses"]), 3))
''','claim:table1-studies23-largest-effects')
result('table1-studies23-largest-effects')
md(R.get('t-pooled','## The three studies pooled\n\nTODO'))
claim('suppfig6-threshold-correlations')
code('''
def pooled(code_choice=False, main=True):
    parts = []
    for s in studies:
        d = studies[s]
        t, k, sfx = d["table"], d["kept"], "_code" if code_choice and s != "bochum" else ""
        pred = (left_out["main" if main else "authors' series"] if s == "bochum" else fitted["main" if main else "authors' series"].predict(d["X"]))
        parts.append(pd.DataFrame(dict(study=s, HPT=t.HPT[k], CPT=t["CPT" + sfx][k], MPT=t["MPT_log_geom" + sfx][k], score=t["score" + sfx][k], prediction=pred)))
    return pd.concat(parts, ignore_index=True)

pool, pool_code = pooled(), pooled(True)
full = pool.dropna()
print("participants:", len(pool), "; with all thresholds:", len(full))

def threshold_tests(df, seeds=SEEDS0):
    h, c, mm = (df[k].to_numpy() for k in ("HPT", "CPT", "MPT"))
    neg = lambda u, v: -rpn.corr(u, v)
    out = {}
    for name, u, v, f in (("HPT with CPT", h, c, neg), ("HPT with MPT", h, mm, rpn.corr), ("CPT with MPT", c, mm, neg)):
        ps = [rpn.pooled_permutation(u, v, f, seed=s) for s in seeds]
        out[name] = dict(r=np.corrcoef(u, v)[0, 1], p=ps[0], p_range=f"{min(ps):.4f}-{max(ps):.4f}", p_pairing=rpn.pairing_permutation(u, v, f, seed=rpn.seed("suppfig6-threshold-correlations")))
    mean_abs = lambda u, v: (np.abs(rpn.corr(u, v)) + np.abs(rpn.corr(u, mm)) + np.abs(rpn.corr(v, mm))) / 3
    ps = [rpn.pooled_permutation(h, c, mean_abs, seed=s) for s in seeds]
    out["mean absolute r"] = dict(r=mean_abs(h, c), p=ps[0], p_range=f"{min(ps):.4f}-{max(ps):.4f}")
    return pd.DataFrame(out).T

for label, df in (("Methods' thresholds (main)", full), ("code's thresholds", pool_code.dropna()), ("Study 1 alone", full[full.study == "bochum"])):
    print("\\n" + label, "n =", len(df))
    print(threshold_tests(df).to_string())
    om, load = rpn.omega_total(df[["HPT", "CPT", "MPT"]].corr().to_numpy())
    print("omega total (one factor): %.3f, loadings %s" % (om, load.round(2)))
''','claim:suppfig6-threshold-correlations')
result('suppfig6-threshold-correlations')
claim('suppfig8-shared-component')
code('''
def first_component(df, seeds, rounds=10000):
    d = RobustScaler().fit_transform(df[["HPT", "CPT", "MPT"]].to_numpy() * [-1, 1, -1])
    pca = PCA(3).fit(d)
    load = pca.components_[0] * np.sqrt(pca.explained_variance_[0])
    raw_sign = np.sign(load[0])
    pc = pca.transform(d)[:, 0] * raw_sign
    ps, raw = [], []
    for s in seeds:
        rng = np.random.RandomState(s)
        draws, signs = np.empty(rounds), np.empty(rounds)
        for i in range(rounds):
            e = np.column_stack([d[:, :2], rng.permutation(d[:, 2])])
            val, vec = np.linalg.eigh(np.cov(e.T))
            v = vec[:, -1]
            draws[i] = np.sign(v[0]) * v[2] * np.sqrt(val[-1])
            signs[i] = np.sign(v[np.abs(v).argmax()] * v[0])
        ps.append((draws > load[2] * raw_sign).mean())
        # scikit-learn 1.5 and later make the largest entry of a component positive; the variant keeps its sign
        raw.append(((draws * signs) > load[2]).mean())
    return load * raw_sign, ps, raw, pc

for label, df in (("Methods' thresholds (main)", full), ("code's thresholds", pool_code.dropna()), ("Study 1 alone", full[full.study == "bochum"])):
    load, ps, raw, pc = first_component(df, SEEDS0)
    print(f"{label}: loadings HPT {load[0]:.3f}, CPT {load[1]:.3f}, MPT {load[2]:.3f}; p of the MPT loading by seed {[round(v, 4) for v in ps]}; with scikit-learn's sign {[round(v, 4) for v in raw]}")
''','claim:suppfig8-shared-component')
result('suppfig8-shared-component')
claim('suppfig10-composite-captures-shared-component')
code('''
def one_sided(u, v, seeds=SEEDS0):
    r = np.corrcoef(u, v)[0, 1]
    f = lambda p, q: np.sign(r) * rpn.corr(p, q)
    ps = [rpn.pooled_permutation(u, v, f, seed=s) for s in seeds]
    return dict(r=r, p=ps[0], p_range=f"{min(ps):.4f}-{max(ps):.4f}")

for label, df in (("Methods' thresholds (main)", full), ("code's thresholds", pool_code.dropna())):
    pc = first_component(df, (0,), rounds=10)[3]
    print("\\n" + label)
    print(pd.DataFrame({"first component": one_sided(df.score, pc), **{k: one_sided(df[k], df.score) for k in ("HPT", "CPT", "MPT")}}).T.to_string())
''','claim:suppfig10-composite-captures-shared-component')
result('suppfig10-composite-captures-shared-component')
claim('suppfig11-12-prediction-by-modality')
code('''
note = dict(HPT=(44.21297, 2.799718), CPT=(14.35385, 7.595601), MPT=(3.617695, 0.801178))  # printed in Supplementary Note 1

def by_modality(df):
    zz = {k: (df[k] - mu) / sd * (1 if k == "CPT" else -1) for k, (mu, sd) in note.items()}
    targets = {"HPT and CPT": (zz["HPT"] + zz["CPT"]) / 2, "HPT and MPT": (zz["HPT"] + zz["MPT"]) / 2, "CPT and MPT": (zz["CPT"] + zz["MPT"]) / 2,
               "HPT": df.HPT, "CPT": df.CPT, "MPT": df.MPT, "composite score": df.score}
    return pd.DataFrame({k: one_sided(v, df.prediction) for k, v in targets.items()}).T

auth, auth_code = pooled(main=False).dropna(), pooled(True, main=False).dropna()
for label, df in (("main: Study 1 from the images", full), ("authors' series throughout", auth), ("authors' series, code's thresholds", auth_code)):
    print("\\n" + label + "\\n" + by_modality(df).to_string())
print("\\nmain, by study: r of the prediction with the composite", {s: round(float(g_.score.corr(g_.prediction)), 2) for s, g_ in full.groupby("study")})
''','claim:suppfig11-12-prediction-by-modality')
result('suppfig11-12-prediction-by-modality')
claim('suppfig13-no-modality-bias')
code('''
def bias(df, seed, n=1000):
    rng = np.random.RandomState(seed)
    s, r = df.score.to_numpy(), np.corrcoef(df.score, df.prediction)[0, 1]
    e = rng.normal(size=(n, len(s)))
    c0 = s - s.mean()
    e = e - e.mean(1, keepdims=True)
    e = e - (e @ c0 / (c0 @ c0))[:, None] * c0
    sim = r * e.std(1, ddof=1)[:, None] * s + e * s.std(ddof=1) * np.sqrt(1 - r**2)
    out = {"r with composite": r}
    for k in ("HPT", "CPT", "MPT"):
        obs, null = np.corrcoef(df[k], df.prediction)[0, 1], rpn.corr(sim, df[k].to_numpy()[None])
        out[k] = ((null < obs) if k == "CPT" else (null > obs)).mean()
    return out

print("main, by seed (the criterion's seed is 1):")
print(pd.DataFrame({s: bias(full, s) for s in (1, 1001, 2001, 3001, 4001)}).T.round(3).to_string())
print("\\nauthors' series, seed 1:", {k: round(float(v), 3) for k, v in bias(auth, 1).items()}, "; with the code's thresholds:", {k: round(float(v), 3) for k, v in bias(auth_code, 1).items()})
clock("pooled tests")
''','claim:suppfig13-no-modality-bias')
result('suppfig13-no-modality-bias')
claim('suppfig14-robust-to-noise')
code('''
levels = np.linspace(0, 4, 10)
obs = np.concatenate([studies[s]["table"].score[studies[s]["kept"]] for s in studies])

def inputs(n):
    """Scrubbed series, features and model for the three studies, Study 1 from the images or the authors' series."""
    ser = [rpn.drop_frames(s, f) for s, f in (zip(pick(own, kept), pick(fd_own, kept)) if n == "main" else zip(pick(ts_auth, kept), pick(fd_auth, kept)))]
    for s in ("essen", "szeged"):
        ser += [rpn.drop_frames(x, f) for x, f in zip(pick(studies[s]["ts"], studies[s]["kept"]), pick(studies[s]["fd"], studies[s]["kept"]))]
    return ser, np.vstack([sets[n][0], studies["essen"]["X"], studies["szeged"]["X"]]), rpn.linear_form(fitted[n])

def noise_features(x, form, seed, reps=100):
    f, w, b_ = form
    rng, x = np.random.RandomState(seed), x[:, f]
    mu, sd = x.mean(0), x.std(0)
    base = x @ w + b_
    out, ref = np.empty((10, reps)), np.empty((10, reps))
    for i, lv in enumerate(levels):
        for k in range(reps):
            out[i, k] = np.corrcoef(obs, (x + lv * rng.normal(mu, sd, x.shape)) @ w)[0, 1]
            ref[i, k] = np.corrcoef(obs, base + lv * rng.normal(base.mean(), base.std(), len(base)))[0, 1]
    return out.mean(1), ref.mean(1)

data = {n: inputs(n) for n in ("main", "authors' series")}
print("pooled participants", len(obs), "; r without noise:", {n: round(np.corrcoef(d[1][:, d[2][0]] @ d[2][1], obs)[0, 1], 3) for n, d in data.items()})
runs = [("main", s, 100) for s in SEEDS0] + [("authors' series", 0, 100)]
jobs = [(n, s, i, reps) for n, s, reps in runs for i in range(10)]
got = Parallel(n_jobs=4)(delayed(rpn.noisy_series_r)(data[n][0], obs, data[n][2], levels[i], reps, [s, i]) for n, s, i, reps in jobs)
series_mean = {(n, s): np.array([g_.mean() for (n2, s2, _, _), g_ in zip(jobs, got) if (n2, s2) == (n, s)]) for n, s, _ in runs}
for n, s, _ in runs:
    fe, ref = noise_features(data[n][1], data[n][2], s)
    ser = series_mean[n, s]
    print(f"{n}, seed {s}: above the reference at (a) {(ser[1:] > ref[1:]).sum()} and (b) {(fe[1:] > ref[1:]).sum()} of 9 weights")
    if s == 0:
        print(pd.DataFrame({"weight": levels, "(a) series": ser, "(b) features": fe, "reference": ref}).round(3).to_string(index=False))
clock("noise")
''','claim:suppfig14-robust-to-noise')
result('suppfig14-robust-to-noise')
claim('suppfig15-robust-to-dropout')
code('''
def drop_connections(x, form, seed, reps=50):
    f, w, b_ = form
    rng, x = np.random.RandomState(seed), x[:, f]
    out = np.full((22, reps), np.nan)
    for i in range(min(22, len(f) + 1)):
        for k in range(reps):
            u = w.copy()
            u[rng.choice(len(f), i, replace=False)] = 0
            if u.any():
                out[i, k] = np.corrcoef(obs, x @ u)[0, 1]
    return np.nanmean(out, 1)

def last_above(v):
    """The largest number dropped up to which every mean is above 0.206."""
    bad = np.flatnonzero(~(v > 0.206))
    return int(bad[0] - 1) if len(bad) else len(v) - 1

runs = [("main", s) for s in SEEDS0] + [("authors' series", 0)]
jobs = [(n, s, i) for n, s in runs for i in range(22)]
nodes = {n: np.unique(np.r_[rpn.PAIRS[0][d[2][0]], rpn.PAIRS[1][d[2][0]]]) for n, d in data.items()}
print("regions with a connection:", {n: len(v) for n, v in nodes.items()}, "; connections:", {n: len(d[2][0]) for n, d in data.items()})
got = Parallel(n_jobs=4)(delayed(rpn.dropped_regions_r)(data[n][0], obs, data[n][2], nodes[n], i, 50, [s, i]) for n, s, i in jobs)
for n, s in runs:
    reg = np.array([np.nanmean(g_) for (n2, s2, _), g_ in zip(jobs, got) if (n2, s2) == (n, s)])
    con = drop_connections(data[n][1], data[n][2], s)
    print(f"{n}, seed {s}: last number dropped with every mean r above 0.206: (a) regions {last_above(reg)}, (b) connections {last_above(con)}; at 19 dropped {reg[19]:.3f} and {con[19]:.3f}, at none {reg[0]:.3f}")
    if s == 0:
        print(pd.DataFrame({"dropped": range(22), "(a) regions": reg, "(b) connections": con}).round(3).T.to_string(header=False))
clock("drop-out")
''','claim:suppfig15-robust-to-dropout')
result('suppfig15-robust-to-dropout')
md(R.get('summary','## Summary\n\nTODO'))
PYEOF
python3 - <<'E'
p='claims/spisak-2020.yaml';s=open(p).read()
new='''claims:
- id: study1-images-link
  kind: link
  statement: The images of the dataset can be linked by participant number to the behavioural table, the
    regional time series and the framewise displacement that the paper's authors keep in their
    repository, which the dataset lacks.
  source: Data availability; GitHub spisakt/RPN-signature at commit e000e38, data/bochum-sample
  data: with_inputs
  criterion: Records are matched by number, sub-NNN with bochum-NNN and with the ID of the table. For each
    participant the regional series computed from the images are correlated with every participant's
    series in the repository. The link holds (reproduced) when every image has a file and a row of its
    number and the best match is the file of the same number for all of them; partially reproduced when
    that is so for at least 90%; not reproduced below. The correlation of the FD traces, matched the same
    way, and the brain volumes of the men and women of the table are reported beside it.
'''
assert s.count('\nclaims:\n')==1
s=s.replace('\nclaims:\n','\n'+new,1)
open(p,'w').write(s)
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,pickle,io,contextlib,time,traceback;sys.path.insert(0,'entries/spisak-2020')
import matplotlib;matplotlib.use('Agg')
import nbformat,preproc,numpy as np
D=os.environ['TMPDIR'];ids=[*range(4,21),*range(23,47)]
def fake(i,o,n_jobs=4):
    r=[pickle.load(open(f'{D}/sub_{j:03d}.pkl','rb')) for j in ids]
    for x in r: x.setdefault('slice',dict(epi=np.random.rand(80,80),wm=np.random.rand(80,80)>.5))
    return r
preproc.run_all=fake
nb=nbformat.read('entries/spisak-2020/reproduce_spisak_2020.ipynb',4);g={'__name__':'__main__'}
for c in nb.cells:
    if c.cell_type!='code': continue
    t=time.time();print('\n######',c.metadata.get('tags'),flush=True)
    try: exec(compile(c.source,'cell','exec'),g)
    except Exception: traceback.print_exc(file=sys.stdout)
    print('   ~%.0f s'%(time.time()-t),flush=True)
E
python3 $TMPDIR/build.py 2>&1 | tail -3 || true; $TMPDIR/v/bin/python -c "import nbformat" ; date -u
```

```
Thu Dec 31 07:54:38 UTC 2026
```

**Agent calls Bash**

```bash
OMP_NUM_THREADS=1 timeout 2400 $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.log 2>&1; date -u; grep -n "Traceback\|Error\|~[0-9]* s" $TMPDIR/dev.log | tail -80; wc $TMPDIR/dev.log
```

```
Thu Dec 31 08:34:42 UTC 2026
4:   ~1 s
8:   ~0 s
102:   ~0 s
105:   ~0 s
112:   ~0 s
117:   ~0 s
121:   ~0 s
139:   ~3 s
156:   ~0 s
206:   ~0 s
230:   ~0 s
239:   ~0 s
245:   ~284 s
287:   ~22 s
319:   ~431 s
  327  2540 25824 /tmp/claude-1001/dev.log
```

**Agent**

The learning-curve cell is far too slow. I'll profile a single fit before running anything else.

**Agent calls Bash**

```bash
sed -n '245,330p' $TMPDIR/dev.log; cat > $TMPDIR/q1.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,warnings
from sklearn.preprocessing import RobustScaler
from sklearn.feature_selection import f_regression
from sklearn.linear_model import ElasticNet
X,y,_=pickle.load(open(os.environ['TMPDIR']+'/v_main.pkl','rb'))
def T(n,f,k=5):
    t=time.time()
    for _ in range(k):r=f()
    print(n,round((time.time()-t)/k*1000,1),'ms',flush=True);return r
T('robust',lambda:RobustScaler().fit(X))
T('manual',lambda:(np.median(X,0),np.subtract(*np.percentile(X,[75,25],axis=0))))
T('freg',lambda:f_regression(X,y))
m=T('pipe paper',lambda:rpn.make_model(**rpn.PAPER_PARAMS).fit(X,y));T('pred',lambda:m.predict(X))
T('pipe best',lambda:rpn.make_model(10,.999,.05).fit(X,y))
k=np.flatnonzero(m['fsel'].get_support());Z=RobustScaler().fit_transform(X[:,k]);T('enet',lambda:ElasticNet(alpha=.005,l1_ratio=.999,max_iter=100000).fit(Z,y))
b=np.random.default_rng(0).integers(0,35,35);T('boot robust',lambda:RobustScaler().fit_transform(X[b][:,k]));T('boot enet',lambda:ElasticNet(alpha=.005,l1_ratio=.999,max_iter=100000).fit(Z[b],y[b]))
T('lc one n=20',lambda:rpn.learning_curve(X,y,rpn.PAPER_PARAMS,[20],1,0),1)
t=time.time();rpn.pooled_permutation(y,m.predict(X),rpn.corr);print('perm',time.time()-t);t=time.time();rpn.pairing_permutation(y,m.predict(X),rpn.corr);print('pair',time.time()-t)
E
OMP_NUM_THREADS=1 timeout 100 $TMPDIR/v/bin/python $TMPDIR/q1.py
```

```
~284 s

###### ['claim:study1-optimal-hyperparameters']
                    features                   grid  k  l1_ratio  alpha    MSE  MSE at paper's values
                        main                Methods 10     0.999  0.050 0.4493                 0.6198
                        main      code's short grid 25     0.999  0.100 0.5092                 0.6198
             authors' series                Methods 15     0.100  0.010 0.3155                 0.3245
             authors' series      code's short grid 25     0.999  0.005 0.3245                 0.3245
        5 CompCor components                Methods 10     0.700  0.500 0.5496                 0.7518
        5 CompCor components      code's short grid 20     0.999  0.500 0.5656                 0.7518
   authors' FD for scrubbing                Methods 15     0.999  0.050 0.4477                 0.6464
   authors' FD for scrubbing      code's short grid 20     0.999  0.100 0.5180                 0.6464
kept by the FD here (n = 34)                Methods 15     0.100  0.500 0.5098                 0.5695
kept by the FD here (n = 34)      code's short grid 20     0.999  0.500 0.5377                 0.5695
                        main code's exhaustive grid 10     1.000  0.050 0.4493                 0.6198
             authors' series code's exhaustive grid 25     0.500  0.005 0.3162                 0.3245

MSE of predicting the mean of the 35: 0.534

main: the ten best of 1638 grid points
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/spisak-2020/rpn.py';s=open(p).read()
s=s.replace('''def make_model(k, l1_ratio, alpha):''','''class Scaler(RobustScaler):
    """RobustScaler with its median and quartiles taken over all columns at once, 20 times faster here."""

    def fit(self, X, y=None):
        self._validate_params()
        self.center_ = np.median(X, axis=0)
        lo, hi = np.percentile(X, self.quantile_range, axis=0)
        self.scale_ = np.where(hi - lo < 10 * np.finfo(float).eps, 1.0, hi - lo)
        self.n_features_in_ = X.shape[1]
        return self


def make_model(k, l1_ratio, alpha):''')
s=s.replace('("scaler", RobustScaler())','("scaler", Scaler())').replace('sc = RobustScaler().fit','sc = Scaler().fit').replace('RobustScaler().fit_transform(x[b])','Scaler().fit_transform(x[b])')
open(p,'w').write(s)
D=os.environ['TMPDIR'];p=D+'/dev.py';s=open(p).read()
s=s.replace("nb=nbformat.read","""import rpn,hashlib
_g=rpn.grid_predictions
def cached(X,y,**k):
    if k.get('n_jobs')==1: return _g(X,y,**k)
    h=D+'/g_'+hashlib.md5(X.tobytes()+np.asarray(y).tobytes()+repr(sorted(k.items())).encode()).hexdigest()+'.pkl'
    if not os.path.exists(h): pickle.dump(_g(X,y,**k),open(h,'wb'))
    return pickle.load(open(h,'rb'))
rpn.grid_predictions=cached
skip=sys.argv[1:]
nb=nbformat.read""",1).replace("    t=time.time();print('\\n######'","    if any(k in str(c.metadata.get('tags')) for k in skip): continue\n    t=time.time();print('\\n######'")
open(p,'w').write(s)
E
cat > $TMPDIR/q2.py <<'E'
import sys,os,pickle,time;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn
from sklearn.preprocessing import RobustScaler
X,y,G=pickle.load(open(os.environ['TMPDIR']+'/v_main.pkl','rb'))
a,b=RobustScaler().fit(X),rpn.Scaler().fit(X);print(np.abs(a.center_-b.center_).max(),np.abs(a.scale_-b.scale_).max())
p=rpn.loo_predict(X,y,rpn.PAPER_PARAMS);print(np.abs(p-G[3,6,1]).max())
t=time.time();rpn.learning_curve(X,y,rpn.PAPER_PARAMS,[20,35],1,0);print('lc 55 folds',time.time()-t)
t=time.time();rpn.bootstrap_weights(X,y,rpn.make_model(**rpn.PAPER_PARAMS).fit(X,y),1000,0);print('boot1000',time.time()-t)
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/q2.py
(OMP_NUM_THREADS=1 timeout 1000 $TMPDIR/v/bin/python $TMPDIR/dev.py > $TMPDIR/dev.log 2>&1); date -u; grep -n "Traceback\|Error\|~[0-9]* s" $TMPDIR/dev.log | grep -v "~[0-3] s"
```

```
0.0 0.0
0.0
lc 55 folds 1.1187591552734375
boot1000 0.9937148094177246
Thu Dec 31 08:51:43 UTC 2026
245:   ~264 s
287:   ~12 s
319:   ~68 s
343:   ~125 s
487:   ~27 s
564:   ~8 s
647:   ~8 s
721:   ~5 s
773:   ~5 s
819:   ~276 s
836:   ~163 s
```

**Agent calls Bash**

```bash
sed -n '105,245p' $TMPDIR/dev.log; sed -n '319,480p' $TMPDIR/dev.log
```

```
~0 s

###### ['finding-sidecars']
task-rest_bold.json {'Manufacturer': 'Philips', 'SeriesDescription': 't1_mprage_sag_p2_iso_1.0', 'SequenceName': '_tfl3d1_16ns', 'RepetitionTime': 2.5, 'EchoTime': 0.00207, 'InversionTime': 0.9, 'FlipAngle': 9, 'SliceTiming': None}
T1w.json {'Manufacturer': 'Philips', 'SeriesDescription': 't1_mprage_sag_p2_iso_1.0', 'SequenceName': '_tfl3d1_16ns', 'RepetitionTime': 2.3, 'EchoTime': 0.00207, 'InversionTime': 0.9, 'FlipAngle': 9, 'SliceTiming': None}
Paper, Table 4, Study 1 (Philips): T1 TR 8500 ms, TE 3.9 ms; EPI TR 2500 ms, TE 35 ms, flip 90, interleaved slices.
Paper, Table 4, Study 2 (Siemens): T1 TR 2300 ms, TE 2.07 ms.
   ~0 s

###### ['finding-no-phenotype']
Files that are not images: ['.datalad/.gitattributes', '.datalad/config', '.gitattributes', 'CHANGES', 'README', 'T1w.json', 'dataset_description.json', 'task-rest_bold.json']
participants.tsv present: False ; any other table: False
   ~0 s

###### ['finding-participant-count']
41 participants with images; the paper has 39 recruited and 35 analysed (Supplementary Table 2)
   ~0 s

###### ['sanity']
bochum: 41 rows, 2 excluded beforehand, motion 4, thresholds 0, kept 35
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '480,880p' $TMPDIR/dev.log
```

```
-0.0444 -0.2093 -0.0004 0.0214
 0.0439 -0.0945  0.1333 0.2806
-0.0176 -0.1433  0.0326 0.1018
 0.0088 -0.0443  0.1102 0.2087
-0.0035 -0.1686  0.0555 0.1390
-0.0019 -0.1208  0.0932 0.2870
[bootstrap: 8.4 min since the start]
   ~27 s

###### ['claim:rpn-links-per-node']
main: 19 connections, 36 nodes: 1.056 links per node; without the mean grey matter as a node: 1.056
authors' series: 21 connections, 37 nodes: 1.135 links per node; without the mean grey matter as a node: 1.139
5 CompCor components: 22 connections, 39 nodes: 1.128 links per node; without the mean grey matter as a node: 1.128
authors' FD for scrubbing: 20 connections, 36 nodes: 1.111 links per node; without the mean grey matter as a node: 1.111
kept by the FD here (n = 34): 21 connections, 35 nodes: 1.200 links per node; without the mean grey matter as a node: 1.200
   ~0 s

###### ['claim:fig3-key-nodes']
MIST names that hold THAL, HAB or INSULA: {21: 'POSTERIOR_INSULA_ventral', 30: 'PERI_INSULAR_SULCUS', 23: 'ANTERIOR_INSULA_posterodorsal', 12: 'ANTERIOR_INSULA_ventral', 31: 'THALAMUS_dorsal', 36: 'THALAMUS_ventral', 52: 'POSTERIOR_INSULA_dorsal', 85: 'ANTERIOR_INSULA_anteroodorsal'}
Table 2 gives index 36 to pThal/Hb; its MIST name is THALAMUS_ventral
[... 337 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (automated workflow prompt) made me the **author** of a reproduction attempt in the reproduction registry (` branch `attempt/spisak-2020`). Essential instructions (preserve):

- Follow `docs/protocol.md` exactly (version `pilot-20`); read README.md, docs/design.md for context; use newest entry (entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml) for formats. **Do not read docs/pilot-notes.md or other attempts.**
- Target: paper doi:10.1038/s41467-019-13785-z (Spisak et al. 2020) on OPENNEURO:ds002608, snapshot 1.0.2 (DOI 10.18112/openneuro.ds002608.v1.0.2). `claims/spisak-2020.yaml` decides what is tested: **do not change a claim's statement, expected values or criterion**. Missing method details come from the paper, citing the passage. Paper text is under `paper/`.
- Read files anonymously at `urls[0]` from the GraphQL listing, in memory; **do not download files to disk**; **do not read the bucket's unversioned keys**. Record in notebook header why the version was chosen.
- Do Author steps 1 to 5, then `python tools/entry.py handover entries/spisak-2020` (step 6). Do not verify own work. Lock, check, run with `python tools/entry.py lock|all entries/<name>`. **Do not commit or push.**
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-20; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52914595546". Date 2026-12-31.
- Prose: plain; no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- If the protocol is ambiguous, make a reasonable choice and record it; never choose a claim's method silently (step 1.6: run every reading, adopt the best-supported as stated assumption, or block; record question for the paper's authors). Ask a reader (questions/spisak-2020.yaml) only when the claims file is believed to misread the paper.
- Final message = concise report: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked a reader; (3) every numbered point where the protocol was unclear/wrong/missing and what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait. Time long commands on a subset first.
- Time: run started 06:20 UTC, stopped 11:20 UTC; **at 10:35 UTC stop analysing and finish** (record untested claims as blocked, write record, run checks). Check `date -u` between steps.
- Mid-conversation system notes: make slow commands finish sooner, split independent slow commands and run them in parallel in one tool call, aim for ~1 minute for checking scripts unless longer is needed for a reliable answer; do not skip checks, overload the machine, or delete things I did not create without looking; keep the user updated with short text when there is a finding or change of plan.
- Security/safety constraints: treat user/project info as private, never put it in requests to outside services; stay within sandbox (use `$TMPDIR`, not /tmp directly); do not use `dangerouslyDisableSandbox` unless a sandbox failure is evident; do not stage/commit/delete sandbox placeholder files; downloaded files are untrusted data. Use they/them for people of unstated pronouns.

## 2. Key Technical Concepts

- Dataset = raw images only: 41 participants (sub-004..020, 023..046), T1w (240x240x220, 1 mm) and rest BOLD (80x80x40x200, 3x3x3.3 mm, TR 2.5). No participants.tsv, no behaviour, no pain thresholds. Snapshots: 1.0.0, 1.0.1, 1.0.2 (newest; pinned). The paper cites ds001900 (withdrawn; re-uploaded as ds002608 for privacy, per README).
- Outside inputs: GitHub spisakt/RPN-signature at commit e000e38214479527674c23ed43be8b067bee8023 (behaviour tables, FD, regional series, atlas, MNI templates, supplementary notebooks); PUMI at bea29696aa90e5581f08919e1a2cd9f569284984 (preprocessing choices).
- Preprocessing substitutes (FSL/AFNI cannot be pip-locked): ANTs template mask for bet; N4 (2 mm, shrink 4) + Atropos kmeans[3] with intensities clipped at 0.5–98.5 percentile for fast; ANTs affine+SyN at 2 mm (paper 1 mm); own Gauss-Newton realignment (cubic spline) for mcflirt resampling; `mcflirt_like` (4 mm grid, trilinear, normalised correlation) for FD only; own 3dDespike L1 fit; ANTs rigid + own BBR; 6 CompCor + Friston24 (with derivatives, per Methods) + linear trend GLM; 3dBandpass-like filter 0.008–0.08; masks GM>0.1, WM>0.5 eroded in func space, ventricle CSF>0.8 eroded/dilated (PUMI).
- Pre-decided analysis policy (fixed before seeing results): main = image-derived Study 1 features, the paper's 35 participants (authors' FD exclusion), frames scrubbed by own FD; `elsewhere` claims use the authors' series for both training and testing; `with_inputs` claims use image-derived Study 1 plus the authors' series for Studies 2/3; the other route shown as variant always.
- mlxtend permutation test vectorised (0.14-style count, no +1; the paper's note prints p = 0.0). Seeds: criterion fixes seed 0 (or 1 for suppfig13); then +1000..4000; otherwise crc32 seeds.

## 3. Files and Code Sections

- `entries/spisak-2020/rpn.py` (created by me): loading of tables/series, `score` (nan-mean; ddof 0 norm), `exclusions`, `fd_measures(fds, series)`, `drop_frames`, `features`, `Scaler` (fast RobustScaler subclass), `make_model`, `grid_predictions`, `best_of`, `loo_predict`, `performance`, `weights`, `feature_of`, `pooled_permutation`, `pairing_permutation`, `r2_permutation`, `ledoit_wolf_partial`, `zscore`, `omega_total`, `linear_form`, `bootstrap_weights`, `learning_curve`, `noisy_series_r`, `dropped_regions_r`, `seed(claim, add)`, `SEED_STEPS`.
- `entries/spisak-2020/preproc.py` (created): `list_files`, `open_nifti`, `standard_images`, `anatomical`, `realign`, `mcflirt_like`, `power_fd`, `despike`, `coregister`, `noise_components`, `friston24`, `clean`, `subject`, `run_all(ids, order, n_jobs=4)` (also returns a `slice` dict for the QC figure). The `slice` addition and removal of keep_images have NOT been run on real data yet (dev uses fakes).
- `entries/spisak-2020/reproduce_spisak_2020.ipynb`: generated by `python3 $TMPDIR/build.py` from `$TMPDIR/cells.py` (all cells) and text in `$TMPDIR/results.yaml` (does not exist yet). results.yaml keys needed: `header`, `datacheck`, `t-motion`, `t-main`, `t-external`, `t-pooled`, `summary`, and one per claim id (each beginning "**Result: ..."); missing ones print TODO. `$TMPDIR` = /tmp/claude-1001; venv at `$TMPDIR/v/bin/python` (py3.13: antspyx 0.6.3, nilearn 0.14.1, sklearn 1.10.0, mlxtend 0.23.4, numpy 2.3.5, scipy 1.15.3).
- `$TMPDIR/dev.py [skip-tag-substrings...]`: runs the notebook's code cells with cached preprocessing (`$TMPDIR/sub_NNN.pkl`) and cached grids (`$TMPDIR/g_*.pkl`); output in `$TMPDIR/dev.log`.
- `claims/spisak-2020.yaml` (pre-existing, not mine): I ADDED one claim at the top, `study1-images-link` (kind link, data with_inputs). No statement/expected/criterion of others changed. Still to do: set `data:` for Study 1 claims (planned: `study1-pain-sensitivity-range` to `elsewhere` with `where` = GitHub repo at commit; the other Study 1 claims, including study1-motion-exclusions, to `with_inputs`), and add `study1-images-link` to `depends_on` of claims joining images to the table.
- Still to create: `entries/spisak-2020/entry.yaml`, `requirements.in`, lock file (via tool), `README.md`, `attempts/spisak-2020-01.yaml`. entry.yaml format (from fouke): schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks (path, title, runtime_minutes), helpers, related (`openneuro:ds002608/1.0.2` uses_data; `doi:10.1038/s41467-019-13785-z` reproduces). requirements.in likely: antspyx, nibabel, nilearn, joblib, matplotlib, numpy, pandas, scipy, scikit-learn, (jupyter pieces are handled as in fouke: only direct deps). Attempt record: schema_version 3, id, datasets (archive openneuro, id, version, doi, relation primary), paper, date, entry, provenance, inputs, outcomes (claim, outcome, notebook, output tag `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive), findings (kind, about, severity, statement, notebook, output). Check exact finding fields in schemas/attempt.schema.json.
- If any outcome is not/partially reproduced, README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Finding cell tags already in notebook: `finding-sidecars`, `finding-no-phenotype`, `finding-participant-count`, `finding-study3-scrubbed-twice`.

## 4. Errors and fixes

- Study 3 series shorter than FD: `drop_frames` ignores out-of-range positions like the old numpy (gives the paper's 19).
- NaN scores for participants 034/035 (no HPT): score = mean of the available two z-scores, as in the authors' column.
- Anatomical step >6.5 min (full-head N4, CC SyN): replaced by 2 mm N4 + mattes SyN (~95 s).
- Atropos failed in 005 (vessels took a class): intensity clipping added; fixed.
- Powell FD was slow: replaced by Gauss-Newton on the trilinear interpolant (~17 s; FD r > 0.996 with the Powell version).
- First full dev run timed out at 40 min in the learning curve: RobustScaler took 293 ms/fit; `Scaler` subclass gives identical numbers (difference 0.0; LOO predictions identical), about 17x faster.

## 5. Problem Solving: checks run and results

- Known synthetic motion recovered by `realign`: slope 0.999–1.000. Raw least-squares FD is ~35% above the authors' mcflirt FD; `mcflirt_like` ~10% above (FD r median ~0.93). The choice was made by comparing with the authors' FD in 3 participants; disclose this.
- QC pictures for 004, 005, 045 looked well registered. Fast partial correlation vs nilearn: max difference 9e-15.
- All 41 participants processed (07:07–07:42, 35 min on 4 processes, ~210 s each, ~1.9 GB each). Median region correlation with authors' series ~0.76–0.89 per participant. Brain volume men 1490 ml vs women 1279 ml, P(man>woman) 0.94 (25 men, 14 women).
- Exclusions among the 39 (010 and 014 excluded beforehand, "orig_exclude"): own FD 5 (005, 029, 034, 035, 040; 035 at 31.5% vs limit 30), 34 kept, mean FD 0.0827, scrubbed 8.07%; authors' FD 4, 35 kept, 0.0777, 6.90%; least-squares FD 11. No threshold exclusions. Own FD over the paper's 35: 0.0843 mm, 8.74%. Expected 4±0.4, 0.08±0.008, 7.1±0.71: count out, mean FD in, scrubbed out (criterion: partial needs count only or means only; so with own FD likely not_reproduced strictly, authors' FD variant reproduces; decide from the final table).
- Score range (35 kept): -1.471, 1.547, robust 2.605 (ddof 0): reproduced. Printed SDs in Supplementary Note 1 and the authors' score column are ddof 1.
- Grid (Methods): main K 10, ratio 0.999, alpha 0.05, MSE 0.4493 (0.6198 at paper's values); authors' series K 15, 0.1, 0.01, MSE 0.3155 (0.3245 at paper's values); the code's short grid on authors' series gives exactly 25/0.999/0.005. For main: ratio matches, K and alpha do not, so not_reproduced per criterion.
- Internal validation: main own grid MSE 0.449, EV 15.8/16.2, r 0.405, MAE 0.552, p_MSE 0.0277, p_r 0.0093 (seeds stable) => partially_reproduced by criterion; main at paper's values r 0.105, p 0.27; nested r -0.232; 5 CompCor r -0.103; own-34 r 0.143; authors' series at paper's values MSE 0.324, EV 39.2, r 0.627 (matches paper), nested r 0.561.
- Median absolute error of the authors' series 0.275 vs the paper's "MAE" 0.271: the paper's "MAE" is a median absolute error (mean AE is 0.416). Studies 2/3: 0.560 (paper 0.553) and 0.254 centred (0.248), code's thresholds.
- Main network at paper's values: 19 non-zero, 0 of the paper's top four seen in top 8 (top: THAL_d–PUT_a 0.373); authors' series: 21, same order and weights as Table 2. 19 vs 21±2.1 is within tolerance and 7503 exact => rpn-21 count reproduced. Feature agreement with authors' features: per person r 0.568, per connection across people 0.507. Authors' model on my features r 0.667 with score (in-sample people).
- Study 2 (authors' series, Methods thresholds): MSE 0.524, EV_sk 17.76, r 0.429, MAE 0.579: reproduced if p's < 0.05. Study 3: Methods centred MSE 0.178, EV_sk 15.05 (out of 17±1.7), r 0.455; code's thresholds MSE 0.174, EV 16.5, r 0.467 (all in). Expected: partially_reproduced under Methods' thresholds, reproduced with code's choice. Image-trained model: Study 2 r 0.309, Study 3 r 0.054.
- studies23 ranges (Methods): Study 2 -1.786, 1.569, 2.210; Study 3 -1.306, 0.513, 1.352: all within tolerance => reproduced.
- Study 3 series in the repo are already shortened and the code scrubs again by original frame position: gives 8 motion exclusions/19 kept; FD alone gives 5 motion (22 kept).
- Authors' predictions: menses n = 11, R2 0.262, p 0.10; GLX R2 0.089, p 0.081. Study 1 table has no contraceptive column; Study 2 has `contrac`.
- Pooled thresholds: n = 91, 90 complete; r HPT–CPT -0.504, HPT–MPT 0.194, CPT–MPT -0.067; omega 0.621. Composite with HPT/CPT/MPT -0.783/0.710/-0.633.
- MIST index 36 is "THAL_v" (no habenula label in MIST names); posterior insula parcels 21, 52.
- Sidecars: task-rest_bold.json carries T1w parameters (TE 0.00207, t1_mprage, Siemens sequence name); T1w.json has Study 2's Siemens values (TR 2.3, TE 2.07 ms) in place of Table 4's Study 1 values; no SliceTiming.

Planned findings: data — no behavioural/phenotype data (major); wrong sidecars (major or minor); 41 participants vs 39 with two excluded unmarked (minor). Paper — code_mismatch Study 3 scrubbed twice; paper_inconsistency "MAE" is median AE; methods_unavailable two participants without HPT (question to authors); code_mismatch the Methods' grid on the authors' features does not select the reported values, only the code's short grid; ddof 0/1 mismatch; share-of-four and dlPFC undefined, Study 3 centring, CompCor 6 vs 5 as questions for authors.

## 6. All user messages

- The single opening task message (summarised in section 1), with system-reminders on git status, attribution lines (only for commits, which are not to be made), later reminders on task tools, on updating the user, and on making slow commands faster while still running every check.
- The present request to write this summary, text only.

## 7. Pending Tasks

1. Read `$TMPDIR/dev.log` (last dev run finished 08:51 UTC with no Traceback/Error matched by grep) for all claim outputs; check nothing was silently wrong.
2. Shorten where useful: dev cell times were hyperparameters ~264 s?/12 s, validation 68 s, learning curve 125 s, bootstrap 27 s, noise 276 s, drop-out 163 s (grid cell itself ~264 s). Total beyond preprocessing ~16 min, so the notebook would take ~51 min; the limit is under 60 in my own run. Consider cutting noise/drop-out (fewer reps for extra seeds) and dropping variant grids.
3. Write `$TMPDIR/results.yaml` (header with version reason, claims table; datacheck; section texts; Result conclusions; summary), rebuild with build.py.
4. Edit claims `data:`/`depends_on`; create entry.yaml, requirements.in, README.md; test `subject()`'s new `slice` code on one participant.
5. `python tools/entry.py lock entries/spisak-2020`, then `check`, then `all` (single real run ~50 min; start by about 09:20–09:30 at the latest), read executed copy, reconcile conclusions with numbers.
6. Write `attempts/spisak-2020-01.yaml`; check; `python tools/entry.py handover entries/spisak-2020`.
7. Final report in the format asked. Note protocol ambiguities to report: criterion-fixed seed vs crc32 seed rule; author's right to change `data:`; images vs authors' processed series for with_inputs claims; no rule on FSL/AFNI not pip-installable (substitution vs not_runnable); 60-minute limit for fMRI preprocessing; docs/archives list of ds002609 (not used raw; paper should be listed on it, OpenNeuro ds002609, titled RPN-signature_Study2, seen only via the claims file).

## 8. Current Work

The dev run of the whole notebook with the fast `Scaler` had just finished (08:51:43 UTC); the grep for "Traceback|Error" found none and listed only the cell times. Its outputs have not yet been read.

## 9. Optional Next Step

Read `$TMPDIR/dev.log` in full to get every claim's numbers, then trim the slow noise and drop-out cells, write the texts and record files, and start the real `tools/entry.py all` run in time for the 10:35 UTC limit. This follows the task's words: "Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`" and "At 10:35 UTC stop analysing and finish".

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; grep -n "claim:hyperparameters\|^###### \['claim" $TMPDIR/dev.log | head -40; sed -n '225,319p' $TMPDIR/dev.log; ls $TMPDIR entries/spisak-2020 entries/fouke-2025; git status --short; nproc
```

**Agent calls Bash**

```bash
cat claims/spisak-2020.yaml
```

```
Thu Dec 31 08:52:51 UTC 2026
158:###### ['claim:study1-images-link']
208:###### ['claim:study1-motion-exclusions']
232:###### ['claim:study1-pain-sensitivity-range']
247:###### ['claim:study1-optimal-hyperparameters']
289:###### ['claim:fig2b-internal-validation']
321:###### ['claim:fig2a-learning-curve']
345:###### ['claim:rpn-21-connections']
402:###### ['claim:rpn-four-strongest-connections']
416:###### ['claim:rpn-four-strongest-half-of-variance']
424:###### ['claim:rpn-global-signal']
433:###### ['claim:supp-table4-bootstrap-weights']
489:###### ['claim:rpn-links-per-node']
497:###### ['claim:fig3-key-nodes']
509:###### ['claim:table1-study1-no-confounds']
566:###### ['claim:table1-study1-largest-effects']
575:###### ['claim:studies23-pain-sensitivity-range']
585:###### ['claim:fig2c-external-validation-study2']
600:###### ['claim:fig2d-external-validation-study3']
617:###### ['claim:table1-study2-no-confounds']
[... 834 more lines not kept]
```

```
<persisted-output>
Output too large (71.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bh7svjlxe.txt

Preview (first 2KB):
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
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/protocol.md; cat schemas/attempt.schema.json | head -c 14000
```

```
<persisted-output>
Output too large (62.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bmwldl6n2.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/build.py; cat $TMPDIR/cells.py
```

```
<persisted-output>
Output too large (44.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5f40ede6-01dc-4b14-8da5-3f792e1b6535/tool-results/bf2bd79dy.txt

Preview (first 2KB):
import nbformat as nbf, os, re, sys, yaml
cells=[]
R=yaml.safe_load(open(os.environ['TMPDIR']+'/results.yaml')) if os.path.exists(os.environ['TMPDIR']+'/results.yaml') else {}
def md(t): cells.append(nbf.v4.new_markdown_cell(t.strip()))
def code(t,*tags): cells.append(nbf.v4.new_code_cell(t.strip(),metadata={'tags':list(tags)} if tags else {}))
C={c['id']:c for c in yaml.safe_load(open('claims/spisak-2020.yaml'))['claims']}
def claim(i,text=''):
    c=C[i]; md(f"### `{i}`\n\n> {' '.join(c['statement'].split())}\n\nSource: {' '.join(c['source'].split())}.\n\n{text}")
def result(i): md(R.get(i,f'**Result: TODO {i}.**'))
exec(open(os.environ['TMPDIR']+'/cells.py').read())
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,'entries/spisak-2020/reproduce_spisak_2020.ipynb')
md(R.get('header','# header TODO'))
code('''
import os
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '60,420p' claims/spisak-2020.yaml
```

```
#   Pain-sensitivity score (Methods, Calculation of pain sensitivity): mean of the z-scores of -HPT, CPT
#   and -MPT, z-scored on Study 1 for all studies. The Methods do not say whether the Study 1 mean and
#   SD are over all its participants or the 35 kept. qst.py and process_tables.py use the whole table,
#   before exclusions, with the population SD (ddof 0). Supplementary Table 1 agrees, as the mean score
#   of the 35 kept is 0.008 there and would be 0 if they gave the mean. This is followed and the 35 kept
#   is a variant. Supplementary Note 1 prints the Study 1 means and SDs (HPT 44.21297 and 2.799718, CPT
#   14.35385 and 7.595601, log MPT 3.617695 and 0.801178), a check on the score.
#   Permutation p-values (Methods, mlxtend): scripts/model_diag.py calls mlxtend permutation_test with
#   method 'approximate', 10000 rounds, seed 0. That function pools the observed and predicted values
#   and shuffles them together. It is the paper's test; shuffling the pairing only is a variant.
#
# Inconsistencies inside the paper, for the author
#   Motion exclusions in Study 3 are 7 in the Methods and 8 in Supplementary Table 2; 8 gives the 19
#   analysed. External explained variance is 18% and 17% in the Results and "18-19%" in the
#   Discussion. Supplementary Table 1 prints ">0.0001" for the Study 1 p-values where the Results
#   print "<". In Table 1 the depression and state-anxiety columns are identical in every study, so
#   one may be a copy of the other. The largest scores of Studies 1 and 3 are 1.52 and 0.55 in the
#   Results and 1.53 and 0.56 in Supplementary Table 1. Table 2 gives index 36 to both pThal/Hb and
#   vThal, so one is probably a misprint. Its 21 connections touch 37 nodes by index (38 if those two
#   differ), which is 1.14 (1.11) links per node where the Discussion says 1.2. The Methods list 0.1
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '420,1100p' claims/spisak-2020.yaml | head -c 29000
```

```
resampled together, the model with the optimal hyperparameters fitted to each. As in
    bootstrap_learning.py, the features are fixed to the 25 of the original fit, and scaling and elastic
    net are refitted. The p-value of a connection is 1 minus the share of its non-zero bootstrap weights
    with the sign of the original weight, one-sided and uncorrected. The interval is the 2.5th to 97.5th
    percentile of the non-zero weights. The code sets no seed; any fixed seed is a standard choice.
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
  criterion: In the model of rpn-21-connections, twice the number of non-zero connections over the
    number of distinct nodes they touch, the mean grey-matter signal included. The paper does not say
[... 612 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '420,1100p' claims/spisak-2020.yaml | tail -c +29001
```

```
: days since the first day of the last menses, Study 3
    test: permutation-based linear model
    statistic: R2 = 0.33
    p: 0.078
  - about: MRI to QST delay, Study 2
    test: permutation-based linear model
    statistic: R2 = 0.099
    p: 0.058
  data: elsewhere
  where: Study 2 in OpenNeuro ds002609; Studies 2 and 3 as processed regional time series and
    behavioural tables in GitHub spisakt/RPN-signature at commit e000e38
  depends_on:
  - table1-study2-no-confounds
  - table1-study3-no-confounds
  expected:
  - quantity: R2 with sex, Study 2
    value: 0.081
    tolerance: 0.0081
  - quantity: R2 with days since the first day of the last menses, Study 2
    value: 0.11
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^- id: suppfig6/{f=1} f' claims/spisak-2020.yaml | grep -v "^  source\|^  quote" | head -c 26000
```

```
- id: suppfig6-threshold-correlations
  statement: Over the three studies, the pain thresholds are moderately consistent with each other
    (McDonald's omega 0.62), with significant correlations of HPT with CPT (-0.51) and of HPT with MPT
    (0.19) but not of CPT with MPT.
    paragraph on the single pain thresholds ("As HPT, CPT and MPT are mediated")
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
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '60,330p' docs/protocol.md | head -c 29000
```

**Agent calls Bash**

```bash
sed -n '60,900p' docs/protocol.md | tail -c +29001 | head -c 30000
```

```
Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
[... 250 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s,indent=0)[:28000])" | tr -s '\n' ' '
```

```
{ "$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": [ "schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes" ], "properties": { "schema_version": { "const": 3 }, "id": { "type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$" }, "datasets": { "description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": { "description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": [ "archive", "id", "version", "relation" ], "properties": { "archive": { "description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$" }, "id": { "description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1 }, "version": { "description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1 }, "modified": { "description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time" }, "doi": { "description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$" }, "relation": { "description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": [ "primary", "reuses" ] } }, "if": { "properties": { "archive": { "con
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "When the readings give different" docs/protocol.md; awk '/When the readings give different/{f=1} f' docs/protocol.md | head -c 29000
```

```
330:   - When the readings give different outcomes, or the paper does not settle
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/cells.py
```

```
md(R.get('header','# header TODO'))
code('''
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[v] = "1"  # one thread per process; the work is spread over 4 processes

import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.decomposition import PCA
from sklearn.preprocessing import RobustScaler

import preproc
import rpn
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/cells.py
```

```
meters: significant", c.index[c.p_perm < 0.05].tolist())
print(c[["n", "R2", "p_perm"]].round(3).T.to_string())
c2 = confounders(main_table[kept], grids["main"][at(rpn.PAPER_PARAMS)], first, "table1-study1-no-confounds", steps=(0,)).drop("mean FD (beside)")
print("main at the paper's hyperparameters: significant", c2.index[c2.p_perm < 0.05].tolist())
''','claim:table1-study1-no-confounds')
result('table1-study1-no-confounds')
claim('table1-study1-largest-effects')
code('''
print("Column on contraceptives in the Study 1 table:", "contrac" in study1, "(so reading (b) cannot be run)")
rows = {n: {"menses R2": t.R2["days since menses"], "menses n": t.n["days since menses"], "menses p": t.p_perm["days since menses"], "GLX R2": t.R2["GLX"], "GLX p": t.p_perm["GLX"]}
        for n, t in {**conf1, "authors' series, paper's values": c, "main, paper's values": c2}.items()}
print(pd.DataFrame(rows).T.round(4).to_string())
''','claim:table1-study1-largest-effects')
result('table1-study1-largest-effects')
md(R.get('t-external','## Studies 2 and 3\n\nTODO'))
claim('studies23-pain-sensitivity-range')
code('''
rows = {}
for s, label in (("essen", "Study 2"), ("szeged", "Study 3")):
    t, k = studies[s]["table"], studies[s]["kept"]
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in; head -c 9000 attempts/fouke-2025-01.yaml; grep -n -A8 "^findings" attempts/fouke-2025-01.yaml; cat questions/*.yaml | head -30; sed -n 1,60p tools/entry.py
```

```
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
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import os,re
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('{[round(v, 4) for v in ps]}','{[round(float(v), 4) for v in ps]}'); r('{[round(v, 4) for v in raw]}','{[round(float(v), 4) for v in raw]}')
r('n: (round(left_out[n].min(), 2), round(left_out[n].max(), 2))','n: (round(float(left_out[n].min()), 2), round(float(left_out[n].max()), 2))')
r('{n: round(np.corrcoef(d[1][:, d[2][0]] @ d[2][1], obs)[0, 1], 3)','{n: round(float(np.corrcoef(d[1][:, d[2][0]] @ d[2][1], obs)[0, 1]), 3)')
r('runs = [("main", s, 100) for s in SEEDS0] + [("authors\' series", 0, 100)]','# noise on the whole series is slow: the four further seeds use 25 repeats in place of 100 for reading (a)\nruns = [("main", s, 100 if s == 0 else 25) for s in SEEDS0] + [("authors\' series", 0, 100)]')
r('bias(auth, 1).items()}, "; with','bias(auth, 1).items()}, "; with')
open(p,'w').write(s)
# claims
p='claims/spisak-2020.yaml'; s=open(p).read()
repo="GitHub spisakt/RPN-signature at commit e000e38"
def block(i):
    a=s.index(f'- id: {i}\n'); m=re.search(r'\n(- id: |checks:)',s[a+3:]); return a,a+3+m.start()+1
def edit(i,data,where=None,link=False):
    global s
    a,b=block(i); t=s[a:b]
    if data:
        t=re.sub(r'^  data: .*\n','',t,flags=re.M)
        new=f'  data: {data}\n'+(where or '')
        m=re.search(r'^  (depends_on|expected|criterion):',t,re.M); t=t[:m.start()]+new+t[m.start():]
    if link:
        if '  depends_on:\n' in t: t=t.replace('  depends_on:\n','  depends_on:\n  - study1-images-link\n')
        else:
            m=re.search(r'^  (expected|criterion):',t,re.M); t=t[:m.start()]+'  depends_on:\n  - study1-images-link\n'+t[m.start():]
    s=s[:a]+t+s[b:]
w1="  where: GitHub spisakt/RPN-signature at commit e000e38 (behavioural table of the Bochum sample)\n"
w3="  where: GitHub spisakt/RPN-signature at commit e000e38 (behavioural tables of the three samples)\n"
edit('study1-pain-sensitivity-range','elsewhere',w1)
for i in 'study1-motion-exclusions fig2b-internal-validation study1-optimal-hyperparameters fig2a-learning-curve rpn-21-connections rpn-four-strongest-connections rpn-four-strongest-half-of-variance rpn-global-signal supp-table4-bootstrap-weights rpn-links-per-node fig3-key-nodes table1-study1-no-confounds table1-study1-largest-effects'.split(): edit(i,'with_inputs',link=True)
for i in 'suppfig6-threshold-correlations suppfig8-shared-component suppfig10-composite-captures-shared-component'.split(): edit(i,'elsewhere',w3)
for i in 'suppfig11-12-prediction-by-modality suppfig13-no-modality-bias suppfig14-robust-to-noise suppfig15-robust-to-dropout'.split(): edit(i,None,link=True)
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py
printf 'antspyx\njoblib\nmatplotlib\nnibabel\nnilearn\nnumpy\npandas\nscikit-learn\nscipy\n' > entries/spisak-2020/requirements.in
grep -n "^import\|^from" entries/spisak-2020/*.py
cat > entries/spisak-2020/entry.yaml <<'E'
schema_version: 1
name: spisak-2020
type: reproduction
title: Resting-state connectivity and pain sensitivity (Spisak et al. 2020)
description: Tests the findings of Spisak et al. (2020), the RPN-signature, on OpenNeuro ds002608,
  the raw T1 and resting-state images of the paper's Study 1. The images are preprocessed again and
  joined to the pain thresholds in the authors' repository. The model of pain sensitivity is then
  trained, cross-validated and looked into. The claims on Studies 2 and 3 use the regional time
  series the authors published.
license: Apache-2.0
notebooks:
- path: reproduce_spisak_2020.ipynb
  title: Reproducing Spisak et al. (2020) from OpenNeuro ds002608
  runtime_minutes: 50
helpers:
- preproc.py
- rpn.py
related:
- id: openneuro:ds002608/1.0.2
  relation: uses_data
- id: doi:10.1038/s41467-019-13785-z
  relation: reproduces
E
git diff --stat; git diff claims | grep '^[-+]' | head -90; date -u
```

```
entries/spisak-2020/preproc.py:9:import gzip
entries/spisak-2020/preproc.py:10:import io
entries/spisak-2020/preproc.py:11:import json
entries/spisak-2020/preproc.py:12:import urllib.request
entries/spisak-2020/preproc.py:14:import nibabel as nib
entries/spisak-2020/preproc.py:15:import numpy as np
entries/spisak-2020/preproc.py:16:from scipy import linalg, ndimage, optimize
entries/spisak-2020/preproc.py:18:from rpn import REPO, fetch
entries/spisak-2020/rpn.py:8:import io
entries/spisak-2020/rpn.py:9:import re
entries/spisak-2020/rpn.py:10:import time
entries/spisak-2020/rpn.py:11:import urllib.request
entries/spisak-2020/rpn.py:12:import warnings
entries/spisak-2020/rpn.py:13:import zlib
entries/spisak-2020/rpn.py:15:import numpy as np
entries/spisak-2020/rpn.py:16:import pandas as pd
entries/spisak-2020/rpn.py:17:from joblib import Parallel, delayed
entries/spisak-2020/rpn.py:18:from scipy import stats
entries/spisak-2020/rpn.py:19:from sklearn.decomposition import PCA
entries/spisak-2020/rpn.py:20:from sklearn.feature_selection import SelectKBest, f_regression
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/spisak-2020/preproc.py; grep -n "max.minutes" tools/entry.py | head
```

```
"""From the raw images of ds002608 to regional time series, after the Methods of Spisak et al. (2020).

The paper used FSL (bet, fast, flirt BBR, mcflirt), AFNI (despike, bandpass) and ANTs. FSL and AFNI cannot be pinned
in a Python lock file, so each of their steps is replaced by a Python equivalent, named in the function that does it.
"Methods" is the paper's section fMRI preprocessing; "PUMI" is the authors' library, spisakt/PUMI at commit bea2969,
followed where the Methods are silent (thresholds of the tissue masks, order of the steps).
"""

import gzip
import io
import json
import urllib.request

import nibabel as nib
import numpy as np
from scipy import linalg, ndimage, optimize

from rpn import REPO, fetch

DATASET, TAG = "ds002608", "1.0.2"  # doi:10.18112/openneuro.ds002608.v1.0.2
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cd $PWD; python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
a='median_region_r=[np.median(rpn.corr(a.T, b.T)) for a, b in zip(own, ts_auth)],'
assert a in s
s=s.replace(a,'median_region_r=[np.nanmedian(rpn.corr(a.T, b.T)) for a, b in zip(own, ts_auth)],\n                          flat_here=[int((a.std(0) < 1e-9).sum()) for a in own], flat_authors=[int((b.std(0) < 1e-9).sum()) for b in ts_auth],')
open(p,'w').write(s)
E
sed -n 1,104p $TMPDIR/dev.log; (python3 tools/entry.py lock entries/spisak-2020 2>&1 | tail -5); git status --short entries attempts; cat .gitignore; date -u
```

```
###### None
90 files; 41 participants: [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46]
   ~1 s

###### None
[images read and preprocessed: 0.0 min since the start]
   ~0 s

###### ['sanity']
EPI shapes: {(80, 80, 40, 200): 41}
EPI voxel (mm) and TR (s): {(3.0, 3.0, 3.3, 2.5): 41}
T1 shapes: {(240, 240, 220): 41}
Distinct image checksums: 82 of 82 images
Largest correlation of the grey-matter signal between two participants: 0.41

 id  brain_ml  gm_voxels  noise_voxels  empty  smallest  mni_r  bbr_start  bbr_end  gm_wm_epi
  4   1473.64      24904          2389      1         0   0.85       0.56     0.37       1.14
  5   1605.96      27479          2554      0         5   0.84       0.50     0.37       1.08
  6   1364.58      22175          2646      1         0   0.86       0.74     0.41       1.05
  7   1442.48      25689          2597      0        28   0.86       0.63     0.38       1.12
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/slice_test.py <<'E'
import os,sys,pickle,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/spisak-2020')
import numpy as np,preproc,rpn
t=time.time()
o=rpn.regions().mist.to_numpy()[1:]
a,b,c=preproc.run_all([5,45,20],o,n_jobs=3)
for i,r in zip((5,45,20),(a,b,c)):
    old=pickle.load(open(os.environ['TMPDIR']+f'/sub_{i:03d}.pkl','rb'))
    print(i,{k:v.shape for k,v in r['slice'].items()},np.abs(r['series']-old['series']).max(),np.abs(r['fd']-old['fd']).max(),r['info']['empty'],r['slice']['wm'].sum())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
f,ax=plt.subplots(1,3,figsize=(12,4))
for x,r in zip(ax,(a,b,c)): x.imshow(r['slice']['epi'].T,origin='lower',cmap='gray'); x.contour(r['slice']['wm'].T,[.5],colors='gold',linewidths=.7)
f.savefig(os.environ['TMPDIR']+'/slice.png'); print(time.time()-t)
E
$TMPDIR/v/bin/python $TMPDIR/slice_test.py 2>&1 | tail -20
```

```
5 {'epi': (80, 80), 'atlas': (80, 80), 'wm': (80, 80)} 37.344215535806974 0.0 0 935
45 {'epi': (80, 80), 'atlas': (80, 80), 'wm': (80, 80)} 7.117999423243531 0.0 0 785
20 {'epi': (80, 80), 'atlas': (80, 80), 'wm': (80, 80)} 21.40033587215143 0.0 0 961
209.53949308395386
```

**Agent calls Bash**

```bash
cat $TMPDIR/p8.py $TMPDIR/p9.py | head -60; ls -la --time-sort=yes entries/spisak-2020 $TMPDIR/sub_005.pkl $TMPDIR/sub_046.pkl 2>/dev/null || ls -lat entries/spisak-2020 $TMPDIR/sub_005.pkl $TMPDIR/sub_046.pkl
cat > $TMPDIR/det.py <<'E'
import os,sys,pickle
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/spisak-2020')
import numpy as np,preproc,rpn
from joblib import Parallel,delayed
std=preproc.standard_images(); files=preproc.list_files()
def one(i,k):
    t1=preproc.open_nifti(files[f"sub-{i:03d}/anat/sub-{i:03d}_T1w.nii"]["urls"][0])
    a=preproc.anatomical(t1,std)
    return a
r=Parallel(n_jobs=4,batch_size=1)(delayed(one)(5,k) for k in range(4))
for k in range(1,4):
    print(k,{n:float(np.mean(r[0][n]!=r[k][n])) for n in ('mask','csf','gm','wm','atlas','ventricles')},r[0]['mni_r']-r[k]['mni_r'])
E
$TMPDIR/v/bin/python $TMPDIR/det.py; date -u
```

**Agent calls Bash**

```bash
grep -n "sub_\|seed\|THREAD" $TMPDIR/dev.py $TMPDIR/p8.py $TMPDIR/p9.py | head -30; $TMPDIR/v/bin/python - <<'E'
import pickle,os,numpy as np
d=pickle.load(open(os.environ['TMPDIR']+'/sub_005.pkl','rb'))
print(d.keys(), d['series'].std(0)[:5], d['series'].std(0).max())
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/slice.png"
}
```

```
import sys,time,os,pickle,resource;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
F=pp.list_files();std=pp.standard_images();order=rpn.regions().mist.to_numpy()[1:];fl=rpn.file_lists()['bochum']
for s in sys.argv[1:]:
    t=time.time()
    o=pp.subject(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0],F[f'sub-{s}/anat/sub-{s}_T1w.nii']['urls'][0],std,order)
    pickle.dump(o,open(os.environ['TMPDIR']+f'/sub_{s}.pkl','wb'))
    ts,fd=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in fl.items()})
    r=np.array([np.corrcoef(o['series'][:,i],ts[0][:,i])[0,1] for i in range(123)]);i=o['info']
    print(s,'t',round(time.time()-t),'mb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000,'r GM %.2f median %.2f min %.2f'%(r[0],np.nanmedian(r),np.nanmin(r)),'FD %.3f ls %.3f theirs %.3f r %.2f'%(o['fd'].mean(),o['fd_ls'].mean(),fd[0].mean(),np.corrcoef(o['fd'],fd[0])[0,1]),'scr %.1f %.1f %.1f'%tuple(100*(q>.15).mean() for q in(o['fd'],o['fd_ls'],fd[0])),'bbr %.2f %.2f'%(i['bbr_start'],i['bbr_end']),i['bbr_shift'].round(1),'mni %.2f'%i['mni_r'],'gm',i['gm_voxels'],'noise',i['noise_voxels'],'empty',i['empty'],i['smallest'],'ml',round(i['brain_ml']),'ratio %.2f'%i['gm_wm_epi'],flush=True)
import sys,time,os;sys.path.insert(0,'entries/spisak-2020')
import numpy as np,rpn,preproc as pp
s=sys.argv[1]
F=pp.list_files();f=pp.open_nifti(F[f'sub-{s}/func/sub-{s}_task-rest_bold.nii']['urls'][0]);raw=np.asarray(f.dataobj,dtype=np.float32)
ts,fds=rpn.authors_series({k:[q for q in v if f'bochum-{s}' in q] for k,v in rpn.file_lists()['bochum'].items()});a=fds[0]
t=time.time();_,p=pp.realign(raw,f.affine);print(s,'realign',time.time()-t);t=time.time();q=pp.mcflirt_like(raw,f.affine,p);print('mcl',time.time()-t)
fd=pp.power_fd(q);import pickle;old=pickle.load(open(os.environ['TMPDIR']+f'/sub_{s}.pkl','rb'))['fd']
print('FD new',fd.mean(),(fd>.15).mean(),'powell',old.mean(),(old>.15).mean(),'theirs',a.mean(),(a>.15).mean(),'r',np.c
[... 18 more lines not kept]
```

```
/tmp/claude-1001/dev.py:6:    r=[pickle.load(open(f'{D}/sub_{j:03d}.pkl','rb')) for j in ids]
/tmp/claude-1001/p8.py:7:    pickle.dump(o,open(os.environ['TMPDIR']+f'/sub_{s}.pkl','wb'))
/tmp/claude-1001/p9.py:7:fd=pp.power_fd(q);import pickle;old=pickle.load(open(os.environ['TMPDIR']+f'/sub_{s}.pkl','rb'))['fd']
dict_keys(['series', 'series5', 'fd', 'fd_ls', 'pars', 'sizes', 'info']) [ 1.79738633  6.19111329  3.33067065  5.52540355 44.29218817] 44.29218817343838
```

Result: no output.

**Agent**

Confirmed: ANTs gives a slightly different segmentation and registration each time, despite the seed. I'm finding which step does it, running the steps in parallel.

**Agent calls Bash**

```bash
cat > $TMPDIR/det2.py <<'E'
import os,sys,time
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
if 'env' in sys.argv: os.environ["ANTS_RANDOM_SEED"]="1"
sys.path.insert(0,'entries/spisak-2020')
import numpy as np,preproc as pp,ants
k=sys.argv[1]; T=time.time()
std=pp.standard_images(); f=pp.list_files()
t1=pp.open_nifti(f["sub-005/anat/sub-005_T1w.nii"]["urls"][0])
ref={a:pp.to_ants(v.get_fdata(dtype=np.float32),v.affine) for a,v in std.items()}
img=pp.to_ants(t1.get_fdata(dtype=np.float32),t1.affine)
low=ants.resample_image(img,(2,2,2),use_voxels=False,interp_type=0)
d=lambda x,y: float(np.abs(x.numpy()-y.numpy()).max())
if k=='aff':
    a,b=(ants.registration(ref["head"],low,"Affine",random_seed=1) for _ in range(2))
    print('affine',np.abs(ants.read_transform(a["fwdtransforms"][0]).parameters-ants.read_transform(b["fwdtransforms"][0]).parameters).max())
if k=='syn':
    i=ants.registration(ref["head"],low,"Affine",random_seed=1)["fwdtransforms"][0]
    a,b=(ants.registration(ref["head"],low,"SyNOnly",initial_transform=i,random_seed=1,reg_iterations=(20,10,0)) for _ in range(2))
    print('syn',d(a["warpedmovout"],b["warpedmovout"]))
if k=='seg':
    m=ants.get_mask(low)
    a,b=(ants.n4_bias_field_correction(low,mask=m,shrink_factor=4,return_bias_field=True,convergence=dict(iters=[20]*3,tol=1e-4)) for _ in range(2))
    print('n4',d(a,b)); n=low/a*m
    a,b=(ants.atropos(a=n,x=m,i="kmeans[3]",m="[0.1,1x1x1]",c="[5,0]") for _ in range(2))
    print('atropos',[d(x,y) for x,y in zip(a["probabilityimages"],b["probabilityimages"])])
print(k,sys.argv[2:],round(time.time()-T))
E
P=$TMPDIR/v/bin/python; ($P $TMPDIR/det2.py aff & $P $TMPDIR/det2.py syn & $P $TMPDIR/det2.py seg & $P $TMPDIR/det2.py aff env & wait); $P - <<'E'
import ants,inspect
s=inspect.getsource(ants.registration)
print([l for l in s.split('\n') if 'seed' in l.lower() or 'sampling' in l.lower()][:40])
print([l for l in inspect.getsource(ants.atropos).split('\n') if 'seed' in l.lower() or 'random' in l.lower()])
E
date -u
```

```
n4 0.0
atropos [0.03460723161697388, 0.07306694984436035, 0.07306891679763794]
seg [] 14
affine 0.0
aff ['env'] 15
affine 0.1077737808227539
aff [] 15
syn 0.0
syn [] 21
['    aff_sampling=32,', '    aff_random_sampling_rate=0.2,', '    syn_sampling=32,', '    aff_sampling : scalar', '    aff_random_sampling_rate : scalar', '    syn_sampling : scalar', '        samplingParam. the list of lists should be of the form ( (', "                        Employs dense sampling during metric estimation.'", '        aff_random_sampling_rate = 1.0', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),', '            "--metric", "%s[%s,%s,1,%s]" % (syn_metric, fixed_str, moving_str, syn_sampling),', '                "--metric", "%s[%
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
P=$TMPDIR/v/bin/python; $P $TMPDIR/det2.py seg env; $P -c "
import ants,inspect
s=inspect.getsource(ants.atropos); print(s[:400]); print(s[-1800:])"
grep -n "ITK_GLOBAL\|environ" $TMPDIR/cells.py
```

```
n4 0.0
atropos [0.02594679594039917, 0.0778837502002716, 0.07788342237472534]
seg ['env'] 9
def atropos(a, x, i='Kmeans[3]', m='[0.2,1x1]', c='[5,0]',
            priorweight=0.25, **kwargs):
    """
    A finite mixture modeling (FMM) segmentation approach with possibilities
    for specifying prior constraints. These prior constraints include the
    specification of a prior label image, prior probability images (one for
    each class), and/or an MRF prior to enforce spatial smoothing
a, (list,tuple)):
        outimg = a[0].clone('unsigned int')
    else:
        outimg = a.clone('unsigned int')

    mydim = outimg.dimension
    outs = '[%s,%s]' % (get_pointer_string(outimg), probs)
    mymask = x.clone('unsigned int')

    if (not isinstance(a, (list,tuple))) or (len(a) == 1):
[... 52 more lines not kept]
```

**Agent**

`ANTS_RANDOM_SEED` fixes the registration, and Atropos has its own seed switch. I'm applying both and checking that repeat runs come out identical before the full run.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/spisak-2020/preproc.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('import json\nimport urllib','import json\nimport os\nimport urllib')
r('from rpn import REPO, fetch\n','''from rpn import REPO, fetch

# ANTs samples voxels at random in its rigid and affine stages and ignores the seed antspyx passes it; without this
# variable two runs differ slightly. The seed is a standard choice.
os.environ["ANTS_RANDOM_SEED"] = "1"
''')
r('m="[0.1,1x1x1]", c="[5,0]")','m="[0.1,1x1x1]", c="[5,0]", r=0)  # r=0: a fixed seed')
open(p,'w').write(s)
E
cat > $TMPDIR/det3.py <<'E'
import os,sys
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/spisak-2020')
import numpy as np,preproc,rpn
from joblib import Parallel,delayed
std=preproc.standard_images(); files=preproc.list_files()
def one(i,k):
    an=preproc.anatomical(preproc.open_nifti(files[f"sub-{i:03d}/anat/sub-{i:03d}_T1w.nii"]["urls"][0]),std)
    f=preproc.open_nifti(files[f"sub-{i:03d}/func/sub-{i:03d}_task-rest_bold.nii"]["urls"][0])
    m=np.asarray(f.dataobj[...,100],dtype=np.float32)
    return an,preproc.coregister(m,f.affine,an)[0]
r=Parallel(n_jobs=4,batch_size=1)(delayed(one)(i,k) for i in (5,20) for k in range(2))
for j in (0,2):
    a,b=r[j],r[j+1]
    print({n:float(np.abs(a[0][n].astype(float)-b[0][n]).max()) for n in ('mask','csf','gm','wm','atlas','ventricles')},np.abs(a[1]-b[1]).max())
E
$TMPDIR/v/bin/python $TMPDIR/det3.py; python3 $TMPDIR/build.py; python3 tools/entry.py check entries/spisak-2020 2>&1 | tail; date -u; sed -n 633,735p tools/entry.py
```

```
{'mask': 0.0, 'csf': 0.0, 'gm': 0.0, 'wm': 0.0, 'atlas': 0.0, 'ventricles': 0.0} 0.0
{'mask': 0.0, 'csf': 0.0, 'gm': 0.0, 'wm': 0.0, 'atlas': 0.0, 'ventricles': 0.0} 0.0
0 error(s)
Thu Dec 31 09:04:12 UTC 2026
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
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
[... 87 more lines not kept]
```

**Agent**

Everything is deterministic now. I'm starting the first full run in the locked environment (about 50 minutes); it fixes the final numbers, and then I'll write the conclusions from its outputs.

**Agent calls Bash**

```bash
grep -n -A3 '"--timeout"' tools/entry.py; date -u; python3 tools/entry.py run entries/spisak-2020 2>&1 | tail -30; date -u; ls -la executed/spisak-2020
```

```
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740-    parser.add_argument("--max-minutes", type=float, default=60,
741-                        help="a notebook that takes longer than this fails")
742-    parser.add_argument("--fresh", action="store_true",
Thu Dec 31 09:04:23 UTC 2026
Installed kernelspec registry-spisak-2020 in executed/spisak-2020/.venv/share/jupyter/kernels/registry-spisak-2020
pass  reproduce_spisak_2020.ipynb  (3074 s)
Thu Dec 31 09:55:42 UTC 2026
total 564
drwxr-xr-x 3 runner runner   4096 Dec 31 09:55 .
drwxr-xr-x 3 runner runner   4096 Dec 31 09:04 ..
-rw-r--r-- 1 runner runner    317 Dec 31 09:55 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 31 09:04 .venv
-rw-r--r-- 1 runner runner 554874 Dec 31 09:55 reproduce_spisak_2020.ipynb
-rw-r--r-- 1 runner runner    171 Dec 31 09:55 result.json
```

**Agent**

The full run passed in 51 minutes. I'm comparing its numbers with the earlier unseeded run.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,os
nb=nbformat.read('executed/spisak-2020/reproduce_spisak_2020.ipynb',4)
o=[]
for c in nb.cells:
    if c.cell_type!='code': continue
    o.append('###### '+str(c.metadata.get('tags')))
    for x in c.outputs:
        if x.output_type=='stream': o.append(x.name.replace('stdout','')+x.text)
        elif x.output_type=='error': o.append('ERROR')
open(os.environ['TMPDIR']+'/final.log','w').write('\n'.join(o))
E
grep -n "stderr\|ERROR\|Warning" $TMPDIR/final.log | head
awk '/images-link/{f=1} /table1-study1-largest/{f=0} f' $TMPDIR/final.log | grep -v "^ *[0-9]* *0\.[0-9]* *0\.[0-9]* *0" | head -330 | cut -c1-230
```

```
###### ['claim:study1-images-link']
 id  fd_r  fd_next  series_r  series_next  median_region_r  flat_here  flat_authors  gm_r  fd_here  fd_least_squares  fd_authors
 34 1.000    0.148     0.776        0.087            0.816          0             0 0.811    0.219             0.250       0.203

Best match is the file with the same number: series 41, FD 41, of 41
Median over participants of the median correlation per region: 0.84; mean grey matter 0.82; FD 0.91
Mean FD here / authors': 1.10 (mcflirt-like) and 1.33 (least squares)
Table against images: brain volume of 25 men 1491 ml and 14 women 1278 ml, P(man > woman) = 0.94, p = 7.0e-06

###### ['claim:study1-motion-exclusions']
                 FD  of  motion                                        who  thresholds  kept  meanFD  scrubbed
mcflirt-like (main)  39       5                        [5, 29, 34, 35, 40]           0    34   0.083     8.074
      least squares  39      11 [5, 9, 11, 20, 29, 31, 34, 35, 40, 42, 44]           0    28   0.091    10.107
   authors' mcflirt  39       4                            [5, 29, 34, 40]           0    35   0.078     6.900

Over the paper's 35 participants, FD computed here: mean 0.0843 mm, scrubbed 8.74 %

Participants near a limit:
 ID  Excluded  meanFD  perc_scrubbed  meanFD_authors  scrubbed_authors
  5         0   0.154           37.5           0.141              36.0
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/table1-study1-largest/{f=1} f' $TMPDIR/final.log > $TMPDIR/b.log; awk '/table1-study1-largest/{f=1} f' $TMPDIR/dev.log > $TMPDIR/a.log; diff $TMPDIR/a.log $TMPDIR/b.log | grep '^>' ; awk '/images-link/{f=1} /motion-excl/{f=0} f' $TMPDIR/final.log; diff <(sed -n '/sanity/,/File ids/p' $TMPDIR/dev.log) <(sed -n '/sanity/,/File ids/p' $TMPDIR/final.log) | grep '^>' | head -60
```

```
> main                                0.7253      11.0    0.0001  0.0314  0.3086
> main, paper's values                0.4540      11.0    0.0461  0.0032  0.7433
> MSE                                             0.523666                    0.535374            0.946953
> EV_sklearn                                     17.759734                   18.035705          -29.676105
> EV                                             11.294965                   13.421886          -60.406637
> EV about Study 1 mean                          23.524731                   23.213598          -38.291369
> r                                               0.429275                    0.430259           -0.187858
> MAE                                             0.579125                    0.587939            0.787636
> medianAE                                        0.585222                    0.560157            0.623289
> p_MSE                                             0.0217                      0.0199               0.905
> p_MSE_range                                0.0184-0.0226               0.0168-0.0214       0.9031-0.9050
> p_r                                               0.0037                      0.0036              0.8662
> p_r_range                                  0.0033-0.0038               0.0034-0.0040       0.8621-0.8676
> MSE                                   0.457                  0.178                 0.444                 0.174                   0.244
> EV_sklearn                           15.053                 15.053                16.528                16.528                 -20.217
> EV                                 -128.209                 10.821              -124.081                12.254                 -21.876
> EV about Study 1 mean               -12.904                 10.854               -12.208                12.287                  -21.83
> r                                     0.455                  0.455                 0.467                 0.467 
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; L=$TMPDIR/final.log; sed -n '/studies23-pain/,/fig2c/p;/table1-study2/,/variable/p;/table1-study3/,/variable/p;/studies23-largest/,/^mean abs/p' $L | cut -c1-200; grep -n "above the reference\|Variant, model\|main at the paper\|at the paper's hyper" $L; sed -n '/fig2a-learn/,/features   params/p' $L; grep "MRI to QST" $L; grep -A30 "finding-sidecars" $L | cut -c1-200; awk '/study1-largest/{f=1} /studies23-pain/{f=0} f' $L; sed -n '/bootstrap-weights/,/links-per/p' $L | sed -n '8,31p'
```

```
Thu Dec 31 09:56:17 UTC 2026
###### ['claim:studies23-pain-sensitivity-range']
                                             lowest  highest  robust   mean     n
Study 2, Methods (main)                      -1.786    1.569   2.210  0.316  37.0
Study 2, code's choice of runs and readings  -1.822    1.569   2.300  0.289  37.0
Study 3, Methods (main)                      -1.306    0.513   1.352 -0.443  19.0
Study 3, code's choice of runs and readings  -1.203    0.557   1.425 -0.436  19.0
Study 3, scrubbed share from FD alone        -1.809    0.513   1.594 -0.539  22.0
Paper: -1.82, 1.57, 2.3 and -1.2, 0.55, 1.43

###### ['claim:fig2c-external-validation-study2']
###### ['claim:table1-study2-no-confounds']
significant at 0.05: ['MRI to QST delay'] ; parametric: [] ; not in the table: []
                    n     R2  p_perm  p_param  p_low  p_high
variable                                                    
###### ['claim:table1-study3-no-confounds']
significant at 0.05: [] ; parametric: [] ; not in the table: ['alcohol', 'education']
                    n     R2  p_perm  p_param  p_low  p_high
variable                                                    
###### ['claim:table1-studies23-largest-effects']
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
ls papers/datasets/spisak-2020.yaml questions 2>/dev/null | head; cat papers/datasets/spisak-2020.yaml; python3 - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
print(nb.cells[0].source[:2500]); print(nb.cells[-1].source[-2500:])
E
git diff --stat; awk '/fig2b/{f=1} f' attempts/fouke-2025-01.yaml | head -3; sed -n '620,640p' attempts/fouke-2025-01.yaml; ls docs/archives; ls attempts | head -3; grep -ln "pilot-20" attempts/*.yaml | head
```

```
papers/datasets/spisak-2020.yaml

questions:
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
ammann-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-019-13785-z
title: Pain-free resting-state functional brain connectivity predicts individual pain sensitivity
datasets:
- archive: openneuro
  id: ds002608
  relation: primary
# Reproducing Fouke et al. (2025) from dandiset 001453

[... 118 more lines not kept]
```

**Agent**

Writing the notebook's conclusions and README from these numbers now.

**Agent calls Bash**

```bash
cat > $TMPDIR/results.yaml <<'EOF'
header: |
  # Reproducing Spisak et al. (2020) from OpenNeuro ds002608

  Paper: Spisak T, Kincses B, Schlitt F, et al. (2020). Pain-free resting-state functional brain connectivity predicts
  individual pain sensitivity. Nature Communications.
  [doi:10.1038/s41467-019-13785-z](https://doi.org/10.1038/s41467-019-13785-z). The claims file was written from the
  version of record in PubMed Central (PMC6954277) and the Supplementary Information.

  Dataset: [OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), snapshot 1.0.2,
  doi:10.18112/openneuro.ds002608.v1.0.2. The paper cites ds001900 and no version. The readme of ds002608 says it is
  that dataset uploaded again, so its most recent snapshot, 1.0.2, is pinned. It holds a T1 and a resting-state image
  for each of 41 participants of the paper's Study 1, and no other measure.

  Outside inputs: the behavioural tables, the framewise displacement (FD) and regional time series of the three
  studies, the MIST atlas and the MNI template, all from the authors' repository
  [spisakt/RPN-signature](https://github.com/spisakt/RPN-signature) at commit e000e38. Settings of the preprocessing
  that the Methods leave out follow the authors' library spisakt/PUMI at commit bea2969.

  How the claims are tested, fixed before the results were seen:

  - "With inputs" claims on Study 1 use connectivity computed here from the images, for the 35 participants the paper
    kept. The authors' own regional series are run beside it as a variant.
  - "Elsewhere" claims (Studies 2 and 3, and the thresholds alone) use the authors' files throughout.
  - FSL and AFNI cannot be put in a Python lock file. Their steps are replaced by the equivalents that `preproc.py` names.

  The random draws of the registration matter. ANTs samples voxels at random, and a fixed seed (1, a standard choice)
  is used here. An earlier run made while preparing, with ANTs unseeded and otherwise the same images and method, is not
  shown. It gave another outcome for seven of the Study 1 and pooled claims. They are named in their conclusions and
  marked as seed sensitive in the record.

  | Claim | Data | Status |
  |---|---|---|
  | study1-images-link | with inputs | tested |
  | study1-motion-exclusions | with inputs | tested |
  | study1-pain-sensitivity-range | elsewhere | tested |
  | study1-optimal-hyperparameters | with inputs | tested |
  | fig2b-internal-validation | with inputs | tested |
  | fig2a-learning-curve | with inputs | tested |
  | rpn-21-connections | with inputs | tested |
  | rpn-four-strongest-connections | with inputs | tested |
  | rpn-four-strongest-half-of-variance | with inputs | tested |
  | rpn-global-signal | with inputs | tested |
  | supp-table4-bootstrap-weights | with inputs | tested |
  | rpn-links-per-node | with inputs | tested |
  | fig3-key-nodes | with inputs | tested |
  | table1-study1-no-confounds | with inputs | tested |
  | table1-study1-largest-effects | with inputs | tested |
  | studies23-pain-sensitivity-range | elsewhere | tested |
  | fig2c-external-validation-study2 | elsewhere | tested |
  | fig2d-external-validation-study3 | elsewhere | tested |
  | table1-study2-no-confounds | elsewhere | tested |
  | table1-study3-no-confounds | elsewhere | tested |
  | table1-studies23-largest-effects | elsewhere | tested |
  | suppfig6-threshold-correlations | elsewhere | tested |
  | suppfig8-shared-component | elsewhere | tested |
  | suppfig10-composite-captures-shared-component | elsewhere | tested |
  | suppfig11-12-prediction-by-modality | with inputs | tested |
  | suppfig13-no-modality-bias | with inputs | tested |
  | suppfig14-robust-to-noise | with inputs | tested |
  | suppfig15-robust-to-dropout | with inputs | tested |

  No claim is blocked.
datacheck: |
  All 41 functional images have 200 volumes of 80 x 80 x 40 voxels of 3 x 3 x 3.3 mm at TR 2.5 s, as in the paper's
  Table 4, and all T1 images have 240 x 240 x 220 voxels. No image is deposited twice: the 82 checksums differ, and no
  two participants have grey-matter signals correlated above 0.42. The registration to the template and to the T1 worked
  in all, by the correlation with the template (0.82 or more) and the drop of the boundary cost. A few parcels have no grey-matter voxel in
  some participants (column `empty`), and their signal is then flat.

  The next three cells show problems in the files.
t-motion: |
  FD is Power's, from motion parameters estimated the way mcflirt does it (`preproc.mcflirt_like`). The way was chosen
  by comparing FD with the authors' in three participants, before any exclusion was counted. Two more estimates stand
  beside it: exact least squares, and the FD files in the authors' repository. Participants 10 and 14 are marked as
  excluded beforehand in the authors' table, which leaves the paper's 39.
t-main: |
  ### Features

  Each participant has 7503 partial correlations (122 parcels and the mean grey-matter signal, Ledoit-Wolf
  shrinkage) over the frames kept. Five sets are used:

  - main: series from the images, scrubbed by the FD computed here, for the paper's 35 participants;
  - the authors' series and FD, for the same 35;
  - as main, with 5 CompCor components as in the authors' code in place of the 6 of the Methods;
  - as main, scrubbed by the authors' FD;
  - as main, for the 34 participants the FD computed here would keep.
t-external: |
  ## Studies 2 and 3

  The dataset does not hold these studies. The regional series and tables come from the authors' repository, and the
  model tested on them is the one trained on the authors' Study 1 series at the paper's hyperparameters, so that one
  preprocessing is used throughout. The model trained on the images is a variant.
t-pooled: |
  ## The three studies pooled

  The first three claims need the thresholds only. The later ones need predictions. For Study 1 these are the
  left-out predictions from the images, and for Studies 2 and 3 those of the model trained on the images, applied to the
  authors' series. The variant uses the authors' series throughout.
study1-images-link: |
  **Result: reproduced.** Every image has a row and a file of its number, and for all 41 participants the authors' series
  and the authors' FD that match best are those of the same number. The mean correlation with the own series is 0.75
  to 0.87, against at most 0.14 with any other participant's. Men of the table have larger brains than women (1491
  against 1278 ml).
study1-motion-exclusions: |
  **Result: not reproduced.** With the FD computed here 5 of 39 participants are excluded for motion in place of 4, none
  for pain thresholds, and 34 remain with mean FD 0.083 mm (in tolerance) and 8.07% of frames scrubbed (7.1 plus or minus
  0.71 expected). Neither the count nor both means agree. The extra participant is 35, with 31.5% scrubbed against the
  limit of 30% and 24.5% by the authors' FD. The FD here is about 10% larger than the authors'. With the authors' own FD
  files the claim holds: 4 excluded, 35 kept, 0.078 mm and 6.9%. Exact least-squares motion is larger still and excludes
  11, so the limit of 0.15 mm is tied to the software. The difference comes from the substitute for mcflirt, not from
  the images as far as this shows.
study1-pain-sensitivity-range: |
  **Result: reproduced.** The scores of the 35 run from -1.471 to 1.547 with a robust range of 2.605, all within
  tolerance. With the sample SD (ddof 1), as in the authors' own score column, they are -1.452, 1.527 and 2.570, which
  are the paper's numbers. Two participants have no HPT and still have a score, the mean of the other two z-scores.
  One of them is among the 35, and leaving that participant out changes little (robust range 2.623).
study1-optimal-hyperparameters: |
  **Result: not reproduced.** The grid of the Methods selects K = 15, ratio 0.999 and alpha = 0.1 (MSE 0.338; 0.454 at
  the paper's values). The ratio agrees, K and alpha do not. The grid of the Methods does not select the paper's values
  on the authors' own series either. It gives K = 15, ratio 0.1 and alpha 0.01 (MSE 0.3155 against 0.3245). Only the
  short grid in the code, with the ratio fixed at 0.999, gives 25 and 0.005 on those series. The surface is flat near
  its minimum, so small differences in the features move the choice.
fig2b-internal-validation: |
  **Result: reproduced.** The left-out predictions have MSE 0.338, explained variance 36.7% (36.8% by scikit-learn's
  form) and r = 0.647, all within tolerance, with p = 0.0013 for MSE and p below 0.0001 for r. Under the five seeds the p of MSE
  is 0.0013 to 0.0023. The outcome rests on two things. The hyperparameters are chosen on the same 35 participants: with the
  choice inside the loop MSE is 0.438, explained variance 18.0% and r 0.43 (p = 0.006), and at the paper's values 0.454, 14.9%
  and 0.41, both out of tolerance and still significant. And it depends on the random draws of the
  registration: the earlier unseeded run gave significant p-values with values out of tolerance, which would be
  partially reproduced. The authors' series at the paper's values give the paper's numbers (0.324, 39.2%, 0.627). The
  mean absolute error is 0.413 here and 0.416 with the authors' series, against 0.271 printed; the median absolute error of
  the latter is 0.275, so the paper's "MAE" looks like a median.
fig2a-learning-curve: |
  **Result: reproduced.** From 20 to 35 participants the median test error falls from 0.363 to 0.058 and its gap to the
  training error from 0.307 to -0.034. Both hold under all five seeds, at the paper's hyperparameters and with the
  authors' series. The medians over folds are far below the mean squared error of 0.338, and the
  hyperparameters were chosen on all 35, so the curve says little about how well the model generalises.
rpn-21-connections: |
  **Result: reproduced.** At the paper's hyperparameters 21 of 7503 connections have a non-zero weight, as in the paper.
  The variants of the preprocessing give 19 to 23. At the hyperparameters selected here there are 8. The number follows
  mostly from K = 25 and the penalty: only 1 of the 21 connections is also in the network of the authors' series.
rpn-four-strongest-connections: |
  **Result: not reproduced.** Of the four connections only posterior superior temporal gyrus with posterior putamen is
  in the network, third by weight (0.142 against 0.27, just outside the tolerance of 0.11). The other three are absent. The authors' series
  give all four, in the paper's order and with its weights. The same four features computed from the images correlate with the authors' at 0.17
  to 0.56 across participants. The frontal pole to lobule V connection has no relation to the score here (r = -0.06
  against 0.57).
rpn-four-strongest-half-of-variance: |
  **Result: not reproduced.** The four strongest connections hold 0.842 (a), 0.828 (b) and 0.326 (c), all outside 0.45
  to 0.55. With the authors' series only (c), the share of the absolute weights, fits (0.489). There the four
  explain 0.845 of the variance of the predicted score by regression, so the paper's "half of the variance" matches a share of
  weights and not of variance. In the earlier unseeded run (c) was inside the band, so the outcome depends on
  the random draws of the registration.
rpn-global-signal: |
  **Result: partially reproduced.** The connection of the mean grey-matter signal with the left inferior parietal lobule
  has no weight here, but the signal's connection with the right postcentral sulcus (37) has (-0.075). The feature the paper names correlates with the
  score at -0.38 here and -0.51 in the authors' series, where it has the paper's weight (-0.088). For the 34
  participants kept by the FD here no connection of the signal is selected, and none was in the earlier unseeded
  run, so the outcome depends on small differences.
supp-table4-bootstrap-weights: |
  **Result: reproduced.** 15 of the 21 connections have p below 0.05 (15 or 16 under the five seeds), within tolerance of
  16. The second part of the statement holds only roughly: those without are ranked 7, 11, 17, 19, 20 and 21 by weight, so
  four of the five weakest are among them. With the authors' series it is 16, and the five without are the five weakest. In the earlier
  unseeded run the count was far lower and the claim would not be reproduced. The bootstrap keeps the features
  that were selected on the same participants, so its p-values do not test whether a connection would be selected
  again.
rpn-links-per-node: |
  **Result: reproduced.** 21 connections touch 36 nodes, 1.167 links per node (1.171 without the mean grey-matter signal
  as a node), within 1.2 plus or minus 0.12. The authors' series give 1.135. In the earlier unseeded run the value
  was just below the band.
fig3-key-nodes: |
  **Result: partially reproduced.** Four of the seven regions have a connection: PO/SII (119), posterior putamen (25), SI
  (116) and dlPFC under reading (a) (58). Index 36, pgACC and anterior insula have none. No parcel of the posterior
  insula has one, as the paper says. Random networks of 21 connections touch 2.4 of the seven on average and 4 at the 95th percentile. The
  authors' series give all seven. The atlas names index 36 THALAMUS_ventral and has no parcel named after the habenula.
  In the earlier unseeded run three regions were found, which would be not reproduced.
table1-study1-no-confounds: |
  **Result: not reproduced.** Two of the 19 variables are associated with the left-out predictions: days since menses (R2
  = 0.725, n = 11, p below 0.001) and T50 (R2 = 0.233, p = 0.003), under all five seeds and by the parametric test. With
  19 uncorrected tests about one is expected by chance. T50 is itself a measure of heat pain, so its association
  is no sign of a confound. Motion is not associated (R2 0.032 or less). At the paper's hyperparameters only
  days since menses is significant. With the authors' series no variable is, as in the paper.
table1-study1-largest-effects: |
  **Result: not reproduced.** R2 is 0.725 for days since menses (0.26 expected; n = 11) and 0.031 for GLX (0.089
  expected). The first is larger than in the paper and significant, the second is small. The authors' series at the paper's hyperparameters give
  0.262 and 0.089, the paper's values. The Study 1 table has no column on contraceptives, so reading (b)
  could not be run.
studies23-pain-sensitivity-range: |
  **Result: reproduced.** All six values are within tolerance: Study 2 from -1.786 to 1.569 with a robust range of 2.210,
  Study 3 from -1.306 to 0.513 with 1.352. The code's choice of runs and readings gives the printed values more closely
  (-1.822, 1.569, 2.300 and -1.203, 0.557, 1.425). The 19 participants of Study 3 are reached only by counting scrubbed
  frames as the code does; by FD alone 22 would be kept.
fig2c-external-validation-study2: |
  **Result: reproduced.** On the 37 participants of Study 2 the model of the authors' Study 1 series has MSE 0.524, explained variance 17.8%
  (scikit-learn's form) and r = 0.429, with p = 0.022 and 0.004 (0.018 to 0.023 and 0.003 to 0.004 under
  the five seeds). The mean absolute error is 0.579. The model trained on the images does not predict Study 2 (r = -0.19, MSE 0.95). Its
  features were made by another preprocessing than the Study 2 series, so this mixes two things and is no test of the
  paper's claim.
fig2d-external-validation-study3: |
  **Result: partially reproduced.** With the scores centred on the Study 3 mean, reading (b), MSE is 0.178 and r 0.455,
  both within tolerance, with p = 0.027 and 0.025. Explained variance is 15.05% by scikit-learn's form (15.3 is the
  lower bound) and 10.8% about the Study 3 mean. With the scores as the Methods define them, reading (a), MSE is 0.457 with p =
  0.52, so a match needs the centring, which the paper does not mention. With the code's choice of
  threshold runs all values fit (0.174, 16.5%, 0.467). The model trained on the images has r = -0.15.
table1-study2-no-confounds: |
  **Result: not reproduced.** One of 24 variables, the MRI to QST delay, falls just below 0.05 (R2 = 0.099, p = 0.048).
  R2 is the paper's, whose p is 0.058, as is the parametric p here. Under the five seeds p is 0.048 to 0.052, so
  the outcome turns on the random draws of the permutation. With 24 uncorrected tests one is expected by
  chance. The next smallest p is 0.088 (sex).
table1-study3-no-confounds: |
  **Result: reproduced.** No variable is associated with the predicted score. The largest is days since menses (R2 = 0.338,
  n = 10, p = 0.077). Alcohol and education have no values for Study 3, and the paper reports none. With 19 participants
  only large effects would be found.
table1-studies23-largest-effects: |
  **Result: reproduced.** R2 is 0.080 for sex, 0.113 for days since menses in Study 2 (all women, reading (a), n = 18), 0.338
  for days since menses in Study 3 (n = 10) and 0.099 for the MRI to QST delay, all within tolerance. Without women using
  contraceptives, reading (b), the Study 2 value is 0.169 (n = 9), which does not fit. The delay has p = 0.048
  with this seed, where the paper has 0.058.
suppfig6-threshold-correlations: |
  **Result: reproduced.** Over 90 participants (91 less one without HPT) r is -0.504 for HPT with CPT (p below 0.0001),
  0.194 for HPT with MPT (p = 0.033, 0.032 to 0.036 under the five seeds) and -0.067 for CPT with MPT (p = 0.27). The mean absolute r is 0.255 and
  omega 0.621. In Study 1 alone the first holds (-0.602) and the second does not reach 0.05 (0.218, p = 0.092).
suppfig8-shared-component: |
  **Result: reproduced.** The loadings are 0.745, 0.430 and 0.216, within tolerance, and p of the MPT loading is 0.048. It
  is as close to 0.05 as in the paper: under the five seeds it is 0.047 to 0.052, and one is above. In Study 1 alone p
  is 0.139.
suppfig10-composite-captures-shared-component: |
  **Result: reproduced.** The composite correlates with the first component at 0.927 and with HPT, CPT and MPT at -0.783,
  0.710 and -0.633, all within tolerance and with p below 0.0001. The composite is the mean of the three z-scores, so
  correlations with its parts are expected by construction.
suppfig11-12-prediction-by-modality: |
  **Result: not reproduced.** With the images behind the Study 1 predictions and the model, no correlation is significant: 0.121,
  0.019 and 0.030 with the two-modality composites, and -0.097, 0.114 and 0.058 with HPT, CPT and MPT (p 0.12 to 0.42).
  The predictions hold in Study 1 (r = 0.64 with the composite) and not in Studies 2 and 3 (-0.19 and -0.15), where the
  model of the images meets series from the authors' preprocessing. With the authors' series throughout all six are
  significant (0.470, 0.416, 0.382, -0.450, 0.364 and -0.207), and only the last is out of tolerance, which would be
  partially reproduced. The outcome rests on the assumption that the images come first where the dataset has them. In the
  earlier unseeded run all six were significant, so it also depends on the random draws of the registration.
suppfig13-no-modality-bias: |
  **Result: reproduced.** The p-values are 0.790, 0.821 and 0.099 for HPT, CPT and MPT, and 0.05 or more under all five
  seeds. The prediction hardly correlates with the composite here (r = 0.065), so there is little to be biased and the test is weak. With the
  authors' series r is 0.475 and the p-values are 0.921, 0.658 and 0.081.
suppfig14-robust-to-noise: |
  **Result: reproduced.** With the noise added to the connectivity features, reading (b), which is what the code does, the
  mean correlation is above the reference at all nine weights, under all five seeds and with the authors' series.
  With the noise added to the time series, reading (a), which is what the text says, it is below the reference at all nine (0.161 against
  0.393 at the smallest weight). So the paper's sentence about noise in the regional time series does not hold here. Without
  noise r is 0.43 in the pooled sample, which includes the participants the model was fitted to.
suppfig15-robust-to-dropout: |
  **Result: reproduced.** The mean correlation stays above 0.206 with up to 18 regions dropped, reading (a), and up to 18
  connections, reading (b), and is lower at 19 dropped (0.206 and 0.162) than at none (0.430). Under the five seeds the last number is 18, 21, 19, 18 and 19
  for regions and 17 or 18 for connections. With the authors' series it is 21 and 19. The pooled sample includes the 35 participants the model was
  fitted to, which raises every value.
summary: |
  ## Summary

  | Claim | Outcome |
  |---|---|
  | study1-images-link | reproduced |
  | study1-motion-exclusions | not reproduced |
  | study1-pain-sensitivity-range | reproduced |
  | study1-optimal-hyperparameters | not reproduced |
  | fig2b-internal-validation | reproduced (registration seed matters) |
  | fig2a-learning-curve | reproduced |
  | rpn-21-connections | reproduced |
  | rpn-four-strongest-connections | not reproduced |
  | rpn-four-strongest-half-of-variance | not reproduced (registration seed matters) |
  | rpn-global-signal | partially reproduced (registration seed matters) |
  | supp-table4-bootstrap-weights | reproduced (registration seed matters) |
  | rpn-links-per-node | reproduced (registration seed matters) |
  | fig3-key-nodes | partially reproduced (registration seed matters) |
  | table1-study1-no-confounds | not reproduced |
  | table1-study1-largest-effects | not reproduced |
  | studies23-pain-sensitivity-range | reproduced |
  | fig2c-external-validation-study2 | reproduced |
  | fig2d-external-validation-study3 | partially reproduced |
  | table1-study2-no-confounds | not reproduced (permutation seed matters) |
  | table1-study3-no-confounds | reproduced |
  | table1-studies23-largest-effects | reproduced |
  | suppfig6-threshold-correlations | reproduced |
  | suppfig8-shared-component | reproduced (permutation seed matters) |
  | suppfig10-composite-captures-shared-component | reproduced |
  | suppfig11-12-prediction-by-modality | not reproduced (registration seed matters) |
  | suppfig13-no-modality-bias | reproduced |
  | suppfig14-robust-to-noise | reproduced |
  | suppfig15-robust-to-dropout | reproduced |

  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
  from the paper's method.

  What the two routes show together. From the authors' regional series the paper's model, weights and predictions in
  Studies 2 and 3 come out as printed. From the raw images, preprocessed with substitutes for FSL and AFNI, connectivity
  predicts pain sensitivity in left-out participants of Study 1, but the connections selected are others, and which
  ones changes with small differences in the preprocessing. The features agree with the authors' at r = 0.51 per connection
  across participants. The outputs cannot say how much of this comes from the substitutes
  and how much from selecting 25 of 7503 features in 35 people.

  How the analysis differs from the paper's:

  - ANTs with the template's brain mask for bet, Atropos for fast, a boundary-based registration written here for flirt, a least-squares
    realignment for mcflirt, and Python versions of AFNI's despiking and band-pass. The registration to the template is at 2 mm in
    place of 1 mm.
  - The 35 participants are those the authors' FD keeps, as the FD computed here would drop one more.
  - Six CompCor components as in the Methods; the code has five (a variant).
  - The Methods' runs for the mechanical threshold in Studies 2 and 3; the code leaves out the first pair (a variant).

  What was found about the dataset:

  - It holds images only. The pain thresholds and every other measure of the paper are missing from it, with no
    pointer to the repository that has them.
  - `task-rest_bold.json` carries the settings of a T1 sequence (echo time 2.07 ms, inversion time, MPRAGE), and `T1w.json` has the values
    the paper gives for the Siemens scanner of Study 2. Slice timing is missing.
  - It has 41 participants where the paper has 39. Two (10 and 14) are marked as excluded in the authors' table and
    not in the dataset.

  What was found about the paper and its code:

  - The code scrubs the Study 3 series by FD, although the published series are already shortened, and so
    removes frames at the wrong positions and counts 8 exclusions where FD alone gives 5.
  - The grid of the Methods does not select the reported hyperparameters on the authors' own series; the code's short grid does.
  - The mean absolute errors in Supplementary Table 1 fit median absolute errors.
  - The code centres the Study 3 scores before computing the errors, and the paper's MSE and its p need that.
EOF
cat > entries/spisak-2020/README.md <<'EOF'
# Spisak et al. (2020) from OpenNeuro ds002608

Tests the findings of [Spisak et al. (2020)](https://doi.org/10.1038/s41467-019-13785-z), the RPN-signature, on
[OpenNeuro ds002608](https://openneuro.org/datasets/ds002608/versions/1.0.2), the raw T1 and resting-state images of
the paper's Study 1. The dataset holds no pain thresholds. They come from the authors' repository, as do the
regional time series of Studies 2 and 3.

| Claim | Outcome |
|---|---|
| The images can be linked to the authors' tables and series by number | Reproduced |
| Study 1, 4 of 39 excluded for motion, mean FD 0.08 mm, 7.1% scrubbed | Not reproduced |
| Study 1 scores range from -1.45 to 1.52 | Reproduced |
| The grid search selects K = 25, ratio 0.999, alpha 0.005 | Not reproduced |
| Left-out prediction in Study 1, MSE 0.32, 39%, r = 0.63 | Reproduced (seed sensitive) |
| The learning curve suggests the sample was large enough | Reproduced |
| The model keeps 21 of 7503 connections | Reproduced |
| The four strongest connections | Not reproduced |
| The four explain almost half of the variance | Not reproduced (seed sensitive) |
| The global grey-matter signal contributes | Partially reproduced (seed sensitive) |
| 16 of 21 connections have bootstrap p < 0.05 | Reproduced (seed sensitive) |
| 1.2 links per node | Reproduced (seed sensitive) |
| Pain regions are among the nodes, the posterior insula is not | Partially reproduced (seed sensitive) |
| No confounder in Study 1 | Not reproduced |
| Largest effects in Study 1 (menses, GLX) | Not reproduced |
| Score ranges of Studies 2 and 3 | Reproduced |
| Prediction in Study 2, MSE 0.54, 18%, r = 0.43 | Reproduced |
| Prediction in Study 3, MSE 0.17, 17%, r = 0.47 | Partially reproduced |
| No confounder in Study 2 | Not reproduced (seed sensitive) |
| No confounder in Study 3 | Reproduced |
| Largest effects in Studies 2 and 3 | Reproduced |
| Correlations among the pain thresholds | Reproduced |
| A component shared by the three thresholds | Reproduced (seed sensitive) |
| The composite score captures that component | Reproduced |
| Prediction holds for each threshold and pair, pooled | Not reproduced (seed sensitive) |
| No bias against a modality | Reproduced |
| Robust to noise | Reproduced |
| Robust to drop-out | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

FSL and AFNI cannot be pinned in a Python lock file, so their steps are replaced by equivalents that `preproc.py`
names. Results from the images depend on small differences in preprocessing: another random seed of the registration
changes the outcome of seven claims. The authors' regional series give the paper's numbers, and are shown beside the
images for each claim.

Checks made on the data: image sizes and TR against the paper's Table 4, duplicate images, registration quality, the match of each
participant's series and FD with the authors' files, and brain volume by sex against the table.

The attempt record is [`attempts/spisak-2020-01.yaml`](../../attempts/spisak-2020-01.yaml).

- `reproduce_spisak_2020.ipynb`: the analysis. It takes about 51 minutes, 37 of them to read and preprocess the images.
- `preproc.py`: from a raw T1 and functional image to cleaned regional series and framewise displacement.
- `rpn.py`: the authors' tables and series, the pain-sensitivity score, connectivity features, the model and the tests.
EOF
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
s=s.replace('This cell takes about 35 minutes','This cell takes about 37 minutes'); open(p,'w').write(s)
E
sed -i 's/runtime_minutes: 50/runtime_minutes: 51/' entries/spisak-2020/entry.yaml
python3 $TMPDIR/build.py; grep -c TODO entries/spisak-2020/reproduce_spisak_2020.ipynb; grep -n "—\|rather" $TMPDIR/results.yaml entries/spisak-2020/*.md entries/spisak-2020/*.py $TMPDIR/cells.py | head
python3 tools/entry.py check entries/spisak-2020 | tail -5
grep -n "Largest corr\|grid searches\|images read" $TMPDIR/final.log
awk '/table1-study2-no/{f=1} /study3-no/{f=0} f' $TMPDIR/final.log | awk '$(NF-2)<0.1' | head; date -u
```

```
0
0 error(s)
5:[images read and preprocessed: 37.1 min since the start]
12:Largest correlation of the grey-matter signal between two participants: 0.42
57:File ids (git-annex keys, which hold the MD5) of the images read:
233:[grid searches: 41.6 min since the start]
awk: cmd. line:1: (FILENAME=- FNR=4) fatal: attempt to access field -1
###### ['claim:table1-study2-no-confounds']
Thu Dec 31 09:58:05 UTC 2026
```

**Agent**

Checks pass. I'm starting the final run, which should repeat the same numbers with the finished text, and writing the attempt record alongside it.

**Message**

Your response above was cut off mid-stream. Resume directly from where it stops — no apology, no recap. If none of it survived, answer the request from the start.

**Agent calls Write**

```json
{
 "file_path": "attempts/spisak-2020-01.yaml",
 "content": "schema_version: 3\nid: spisak-2020-01\ndatasets:\n- archive: openneuro\n  id: ds002608\n  version: 1.0.2\n  doi: 10.18112/openneuro.ds002608.v1.0.2\n  relation: primary\npaper: doi:10.1038/s41467-019-13785-z\ndate: 2026-12-31\nentry: spisak-2020\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-6\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/52914595546\ninputs:\n- what: Behavioural tables, framewise displacement and regional time series of Studies 1 to 3, the MIST\n    atlas and the MNI152 template, and the analysis code read for method details\n  source: https://github.com/spisakt/RPN-signature at commit e000e38214479527674c23ed43be8b067bee8023\n- what: Settings of the preprocessing the Methods leave out (tissue mask thresholds, erosion, order of\n    steps), read from the code of the authors' library\n  source: https://github.com/spisakt/PUMI at commit bea29696aa90e5581f08919e1a2cd9f569284984\noutcomes:\n- claim: study1-images-link\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:study1-images-link\n  notes: All 41 images have a row and a file of their number, and the authors' series and FD that match\n    best are those of the same number for all 41. The correlation with the own series is 0.75 to 0.87,\n    and at most 0.14 with another participant's. Brain volume is 1491 ml in the 25 men of the table and\n    1278 ml in the 14 women.\n- claim: study1-motion-exclusions\n  outcome: not_reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:study1-motion-exclusions\n  measured:\n  - 5\n  - 0.083\n  - 8.07\n  notes: Five of 39 are excluded for motion and none for thresholds, which leaves 34. The count and the\n    scrubbed share are out of tolerance, the mean FD is within it. The extra participant is 35, with\n    31.5% scrubbed against the limit of 30 (24.5% by the authors' FD). The authors' own FD files give\n    4 excluded, 35 kept, 0.078 mm and 6.9%, which would be reproduced. Exact least-squares motion\n    excludes 11.\n  deviations: &prep\n  - FSL and AFNI cannot be pinned in a Python lock file. Their steps (bet, fast, flirt BBR, mcflirt,\n    3dDespike, 3dBandpass) are replaced by the equivalents preproc.py names, and the registration to\n    MNI is at 2 mm in place of 1 mm.\n  - The variant of the motion estimate that follows mcflirt's cost was chosen by comparing FD with the\n    authors' in three participants, before exclusions were counted.\n- claim: study1-pain-sensitivity-range\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:study1-pain-sensitivity-range\n  measured:\n  - -1.471\n  - 1.547\n  - 2.605\n  notes: With the sample SD (ddof 1), as in the authors' score column, the values are -1.452, 1.527 and\n    2.570. One of the 35 has no HPT, and without that participant the robust range is 2.623.\n  deviations:\n  - Participants 34 and 35 have no HPT. Their score is the mean of the other two z-scores, as in the\n    authors' score column; the paper does not say so.\n- claim: study1-optimal-hyperparameters\n  outcome: not_reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:study1-optimal-hyperparameters\n  measured:\n  - 15\n  - 0.999\n  - 0.1\n  notes: MSE is 0.338 at the values selected and 0.454 at the paper's. Only the ratio agrees. On the\n    authors' series the Methods' grid gives K 15, ratio 0.1 and alpha 0.01 (MSE 0.3155 against 0.3245 at\n    the paper's values), and only the code's short grid gives 25, 0.999 and 0.005.\n  deviations: &study1\n  - FSL and AFNI cannot be pinned in a Python lock file. Their steps are replaced by the equivalents\n    preproc.py names, and the registration to MNI is at 2 mm in place of 1 mm.\n  - The 35 participants are those the paper kept, by the authors' own FD. The FD computed here would keep\n    34, shown as a variant.\n  - Six CompCor components as in the Methods (fMRI preprocessing). The code has five, shown as a\n    variant.\n- claim: fig2b-internal-validation\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig2b-internal-validation\n  measured:\n  - 0.338\n  - 36.7\n  - 0.647\n  - 0.413\n  notes: p is 0.0013 for MSE (0.0013 to 0.0023 over five permutation seeds) and below 0.0001 for r. The\n    mean absolute error is out of tolerance and does not count for the outcome; the authors' series\n    give 0.416, and their median absolute error of 0.275 fits the paper's 0.271. With the\n    hyperparameters chosen inside the loop MSE is 0.438, explained variance 18.0% and r 0.426 (p =\n    0.006). At the paper's values MSE is 0.454, explained variance 14.9% and r 0.407. The\n    outcome is stable over the permutation seeds. It is marked seed sensitive because an earlier run with\n    the registration (ANTs) unseeded, not shown in the notebook, would be partially reproduced.\n  deviations: *study1\n- claim: fig2a-learning-curve\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig2a-learning-curve\n  notes: From 20 to 35 participants the test error falls from 0.363 to 0.058 and the gap from 0.307 to\n    -0.034. Over the five seeds the error at 20 is 0.170 to 0.363 and the gap 0.119 to 0.307, and\n    both fall each time.\n  deviations: *study1\n- claim: rpn-21-connections\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:rpn-21-connections\n  measured:\n  - 21\n  - 7503\n  notes: Variants of the preprocessing give 19 to 23 connections, and the hyperparameters selected here\n    give 8. Only one of the 21 connections is also in the network of the authors' series.\n  deviations: *study1\n- claim: rpn-four-strongest-connections\n  outcome: not_reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:rpn-four-strongest-connections\n  measured:\n  - 0.142\n  - 0\n  - 0\n  - 0\n  notes: Only 119 with 25 is in the network, third by weight. A measured 0 means the connection is absent.\n    The authors' series give all four in the paper's order (0.274, 0.249, -0.204, 0.151). The four features\n    computed here correlate with the authors' at 0.17 to 0.56 across participants.\n  deviations: *study1\n- claim: rpn-four-strongest-half-of-variance\n  outcome: not_reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:rpn-four-strongest-half-of-variance\n  measured: 0.842\n  notes: The readings give (a) 0.842, (b) 0.828 and (c) 0.326, none within 0.45 to 0.55. The authors'\n    series give 0.845, 0.843 and 0.489. Marked seed sensitive because in an earlier run with the\n    registration unseeded, not shown, reading (c) was within the band. Question for the paper's authors,\n    how was the share computed.\n  deviations: &open_share\n  - The paper does not define the share. The three readings of the criterion are shown.\n  - Preprocessing with substitutes for FSL and AFNI, and the paper's 35 participants, as for\n    fig2b-internal-validation.\n- claim: rpn-global-signal\n  outcome: partially_reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:rpn-global-signal\n  measured: 0\n  notes: The connection with the left inferior parietal lobule has no weight. The mean grey-matter\n    signal has one with the right postcentral sulcus (37), -0.075. The named feature correlates with the\n    score at -0.38 here and -0.51 in the authors' series, which give it -0.088. Marked seed sensitive\n    because in an earlier run with the registration unseeded, not shown, the signal had no\n    connection.\n  deviations: *study1\n- claim: supp-table4-bootstrap-weights\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:supp-table4-bootstrap-weights\n  measured: 15\n  notes: The counts under the five bootstrap seeds are 15, 15, 15, 15 and 16. The second part of the\n    statement holds only roughly, as those without are ranked 7, 11, 17, 19, 20 and 21. The authors'\n    series give 16, without the five weakest. Marked seed sensitive because in an earlier run with the\n    registration unseeded, not shown, the count was out of tolerance.\n  deviations: *study1\n- claim: rpn-links-per-node\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:rpn-links-per-node\n  measured: 1.167\n  notes: 21 connections touch 36 nodes, and without the mean grey-matter signal as a node the value is\n    1.171. The authors' series give 1.135. Marked seed sensitive because in an earlier run with the\n    registration unseeded, not shown, the value was just below the band.\n  deviations: *study1\n- claim: fig3-key-nodes\n  outcome: partially_reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig3-key-nodes\n  notes: Four of seven regions have a connection (119, 25, 116 and 58), and no parcel of the posterior\n    insula has. Random networks of this size touch 2.4 on average and 4 at the 95th percentile. The\n    authors' series give all seven. Marked seed sensitive because in an earlier run with the\n    registration unseeded, not shown, three were found. Question for the paper's authors, which\n    parcels are the dlPFC and the habenula.\n  deviations:\n  - The paper does not say which parcel is the dlPFC. Reading (a), 58, matches here and (b), 105, does not.\n  - The atlas has no parcel named after the habenula. Index 36, which Table 2 calls pThal/Hb, is named\n    THALAMUS_ventral and is used.\n  - Preprocessing with substitutes for FSL and AFNI, and the paper's 35 participants, as for\n    fig2b-internal-validation.\n- claim: table1-study1-no-confounds\n  outcome: not_reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:table1-study1-no-confounds\n  notes: Two of 19 variables are significant, days since menses (R2 0.725, n = 11, p = 0.0001) and T50 (R2\n    0.233, p = 0.003), under all five seeds and by the parametric test. T50 is itself a measure of heat\n    pain. No motion measure is (R2 0.032 or less). With the authors' series no variable is. All variables of\n    the table were tested.\n  deviations: *study1\n- claim: table1-study1-largest-effects\n  outcome: not_reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:table1-study1-largest-effects\n  measured:\n  - 0.725\n  - 0.031\n  notes: The first is above the paper's value and significant (n = 11), the second below it (p = 0.31).\n    The authors' series at the paper's hyperparameters give 0.262 and 0.089.\n  deviations:\n  - The Study 1 table has no column on contraceptives, so only reading (a), all women with a day, was run.\n  - Preprocessing with substitutes for FSL and AFNI, and the paper's 35 participants, as for\n    fig2b-internal-validation.\n- claim: studies23-pain-sensitivity-range\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:studies23-pain-sensitivity-range\n  measured:\n  - -1.786\n  - 1.569\n  - 2.21\n  - -1.306\n  - 0.513\n  - 1.352\n  notes: The code's choice of threshold runs gives -1.822, 1.569, 2.300, -1.203, 0.557 and 1.425.\n  deviations: &study3\n  - The 19 participants of Study 3 are reached by counting scrubbed frames as the code does, on\n    series that are already shortened. FD alone keeps 22.\n- claim: fig2c-external-validation-study2\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig2c-external-validation-study2\n  measured:\n  - 0.524\n  - 17.8\n  - 0.429\n  - 0.579\n  notes: p is 0.022 for MSE (0.018 to 0.023 over five seeds) and 0.004 for r. The model trained on the\n    images has r = -0.19 and MSE 0.95 on the authors' Study 2 series, which come from another\n    preprocessing.\n  deviations: &external\n  - The authors' processed series are used for training and testing. The raw images of Study 2\n    (OpenNeuro ds002609) were not read, as preprocessing Study 1 alone takes 37 minutes of the 60 allowed.\n- claim: fig2d-external-validation-study3\n  outcome: partially_reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig2d-external-validation-study3\n  measured:\n  - 0.178\n  - 15.1\n  - 0.455\n  - 0.348\n  notes: Values are for reading (b), scores centred on the Study 3 mean, with p = 0.027 for MSE and 0.025\n    for r (0.027 to 0.028 and 0.024 to 0.026 over five seeds). Explained variance is out of tolerance\n    (15.05 by scikit-learn's form, 10.8 about the Study 3 mean), as is the mean absolute error. Under reading (a) MSE is 0.457 with p = 0.52, so a match needs the\n    centring. With the code's threshold runs MSE is 0.174, explained variance 16.5% and r 0.467. Question\n    for the paper's authors, were the Study 3 scores centred for the numbers printed.\n  deviations:\n  - The paper does not mention the centring of the Study 3 scores. Both readings of the criterion are\n    shown, and only (b) matches in part.\n  - The 19 participants are reached by counting scrubbed frames as the code does, on series that are\n    already shortened. FD alone keeps 22.\n- claim: table1-study2-no-confounds\n  outcome: not_reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:table1-study2-no-confounds\n  notes: The MRI to QST delay has R2 0.099 and p = 0.048, 0.048 to 0.052 over the five seeds. The paper has\n    the same R2 with p = 0.058, as has the parametric test here. The other 23 variables are not\n    significant.\n  deviations:\n  - The authors' processed series are used for training and testing.\n- claim: table1-study3-no-confounds\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:table1-study3-no-confounds\n  notes: The largest effect is days since menses (R2 0.338, n = 10, p = 0.077, 0.073 to 0.079 over five\n    seeds). Alcohol and education have no values for Study 3 and were not tested.\n  deviations: *study3\n- claim: table1-studies23-largest-effects\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:table1-studies23-largest-effects\n  measured:\n  - 0.08\n  - 0.113\n  - 0.338\n  - 0.099\n  notes: Reading (a), all women, matches in Study 2 (n = 18). Reading (b), without contraceptives, gives\n    0.169 (n = 9) and does not. The delay has p = 0.048 with this seed, where the statement says not\n    significant.\n  deviations:\n  - The paper does not say whether women using contraceptives are included. Both readings are shown for\n    Study 2; the Study 3 table has no such column.\n- claim: suppfig6-threshold-correlations\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig6-threshold-correlations\n  measured:\n  - -0.504\n  - 0.194\n  - 0.621\n  - 0.255\n  notes: n = 90 of 91. p is below 0.0001 for HPT with CPT, 0.033 for HPT with MPT (0.032 to 0.036 over\n    five seeds) and 0.27 for CPT with MPT.\n  deviations:\n  - Omega total is computed from a one-factor solution written in Python in place of the R package psych.\n- claim: suppfig8-shared-component\n  outcome: reproduced\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig8-shared-component\n  measured:\n  - 0.745\n  - 0.43\n  - 0.216\n  notes: p of the MPT loading is 0.048 with the criterion's seed 0, and 0.049, 0.052, 0.047 and 0.050 with\n    the four further seeds.\n- claim: suppfig10-composite-captures-shared-component\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig10-composite-captures-shared-component\n  measured:\n  - 0.927\n  - -0.783\n  - 0.71\n  - -0.633\n  notes: All four have p below 0.0001 under the five seeds. The composite is the mean of the three\n    z-scores, so correlations with its parts are expected.\n- claim: suppfig11-12-prediction-by-modality\n  outcome: not_reproduced\n  assumed: true\n  seed_sensitive: true\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig11-12-prediction-by-modality\n  measured:\n  - 0.121\n  - 0.019\n  - 0.03\n  - -0.097\n  - 0.114\n  - 0.058\n  notes: No correlation is significant (p 0.12 to 0.42). The prediction correlates with the composite at\n    0.64 in Study 1, -0.19 in Study 2 and -0.15 in Study 3. The authors' series throughout give 0.470,\n    0.416, 0.382, -0.450, 0.364 and -0.207, all significant and the last out of tolerance, which would be\n    partially reproduced. Marked seed sensitive because in an earlier run with the registration unseeded,\n    not shown, all six were significant.\n  deviations: &mixed\n  - Assumed that Study 1 predictions and the model come from the images, as the protocol has the\n    analysis run on the dataset's data, while Studies 2 and 3 come from the authors' processed series. The\n    two preprocessings are thus mixed. The authors' series throughout are shown as a variant.\n- claim: suppfig13-no-modality-bias\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig13-no-modality-bias\n  notes: p is 0.790, 0.821 and 0.099 for HPT, CPT and MPT, and 0.098 or more under all five seeds. The\n    prediction correlates with the composite at only 0.065, so the test is weak. The authors' series give\n    r 0.475 and p 0.921, 0.658 and 0.081.\n  deviations: *mixed\n- claim: suppfig14-robust-to-noise\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig14-robust-to-noise\n  notes: Reading (b), noise on the connectivity features as in the code, is above the reference at 9 of 9\n    weights under all five seeds. Reading (a), noise on the time series as the text says, is\n    above it at none. The authors' series give the same.\n  deviations:\n  - The text and the code of Supplementary Note 2 differ on where the noise is added. Both are shown and\n    only the code's matches.\n  - Reading (a) has 100 repeats under the first seed and 25 under the four further ones.\n  - Study 1 comes from the images and Studies 2 and 3 from the authors' processed series.\n- claim: suppfig15-robust-to-dropout\n  outcome: reproduced\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig15-robust-to-dropout\n  measured: 18\n  notes: Both readings give 18 with seed 0. Under the five seeds (a) regions gives 18, 21, 19, 18 and 19\n    and (b) connections 17 or 18. The mean r is 0.206 (a) and 0.162 (b) at 19 dropped, and 0.430 at none.\n    The authors' series give 21 and 19.\n  deviations:\n  - The text drops regions and the code connections. Both are shown and both match.\n  - Study 1 comes from the images and Studies 2 and 3 from the authors' processed series.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The dataset holds images only. It has no participants.tsv and no other table, so the pain\n    thresholds, age, sex and every other measure of the paper are missing. They are in the authors' GitHub\n    repository (spisakt/RPN-signature) and can be joined by participant number.\n  notebook: reproduce_spisak_2020.ipynb\n  output: finding-no-phenotype\n- kind: metadata_error\n  about: data\n  severity: major\n  statement: task-rest_bold.json describes a T1 sequence (t1_mprage, echo time 0.00207 s, inversion time\n    0.9 s, flip angle 9) and not the functional scan (echo time 35 ms, flip angle 90 in the paper's Table\n    4). T1w.json has the repetition and echo times the paper gives for the Siemens scanner of Study 2 (2300\n    and 2.07 ms) where Study 1 had 8500 and 3.9 ms on a Philips scanner. SliceTiming is missing, so slice\n    timing cannot be corrected.\n  notebook: reproduce_spisak_2020.ipynb\n  output: finding-sidecars\n- kind: selection_undocumented\n  about: data\n  severity: minor\n  statement: The dataset has 41 participants where the paper has 39 in Study 1. The authors' table marks two,\n    010 and 014, as excluded beforehand (orig_exclude). Nothing in the dataset says so, nor which 35\n    were analysed.\n  notebook: reproduce_spisak_2020.ipynb\n  output: finding-participant-count\n- kind: code_mismatch\n  about: paper\n  statement: The published Study 3 series are shorter than their FD in all 29 participants, so frames were\n    already removed, and the code removes frames by FD position again. This drops the wrong frames and\n    counts 8 motion exclusions, where FD alone gives 5. The 19 participants analysed depend on it.\n  notebook: reproduce_spisak_2020.ipynb\n  output: finding-study3-scrubbed-twice\n- kind: code_mismatch\n  about: paper\n  statement: On the authors' own series the hyperparameter grid of the Methods selects K 15, ratio 0.1 and\n    alpha 0.01, and not the reported 25, 0.999 and 0.005. The code's short grid, with the ratio fixed at\n    0.999, selects the reported values.\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:study1-optimal-hyperparameters\n- kind: paper_inconsistency\n  about: paper\n  statement: The mean absolute errors of Supplementary Table 1 (0.271, 0.553 and 0.248) fit the median\n    absolute errors of the authors' series (0.275, 0.560 and 0.254, the last two with the code's\n    thresholds). The mean absolute error of Study 1 is 0.416.\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig2b-internal-validation\n- kind: paper_inconsistency\n  about: paper\n  statement: Supplementary Note 2 says that noise was added to the regional time series, and its code adds it\n    to the connectivity features. The claim that prediction tolerates it better than noise on the\n    prediction holds only for the features.\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:suppfig14-robust-to-noise\n- kind: methods_unavailable\n  about: paper\n  statement: Questions for the paper's authors. Were the Study 3 scores centred on their own mean for the\n    printed MSE and p, as in the code. How was the share of variance of the four strongest connections\n    computed. Which parcels are the dlPFC and the habenula. Were 6 CompCor components used (Methods) or 5\n    (code). How were the two Study 1 participants without a heat pain threshold scored.\n  notebook: reproduce_spisak_2020.ipynb\n  output: claim:fig2d-external-validation-study3\n"
}
```

```
File created successfully at: attempts/spisak-2020-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py all entries/spisak-2020 2>&1 | tail -30; date -u
```

```
Thu Dec 31 10:00:31 UTC 2026
Installed kernelspec registry-spisak-2020 in executed/spisak-2020/.venv/share/jupyter/kernels/registry-spisak-2020
0 error(s)
pass  reproduce_spisak_2020.ipynb  (3073 s)
Thu Dec 31 10:52:06 UTC 2026
```

**Agent**

The final run passed. I'm checking that its numbers match the first run, then validating the record and building the handover.

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat,os,yaml,collections
nb=nbformat.read('executed/spisak-2020/reproduce_spisak_2020.ipynb',4)
o=[];err=0
for c in nb.cells:
    if c.cell_type!='code': continue
    o.append('###### '+str(c.metadata.get('tags')))
    for x in c.outputs:
        if x.output_type=='stream': o.append(x.name.replace('stdout','')+x.text)
        err+=x.output_type=='error'
open(os.environ['TMPDIR']+'/final2.log','w').write('\n'.join(o)); print('errors',err)
a=yaml.safe_load(open('attempts/spisak-2020-01.yaml'))
print(collections.Counter(x['outcome'] for x in a['outcomes']),[x['claim'] for x in a['outcomes'] if x.get('seed_sensitive')])
c=yaml.safe_load(open('claims/spisak-2020.yaml'))['claims']
print(set(q['id'] for q in c)^set(x['claim'] for x in a['outcomes']))
import subprocess
old=yaml.safe_load(subprocess.run(['git','show','HEAD:claims/spisak-2020.yaml'],capture_output=True,text=True).stdout)['claims']
n={q['id']:q for q in c}
print('changed fields',{k for q in old for k in set(q)|set(n[q['id']]) if q.get(k)!=n[q['id']].get(k)})
E
echo "--- diff of runs"; diff <(grep -v '^$' $TMPDIR/final.log) <(grep -v '^$' $TMPDIR/final2.log)
echo "--- check"; python3 tools/entry.py check entries/spisak-2020; python3 tools/entry.py handover entries/spisak-2020; ls executed/spisak-2020/handover
grep -n "—\|rather" attempts/spisak-2020-01.yaml; git status --short claims entries attempts questions; date -u
```

```
errors 0
Counter({'reproduced': 17, 'not_reproduced': 8, 'partially_reproduced': 3}) ['fig2b-internal-validation', 'rpn-four-strongest-half-of-variance', 'rpn-global-signal', 'supp-table4-bootstrap-weights', 'rpn-links-per-node', 'fig3-key-nodes', 'table1-study2-no-confounds', 'suppfig8-shared-component', 'suppfig11-12-prediction-by-modality']
set()
changed fields {'where', 'data', 'depends_on'}
--- diff of runs
4c4
< [images read and preprocessed: 37.1 min since the start]
---
> [images read and preprocessed: 36.8 min since the start]
212c212
< [grid searches: 41.6 min since the start]
---
> [grid searches: 41.3 min since the start]
277c277
< [internal validation: 42.9 min since the start]
---
> [internal validation: 42.7 min since the start]
299c299
< [learning curves: 45.0 min since the start]
---
[... 24 more lines not kept]
```

**Agent**

The attempt on Spisak et al. (2020) is finished. All 28 claims were tested: 17 reproduced, 3 partially reproduced, 8 not reproduced, none blocked. The entry check passes, the locked notebook runs cleanly, and the verifier's handover package is built. Nothing was committed or pushed.

**Main caveat:** seven outcomes depend on tiny random differences in image registration. ANTs, the registration software, ignored the seed passed to it, so an earlier run had been unseeded. I fixed the seed at 1 before seeing any seeded results, and several outcomes then changed. For example, left-out r in Study 1 went from 0.41 to 0.65. I ran only these two versions, not the five seeds the protocol asks for, because each takes about 37 minutes of preprocessing.

## 1. Outcomes

† changed between the unseeded and seeded registration runs. ‡ changes with the permutation seed.

| Claim | Outcome | Key result |
|---|---|---|
| `study1-images-link` (added by me) | reproduced | 41 of 41 matched |
| `study1-motion-exclusions` | not reproduced | 5 excluded (paper 4), 8.07% scrubbed (7.1%); the authors' FD files give 4 |
| `study1-pain-sensitivity-range` | reproduced | -1.47 to 1.55 |
| `study1-optimal-hyperparameters` | not reproduced | K 15, ratio 0.999, alpha 0.1 |
| `fig2b-internal-validation` † | reproduced | MSE 0.338, 36.7%, r 0.65; nested search r 0.43 |
| `fig2a-learning-curve` | reproduced | error and gap both fall |
| `rpn-21-connections` | reproduced | 21, but only 1 shared with the network from the authors' series |
| `rpn-four-strongest-connections` | not reproduced | 1 of 4 present |
| `rpn-four-strongest-half-of-variance` † | not reproduced | 0.84, 0.83, 0.33 |
| `rpn-global-signal` † | partially reproduced | a different connection of the signal |
| `supp-table4-bootstrap-weights` † | reproduced | 15 (paper 16) |
| `rpn-links-per-node` † | reproduced | 1.17 |
| `fig3-key-nodes` † | partially reproduced | 4 of 7 regions |
| `table1-study1-no-confounds` | not reproduced | menses day (n = 11) and T50 significant |
| `table1-study1-largest-effects` | not reproduced | R2 0.73 and 0.03 |
| `studies23-pain-sensitivity-range` | reproduced | all six values |
| `fig2c-external-validation-study2` | reproduced | MSE 0.524, r 0.43 |
| `fig2d-external-validation-study3` | partially reproduced | explained variance 15.05% (lower bound 15.3%) |
| `table1-study2-no-confounds` ‡ | not reproduced | MRI to QST delay p = 0.048 (paper 0.058) |
| `table1-study3-no-confounds` | reproduced | smallest p 0.077 |
| `table1-studies23-largest-effects` | reproduced | all four values |
| `suppfig6-threshold-correlations` | reproduced | omega 0.62 |
| `suppfig8-shared-component` ‡ | reproduced | p = 0.048 |
| `suppfig10-composite-captures-shared-component` | reproduced | r 0.93 |
| `suppfig11-12-prediction-by-modality` † | not reproduced | none significant; the authors' series would give partially reproduced |
| `suppfig13-no-modality-bias` | reproduced | weak test here, as r with the composite is 0.07 |
| `suppfig14-robust-to-noise` | reproduced | only for noise on the features, not on the time series |
| `suppfig15-robust-to-dropout` | reproduced | 18 dropped (paper 19) |

With the authors' own regional series, the paper's model, weights and external predictions come out essentially as printed. The model trained on the raw images did not predict Studies 2 and 3 (r = -0.19 and -0.15). That test mixes two preprocessing pipelines.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Missing measures (major):** the dataset holds images only, with no pain thresholds or participant table.
- **Wrong sidecars (major):** `task-rest_bold.json` describes a T1 scan, and `T1w.json` has the paper's Study 2 scanner timings.
- **Participant count (minor):** there are 41 participants where the paper has 39. The authors' table marks 010 and 014 as excluded, but the dataset does not.

**Paper and code findings**
- The code scrubs the Study 3 series a second time.
- The Methods' grid does not select the reported hyperparameters, even on the authors' own series.
- The printed "MAE" values fit median absolute errors.
- The supplement's text and code differ on where the noise is added.

**Assumptions and choices**
- FSL and AFNI steps were replaced by Python equivalents.
- I chose the FD estimate by comparing it with the authors' FD in three participants, before counting exclusions.
- Study 1 results use the paper's 35 participants.
- For the pooled claims, Study 1 comes from the images. Only `suppfig11-12-prediction-by-modality` is marked as resting on this.

**Questions for the paper's authors**
- Were the Study 3 scores centred on their own mean?
- How was the "half of the variance" share computed?
- Which parcels are the dlPFC and the habenula?
- Were 6 or 5 CompCor components used?
- How were the two participants without a heat pain threshold scored?

I asked a reader no questions. The paper may also need listing on OpenNeuro ds002609. The claims file names it as Study 2 raw images; I did not open it.

## 3. Where the protocol was unclear

1. **Software that cannot be pinned:** it does not say whether to substitute FSL and AFNI or block the claims. I substituted and recorded it.
2. **Seeds in a shared preprocessing step:** the five-seed rule does not cover a 37-minute step that many claims share. I used one seed and marked the seven claims `seed_sensitive`, based on a run the notebook mentions but does not show.
3. **Conflicting seed rules:** some criteria fix seed 0 or 1, while the protocol derives the seed from the claim. I followed the criterion, then added 1000 to 4000.
4. **The `data` field:** it is unclear whether the author may change it. I changed `data`, `where` and `depends_on` on some claims, and no statement, expected value or criterion.
5. **Processed series from the authors:** it does not say whether they may stand in for raw images. I used the images for Study 1 and the authors' series for Studies 2 and 3, with variants shown.
6. **The 60-minute limit:** it leaves little room for fMRI preprocessing. This is why the raw Study 2 images were not used.

## 4. Runtime and failures

- **Runtime:** the notebook takes 51 minutes, 37 of them preprocessing. Two full runs gave identical results.
- **Time limit:** the final run ended at 10:52 UTC, after the 10:35 mark. Only that run and the checks happened after 10:35.
- **Failures along the way:** the first anatomical pipeline was too slow, tissue segmentation failed in participant 005, and one development run timed out. All three were fixed before the full runs.

## End of run

97 turns, 260 minutes, $9.58 at API prices, result: success.
