# lemmik-2025 · claims · run 50762894845

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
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
cd  git log --format=%H -n 30 --diff-filter=A --name-only -- claims | head -40; cat papers/datasets/lemmik-2025.yaml; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-braincomms-fcaf422.txt",
 "offset": 30,
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Reading the paper text now: Methods and the first Results sections are done, with tables next.

**Agent calls Bash**

```bash
cd  grep -n "^## " paper/*.txt; grep -n -i "github\|gitlab\|openneuro\|zenodo\|code avail\|data avail" paper/*.txt | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '429,697p' paper/*.txt | grep -v '^$' | tr '\n' '|' | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '697,1100p' paper/*.txt | awk 'length>0' | awk '{ if (length($0)<40) printf "%s|", $0; else print "\n" $0 }'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -rl "ds006670" --include=*.yaml --include=*.json . 2>/dev/null | grep -v "^./paper" | head; which pdftotext; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && wc -l $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "
import json;d=json.load(open('targets/openneuro.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  if 'ds006670' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"; python3 -c "import fitz" && echo fitz; python3 -c "import pypdf" && echo pypdf
```

```
Exit code 1
{
 "id": "ds006670",
 "name": "Adulthood in vivo MRI of C57BL6J mice: T1w, RARE T2w, PDw, MTw, DWI",
 "url": "https://openneuro.org/datasets/ds006670/versions/1.0.2",
 "doi": "10.18112/openneuro.ds006670.v1.0.2",
 "published_version": "1.0.2",
 "git_commit": "913452f16ff3f5c5e3220bb2ecdec57c337245c0",
 "versions": 3,
 "latest": true,
 "published": "2025-11-12",
 "license": "CC0",
 "bids_version": "1.10.1",
 "modalities": [
  "mri"
 ],
 "subjects": 38,
 "sessions": [],
 "tasks": [],
 "asset_count": 1136,
[... 140 more lines not kept]
```

**Agent**

The dataset is Cohort 2 only (adult in vivo structural and diffusion MRI, 38 subjects). Cohort 1 is in ds006663. Next I'm reading the supplement PDF.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-braincomms-fcaf422.supp-fcaf422_supplementary_data.pdf",
 "pages": "1-12"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  pip download --help >/dev/null 2>&1; python3 -m pip install --quiet --target $TMPDIR/py pypdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/py python3 -c "
import pypdf,os
r=pypdf.PdfReader([f for f in os.listdir('paper') if f.endswith('.pdf')] and 'paper/'+[f for f in os.listdir('paper') if f.endswith('.pdf')][0])
print(len(r.pages))
open(os.environ['TMPDIR']+'/supp.txt','w').write('\n\n=====PAGE=====\n'.join(p.extract_text() for p in r.pages))
"; wc -c $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp.txt"
}
```

```
1	1 
2	 
3	Supplemental methods 
4	Further notes on experimental animals 
5	Experimental animals (C3ar1tm1Cge/tm1Cge and C3ar1+/+ littermates) were generated through 
6	heterozygote incrosses. The resulting genotype distribution followed Mendelian ratios, with a non-
7	significant trend toward an increased proportion of C3ar1+/+ animals (Supplemental figure 1A). 
8	This trend cannot be fully explained by early deaths (N = 3), which may be attributable to 
9	maternal cannibalism. Although the observed bias was not statistically significant, it remains 
10	possible that C3ar1 deficiency (heterozygous or homozygous) may be detrimental in utero. Future 
11	studies with larger sample sizes will be necessary to clarify this possibility.  
12	 
13	Supplemental figure 1 | Genotype and sex ratios. (A) Genotype ratios for litters in Cohort 1 and 2. Litters that contained animals 
14	with an unsuccessful genotyping result were removed due to ambiguity. χ² statistic against expected Mendelian ratios (25%, 50%, 25%): 
15	4.93, p-value: 0.09. (B) Sex ratios for Cohort 1 and 2. Only C3ar1tm1Cge/tm1Cge mice appeared to show a slightly biased sex ratio but this was 
16	not significant (χ² statistic: 1.0, p-value: 0.3). (A–B) Early deaths refer to animals who died before the first 2 weeks. 
17	The heterozygote breeders were generated by outcrossing heterozygous mice to bought wild-type 
18	Charles River C57BL/6Js. The breeders used to produce the experimental animals were derived 
19	either from the first, second or third of these outcrosses. Sibling crosses were not conducted, and 
20	parental age was between 2–4 months to minimise genetic drift. Charles River C57BL/6Js are on 
[... 760 more lines not kept]
```

**Agent**

Supplement read (19 pages, text extracted). Now the linked code repository.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/hannalemmik/C3ar1_longitudinal_MRI_paper_2025 code 2>&1 | tail -3; cd code && git log -1 --format='%H %ci' && find . -path ./.git -prune -o -type f -print | grep -v -E '\.(nii|nii\.gz|png|svg|jpg)$' | head -100; du -sh .
```

```
5eb7c86244f0cc2e8b5fac483ef1fca06cd8ebf7 2026-03-24 12:00:56 +0100
./README.md
./Fig2B_C.ipynb
./Figure4.ipynb
./LICENSE
./Figure3B.ipynb
./.gitattributes
./Figure5C.ipynb
./Fig2E_F_G.ipynb
./analysis/gt_efficiency_null_shuffle_PND90.xlsx
./analysis/gt_clustering_null_shuffle_PND30.xlsx
./analysis/gt_clustering_PND90.xlsx
./analysis/gt_fc_PND30.xlsx
./analysis/~$random_network_clustering_PND30.xlsx
./analysis/gt_fc_PND90.xlsx
./analysis/gt_efficiency_PND30.xlsx
./analysis/gt_clustering_null_shuffle_PND90.xlsx
./analysis/gt_efficiency_null_shuffle_PND30.xlsx
./analysis/.DS_Store
./analysis/gt_efficiency_PND90.xlsx
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat README.md; ls data | grep -v pearson; ls; grep -il "cohort2\|cohort 2\|COMR2\b" *.ipynb
```

```
# Complement receptor C3ar1 deficiency does not alter brain structure or functional connectivity across early life development


Hanna Lemmik, Eugene Kim, Eilidh MacNicol, Davide Maselli, Michel Bernanos, Zhuoni Li, Dauda Abdullahi, Esther Walters, Maria Elisa Serrano Navacerrada, Wuding Zhou, Aleksandar Ivetic, Diana Cash, Laura Westacott

Code and data to reproduce figures
Cohort1_demographics.xlsx
KO_validation_Arg_Cd206.xlsx
KO_validation_C3ar1_M0.xlsx
KO_validation_C3ar1_M0vsM2.xlsx
KO_validation_C3ar1_M2.xlsx
LONGC3_DCh_ROIvalues.xlsx
PPI_raw_unblinded.xlsx
fisher_matrices
totalvol_Cohort1_PND30.xlsx
totalvol_Cohort1_PND90.xlsx
totalvol_Cohort1_exvivo.xlsx
totalvol_Cohort2.xlsx
volROI_Cohort1_PND30.xlsx
volROI_Cohort1_PND90.xlsx
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 - <<'EOF'
import json
for nb in ['Fig2B_C.ipynb','Fig2E_F_G.ipynb']:
    d=json.load(open(nb))
    print('#######',nb)
    for i,c in enumerate(d['cells']):
        src=''.join(c['source'])
        print(f'--- cell {i} [{c["cell_type"]}]'); print(src[:3000])
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain')
            if t: print('>>OUT:', ''.join(t)[:1500])
EOF
```

```
####### Fig2B_C.ipynb
--- cell 0 [code]
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import statsmodels.api as sm
from statsmodels.formula.api import ols
from statannot import add_stat_annotation
from matplotlib.lines import Line2D
from scipy.stats import shapiro, levene, ttest_ind, mannwhitneyu, kruskal
import pingouin as pg

# set rcParams to edit text in illustrator
plt.rcParams['pdf.fonttype'] = 42
plt.rcParams['font.size'] = 12
plt.rcParams['font.family'] = 'sans-serif'  
plt.rcParams['font.sans-serif'] = ['Arial']  
--- cell 1 [markdown]
# Get data
[... 651 more lines not kept]
```

**Agent**

The code settles Cohort 2's total-volume test (two-way ANOVA, sex × genotype). Next I'm extracting the Supplemental Fig. 5 image to see which regions it labels.

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/img; PYTHONPATH=$TMPDIR/py python3 -c "
import pypdf,os,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
p=r.pages[8]
for i,im in enumerate(p.images):
    fn=os.environ['TMPDIR']+'/img/p9_%d_%s'%(i,im.name); open(fn,'wb').write(im.data); print(fn, len(im.data))
" 2>&1 | grep -v Ignoring
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -m pip install --quiet --target $TMPDIR/py pillow 2>&1|tail -1; PYTHONPATH=$TMPDIR/py python3 -c "
import pypdf,os,glob
r=pypdf.PdfReader(glob.glob('paper/*.pdf')[0])
for pg in [8]:
  for i,im in enumerate(r.pages[pg].images):
    fn=os.environ['TMPDIR']+'/img/p%d_%d_%s'%(pg+1,i,im.name); im.image.save(fn); print(fn, im.image.size)
" 2>&1 | grep -v Ignoring
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9_1_Im5.png"
}
```

Result: no output.

**Agent**

Supplemental Fig. 5 shows FWE-significant clusters in both directions in Cohort 2. Now a quick look at the remaining notebooks for method details.

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 - <<'EOF'
import json
for nb in ['Figure3B.ipynb','Figure4.ipynb','Figure5C.ipynb','Figure6.ipynb','Fig1D_E_Supp3C_D_E.ipynb']:
    d=json.load(open(nb))
    print('#######',nb, len(d['cells']))
    for i,c in enumerate(d['cells']):
        src=''.join(c['source'])
        if c['cell_type']!='code': print(f'-- md {i}:', src[:200]); continue
        keep=[l for l in src.split('\n') if any(k in l for k in ['anova','ttest','kruskal','mixed','permut','trapz','n_perm','multipletests','regions','wm_','white','def ','thresh','sparsit','mixedlm','fdr','bonf','read_','np.random'])]
        if keep: print(f'-- cell {i}:'); print('\n'.join(keep[:25]))
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain')
            if t and 'Figure size' not in ''.join(t): print('>>OUT:', ''.join(t)[:800])
EOF
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8320d183-8a31-48ee-9a71-19620a22f3ec/tool-results/bhl6v2p7y.txt

Preview (first 2KB):
####### Figure3B.ipynb 15
-- cell 0:
from scipy.stats import ttest_1samp
from statsmodels.stats.multitest import multipletests
-- md 1: ## Read in data
-- cell 2:
df_30 = pd.read_excel(xls_path, sheet_name='ses-PND30_median_FA')
df_90 = pd.read_excel(xls_path, sheet_name='ses-PND90_median_FA')
-- md 3: ## Preproccesing
-- cell 4:
# only keep white matter + subject columns
wm_cols = [
    'subject', 'arbor_vitae', 'stria_terminalis_tracts', 'cerebellar_white_matter',
    'midbrain_white_matter', 'olfactory_tracts', 'optic_tract', 'white_matter',
df_30 = df_30[wm_cols].set_index('subject')
df_90 = df_90[wm_cols].set_index('subject')
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8320d183-8a31-48ee-9a71-19620a22f3ec/tool-results/bhl6v2p7y.txt | cut -c1-200 | head -300
```

```
####### Figure3B.ipynb 15
-- cell 0:
from scipy.stats import ttest_1samp
from statsmodels.stats.multitest import multipletests
-- md 1: ## Read in data
-- cell 2:
df_30 = pd.read_excel(xls_path, sheet_name='ses-PND30_median_FA')
df_90 = pd.read_excel(xls_path, sheet_name='ses-PND90_median_FA')
-- md 3: ## Preproccesing
-- cell 4:
# only keep white matter + subject columns
wm_cols = [
    'subject', 'arbor_vitae', 'stria_terminalis_tracts', 'cerebellar_white_matter',
    'midbrain_white_matter', 'olfactory_tracts', 'optic_tract', 'white_matter',
df_30 = df_30[wm_cols].set_index('subject')
df_90 = df_90[wm_cols].set_index('subject')
df_30_long = df_30.reset_index().melt(id_vars='subject', var_name='wm_area', value_name='wm_area_value_PND30')
df_90_long = df_90.reset_index().melt(id_vars='subject', var_name='wm_area', value_name='wm_area_value_PND90')
combined_df = pd.merge(df_30_long, df_90_long, on=['subject', 'wm_area'])
-- cell 5:
[... 280 more lines not kept]
```

**Agent**

I have what I need from the code. Next I'm checking the claims schema conventions before writing.

**Agent calls Bash**

```bash
cd  sed -n 1,60p tools/claims_check.py; grep -l "archive: openneuro" claims/*.yaml | head -3; grep -h -A3 "data: elsewhere" claims/*.yaml | head -30; grep -rh "^  [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 claims/dimakopoulos-2022.yaml; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
# Claims for Dimakopoulos, Megevand, Stieglitz, Imbach & Sarnthein (2022), eLife 11:e78677,
# on OpenNeuro ds004752.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-10-28, protocol pilot-12 as stated in docs/protocol.md.
#
# Text read: the version of record, full text from Europe PMC (PMC9374435, full-text XML converted
# to text): main text, figure legends, Table 1 and Materials and methods. The supplement is
# given by its descriptions only: Supplementary file 1 (coordinates of the hippocampal electrode
# tips, and the ECoG locations of Participants 1 to 4) and the legends of Figure 1, figure
# supplement 1 and Figure 4, figure supplement 1 are not in the text. No claim below rests on
# their content beyond what the main text states.
#
# Code read: https://github.com/vdimakopoulos/verbal_working_memory at commit 395ae13 (MATLAB,
# FieldTrip). It holds the preprocessing helpers (trial selection, bipolar montage, task-period
# windows), the beamforming and Granger script (Source Localization/MainSourceAnalysisConnectivity.m),
# the 10% trial subsampling (calculateGranger_random_trial_sampling.m), the per-participant
# ΔGranger and figure scripts (MeanSourceGranger.m, DeltaGranger_EEG.m,
# Delta_Granger_EEG_incorrectTrials.m), the group spectrum statistics (statistics_fr.m) and a
# single-participant behaviour script (BehaviourAnalysis.m). It does not hold the calls of the
# paired permutation test of Figure 4d to 4f, nor of the Kruskal-Wallis and Dunn's tests of
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:12000])"
```

```
`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
      "type": "string",
      "minLength": 1
     },
     "datasets": {
      "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
      "type": "array",
      "items": {
       "type": "string"
      },
      "minItems": 1
     }
    },
    "allOf": [
     {
      "not": {
       "required": [
        "quote",
        "inferred"
       ]
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 - <<'EOF'
import json
d=json.load(open('Figure3B.ipynb'))
print(''.join(d['cells'][4]['source'])[:1500])
print(''.join(d['cells'][11]['source']))
d=json.load(open('Figure4.ipynb'))
for i in [23,25,26,27,28,29,30,31,32,33,34]:
  if i<len(d['cells']):
    c=d['cells'][i]; s=''.join(c['source'])
    if 'perm' in s or 'trapz' in s or 'ttest' in s: print('--',i); print(s[:2500])
EOF
```

```
# only keep white matter + subject columns
wm_cols = [
    'subject', 'arbor_vitae', 'stria_terminalis_tracts', 'cerebellar_white_matter',
    'diagonal_band', 'fiber_tracts', 'fimbria_fornix', 'internal_capsule',
    'midbrain_white_matter', 'olfactory_tracts', 'optic_tract', 'white_matter',
    'corpus_callosum'
]
df_30 = df_30[wm_cols].set_index('subject')
df_90 = df_90[wm_cols].set_index('subject')

# melt both to long format for merging and plotting
df_30_long = df_30.reset_index().melt(id_vars='subject', var_name='wm_area', value_name='wm_area_value_PND30')
df_90_long = df_90.reset_index().melt(id_vars='subject', var_name='wm_area', value_name='wm_area_value_PND90')

# merge both time points
combined_df = pd.merge(df_30_long, df_90_long, on=['subject', 'wm_area'])


# mixed ANOVA using pingouin
anova_results = pg.mixed_anova(
[... 105 more lines not kept]
```

**Agent**

Writing the claims file now: 3 claims on Cohort 2 that the dataset can test, plus the paper's other findings, which rest on Cohort 1 (ds006663), the Zenodo videos or the code repository.

**Agent calls Write**

```json
{
 "file_path": "claims/lemmik-2025.yaml",
 "content": "# Claims for Lemmik, Kim, MacNicol et al. (2025), Brain Communications fcaf422, \"Complement\n# receptor C3ar1 deficiency does not alter brain structure or functional connectivity across\n# early life development\", on OpenNeuro ds006670.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access full text from Europe PMC (PMC12646079, JATS XML\n# flattened to text): main text, Methods, figure legends, Tables 1 to 3 and Data availability.\n# The supplement (fcaf422_supplementary_data.pdf, 19 pages) was read in full: Supplemental\n# methods (animals, RT-PCR and qPCR, MRI acquisition parameters, structural, diffusion and BOLD\n# preprocessing, ex vivo MRI, behavioural procedures, exclusions), Supplemental figures 1 to 12\n# and Supplemental tables 1 to 6. Supplemental figure 5, the only supplement figure on the\n# dataset's cohort, was viewed as an image; its regions carry no labels.\n#\n# Code read: https://github.com/hannalemmik/C3ar1_longitudinal_MRI_paper_2025 at commit\n# 5eb7c86244f0cc2e8b5fac483ef1fca06cd8ebf7. It holds Jupyter notebooks for the figures\n# (Fig1D_E_Supp3C_D_E, Fig2B_C, Fig2E_F_G, Figure3B, Figure4, Figure5C, Figure6) and\n# intermediary files (total and regional volumes per cohort, white matter FA medians, Pearson\n# and Fisher matrices, graph metrics, PPI and qPCR tables). It does not hold the MRI\n# preprocessing, template construction, Jacobian or FSL randomise steps (\"Additional MRI\n# processing scripts are available upon request from Eugene Kim\"), nor the behavioural analysis.\n# Only the code was read, with the outputs the notebooks print; the intermediary data files were\n# not opened.\n#\n# Data the paper used. Two cohorts of C3ar1 tm1Cge/tm1Cge (KO) mice and wild-type (WT)\n# littermates on C57BL/6J, both sexes.\n# Cohort 1 (N = 35 WT, 34 KO, 20 litters) had in vivo MRI in adolescence (PND27 to 31) and\n# adulthood (PND81 to 92: MPM multi-gradient-echo MTw, PDw and T1w, B1 (AFI) map, RARE T2w,\n# three-shell DWI, BOLD resting state fMRI under medetomidine and isoflurane), ex vivo T2w and DWI\n# after the adult scan, and EPM then OF before the adult scan. Its raw MRI is on OpenNeuro\n# ds006663 v1.0.1, which is not among this paper's registry datasets.\n# Cohort 2 (N = 19 WT, 20 KO, 13 litters) had OF, NOR, EPM and PPI in adulthood (PND74 to 110),\n# then one adult in vivo scan with structural and diffusion MRI only (no BOLD, no adolescent\n# scan). Its MRI is OpenNeuro ds006670 (v1.0.0 in the paper; the archive lists 38 subjects with\n# MPM, T2w, AFI, DWI and spin-echo EPI field maps). The Cohort 2 TBM analysis has 37 mice (males\n# 11 WT and 10 KO, females 8 WT and 8 KO; Supplemental figure 5, and the Fig2E_F_G.ipynb counts).\n# Behavioural videos are on Zenodo (Cohort 2 OF and EPM doi:10.5281/zenodo.17113481, NOR\n# doi:10.5281/zenodo.17113949); the PPI table is in the code repository.\n# So only the Cohort 2 structural and diffusion claims rest on ds006670; every other claim is\n# data elsewhere.\n#\n# Method of the Cohort 2 MRI claims, from the Methods and Supplemental methods (\"the TBM\n# method\"). MTw, PDw and T1w de-ringed (MRtrix3 mrdegibbs), averaged across echoes and rigidly\n# co-registered (antsRegistration). DWI denoised (dwidenoise), de-ringed (mrdegibbs), corrected\n# with FSL topup and eddy, tensor fitted with dtifit (FA, MD, S0). Study template built with\n# antsMultivariateTemplateConstruction2.sh from PDw, T1w, MTw, S0, FA and MD. Jacobian\n# determinants (CreateJacobianDeterminantImage) of each subject's transform to the template:\n# all of rigid, affine and SyN for absolute volume, SyN only for relative volume; total brain\n# volume is the sum of the Jacobian over the template brain mask; for TBM the Jacobians are\n# log-transformed. Voxel-wise statistics with FSL randomise, 5000 permutations for Cohort 2,\n# TFCE, FWE correction, significance at FWE-corrected p < 0.05. Regional volumes are reported\n# relative to total brain size. Images of severely compromised quality were excluded after\n# visual inspection (Supplemental methods, Exclusions).\n# Details the paper and code leave open in the TBM method, named in the criteria: the GLM design\n# of the Cohort 2 genotype and sex contrasts (covariates); any smoothing of the Jacobian maps;\n# TFCE parameters (the FSL defaults are the standard choice); which images were excluded.\nschema_version: 2\npaper: doi:10.1093/braincomms/fcaf422\nclaims:\n- id: c2-tbm-no-genotype\n  statement: >-\n    In Cohort 2, tensor-based morphometry of adult in vivo MRI finds no genotype-dependent\n    difference in regional brain volume between C3ar1-deficient mice and wild-type littermates.\n  source: Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 3\n  quote: >-\n    nor did we observe any genotype-dependent differences using TBM analysis in Cohort 2 (not\n    shown)\n  data: dataset\n  criterion: >-\n    A claim of absence, judged on the paper's test, the TBM method (opening comment): log\n    Jacobians of the SyN-only transform (relative volume, as the Methods, Voxel-wise analysis,\n    report regional volume), FSL randomise with 5000 permutations, TFCE and FWE correction,\n    both contrasts KO > WT and WT > KO. Reproduced when no voxel reaches FWE-corrected p < 0.05\n    in either contrast; not reproduced when any does. The number and location of voxels below\n    FWE p < 0.05 and below 0.5 are reported either way. The design is open; the readings are\n    (a) genotype alone with sexes pooled, as the Study design paragraph says Cohort 2 was powered\n    \"with sexes combined\", and (b) genotype with sex as a covariate. Jacobian smoothing is not\n    stated; no smoothing is the primary reading and a Gaussian kernel of one voxel sigma is shown\n    as a variant. Absolute volume (all transforms) is shown as a variant, as is the two-way\n    ANOVA (sex, genotype and interaction) of total brain volume that Fig2B_C.ipynb runs on\n    Cohort 2 (its printed output gives genotype F = 1.31, p = 0.26, 33 residual df).\n- id: c2-sex-regional-volume\n  statement: >-\n    In Cohort 2, adult in vivo TBM shows sex differences in relative regional volume with\n    genotypes combined, with regions larger in females and regions larger in males at\n    FWE-corrected p < 0.05, as Cohort 1 showed in adulthood.\n  source: >-\n    Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 2;\n    Supplemental figure 5\n  quote: >-\n    many of these sex differences were no longer observed in adulthood (see also Supplemental Fig.\n    5 for Cohort 2 data), but females showed larger relative volumes in the dorsal anterior\n    cingulate cortex (ACAd), secondary motor cortex (MOs) and primary somatosensory cortex (SSp)\n  statistics:\n  - test: FWE-corrected voxel-wise t-test (FSL randomise, TFCE)\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FWE\n    n: 21 males (11 WT, 10 KO) and 16 females (8 WT, 8 KO)\n  data: dataset\n  criterion: >-\n    The TBM method (opening comment) on relative volume, contrasts female > male and male >\n    female with genotypes combined, as the Supplemental figure 5 legend says. Reproduced when\n    both contrasts have voxels at FWE-corrected p < 0.05; partially reproduced when one does;\n    not reproduced when neither does. The legend does not name the regions; the figure image\n    shows significant female-larger clusters mostly in dorsal and lateral cortex and smaller\n    male-larger clusters ventrally and caudally. The regions found are reported with their\n    Allen atlas labels and compared, as a description only, with the Cohort 1 adult regions of\n    the quote (females ACAd, MOs, SSp; males MEA, BST). The design is open; the readings are (a)\n    sex alone and (b) sex with genotype as a covariate. Jacobian smoothing as in\n    c2-tbm-no-genotype.\n- id: c2-fa-null\n  statement: >-\n    In Cohort 2, adult fractional anisotropy does not differ between C3ar1-deficient and\n    wild-type mice.\n  source: Methods, Fractional anisotropy, paragraph 1\n  quote: >-\n    Fractional anisotropy is not reported for Cohort 2 in this manuscript for brevity (null\n    results)\n  data: dataset\n  criterion: >-\n    A claim of absence. The paper names no test for Cohort 2 FA; its FA tests for Cohort 1\n    (Methods, Fractional anisotropy) are, together, the paper's test here. (i) Voxel-wise\n    FA from dtifit, registered to the study template, FSL randomise with TFCE and FWE\n    correction, both genotype contrasts; the permutation count is 5000 for Cohort 2 voxel-wise\n    analyses (Methods, Voxel-wise analysis). (ii) ROI medians of FA within each white matter\n    region of the atlas, compared by a mixed ANOVA with genotype between subjects and region\n    within subjects (pingouin mixed_anova in Figure3B.ipynb, whose white matter regions are\n    arbor vitae, stria terminalis tracts, cerebellar white matter, diagonal band, fiber tracts,\n    fimbria fornix, internal capsule, midbrain white matter, olfactory tracts, optic tract,\n    white matter and corpus callosum). Reproduced when no voxel reaches FWE p < 0.05 and the\n    genotype and genotype-by-region effects of the ANOVA have p >= 0.05; not reproduced when\n    either test finds a genotype effect. Effect sizes and the subthreshold voxels are reported\n    either way. The paper's in-house 72-region Allen atlas is not public; the Allen CCF regions\n    nearest the twelve names are used, an assumption. Design (sex covariate or not) open as in\n    c2-tbm-no-genotype.\n- id: fig1-ko-validation\n  statement: >-\n    C3ar1 tm1Cge/tm1Cge bone marrow-derived macrophages express no detectable C3ar1 transcript\n    in M0-like or IL4-induced M2-like state (PCR and qPCR, 4 mice per genotype).\n  source: Results, C3ar1 tm1Cge/tm1Cge mice lack detectable C3ar1 mRNA; Figure 1B to 1E\n  quote: >-\n    These results were further corroborated by quantitative PCR (qPCR, N = 8) in homozygous\n    knockout animals in either M0-like ( Fig. 1D ) or interleukin 4 (IL4)-induced M2-like\n    macrophages\n  statistics:\n  - about: M0 macrophages, KO against WT\n    test: Kruskal Wallis test\n    p: 0.05\n    p_relation: \"<\"\n    n: 4 mice per genotype\n  - about: M2 macrophages, KO against WT\n    test: Kruskal Wallis test\n    p: 0.05\n    p_relation: \"<\"\n    n: 4 mice per genotype\n  data: elsewhere\n  where: >-\n    GitHub hannalemmik/C3ar1_longitudinal_MRI_paper_2025, commit 5eb7c86, data/KO_validation_*.xlsx\n    (qPCR); the gels are in the paper only\n  criterion: >-\n    Relative expression by the delta-delta Ct method normalised to Hprt (Supplemental methods),\n    KO against WT by Kruskal-Wallis per macrophage state as in Fig1D_E_Supp3C_D_E.ipynb.\n    Reproduced when KO expression is lower with p < 0.05 in both states.\n- id: fig2b-total-volume-adolescence\n  statement: >-\n    In Cohort 1 adolescence, total brain volume does not differ by genotype, and females have\n    smaller total brain volume than males.\n  source: Figure 2B; Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 1\n  quote: >-\n    There were no genotype-dependent differences in total brain volume in vivo in adolescence (\n    Fig. 2B ) nor in adulthood ( Fig. 2C ). In all adolescent mice, irrespective of genotype,\n    female mice exhibited significantly smaller total brain volumes compared to males\n  statistics:\n  - about: genotype\n    test: two-way ANOVA\n    statistic: F[1,65] = 0.35\n    p: 0.56\n  - about: sex\n    test: two-way ANOVA\n    statistic: F[1,65] = 16.72\n    p: 0.001\n    p_relation: \"<\"\n  - about: genotype by sex\n    test: two-way ANOVA\n    statistic: F[1,65] = 3.26\n    p: 0.76\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Total brain volume as the sum of the full-transform Jacobian over the template brain mask\n    (Methods, Jacobian determinant maps); two-way ANOVA of sex, genotype and their interaction\n    (pingouin anova in Fig2B_C.ipynb), 69 mice. Reproduced when genotype has p >= 0.05 and sex\n    has p < 0.05 with females smaller. The legend's interaction P = 0.76 does not fit F = 3.26\n    on 1 and 65 df; the code prints p = 0.076, so the printed value is likely a typo; this does\n    not enter the criterion.\n- id: fig2c-total-volume-adulthood\n  statement: >-\n    In Cohort 1 adulthood, total brain volume differs neither by genotype nor by sex.\n  source: Figure 2C; Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 1\n  quote: These sex differences disappeared by adulthood\n  statistics:\n  - about: genotype\n    test: two-way ANOVA\n    statistic: F[1,65] = 0.74\n    p: 0.39\n  - about: sex\n    test: two-way ANOVA\n    statistic: F[1,65] = 0.26\n    p: 0.61\n  - about: genotype by sex\n    test: two-way ANOVA\n    statistic: F[1,65] = 3.33\n    p: 0.07\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    As fig2b-total-volume-adolescence, on the adult scan. Reproduced when genotype, sex and\n    interaction each have p >= 0.05.\n- id: fig2d-regional-genotype\n  statement: >-\n    In Cohort 1, TBM finds no genotype effect on regional volume in adolescence; in adulthood\n    KO mice have a significantly larger right pretectal area (72 voxels) in vivo, which is not\n    seen ex vivo in the same mice.\n  source: Figure 2D i and ii; Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 2\n  quote: >-\n    no significant genotype-dependent differences in regional brain volumes were detected in\n    adolescence ( Fig. 2D i). In adulthood ( Fig. 2D ii), C3ar1 tm1Cge/tm1Cge mice showed a\n    significant (TFCE-corrected P < 0.05) volume increase in the right pretectal area (72\n    voxels) ... but these differences were no longer observed in the same study cohort ex vivo\n  statistics:\n  - about: adult in vivo, right pretectal area, KO > WT\n    test: FWE-corrected voxel-wise t-test (FSL randomise, TFCE)\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FWE\n    n: 35 WT and 34 KO\n  expected:\n  - quantity: significant voxels in the right pretectal area, adult in vivo\n    value: 72\n    tolerance: 7.2\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    The TBM method (opening comment) with 10000 permutations (Cohort 1), relative volume.\n    Reproduced when no voxel reaches FWE p < 0.05 in adolescence or ex vivo, and in adult in\n    vivo the only significant cluster is in the right pretectal area, KO larger, within the\n    voxel tolerance.\n- id: fig2d-sex-adolescence\n  statement: >-\n    In Cohort 1 adolescence, females have larger relative volumes in the agranular insular\n    cortex, superior colliculus, medial septum and CA1, and males in white matter tracts and\n    the median preoptic nucleus.\n  source: Figure 2D iii; Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 3\n  quote: >-\n    Adolescent female mice had significantly larger volumes (relative to total brain volume)\n    bilaterally in the agranular insular cortex (AI), superior colliculus (SC), medial septum\n    (MS) and in the CA1 region of the hippocampus, whereas male mice had increased relative\n    volumes in white matter areas including the olfactory tract, corpus callosum, hippocampal\n    commissure, and notably also in the median preoptic nucleus (MEPO)\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    The TBM method, 10000 permutations, sex contrasts with genotypes combined. Reproduced when\n    FWE-significant voxels fall in each named region in the named direction; partially when in\n    most of them.\n- id: fig2d-sex-adulthood\n  statement: >-\n    In Cohort 1 adulthood, females have larger relative volumes in ACAd, MOs and SSp, and males\n    in the medial amygdala and bed nucleus of the stria terminalis, the latter also seen ex vivo.\n  source: Figure 2D iv; Supplemental figure 6; Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 3\n  quote: >-\n    females showed larger relative volumes in the dorsal anterior cingulate cortex (ACAd),\n    secondary motor cortex (MOs) and primary somatosensory cortex (SSp). Adult males had larger\n    relative volumes in areas including the medial amygdala (MEA) and the bed nucleus of stria\n    terminalis (BST) which ... were also observed ex vivo in this study cohort\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: As fig2d-sex-adolescence, on the adult in vivo and ex vivo scans.\n- id: fig2efg-volume-variability\n  statement: >-\n    The coefficient of variation of regional volume does not differ between genotypes and is\n    low, 4.2 to 5.5% in vivo and 4.2% ex vivo, with hippocampal CV 3.7 to 3.8% in vivo and 4.2%\n    ex vivo.\n  source: Figure 2E to 2G; Results, C3ar1-deficiency does not influence total or regional brain volume, paragraph 5\n  quote: >-\n    The overall variability was low, ranging from 4.2–5.5% in vivo and 4.2% ex vivo , while\n    hippocampal variability ... was 3.7–3.8% in vivo and 4.2% ex vivo in our study\n  statistics:\n  - test: Kruskal Wallis\n    p: 0.05\n    p_relation: \">\"\n    n: 66 regions per genotype\n  expected:\n  - quantity: overall regional CV in vivo, lower bound of range\n    value: 4.2\n    tolerance: 0.42\n    unit: \"%\"\n  - quantity: overall regional CV in vivo, upper bound of range\n    value: 5.5\n    tolerance: 0.55\n    unit: \"%\"\n  - quantity: overall regional CV ex vivo\n    value: 4.2\n    tolerance: 0.42\n    unit: \"%\"\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    CV = SD / mean per atlas region and genotype, CSF regions removed (66 regions), KO against\n    WT by Kruskal-Wallis per scan, as in Fig2E_F_G.ipynb. Reproduced when all three tests have p\n    >= 0.05 and the values fall in the widened ranges.\n- id: fig3a-fa-voxelwise-null\n  statement: >-\n    Voxel-wise FA in Cohort 1 shows no significant genotype effect; only subthreshold decreases\n    in KO mice in the corpus callosum and optic tract, not seen ex vivo.\n  source: Figure 3A; Results, C3ar1-deficiency does not influence fractional anisotropy, paragraph 1\n  quote: >-\n    Using voxel-wise analysis, we observed sub-threshold, non-significant (0.05 < P < 0.5)\n    decreases in fractional anisotropy in C3ar1 -deficient mice compared to wild-types\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Absence, on the paper's test, FSL randomise with 10000 permutations, TFCE, FWE, both\n    genotype contrasts, per time point. Reproduced when no voxel reaches FWE p < 0.05.\n- id: fig3b-fa-roi-maturation\n  statement: >-\n    ROI white matter FA in Cohort 1 shows no genotype effect at either age or in its change,\n    and FA increases from adolescence to adulthood in all white matter areas except the\n    olfactory tract.\n  source: Figure 3B; Results, C3ar1-deficiency does not influence fractional anisotropy, paragraph 2\n  quote: >-\n    There were no genotype-dependent differences in the change in fractional anisotropy over\n    time, but it increased between adolescence and adulthood in all white matter areas except\n    the olfactory tract\n  statistics:\n  - about: genotype and genotype by region, each age and change\n    test: mixed ANOVA\n    p: 0.05\n    p_relation: \">\"\n  - about: change from 0 per region, all but olfactory tract\n    test: two-sided one-sample t test\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n    n: 30 WT and 25 KO\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Median FA per white matter region (the twelve of Figure3B.ipynb), mixed ANOVA genotype by\n    region per age and on change; one-sample t tests of change against 0 per region, BH\n    corrected. Reproduced when the ANOVA genotype terms have p >= 0.05 and every region but the\n    olfactory tract has a BH-corrected increase.\n- id: fig4-global-connectivity-null\n  statement: >-\n    Global FC, clustering coefficient and global efficiency do not differ by genotype in\n    adolescence, adulthood or their change.\n  source: Figure 4; Supplemental table 1\n  quote: >-\n    No genotype-dependent differences in global FC were observed in adolescence ( Fig. 4A ),\n    adulthood ( Fig. 4D ) or in the change over time ( Fig. 4G )\n  statistics:\n  - about: GE adolescence, the smallest p\n    test: AUC permutation test (10000 iterations)\n    p: 0.06\n    corrected: Bonferroni\n    n: 32 WT and 32 KO\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    36 regions, Pearson matrices Fisher z transformed, proportional thresholds 5 to 50% in 5%\n    steps, AUC by numpy.trapz, KO against WT by a two-sided label permutation test of the mean\n    AUC difference (10000), Bonferroni over three tests per measure (Methods; Figure4.ipynb).\n    Reproduced when all nine corrected p values are >= 0.05. The Methods name NetworkX\n    global_efficiency and clustering; Figure4.ipynb uses bctpy efficiency_wei and\n    clustering_coef_wu; the Methods are followed and the code's choice is a variant.\n- id: fig4-maturation-efficiency-clustering\n  statement: >-\n    With genotypes combined, global efficiency and clustering coefficient increase from\n    adolescence to adulthood, significantly only at 30 to 50% sparsity, with small effects\n    (Cohen's d 0.30 to 0.32).\n  source: Figure 4H and 4I; Results, C3ar1-deficiency does not influence global functional brain connectivity, paragraph 3\n  quote: >-\n    Global efficiency and clustering coefficient appeared to increase with brain maturation when\n    genotype groups were combined, but this was only significant when graph sparsity was lower,\n    that is, when 30–50% of the strongest connections were retained, with small effect sizes\n    observed (Cohen's d = 0.30–0.32)\n  statistics:\n  - test: two-sided one-sample t tests (difference from 0)\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg over 10 sparsity levels\n    n: 30 WT and 31 KO\n  expected:\n  - quantity: Cohen's d, lower bound of range\n    value: 0.30\n    tolerance: 0.03\n  - quantity: Cohen's d, upper bound of range\n    value: 0.32\n    tolerance: 0.032\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n- id: table1-sex-separated-null\n  statement: >-\n    Treating males and females separately, there is no effect of genotype on any global\n    connectivity measure.\n  source: Table 1; Supplemental table 2\n  quote: >-\n    we found no effects of genotype across global connectivity measures when we treated males\n    and females as separate groups\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Linear mixed-effects models with a random effect of subject and fixed genotype, sex and\n    interaction, Bonferroni over three tests per measure (Supplemental table 2 legend).\n    Reproduced when every corrected genotype p is >= 0.05. What the repeated measure of the\n    model is (sparsity levels or AUC) is not stated; the readings are the AUC per subject and\n    the ten sparsity values per subject.\n- id: fig5a-edges-nbs-null\n  statement: >-\n    No individual connection differs by genotype after FDR correction, and the |t| >= 2\n    components (68 edges in adolescence, 15 in adulthood, 1 for change) are not significant by\n    network-based statistics.\n  source: Figure 5A; Results, C3ar1-deficiency does not influence functional brain networks, paragraph 1\n  quote: >-\n    However, no edges remained significant after FDR correction. Then, using NBS ... we\n    determined that the network sizes observed after thresholding at | t | ≥ 2 ( N = 68 at\n    adolescence, N = 15 at adulthood, and N = 1 for change) could occur by chance\n  expected:\n  - quantity: suprathreshold component size, adolescence\n    value: 68\n    tolerance: 6.8\n  - quantity: suprathreshold component size, adulthood\n    value: 15\n    tolerance: 1.5\n  - quantity: suprathreshold component size, change\n    value: 1\n    tolerance: 0.1\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Student's t per edge, BH over the upper triangle; NBS at |t| >= 2 with 10000 label\n    permutations of maximal component size (Methods). Reproduced when no edge survives FDR and\n    no component has NBS p < 0.05.\n- id: fig5b-node-strength-null\n  statement: >-\n    Node strength of 20 anxiety-related regions shows no genotype or genotype-by-region effect;\n    only region is significant.\n  source: Figure 5B; Supplemental table 3\n  quote: >-\n    Only the region effect was significant at both time-points (both P values < 0.001, η p 2 =\n    0.69 in adolescence and η p 2 = 0.73 in adulthood)\n  statistics:\n  - about: region effect, each age\n    test: mixed ANOVA\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: partial eta squared of region, adolescence\n    value: 0.69\n    tolerance: 0.069\n  - quantity: partial eta squared of region, adulthood\n    value: 0.73\n    tolerance: 0.073\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Mean absolute Fisher z connectivity of each of the 20 regions to all others; mixed ANOVA\n    genotype between, region within (Methods, A priori node strength analysis). Reproduced when\n    genotype and interaction have p >= 0.05 and region p < 0.001 within tolerance.\n- id: fig5c-networks-null\n  statement: >-\n    FC and global efficiency within the default mode, salience and anxiety networks do not\n    differ by genotype at either time point.\n  source: Figure 5C; Results, C3ar1-deficiency does not influence functional brain networks, paragraph 3\n  quote: >-\n    Consistent with our earlier findings, we did not observe genotype-dependent differences in\n    these networks at either time-point\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Per network, mixed effects linear models with genotype, time point and interaction fixed\n    and mouse random, Bonferroni over three tests (Figure 5C legend); the Methods instead name\n    Student's t tests with BH; the legend is followed and the Methods' test is a variant.\n    Reproduced when no genotype or interaction term has corrected p < 0.05.\n- id: fig6-seed-connectivity\n  statement: >-\n    Voxel-wise seed-based analysis shows weak, widespread increases in connectivity in KO mice\n    from left prefrontal cortex and left ventral hippocampus seeds at both ages, not corrected\n    across seeds.\n  source: Figure 6; Results, C3ar1-deficiency does not influence functional brain networks, paragraph 4\n  quote: >-\n    some anxiety-related regions ... showed weak and widespread increases in connectivity in C3ar1\n    -deficient animals compared to controls at both time-points\n  statistics:\n  - test: voxel-wise permutation test (FSL randomise, 5000, TFCE)\n    p: 0.05\n    p_relation: \"<\"\n    corrected: FWE within seed, not across seeds\n  data: elsewhere\n  where: OpenNeuro ds006663 v1.0.1 (Cohort 1, doi:10.18112/openneuro.ds006663.v1.0.1)\n  criterion: >-\n    Seed time course regressed on every voxel, KO > WT with randomise 5000, TFCE, FWE per seed.\n    Reproduced when, for both seeds at both ages, voxels at FWE p < 0.05 show KO > WT.\n- id: fig7-cohort1-behaviour-null\n  statement: >-\n    In Cohort 1, OF and EPM measures of locomotion and anxiety-like behaviour show no genotype\n    effect.\n  source: Figure 7A to 7F; Supplemental table 5\n  quote: >-\n    In Cohort 1, no significant genotype effects were observed for anxiety-like behaviours (\n    Supplemental table 4 for description of anxiety-like metric selection) or locomotor activity\n  data: elsewhere\n  where: >-\n    Zenodo doi:10.5281/zenodo.17100928 (OF videos) and doi:10.5281/zenodo.17107902 (EPM videos)\n  criterion: >-\n    Two-way ANOVA of genotype and sex when Shapiro-Wilk and Levene hold, otherwise\n    Kruskal-Wallis over four groups (Methods). Reproduced when no genotype term has p < 0.05.\n    Tracking was by CleverSys, which cannot be rerun on the videos as such.\n- id: c2-of-centre-distance\n  statement: >-\n    In Cohort 2, C3ar1-deficient mice travel less distance in the centre of the open field\n    (uncorrected p < 0.01, Cohen's d 0.92), an effect not seen in Cohort 1.\n  source: Results, C3ar1-deficient mice do not have discernible behavioural phenotypes, paragraph 4; Supplemental table 6\n  quote: >-\n    except for reduced distance travelled in the centre of the OF arena by C3ar1 -deficient mice\n    (uncorrected two-sample t -test P < 0.01, Cohen's d = 0.92)\n  statistics:\n  - test: two-sample t-test, uncorrected\n    statistic: t = 2.88\n    p: 0.007\n    n: 19 WT and 20 KO\n  expected:\n  - quantity: Cohen's d\n    value: 0.92\n    tolerance: 0.092\n  data: elsewhere\n  where: Zenodo doi:10.5281/zenodo.17113481 (Cohort 2 OF and EPM videos)\n- id: c2-behaviour-null\n  statement: >-\n    In Cohort 2, other OF and EPM measures, PPI and NOR show no genotype difference; PPI rises\n    with prepulse intensity and both genotypes prefer the novel object above chance.\n  source: Figure 7G and 7J; Supplemental table 6; Results, C3ar1-deficient mice do not have discernible behavioural phenotypes, paragraph 6\n  quote: >-\n    PPI testing (performed exclusively on Cohort 2) showed no effect of C3ar1 deletion, though\n    PPI increased with prepulse intensity as expected ... NOR testing (also performed\n    exclusively on Cohort 2) revealed no genotype differences, with all groups demonstrating\n    successful learning based on recognition indices significantly above chance levels\n  statistics:\n  - about: NOR recognition index, WT against KO\n    test: Student's t test\n    statistic: t[37] = 0.42\n    p: 0.67\n  - about: PPI, WT against KO at each prepulse\n    test: Student's t tests\n    p: 0.05\n    p_relation: \">\"\n  - about: PPI increase with prepulse intensity\n    test: paired t tests\n    p: 0.001\n    p_relation: \"<\"\n  data: elsewhere\n  where: >-\n    Zenodo doi:10.5281/zenodo.17113949 (NOR videos), doi:10.5281/zenodo.17113481 (OF and EPM);\n    PPI table in GitHub hannalemmik/C3ar1_longitudinal_MRI_paper_2025, commit 5eb7c86,\n    data/PPI_raw_unblinded.xlsx\n  criterion: >-\n    Student's t tests WT against KO when Shapiro-Wilk and Levene hold, otherwise Kruskal-Wallis\n    (Methods); one-sample t tests of RI against 50%. Reproduced when only OF distance centre\n    has p < 0.05 among genotype tests, PPI rises across 3, 6 and 12 dB, and RI exceeds 50% in\n    both genotypes.\n"
}
```

```
File created successfully at: claims/lemmik-2025.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/lemmik-2025.yaml paper/10.1093-braincomms-fcaf422.txt; echo "--- with supplement"; python tools/claims_check.py claims/lemmik-2025.yaml paper/10.1093-braincomms-fcaf422.txt $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" claims/lemmik-2025.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/lemmik-2025.yaml'));c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum(x.get('data')=='dataset' for x in c))"; git status --short
```

```
22 22 13 20 3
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
?? claims/lemmik-2025.yaml
?? scripts
```

**Agent**

I wrote `claims/lemmik-2025.yaml`, and the quote checker passes with 0 problems: 22 claims, 22 quotes, 21 statistical values checked.

**Text read**
- **Paper:** the version of record, open access from Europe PMC (PMC12646079), including Methods, figure legends and Tables 1 to 3.
- **Supplement:** the full 19-page PDF (supplemental methods, Supplemental figures 1 to 12, Supplemental tables 1 to 6). I extracted its text with pypdf, which I installed in the temp directory. I looked at Supplemental figure 5 as an image; its regions are not labelled.
- **Code:** the GitHub repository hannalemmik/C3ar1_longitudinal_MRI_paper_2025 at commit 5eb7c86. It holds the figure notebooks with their printed outputs, which I read. It does not hold the MRI preprocessing, template, Jacobian or FSL randomise steps; the paper says those scripts are "available upon request".

**Which claims the dataset can test.** ds006670 holds only Cohort 2: adult in vivo structural and diffusion MRI, 38 subjects. Three claims use it (`data: dataset`):
- `c2-tbm-no-genotype`: no genotype difference in regional volume.
- `c2-sex-regional-volume`: sex differences in regional volume (Supplemental figure 5).
- `c2-fa-null`: fractional anisotropy (FA) shows no genotype difference ("null results").

The other 19 are `data: elsewhere`:
- Cohort 1 MRI is on OpenNeuro ds006663, which the registry does not list for this paper.
- The behaviour data are videos on Zenodo.
- The qPCR and PPI (prepulse inhibition) tables are in the code repository.

**Counts:** 22 claims, all with quotes; 13 with statistics, 20 with criteria.

**Details the paper leaves open, and the readings named**
- **Cohort 2 statistical design** (structural claims): the paper does not say which covariates the genotype and sex contrasts used.
  - Genotype: genotype alone with sexes pooled (Cohort 2 was powered "with sexes combined"), or genotype with sex as a covariate.
  - Sex: sex alone, or sex with genotype as a covariate.
- **Smoothing of the Jacobian maps:** not stated. The main reading is none; a one-voxel Gaussian is a variant. TFCE parameters are taken as the FSL defaults, a standard choice.
- **Test for Cohort 2 FA:** the paper names none. I used the two Cohort 1 tests together: voxel-wise randomise with 5000 permutations, and a mixed ANOVA on the 12 white-matter region medians listed in the code. The paper's in-house 72-region atlas is not public, so mapping those regions to the nearest Allen atlas regions is an assumption.
- **Sex-separated connectivity model** (Supplemental table 2): it is not stated whether the model runs on the area under the curve or on the ten sparsity values; both are named.
- **Disagreements between sources:**
  - The Methods name NetworkX for the graph metrics, but the code uses bctpy.
  - For the network analysis, the Methods name t tests with BH correction, but the Figure 5C legend names mixed models with Bonferroni.
  - In each case the criterion follows one source and names the other as a variant.
- **Likely typo:** Figure 2B prints the interaction as P = 0.76, which does not fit F = 3.26 on 1 and 65 degrees of freedom; the code prints 0.076.

**Missing from the paper**
- **Cohort 2 total brain volume:** the paper reports no test. The genotype ANOVA printed by the code (F = 1.31, p = 0.26) is named only as a variant in the criterion, not as an expected value.
- **Sex-difference regions in Cohort 2:** Supplemental figure 5 does not label its regions, so the claim is judged on whether significant regions appear in each direction, not on which regions they are.
- **Behaviour claims:** they need CleverSys tracking, which cannot be rerun from the videos as they are.

## End of run

30 turns, 4 minutes, $2.26 at API prices, result: success.
