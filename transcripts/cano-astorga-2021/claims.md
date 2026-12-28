# cano-astorga-2021 · claims · run 52159473595

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 198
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
[... 178 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhab120.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; grep -l "archive: ebrains" claims/*.yaml | head; grep -rl "5F04-N97" --include=* . 2>/dev/null | grep -v '^./.git/' | head; ls claims | grep -i cano
```

```
total 1584
drwxr-xr-x  2 runner runner    4096 Dec 27 19:42 .
drwxr-xr-x 20 runner runner    4096 Dec 27 19:42 ..
-rw-r--r--  1 runner runner 1521764 Dec 27 19:42 10.1093-cercor-bhab120.supp-supplementary-cano-astorga-accepted_bhab120.pdf
-rw-r--r--  1 runner runner   89130 Dec 27 19:42 10.1093-cercor-bhab120.txt
claims/nagelhus-2023.yaml
./paper/10.1093-cercor-bhab120.txt
./targets/ebrains_choices.yaml
./targets/ebrains.json
```

**Agent calls Bash**

```bash
sed -n '700,1850p' paper/*.txt | grep -v '^$' | grep -v '^\[\?[0-9]*\.\? *[A-Z][a-z]* [A-Z]\{1,2\} *,' | cut -c1-6000 | head -c 45000; which pdftotext; grep -n -i "5F04" -B3 -A25 targets/ebrains_choices.yaml | cut -c1-600 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf - || python -c "
import glob
try:
    import fitz
    for p in fitz.open(glob.glob('paper/*.pdf')[0]): print(p.get_text())
except ImportError:
    import pypdf
    for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages: print(p.extract_text())
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def f(x):
    if isinstance(x,dict):
        if any('5F04-N97' in str(v) for v in x.values() if not isinstance(v,(dict,list))): print(json.dumps(x,indent=1)[:4000])
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
head -60 claims/nagelhus-2023.yaml; grep -n -i ebrains -A12 docs/archives.md | head -60; ls papers/datasets | grep -i cano
```

```
{
 "id": "5f04-n97",
 "kg_id": "020ce3e4-64e6-4901-b715-aa82f264fcc6",
 "name": "Densities and 3D distributions of synapses using FIB/SEM imaging in the human neocortex (Temporal cortex, T2)",
 "url": "https://search.kg.ebrains.eu/instances/020ce3e4-64e6-4901-b715-aa82f264fcc6",
 "doi": "10.25493/5F04-N97",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/5F04-N97"
 ],
 "released": "2020-02-08",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "Synapses have been identified, segmented and quantified in the human neocortex (Temporal cortex, T2) with 3D electron microscopy (FIB-SEM). Layer III of the Temporal cortex (T2 or Brodmann\u2019s area 21) has been studied. 5 cases have been used (AB1, AB2, AB3, H18 and H38) to achieve a total of 9 valid images stacks. Data obtained include the number of asymmetric and symmetric synapses, their sizes and their spatial distribution.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d000004_FIBSEM-HumanNeocortex_pub/00_DataDescriptor_d000004_FIBSEM-HumanNeocortex.pdf",
 "asset_count": 37,
 "size_gb": 0.2381,
 "data_standards": [
  "Excel",
  "no extension",
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/cano-astorga-2021.yaml; sed -n '740,1100p' paper/*.txt | grep -v '^$' | cut -c1-5000 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhab120.supp-supplementary-cano-astorga-accepted_bhab120.pdf",
 "pages": "1-15"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The main text is complete. The supplement is only a PDF and no PDF reader is installed here, so I'm looking for one that will run.

**Agent calls Bash**

```bash
which mutool qpdf gs pdftocairo uv pip node; pip list 2>/dev/null | grep -i -E "pdf|mupdf|fitz|pillow"; ls pyproject.toml requirements* 2>/dev/null; mkdir -p "$TMPDIR/pylib"; python -m pip install -q --target "$TMPDIR/pylib" pymupdf 2>&1 | tail -3; ls "$TMPDIR/pylib"
```

**Agent calls Bash**

```bash
awk 'NR>1100' paper/*.txt | grep -v '^$' | cut -c1-5000 | head -c 22000
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
_yaml
bin
fitz
flatbuffers
flatbuffers-26.12.11.dist-info
google
networkx
networkx-3.7.dist-info
numpy
numpy-2.5.5.dist-info
numpy.libs
onnxruntime
onnxruntime-1.32.0.dist-info
packaging
packaging-26.4.dist-info
protobuf-7.37.1.dist-info
psutil
[... 10 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/sc" && cat > "$TMPDIR/sc/x.py" <<'E'
import sys,os
sys.path.insert(0,os.environ['TMPDIR']+'/pylib')
import pymupdf
d=pymupdf.open(sys.argv[1])
for i,p in enumerate(d):
    print('=====PAGE',i+1); print(p.get_text(sort=True))
    p.get_pixmap(dpi=130).save(f"{os.environ['TMPDIR']}/sc/p{i+1}.png")
E
python -I "$TMPDIR/sc/x.py" paper/*.pdf; ls $TMPDIR/sc; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sc/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sc/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sc/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sc/p11.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/sc/chi.py <<'E'
import os,sys
sys.path.insert(0,os.environ['TMPDIR']+'/pylib')
import math, numpy as np
def chi2p(x,k):
    # survival via regularized gamma for small df
    if k==1: return math.erfc(math.sqrt(x/2))
    if k==2: return math.exp(-x/2)
    if k==3: return math.erfc(math.sqrt(x/2))+math.sqrt(2*x/math.pi)*math.exp(-x/2)
    if k==4: return math.exp(-x/2)*(1+x/2)
def chi(t,y=False):
    t=np.array(t,float); e=t.sum(1,keepdims=True)*t.sum(0)/t.sum()
    d=abs(t-e); d=np.maximum(d-.5,0) if y else d
    k=(t.shape[0]-1)*(t.shape[1]-1); return chi2p((d**2/e).sum(),k)
def two(n,a,A,b,B): 
    t=[[a,A-a],[b,B-b]]; print(n,'chi2 %.5g yates %.5g'%(chi(t),chi(t,True)))
two('ASSS aut v bio',1255,1337,3363,3608)
for n,a,b in [('mac',1011,2826),('perf',182,369),('horse',49,127),('frag',13,41)]: two('AS shape aut v bio '+n,a,1255,b,3363)
print('4x2',chi([[1011,182,49,13],[2826,369,127,41]]))
for n,a,b in [('mac',1011,73),('perf',182,3),('horse',49,5),('frag',13,1)]:
    two('aut AS v SS '+n,a,1255,b,82)
two('aut perf vs macular',182,185,1011,1084)
for n,a,b in [('mac',2826,209),('perf',369,24),('horse',127,10),('frag',41,2)]: two('bio AS v SS '+n,a,3363,b,245)
print('aut4',chi([[1011,182,49,13],[73,3,5,1]]),'bio4',chi([[2826,369,127,41],[209,24,10,2]]))
two('aut head AS v SS',654,959,11,69); two('bio head',914,1169,12,107)
two('AS head aut v bio',654,959,914,1169); two('AS shaft aut v bio',292,959,247,1169)
two('AS shaft+sp',176,959,107,1169); two('AS shaft-sp',116,959,140,1169); two('AS neck',13,959,8,1169)
two('all head',665,1028,926,1276)
print('means dens',np.mean([.54,.50,.44]),np.mean([.66,.63,.68,.58,.77]),np.mean([.54,.50,.44,.66,.63,.68,.58,.77]))
print('%AS',np.mean([95.18,94.13,91.04]),np.std([95.18,94.13,91.04],ddof=1),np.mean([92.83,93.8,95.18,91.48,93.01]))
print('NN',np.mean([835,760,857]),np.mean([707,721,703,747,718]))
print('SAS',np.mean([85257,116131,132104]),np.mean([113952,90727,106981,130042,106746]),np.mean([37829,57193,84027]),np.mean([82397,53326,78535,93887,98375]))
print('pooled',1337/2704,3608/5439,4945/8143, 1255/1337,3363/3608)
E
python -I $TMPDIR/sc/chi.py
```

```
ASSS aut v bio chi2 0.40871 yates 0.44621
AS shape aut v bio mac chi2 0.0050791 yates 0.0058183
AS shape aut v bio perf chi2 0.00099556 yates 0.0011921
AS shape aut v bio horse chi2 0.83984 yates 0.90788
AS shape aut v bio frag chi2 0.60624 yates 0.71765
4x2 0.010828428894069604
aut AS v SS mac chi2 0.057907 yates 0.079963
aut AS v SS perf chi2 0.005866 yates 0.0095941
aut AS v SS horse chi2 0.32839 yates 0.49153
aut AS v SS frag chi2 0.87423 yates 1
aut perf vs macular chi2 0.0067556 yates 0.011052
bio AS v SS mac chi2 0.59837 yates 0.66268
bio AS v SS perf chi2 0.56825 yates 0.64234
bio AS v SS horse chi2 0.80929 yates 0.9456
bio AS v SS frag chi2 0.57483 yates 0.79791
aut4 0.04276718076703961 bio4 0.8729269240282664
aut head AS v SS chi2 1.7592e-18 yates 5.5554e-18
bio head chi2 5.8224e-50 yates 3.1346e-49
AS head aut v bio chi2 1.9151e-07 yates 2.4971e-07
AS shaft aut v bio chi2 8.7247e-07 yates 1.1255e-06
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/cano-astorga-2021.yaml <<'E'
# Claims for Cano-Astorga, DeFelipe & Alonso-Nanclares (2021), "Three-Dimensional Synaptic
# Organization of Layer III of the Human Temporal Neocortex", Cerebral Cortex,
# doi:10.1093/cercor/bhab120. Dataset: EBRAINS 10.25493/5F04-N97, named in the paper's data statement.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the article as served by PubMed Central (PMC8408440, open access JATS, flattened to
# text): main text, Methods, figure legends and Tables 1 to 8. Supplement read from its PDF (11
# pages): Supplementary Tables 1 to 4 and Supplementary Figures 1 to 6 with legends. The main
# figures were not available as images; their legends were read. The movies were not read.
#
# Code: the paper links no analysis code. It names EspINA 2.1.9 (https://cajalbbp.es/espina/) for
# segmentation and measurement, GraphPad Prism 8.00 for the tests and the Spatstat package in R for
# the spatial analysis. No code was read.
#
# Data the paper used (as it reports them). Layer IIIA neuropil of Brodmann's area 21 (middle temporal
# gyrus, T2), 8 human cases. Autopsy: AB1 (male, 45), AB2 (female, 53), AB3 (male, 53), postmortem
# delay under 4 h. Biopsy, temporal lobe epilepsy: H38 (male, 24), H18 (female, 31), H60 (male, 36),
# H47 (female, 41), H94 (male, 27). 22 FIB/SEM stacks, three per case in six cases and two in two
# cases; 5 nm/pixel in xy, 20 nm sections, 2048 x 1536 pixels, 259 to 317 sections. Per synapse:
# type (asymmetric AS, symmetric SS), centroid, area of the synaptic apposition surface (SAS), shape
# (macular, perforated, horseshoe-shaped, fragmented) and, for 2304 synapses, the postsynaptic target
# (spine head, fully or nonfully reconstructed, spine neck, dendritic shaft with or without spines).
# The dataset's description on EBRAINS names five of the cases (AB1, AB2, AB3, H18, H38), 9 stacks,
# with numbers, sizes and spatial distribution of AS and SS. The claims below are the paper's, on
# its full sample; which of them the dataset can test is the author's to find. The claims named
# "by-case" give the paper's values for each case separately.
#
# Methods shared by many claims, with their sources.
#
# Counted synapses. Methods, Direct Counting Method: an unbiased 3D counting frame (CF); objects
# inside it or touching an acceptance plane are counted, those outside or touching an exclusion plane
# are not. Density is the number counted over the CF volume.
#
# Shrinkage. Methods, Three-Dimensional Electron Microscopy: factors 0.90 (volume), 0.93 (area) and
# 0.97 (linear). The main values are corrected and those in parentheses in the tables are not. The
# printed pairs show the direction: corrected volume = uncorrected / 0.90, corrected density =
# uncorrected x 0.90, corrected area = uncorrected / 0.93, corrected distance = uncorrected / 0.97.
# Expected values below are the corrected ones unless they say otherwise.
#
# Fixation artifact. The same section corrects the stack volume for swollen processes (0 to 9.4% of
# the volume). The fraction for each stack is not given. Open; readings (a) CF volume with the
# artifact removed, where a corrected volume is available, (b) CF volume as it is.
#
# Averages. Group values in Tables 2 and 3 are the mean over cases of the case values in
# Supplementary Tables 1 and 2 (the printed values agree, e.g. (0.54 + 0.50 + 0.44) / 3 = 0.49), and
# their SD or SEM is over cases. A case value is not defined in words; the printed case densities
# differ slightly from total count over total volume (AB1 605 / 1146 = 0.53, printed 0.54). Open;
# readings (a) mean over the case's stacks, (b) all the case's synapses pooled.
#
# Tests. Methods, Statistical Analysis: unpaired Mann-Whitney U (MW) for density and SAS area;
# Kruskal-Wallis (KW) for SAS area by shape or target; Kolmogorov-Smirnov (KS) for SAS frequency
# distributions; chi-square on contingency tables for proportions. The significance level is not
# stated; P > 0.05 is reported as no difference, so 0.05 is used. Sidedness is not stated; two-sided
# is used, the only choice under which 3 against 5 cases gives the printed P = 0.0357 (exact, 2/56)
# as its smallest value.
# Chi-square form: the paper does not say how each table was built. For one category of shape or
# target it is read as that category against all others, in the two groups compared. From the
# paper's own counts this gives P = 0.0051 (0.0058 with Yates' correction) for macular AS and 0.0010
# (0.0012) for perforated AS, near the printed 0.0054 and 0.0013. Yates' correction is not mentioned;
# readings are without and with it.
# KW pairwise P values: the paper prints a P value per pair of groups and names no post hoc test.
# Open; readings (a) Dunn's test with adjusted P values after the KW test over all groups, (b) a KW
# test on the two groups alone.
#
# Tolerances: the paper's stated spread (SD or SEM) where it prints one for the value; otherwise 10%
# of the value. A percentage so small that 10% is less than its printed rounding has the rounding
# (half the last printed digit) as its tolerance.
#
# Slips and conflicts in the paper that affect the values below.
# - Supplementary Table 1 prints 756 AS for AB1; 576 is used, as in Supplementary Table 3, and 576 +
#   29 = 605, the printed total.
# - Supplementary Table 3 prints SS totals of 27 (AB1) and 34 (H60) where its categories sum to 29 and
#   38, the counts of Supplementary Table 1.
# - The perforated AS against SS comparison has P = 0.028 in the Results and 0.0028 in the Figure 4
#   legend.
# - The Figure 9 legend says that targets did not differ between autopsy and biopsy; the Results and
#   the Figure 10 legend report a difference for AS (P < 0.0001). Figure 9 is over AS and SS together.
# - Mean density over all samples is 0.60 in Tables 2 and 6 and 0.61 in the Discussion.
# - The Results give 3659 and 7498 um3 as the volumes studied; the CF volumes in Table 2 are 2704 and
#   5439 um3. The first are read as whole stacks. Densities use the CF volumes.
# - The Results mention "an additional three stacks" from H47 for the disector method; the Methods and
#   Supplementary Figure 3 have three stacks, the same as those counted directly.
#
# Left out: comparisons with published values of other studies (Tables 6 to 8), except the one for the
# same case and layer; and the Discussion's remark that estimates vary less when more sections are
# analyzed, for which the paper shows no data.
schema_version: 2
paper: doi:10.1093/cercor/bhab120
claims:
- id: sample-stacks-and-synapses
  statement: In 22 stacks of layer IIIA neuropil (11 158 cubic micrometres), 6595 synapses were
    reconstructed in 3D and 4945 were analyzed after discarding incomplete ones and those touching
    the exclusion edges of the counting frame.
  source: Results, Synaptic Density, Direct Counting Method, paragraph 1; Table 2
  quote: A total of 6595 synapses were individually identified and reconstructed in 3D; of these, 4945
    synapses were analyzed after discarding incomplete synapses or those touching the exclusion
    edges of the CF.
  expected:
  - quantity: number of stacks
    value: 22
    tolerance: 0
  - quantity: synapses reconstructed
    value: 6595
    tolerance: 659.5
  - quantity: synapses analyzed
    value: 4945
    tolerance: 494.5
  - quantity: total volume of the stacks
    value: 11158
    tolerance: 1115.8
    unit: um3
  criterion: Counts over all stacks, with the counting frame rule of the Methods (Direct Counting
    Method). The number of stacks is exact because it is the design of the study. Whether the total
    volume is corrected for shrinkage is not stated; the readings are (a) corrected (divided by
    0.90) and (b) not corrected. Reproduced when all four values are within tolerance.
- id: table2-density-autopsy-lower
  statement: Mean synaptic density is lower in autopsy samples (0.49 synapses per cubic micrometre)
    than in biopsy samples (0.66).
  source: Results, Synaptic Density, Direct Counting Method, paragraph 2; Figure 7; Table 2
  quote: The values obtained in biopsy samples were significantly higher (MW, P = 0.0357)
  statistics:
  - test: unpaired Mann-Whitney U test
    p: 0.0357
    n: 3 autopsy and 5 biopsy cases
  expected:
  - quantity: mean density, autopsy
    value: 0.49
    tolerance: 0.05
    unit: synapses/um3
  - quantity: mean density, biopsy
    value: 0.66
    tolerance: 0.07
    unit: synapses/um3
  criterion: Density per case as in the opening comment (counting frame, shrinkage correction), then
    the mean over cases of each group, and a two-sided Mann-Whitney test on the case values (the
    unit of Figure 7, where each symbol is a case). Case values under the readings (a) mean over
    stacks and (b) pooled, and CF volume with and without the artifact correction. Reproduced when
    both means are within tolerance (the paper's SD over cases) and biopsy is higher with P < 0.05.
    Partially reproduced when biopsy is higher but the test or one of the means fails.
- id: table2-density-overall
  statement: Over all cases the mean synaptic density is about 0.60 synapses per cubic micrometre.
  source: Table 2, row Total; Discussion, Synaptic Density, paragraph 1
  quote: The mean synaptic density found in layer III of the human BA21 was 0.61 synapses/μm 3
  expected:
    quantity: mean density, all cases
    value: 0.6
    tolerance: 0.11
    unit: synapses/um3
  criterion: Tables 2 and 6 print 0.60 and the Discussion 0.61. The readings are (a) the mean over
    the eight cases (0.60 from Supplementary Table 1) and (b) all synapses over all CF volume (4945
    / 8143 = 0.61). The tolerance is the SD in Table 2.
- id: supptable1-density-by-case
  statement: Synaptic density for each case ranges from 0.44 to 0.54 synapses per cubic micrometre
    in the autopsy cases and from 0.58 to 0.77 in the biopsy cases.
  source: Supplementary Table 1; Results, Synaptic Density, Direct Counting Method, paragraph 2
  quote: The mean synaptic density range was 0.44–0.54 synapses/μm 3 from the autopsy samples and
    0.58–0.77 synapses/μm 3 in the case of the biopsy samples
  expected:
  - quantity: density, AB1
    value: 0.54
    tolerance: 0.12
    unit: synapses/um3
  - quantity: density, AB2
    value: 0.5
    tolerance: 0.05
    unit: synapses/um3
  - quantity: density, AB3
    value: 0.44
    tolerance: 0.02
    unit: synapses/um3
  - quantity: density, H38
    value: 0.66
    tolerance: 0.17
    unit: synapses/um3
  - quantity: density, H18
    value: 0.63
    tolerance: 0.12
    unit: synapses/um3
  - quantity: density, H60
    value: 0.68
    tolerance: 0.04
    unit: synapses/um3
  - quantity: density, H47
    value: 0.58
    tolerance: 0.07
    unit: synapses/um3
  - quantity: density, H94
    value: 0.77
    tolerance: 0.05
    unit: synapses/um3
  criterion: Density per case with the counting frame and shrinkage correction of the Methods, under
    the readings (a) mean over the case's stacks and (b) pooled over them, with and without the
    artifact correction. Tolerances are the SDs in Supplementary Table 1. Reproduced when every case
    is within tolerance under one reading; partially reproduced when most are.
- id: supptable1-counts-by-case
  statement: The synapses analyzed in each case number 605, 395 and 337 in AB1, AB2 and AB3, and 661,
    684, 776, 650 and 837 in H38, H18, H60, H47 and H94.
  source: Supplementary Table 1
  inferred: Numbers from Supplementary Table 1; no sentence of the paper states them.
  expected:
  - quantity: synapses analyzed, AB1
    value: 605
    tolerance: 60.5
  - quantity: synapses analyzed, AB2
    value: 395
    tolerance: 39.5
  - quantity: synapses analyzed, AB3
    value: 337
    tolerance: 33.7
  - quantity: synapses analyzed, H38
    value: 661
    tolerance: 66.1
  - quantity: synapses analyzed, H18
    value: 684
    tolerance: 68.4
  - quantity: synapses analyzed, H60
    value: 776
    tolerance: 77.6
  - quantity: synapses analyzed, H47
    value: 650
    tolerance: 65.0
  - quantity: synapses analyzed, H94
    value: 837
    tolerance: 83.7
  criterion: AS and SS counted with the counting frame of the Methods, summed over the case's stacks.
    Reproduced when every case is within tolerance; partially reproduced when most are. The counts
    of AS and SS are reported next to those of the table (AS and SS, AB1 576 and 29, AB2 372 and
    23, AB3 307 and 30, H38 614 and 47, H18 638 and 46, H60 738 and 38, H47 594 and 56, H94 779
    and 58), as are the corrected CF volumes (1146, 794, 764, 1016, 1084, 1136, 1115 and 1087 um3).
- id: suppfig3-disector-matches-direct
  statement: In three stacks of case H47 the disector method gives densities of 0.433, 0.557 and
    0.590 synapses per cubic micrometre (mean 0.53), which the paper calls similar to direct
    counting in the same stacks (mean 0.64).
  source: Results, Synaptic Density, Disector Method; Supplementary Figure 3; Discussion, Synaptic
    Density, paragraph 6
  quote: we obtained the following synaptic densities ... 0.433 synapses/μm 3 , 0.557 synapses/μm 3 , and
    0.590 synapses/μm 3 in the three stacks, respectively ... These values were similar to the values
    obtained in the same stacks by the direct counting method
  expected:
  - quantity: disector density, H47 stack 1, not corrected for shrinkage
    value: 0.433
    tolerance: 0.0433
    unit: synapses/um3
  - quantity: disector density, H47 stack 2, not corrected for shrinkage
    value: 0.557
    tolerance: 0.0557
    unit: synapses/um3
  - quantity: disector density, H47 stack 3, not corrected for shrinkage
    value: 0.59
    tolerance: 0.059
    unit: synapses/um3
  - quantity: mean direct counting density of the three stacks, not corrected for shrinkage
    value: 0.64
    tolerance: 0.064
    unit: synapses/um3
  criterion: Methods, Disector Method. NV = sum of Q- / (a h), with a = 60.69 um2, h = 60 nm (three
    sections) and 101 pairs of disectors, each pair used in both directions; the printed counts
    (319, 410, 434) give the printed densities with 202 disectors. How the pairs were placed along
    the stack is not stated; the readings are (a) evenly spaced and (b) consecutive pairs from the
    first section of the frame. Not corrected for shrinkage (Supplementary Figure 3 legend). The
    paper reports no test of similarity, and its own means differ by 0.11. Reproduced when all four
    values are within tolerance; the ratio of the two means is reported.
- id: disector-as-ss-ratio
  statement: In the same three stacks the AS:SS ratio is 92:8, 91:9 and 89:11 by the disector method
    and 93:7, 93:7 and 89:11 by direct counting.
  source: Results, Proportion of Asymmetric/Symmetric Synapses, paragraph 3
  quote: The AS:SS ratios obtained by the disector method were ... 92:8, 91:9, and 89:11, respectively, in
    the three stacks of images analyzed. Estimation of the AS:SS ratio using the direct counting
    method yielded similar results—93:7, 93:7, and 89:11, respectively.
  depends_on:
  - suppfig3-disector-matches-direct
  expected:
  - quantity: AS percentage by disector, H47 stack 1
    value: 92
    tolerance: 9.2
    unit: "%"
  - quantity: AS percentage by disector, H47 stack 2
    value: 91
    tolerance: 9.1
    unit: "%"
  - quantity: AS percentage by disector, H47 stack 3
    value: 89
    tolerance: 8.9
    unit: "%"
  - quantity: AS percentage by direct counting, H47 stack 1
    value: 93
    tolerance: 9.3
    unit: "%"
  - quantity: AS percentage by direct counting, H47 stack 2
    value: 93
    tolerance: 9.3
    unit: "%"
  - quantity: AS percentage by direct counting, H47 stack 3
    value: 89
    tolerance: 8.9
    unit: "%"
- id: size-frequency-higher-density
  statement: For the same case and layer, the size-frequency method on 30 TEM images gave a much higher
    density (1.04 synapses per cubic micrometre) than direct counting (0.64) or the disector method
    (0.53) in FIB/SEM stacks.
  source: Discussion, Synaptic Density, paragraph 6
  quote: In addition, analysis of 30 TEM images of the same case and layer using the size–frequency method
    revealed a much higher density (1.04 synapses/μm 3 ; Alonso-Nanclares et al. 2008 ).
  data: with_inputs
  depends_on:
  - suppfig3-disector-matches-direct
  expected:
    quantity: density of H47 by the size-frequency method on TEM images
    value: 1.04
    tolerance: 0.104
    unit: synapses/um3
  criterion: The 1.04 comes from TEM images of an earlier study (Alonso-Nanclares et al. 2008), and
    the paper names no deposit of them. Testing the claim needs those images or that study's value
    for H47, set against the two FIB/SEM estimates of H47. Reproduced when the size-frequency value
    is within tolerance and exceeds both. No test is reported.
- id: table2-as-ss-ratio
  statement: The AS:SS ratio is 93:7 in both autopsy and biopsy samples, with no significant
    difference between them.
  source: Results, Proportion of Asymmetric/Symmetric Synapses, paragraph 2; Table 2
  quote: The proportion of AS:SS was 93:7 in both autopsy and biopsy samples ... Hence, no significant
    differences in proportions between autopsy samples and biopsy samples (χ 2 , P > 0.05) were
    observed.
  statistics:
  - test: chi-square test
    p: 0.05
    p_relation: ">"
    n: 1337 autopsy and 3608 biopsy synapses
  expected:
  - quantity: AS percentage, autopsy
    value: 93.45
    tolerance: 2.15
    unit: "%"
  - quantity: AS percentage, biopsy
    value: 93.26
    tolerance: 1.36
    unit: "%"
  criterion: AS percentage as the mean over cases, as in Table 2 (tolerance, its SD over cases), and
    a chi-square test on the counts of AS and SS in autopsy and biopsy. The absence of a difference
    is judged on that test. Reproduced when P > 0.05 and both percentages are within tolerance; not
    reproduced when P <= 0.05. The difference in percentage points is reported either way.
- id: supptable1-as-percentage-by-case
  statement: In every case AS make up 91 to 95% of the synapses.
  source: Supplementary Table 1
  inferred: Numbers from Supplementary Table 1; no sentence of the paper states them for each case.
  expected:
  - quantity: AS percentage, AB1
    value: 95.18
    tolerance: 1.63
    unit: "%"
  - quantity: AS percentage, AB2
    value: 94.13
    tolerance: 4.09
    unit: "%"
  - quantity: AS percentage, AB3
    value: 91.04
    tolerance: 1.55
    unit: "%"
  - quantity: AS percentage, H38
    value: 92.83
    tolerance: 5.19
    unit: "%"
  - quantity: AS percentage, H18
    value: 93.8
    tolerance: 3.92
    unit: "%"
  - quantity: AS percentage, H60
    value: 95.18
    tolerance: 1.36
    unit: "%"
  - quantity: AS percentage, H47
    value: 91.48
    tolerance: 2.46
    unit: "%"
  - quantity: AS percentage, H94
    value: 93.01
    tolerance: 1.26
    unit: "%"
  criterion: AS over all synapses in the counting frame for each case, under the readings (a) mean
    over stacks and (b) pooled. Tolerances are the SDs in the table. Reproduced when every case is
    within tolerance under one reading; partially reproduced when most are.
- id: suppfig4-random-spatial-distribution
  statement: In 21 of 22 stacks the G, F and K functions of the synapse centroids fit complete spatial
    randomness; the remaining stack shows a slight tendency to cluster.
  source: Results, Three-Dimensional Spatial Synaptic Distribution, paragraph 1; Supplementary Figure
    4
  quote: One stack of images did not fit into the CSR model and it showed a slight tendency to cluster. In
    the remaining samples, 21 out 22 stacks, the 3 spatial statistical functions resembled the
    theoretical curve that simulates the random spatial distribution pattern
  expected:
    quantity: fraction of stacks that fit complete spatial randomness
    value: 0.955
    tolerance: 0.0955
  criterion: Methods, Spatial Distribution Analysis of Synapses, and the Supplementary Figure 4
    legend. For each stack, the 3D F, G and K functions of the centroids in Spatstat, against a
    homogeneous Poisson process with an envelope from 99 simulations, for distances of 0 to about
    2000 nm (the figure's axis). A stack fits when the observed functions stay within the envelopes.
    The paper gives no rule for how much departure is allowed. The readings are (a) no departure at
    any distance in F, G or K, and (b) the same but ignoring the dead space at short distances in
    G, which the legend attributes to synapses not overlapping. Also open is which centroids and
    volume are used, (a) synapses counted in the counting frame, with its volume, or (b) all
    reconstructed synapses, with the stack's volume. The edge correction is not stated; the
    Spatstat default is a standard choice and is recorded as such. Reproduced when the fraction of
    stacks that fit is within tolerance. For stacks that do not fit, the direction of departure
    (clustered or dispersed) is reported.
- id: table2-nearest-neighbor-distance
  statement: Synapses are farther apart in autopsy than in biopsy samples, with a mean distance to the
    nearest neighbor of 817 against 719 nm.
  source: Results, Three-Dimensional Spatial Synaptic Distribution, paragraph 2; Table 2
  quote: The mean distance to its nearest neighbor measured between centroids of synaptic junctions showed
    significant differences (MW; P = 0.0357) between autopsy and biopsy samples (817 nm and 719 nm,
    respectively
  statistics:
  - test: unpaired Mann-Whitney U test
    p: 0.0357
    n: 3 autopsy and 5 biopsy cases
  expected:
  - quantity: mean nearest-neighbor distance, autopsy
    value: 817
    tolerance: 51
    unit: nm
  - quantity: mean nearest-neighbor distance, biopsy
    value: 719
    tolerance: 17
    unit: nm
  criterion: Distance between centroids (AS and SS together) to the nearest other synapse, divided by
    0.97 for shrinkage, averaged per case and then over cases, and a two-sided Mann-Whitney test on
    the case values. That the test is on cases is read from its P value, the smallest possible for 3
    against 5. The paper does not say whether a neighbor outside the counting frame counts; the
    readings are (a) neighbors among the synapses counted in the frame and (b) neighbors among all
    reconstructed synapses. Reproduced when both means are within tolerance (SD over cases) and the
    autopsy distance is larger with P < 0.05; partially reproduced when it is larger but the test
    or one of the means fails.
- id: supptable1-nearest-neighbor-by-case
  statement: The mean distance to the nearest neighbor is 760 to 857 nm in the autopsy cases and 703 to
    747 nm in the biopsy cases.
  source: Supplementary Table 1
  inferred: Numbers from Supplementary Table 1; no sentence of the paper states them for each case.
  expected:
  - quantity: nearest-neighbor distance, AB1
    value: 835
    tolerance: 58
    unit: nm
  - quantity: nearest-neighbor distance, AB2
    value: 760
    tolerance: 86
    unit: nm
  - quantity: nearest-neighbor distance, AB3
    value: 857
    tolerance: 94
    unit: nm
  - quantity: nearest-neighbor distance, H38
    value: 707
    tolerance: 72
    unit: nm
  - quantity: nearest-neighbor distance, H18
    value: 721
    tolerance: 59
    unit: nm
  - quantity: nearest-neighbor distance, H60
    value: 703
    tolerance: 37
    unit: nm
  - quantity: nearest-neighbor distance, H47
    value: 747
    tolerance: 31
    unit: nm
  - quantity: nearest-neighbor distance, H94
    value: 718
    tolerance: 14
    unit: nm
  criterion: As in table2-nearest-neighbor-distance, with the same readings on neighbors outside the
    frame, and case values as (a) the mean over stacks or (b) pooled. Tolerances are the SDs in the
    table. Reproduced when every case is within tolerance under one reading; partially reproduced
    when most are.
- id: table3-as-larger-than-ss
  statement: AS are larger than SS in both groups. The mean SAS area is 111 164 against 59 683 nm2 in
    autopsy and 109 690 against 81 304 nm2 in biopsy samples.
  source: Results, Synaptic Size, paragraph 2; Table 3
  quote: In both autopsy and biopsy samples, the average size (measured by the area of the SAS) of the
    synapses showed significant differences (MW; P < 0.0002) between AS and SS, with the latter being
    smaller than the former
  statistics:
  - about: AS against SS, in autopsy and in biopsy samples
    test: unpaired Mann-Whitney U test
    p: 0.0002
    p_relation: "<"
  expected:
  - quantity: mean SAS area of AS, autopsy
    value: 111164
    tolerance: 13750
    unit: nm2
  - quantity: mean SAS area of SS, autopsy
    value: 59683
    tolerance: 13394
    unit: nm2
  - quantity: mean SAS area of AS, biopsy
    value: 109690
    tolerance: 6356
    unit: nm2
  - quantity: mean SAS area of SS, biopsy
    value: 81304
    tolerance: 7878
    unit: nm2
  criterion: SAS area corrected by 0.93, averaged per case and then over cases (the printed means are
    the means of the case values), tolerance the SEM in Table 3. A two-sided Mann-Whitney test of AS
    against SS within each group. The paper does not state the unit of this test. The readings are
    (a) individual synapses and (b) stack means; case means are ruled out, as 3 against 3 cannot
    give P < 0.0002. Reproduced when AS are larger with P < 0.05 in both groups and the four means
    are within tolerance. Partially reproduced when the tests hold and a mean is outside, or
    when they hold in one group only.
- id: supptable2-sas-area-by-case
  statement: In every case the mean SAS area of AS is larger than that of SS.
  source: Supplementary Table 2
  inferred: Read from the case values in Supplementary Table 2; no sentence of the paper states it for
    each case.
  expected:
  - quantity: mean SAS area of AS, AB1
    value: 85257
    tolerance: 2392
    unit: nm2
  - quantity: mean SAS area of SS, AB1
    value: 37829
    tolerance: 3674
    unit: nm2
  - quantity: mean SAS area of AS, AB2
    value: 116131
    tolerance: 4473
    unit: nm2
  - quantity: mean SAS area of SS, AB2
    value: 57193
    tolerance: 9384
    unit: nm2
  - quantity: mean SAS area of AS, AB3
    value: 132104
    tolerance: 5626
    unit: nm2
  - quantity: mean SAS area of SS, AB3
    value: 84027
    tolerance: 10474
    unit: nm2
  - quantity: mean SAS area of AS, H38
    value: 113952
    tolerance: 4266
    unit: nm2
  - quantity: mean SAS area of SS, H38
    value: 82397
    tolerance: 6765
    unit: nm2
  - quantity: mean SAS area of AS, H18
    value: 90727
    tolerance: 3161
    unit: nm2
  - quantity: mean SAS area of SS, H18
    value: 53326
    tolerance: 5085
    unit: nm2
  - quantity: mean SAS area of AS, H60
    value: 106981
    tolerance: 1509
    unit: nm2
  - quantity: mean SAS area of SS, H60
    value: 78535
    tolerance: 7711
    unit: nm2
  - quantity: mean SAS area of AS, H47
    value: 130042
    tolerance: 1680
    unit: nm2
  - quantity: mean SAS area of SS, H47
    value: 93887
    tolerance: 7308
    unit: nm2
  - quantity: mean SAS area of AS, H94
    value: 106746
    tolerance: 3348
    unit: nm2
  - quantity: mean SAS area of SS, H94
    value: 98375
    tolerance: 7874
    unit: nm2
  criterion: SAS area corrected by 0.93, with case means as (a) the mean over all the case's synapses
    or (b) the mean over its stacks. Tolerances are the SEMs in the table. Reproduced when AS exceed
    SS in every case and every mean is within tolerance under one reading; partially reproduced
    when AS exceed SS in every case but a mean is outside.
- id: fig8ab-sas-distribution-as-vs-ss
  statement: The frequency distributions of SAS area differ between AS and SS in both autopsy and
    biopsy samples, with AS larger.
  source: Results, Synaptic Size, paragraph 2; Figure 8A and 8B
  quote: These differences were also found in the frequency distribution analyses in both the autopsy
    samples (KS; P < 0.0001) and the biopsy samples (KS; P = 0.0011), again indicating that AS were
    larger than SS
  statistics:
  - about: AS against SS, autopsy
    test: Kolmogorov-Smirnov test
    p: 0.0001
    p_relation: "<"
  - about: AS against SS, biopsy
    test: Kolmogorov-Smirnov test
    p: 0.0011
  criterion: A two-sample Kolmogorov-Smirnov test (Methods, Statistical Analysis) of the SAS areas of
    individual AS and SS, pooled over the cases of each group; the Figure 8 legend gives the numbers
    of synapses analyzed. Reproduced when P < 0.05 in both groups and the median of AS exceeds that
    of SS; partially reproduced when this holds in one group only.
- id: fig8c-as-size-same-autopsy-biopsy
  statement: The size of AS does not differ between autopsy and biopsy samples, in its average or in
    its frequency distribution.
  source: Results, Synaptic Size, paragraph 3; Figure 8C
  quote: Upon analysis of the average area of the SAS of AS synapses in the autopsy and biopsy samples, no
    significant differences were found (MW; P > 0.05), and the frequency distribution analyses did
    not reveal significant differences (KS; P > 0.05
  statistics:
  - about: average SAS area of AS, autopsy against biopsy
    test: unpaired Mann-Whitney U test
    p: 0.05
    p_relation: ">"
  - about: SAS area distribution of AS, autopsy against biopsy
    test: Kolmogorov-Smirnov test
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's two tests at 0.05. The Kolmogorov-Smirnov test
    is on the SAS areas of individual AS, pooled per group (Figure 8C). The unit of the Mann-Whitney
    test on the "average area" is not stated. The case means are used, as for the paper's other
    averages compared between autopsy and biopsy (density, Figure 7), and this choice is recorded as an
    assumption; stack means and individual synapses are shown as variants. Reproduced when neither
    test finds a difference; partially reproduced when one does; not reproduced when both do. The
    difference in means and the KS distance are reported either way.
- id: table4-shape-proportions
  statement: Most synapses are macular, in both types and both groups. AS are 80.6% macular, 14.5%
    perforated, 3.9% horseshoe-shaped and 1% fragmented in autopsy, and 84%, 11%, 3.8% and 1.2% in
    biopsy samples; 89% of autopsy SS and 85.3% of biopsy SS are macular.
  source: Results, Synaptic Shape, paragraphs 2 and 3; Table 4
  quote: The vast majority (80.6%) presented macular morphology, followed by 14.5% perforated, 3.9%
    horseshoe-shaped, and 1% fragmented ... Similarly, most of them (84%) presented macular morphology,
    followed by 11% perforated, 3.8% horseshoe-shaped, and 1.2% fragmented
  expected:
  - quantity: macular AS, autopsy
    value: 80.6
    tolerance: 8.06
    unit: "%"
  - quantity: perforated AS, autopsy
    value: 14.5
    tolerance: 1.45
    unit: "%"
  - quantity: horseshoe-shaped AS, autopsy
    value: 3.9
    tolerance: 0.39
    unit: "%"
  - quantity: fragmented AS, autopsy
    value: 1
    tolerance: 0.1
    unit: "%"
  - quantity: macular AS, biopsy
    value: 84
    tolerance: 8.4
    unit: "%"
  - quantity: perforated AS, biopsy
    value: 11
    tolerance: 1.1
    unit: "%"
  - quantity: horseshoe-shaped AS, biopsy
    value: 3.8
    tolerance: 0.38
    unit: "%"
  - quantity: fragmented AS, biopsy
    value: 1.2
    tolerance: 0.12
    unit: "%"
  - quantity: macular SS, autopsy
    value: 89
    tolerance: 8.9
    unit: "%"
  - quantity: macular SS, biopsy
    value: 85.3
    tolerance: 8.53
    unit: "%"
  criterion: Percentages of the pooled counts in each group (the counts printed in Table 4 give them),
    with the shape categories of the Methods (Three-Dimensional Analysis of Synapses). Reproduced
    when all are within tolerance; partially reproduced when macular synapses are the majority in all
    four sets and some percentage is outside.
- id: macular-share-overall
  statement: Taking both tissue types together, 83% of synapses are macular and 17% have a more complex
    shape.
  source: Discussion, Synaptic Size and Shape, paragraph 4
  quote: The present results show that most synapses presented a macular shape (taking both tissue types
    together, 83% were macular), whereas 17% were the more complex-shaped synapses
  expected:
  - quantity: macular synapses, all samples
    value: 83
    tolerance: 8.3
    unit: "%"
  - quantity: perforated, horseshoe-shaped and fragmented synapses, all samples
    value: 17
    tolerance: 1.7
    unit: "%"
  criterion: Percentages of the pooled counts of all cases. The readings are (a) AS and SS together
    and (b) AS alone; the counts in Table 4 give 83% for both.
- id: supptable3-shape-by-case
  statement: In every case macular synapses are the large majority of AS (75.9 to 86.2%) and of SS (77.6
    to 100%).
  source: Supplementary Table 3
  inferred: Read from the case values in Supplementary Table 3; no sentence of the paper states it for
    each case.
  expected:
  - quantity: macular AS, AB1
    value: 85.2
    tolerance: 8.52
    unit: "%"
  - quantity: macular AS, AB2
    value: 77.2
    tolerance: 7.72
    unit: "%"
  - quantity: macular AS, AB3
    value: 75.9
    tolerance: 7.59
    unit: "%"
  - quantity: macular AS, H38
    value: 84.5
    tolerance: 8.45
    unit: "%"
  - quantity: macular AS, H18
    value: 84.6
    tolerance: 8.46
    unit: "%"
  - quantity: macular AS, H60
    value: 84.3
    tolerance: 8.43
    unit: "%"
  - quantity: macular AS, H47
    value: 86.2
    tolerance: 8.62
    unit: "%"
  - quantity: macular AS, H94
    value: 81.3
    tolerance: 8.13
    unit: "%"
  criterion: Percentages of each case's AS and SS counts. Reproduced when macular synapses are more than
    half of AS and of SS in every case and the AS percentages are within tolerance; partially
    reproduced when they are the majority in every case and a percentage is outside.
- id: fig4b-shape-autopsy-vs-biopsy
  statement: Among AS, macular synapses are more frequent in biopsy samples and perforated synapses more
    frequent in autopsy samples.
  source: Results, Synaptic Shape, paragraph 4; Figure 4B
  quote: Regarding AS, significant differences between biopsy and autopsy samples were found in the
    frequency distribution of the macular (χ 2 , P = 0.0054) and the perforated synapses (χ 2 , P =
    0.0013), indicating that macular synapses were more frequent in the biopsy samples, while
    perforated synapses were more frequent in the autopsy samples
  statistics:
  - about: macular AS, biopsy against autopsy
    test: chi-square test
    p: 0.0054
    n: 1255 autopsy and 3363 biopsy AS
  - about: perforated AS, biopsy against autopsy
    test: chi-square test
    p: 0.0013
    n: 1255 autopsy and 3363 biopsy AS
  criterion: Two chi-square tests on 2 x 2 tables of pooled AS counts, the category against all other
    shapes, in autopsy and biopsy, without and with Yates' correction (opening comment). Reproduced
    when macular AS are more frequent in biopsy and perforated AS in autopsy, each with P < 0.05;
    partially reproduced when one of the two holds.
- id: fig4c-perforated-more-as-autopsy
  statement: In autopsy samples the AS:SS ratio is higher among perforated synapses (98.4% AS) than
    among macular synapses (93.3% AS), while horseshoe-shaped and fragmented synapses do not differ
    (91:9 and 93:7).
  source: Results, Synaptic Shape, paragraph 5; Figure 4C
  quote: This proportion was maintained (χ 2 , P > 0.05) in the case of horseshoe-shaped and fragmented
    synapses (91:9 and 93:7 of AS:SS, respectively), but changed significantly (χ 2 , P = 0.028) in the
    case of the perforated synapses, which were comprised of 98.4% AS and 1.6% SS
  statistics:
  - about: perforated synapses, AS against SS, as printed in the Results
    test: chi-square test
    p: 0.028
  - about: perforated synapses, AS against SS, as printed in the Figure 4 legend
    test: chi-square test
    p: 0.0028
  - about: horseshoe-shaped and fragmented synapses, AS against SS
    test: chi-square test
    p: 0.05
    p_relation: ">"
  expected:
  - quantity: AS percentage among macular synapses, autopsy
    value: 93.3
    tolerance: 9.33
    unit: "%"
  - quantity: AS percentage among perforated synapses, autopsy
    value: 98.4
    tolerance: 9.84
    unit: "%"
  - quantity: AS percentage among horseshoe-shaped synapses, autopsy
    value: 91
    tolerance: 9.1
    unit: "%"
  - quantity: AS percentage among fragmented synapses, autopsy
    value: 93
    tolerance: 9.3
    unit: "%"
  criterion: Chi-square tests on pooled autopsy counts, each without and with Yates' correction. What
    each category is compared with is not stated. The readings are (a) the category against all other
    shapes, in AS and SS (as the Figure 4 legend puts it, more frequent among AS than SS), and (b)
    the category against macular synapses, in AS and SS (as the Results put it, the macular
    proportion was maintained or changed). Reproduced when the perforated test has P < 0.05 with a
    higher AS share, the horseshoe-shaped and fragmented tests have P > 0.05, and the percentages
    are within tolerance; partially reproduced when only the perforated effect holds.
- id: fig4d-no-shape-preference-biopsy
  statement: In biopsy samples the AS:SS ratio is the same in all shape categories (93.1% AS among
    macular, 94:6 perforated, 93:7 horseshoe-shaped, 95:5 fragmented).
  source: Results, Synaptic Shape, paragraph 6; Figure 4D
  quote: This proportion was maintained (χ 2 , P > 0.05) in all morphological categories (perforated ...
    94:6; horseshoe-shaped ... 93:7; fragmented ... 95:5).
  statistics:
  - test: chi-square test
    p: 0.05
    p_relation: ">"
  expected:
  - quantity: AS percentage among macular synapses, biopsy
    value: 93.1
    tolerance: 9.31
    unit: "%"
  - quantity: AS percentage among perforated synapses, biopsy
    value: 94
    tolerance: 9.4
    unit: "%"
  - quantity: AS percentage among horseshoe-shaped synapses, biopsy
    value: 93
    tolerance: 9.3
    unit: "%"
  - quantity: AS percentage among fragmented synapses, biopsy
    value: 95
    tolerance: 9.5
    unit: "%"
  criterion: A claim of absence, judged on the paper's chi-square tests at 0.05 on pooled biopsy counts,
    built as in fig4c-perforated-more-as-autopsy. The two readings of the comparison (against all
    other shapes, or against macular synapses) are both run; if they disagree, the one that gives
    the paper's result in fig4c is adopted as an assumption. Reproduced when no category has P <=
    0.05 and the percentages are within tolerance; not reproduced when any category has P <= 0.05.
- id: suppfig5-macular-as-smaller
  statement: Macular AS have a smaller SAS area than perforated, horseshoe-shaped and fragmented AS, in
    both autopsy and biopsy samples.
  source: Results, Synaptic Size and Shape; Supplementary Figure 5
  quote: We found that the area of the macular AS was significantly smaller than the area of the
    perforated, horseshoe, and fragmented AS (KW, P < 0.0001) in both autopsy samples
  statistics:
  - about: macular against perforated, horseshoe-shaped and fragmented AS, in autopsy and in biopsy
      samples
    test: Kruskal-Wallis test
    p: 0.0001
    p_relation: "<"
  criterion: SAS areas of individual AS, pooled over the cases of each group (Supplementary Figure 5
    plots frequency histograms of synapses), with a Kruskal-Wallis test over the four shapes and
    comparisons of macular with each other shape. The post hoc test is not named; the readings are
    (a) Dunn's test with adjusted P values and (b) a Kruskal-Wallis test on each pair. Reproduced
    when, in both groups, the overall test and the three comparisons have P < 0.05 with macular AS
    smaller; partially reproduced when macular AS have the smallest median in both groups but some
    comparison is not significant.
- id: fig9-target-distribution
  statement: Of the synapses with an identified target, 63.62% in autopsy and 71.63% in biopsy samples
    are AS on spine heads, 28.40% and 19.36% AS on dendritic shafts, 5.44% and 7.29% SS on dendritic
    shafts, and the rest are on spine necks or are SS on spine heads.
  source: Results, Study of the Postsynaptic Elements, paragraph 2; Figure 9
  quote: In the autopsy samples, the postsynaptic elements of 1028 synapses were determined; of these,
    63.62% were AS established on spine heads, 28.40% were AS on dendritic shafts, 5.44% were SS on
    dendritic shafts, and 1.28% were AS on spine necks ... In biopsy samples, the postsynaptic elements
    of 1276 synapses were determined; 71.63% of them were AS established on spine heads, 19.36% were
    AS on dendritic shafts, 7.29% were SS on dendritic shafts, and 0.94% were SS on spine heads
  expected:
  - quantity: AS on spine heads, autopsy
    value: 63.62
    tolerance: 6.362
    unit: "%"
  - quantity: AS on dendritic shafts, autopsy
    value: 28.4
    tolerance: 2.84
    unit: "%"
  - quantity: SS on dendritic shafts, autopsy
    value: 5.44
    tolerance: 0.544
    unit: "%"
  - quantity: AS on spine heads, biopsy
    value: 71.63
    tolerance: 7.163
    unit: "%"
  - quantity: AS on dendritic shafts, biopsy
    value: 19.36
    tolerance: 1.936
    unit: "%"
  - quantity: SS on dendritic shafts, biopsy
    value: 7.29
    tolerance: 0.729
    unit: "%"
  criterion: Percentages of all synapses with an identified target, pooled over the cases of each
    group. Spine heads include fully and nonfully reconstructed ones, and shafts those with and
    without spines (Figure 9 legend). Reproduced when the six values are within tolerance; partially
    reproduced when their order is the same and some value is outside. The percentages below 2% (AS
    on necks, SS on heads and necks) are reported next to the paper's.
- id: fig10-as-prefer-spines-ss-shafts
  statement: AS prefer spine heads and SS prefer dendritic shafts, in both groups. 68.19% of autopsy and
    78.19% of biopsy AS are on spine heads, and 81.16% and 86.92% of SS are on dendritic shafts.
  source: Results, Study of the Postsynaptic Elements, paragraphs 3 to 5; Figure 10; Table 5
  quote: AS showed a preference for the heads of the spines (χ 2 , P < 0.0001), while the SS showed a
    preference for the dendritic shafts (χ 2 , P < 0.0001
  statistics:
  - about: AS and spine heads, in autopsy and biopsy samples
    test: chi-square test
    p: 0.0001
    p_relation: "<"
  - about: SS and dendritic shafts, in autopsy and biopsy samples
    test: chi-square test
    p: 0.0001
    p_relation: "<"
  expected:
  - quantity: AS on spine heads, autopsy
    value: 68.19
    tolerance: 6.819
    unit: "%"
  - quantity: AS on spine heads, biopsy
    value: 78.19
    tolerance: 7.819
    unit: "%"
  - quantity: SS on dendritic shafts, autopsy
    value: 81.16
    tolerance: 8.116
    unit: "%"
  - quantity: SS on dendritic shafts, biopsy
    value: 86.92
    tolerance: 8.692
    unit: "%"
  criterion: Pooled counts of each group, with spine heads including nonfully reconstructed ones and
    shafts with and without spines together (Figure 10 legend). In each group, chi-square tests on 2
    x 2 tables of synaptic type (AS, SS) by target, one for spine heads against all other targets and
    one for shafts against all other targets, without and with Yates' correction. Reproduced when
    all four tests have P < 0.05 in the stated direction and the percentages are within tolerance;
    partially reproduced when the tests hold and a percentage is outside.
- id: target-as-ss-ratio
  statement: The AS:SS ratio is 98:2 (autopsy) and 99:1 (biopsy) among synapses on spine heads, and
    84:16 and 73:27 among those on dendritic shafts.
  source: Results, Study of the Postsynaptic Elements, paragraph 5
  quote: Considering all types of synapses established on the spine heads, the proportion of AS:SS was
    98:2 and 99:1, in autopsy and biopsy samples, respectively; while in those established on dendritic
    shafts, this proportion was 84:16 (autopsy) and 73:27 (biopsy).
  expected:
  - quantity: AS percentage on spine heads, autopsy
    value: 98
    tolerance: 9.8
    unit: "%"
  - quantity: AS percentage on spine heads, biopsy
    value: 99
    tolerance: 9.9
    unit: "%"
  - quantity: AS percentage on dendritic shafts, autopsy
    value: 84
    tolerance: 8.4
    unit: "%"
  - quantity: AS percentage on dendritic shafts, biopsy
    value: 73
    tolerance: 7.3
    unit: "%"
- id: targets-overall-as-spines-ss-shafts
  statement: Over all samples 75% of AS are on dendritic spines and 85% of SS are on dendritic shafts.
  source: Table 8, row Present study; Abstract; Discussion, Postsynaptic Targets, paragraph 5
  quote: most asymmetric synapses were established on dendritic spines (75%), while most symmetric synapses
    were established on dendritic shafts (85%)
  expected:
  - quantity: AS on dendritic spines, all samples
    value: 75
    tolerance: 7.5
    unit: "%"
  - quantity: SS on dendritic shafts, all samples
    value: 85
    tolerance: 8.5
    unit: "%"
  criterion: Percentages of the pooled counts of all cases with an identified target (2128 AS, 176 SS),
    with spine heads, nonfully reconstructed heads and necks counted as spines (the counts in Table 5
    then give 74.7 and 84.7%).
- id: supptable4-targets-by-case
  statement: In every case most AS are on spines (67 to 93%) and most SS are on dendritic shafts (73 to
    93%).
  source: Supplementary Table 4
  inferred: Percentages computed by the reader from the counts in Supplementary Table 4 (spines are heads,
    putative heads and necks; shafts are those with and without spines); no sentence of the paper
    states them.
  expected:
  - quantity: AS on spines, AB1 (229 of 342)
    value: 67.0
    tolerance: 6.7
    unit: "%"
  - quantity: AS on spines, AB2 (242 of 336)
    value: 72.0
    tolerance: 7.2
    unit: "%"
  - quantity: AS on spines, AB3 (196 of 281)
    value: 69.8
    tolerance: 6.98
    unit: "%"
  - quantity: AS on spines, H38 (129 of 139)
    value: 92.8
    tolerance: 9.28
    unit: "%"
  - quantity: AS on spines, H18 (150 of 217)
    value: 69.1
    tolerance: 6.91
    unit: "%"
  - quantity: AS on spines, H60 (174 of 207)
    value: 84.1
    tolerance: 8.41
    unit: "%"
  - quantity: AS on spines, H47 (111 of 158)
    value: 70.3
    tolerance: 7.03
    unit: "%"
  - quantity: AS on spines, H94 (358 of 448)
    value: 79.9
    tolerance: 7.99
    unit: "%"
  criterion: Reproduced when, in every case, more than half of AS are on spines and more than half of SS
    are on shafts, and the AS percentages are within tolerance; partially reproduced when the
    majorities hold in every case and a percentage is outside.
- id: fig10-as-spine-heads-biopsy-higher
  statement: AS on spine heads are more frequent in biopsy samples, and AS on dendritic shafts more
    frequent in autopsy samples.
  source: Results, Study of the Postsynaptic Elements, paragraph 6; Figure 10; Table 5
  quote: Significant differences (χ 2 , P < 0.0001) between the autopsy and biopsy samples were found with
    regard to the AS spine heads and the dendritic shafts frequencies—spine heads were more frequent in
    the biopsy samples, while dendritic shafts were more frequent in the autopsy samples
  statistics:
  - about: AS on spine heads and on dendritic shafts, autopsy against biopsy
    test: chi-square test
    p: 0.0001
    p_relation: "<"
    n: 959 autopsy and 1169 biopsy AS
  criterion: Pooled AS counts, with spine heads including nonfully reconstructed ones and shafts with and
    without spines together (Figure 10 legend). Two chi-square tests on 2 x 2 tables, spine heads
    against all other targets and shafts against all other targets, in autopsy and biopsy, without
    and with Yates' correction. Reproduced when both have P < 0.05 in the stated direction;
    partially reproduced when one does.
- id: fig11-single-as-per-spine-head
  statement: Most spine heads receive a single AS (94.4% in autopsy, 96.5% in biopsy). Two AS are found
    on 2.7% and 2.4%, one AS with one SS on 2.7% and 0.6%, and a single SS on 0.2% and 0.5%.
  source: Results, Study of the Postsynaptic Elements, paragraph 7; Figure 11
  quote: The most frequent finding was a spine head establishing a single AS (94.4% and 96.5% in the autopsy
    and biopsy samples, respectively), followed by two AS (2.7% and 2.4% in the autopsy and biopsy
    samples, respectively), while the proportion of spine heads receiving one AS and one SS was 2.7%
    (autopsy samples) and 0.6% (biopsy samples).
  expected:
  - quantity: spine heads with a single AS, autopsy
    value: 94.4
    tolerance: 9.44
    unit: "%"
  - quantity: spine heads with a single AS, biopsy
    value: 96.5
    tolerance: 9.65
    unit: "%"
  - quantity: spine heads with two AS, autopsy
    value: 2.7
    tolerance: 0.27
    unit: "%"
  - quantity: spine heads with two AS, biopsy
    value: 2.4
    tolerance: 0.24
    unit: "%"
  - quantity: spine heads with one AS and one SS, autopsy
    value: 2.7
    tolerance: 0.27
    unit: "%"
  - quantity: spine heads with one AS and one SS, biopsy
    value: 0.6
    tolerance: 0.06
    unit: "%"
  - quantity: spine heads with a single SS, autopsy
    value: 0.2
    tolerance: 0.05
    unit: "%"
  - quantity: spine heads with a single SS, biopsy
    value: 0.5
    tolerance: 0.05
    unit: "%"
  criterion: Percentages of spine heads, fully and nonfully reconstructed together (Figure 11 legend),
    pooled over the cases of each group. The unit is the spine head, so synapses must be assigned to
    the head they share. Reproduced when all values are within tolerance; partially reproduced when a
    single AS is the most frequent finding in both groups, above 90%, and another value is outside.
- id: suppfig6-as-spine-heads-larger
  statement: AS on spine heads have a larger SAS area than AS on spine necks and AS on dendritic shafts,
    in both autopsy and biopsy samples.
  source: Results, Postsynaptic Elements and Synaptic Size; Supplementary Figure 6
  quote: AS established on spine heads were larger than AS established on spine necks in both the autopsy
    (KW; P = 0.0023) and biopsy samples (KW; P = 0.0244). Also, AS established on spine heads were larger
    than AS established on dendritic shafts in both autopsy (KW, P = 0.0002) and biopsy samples (KW; P <
    0.0001)
  statistics:
  - about: spine heads against spine necks, autopsy
    test: Kruskal-Wallis test
    p: 0.0023
  - about: spine heads against spine necks, biopsy
    test: Kruskal-Wallis test
    p: 0.0244
  - about: spine heads against dendritic shafts, autopsy
    test: Kruskal-Wallis test
    p: 0.0002
  - about: spine heads against dendritic shafts, biopsy
    test: Kruskal-Wallis test
    p: 0.0001
    p_relation: "<"
  criterion: SAS areas of individual AS, pooled over the cases of each group, on fully reconstructed
    spine heads, spine necks and dendritic shafts; synapses on nonfully reconstructed spines are
    left out, as the Results say. Shafts with and without spines are one group, as in Supplementary
    Figure 6; as the Results name them separately, a second reading keeps them as two groups, each
    compared with spine heads. The post hoc test is not named; the readings are (a) Dunn's test with
    adjusted P values after the Kruskal-Wallis test and (b) a Kruskal-Wallis test on each pair.
    Reproduced when spine head AS are larger with P < 0.05 in all four comparisons; partially
    reproduced when two or three hold.
E
python tools/claims_check.py claims/cano-astorga-2021.yaml paper/10.1093-cercor-bhab120.txt
grep -n -i -P "—|\brather\b" claims/cano-astorga-2021.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/cano-astorga-2021.yaml'))['claims']
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')})
print([x['id'] for x in c if 'criterion' not in x], len({x['id'] for x in c}))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/cano-astorga-2021.yaml` with 32 claims. The checker reports 0 problems: the file fits the schema, and every quote and printed P value was found in the text. Nothing is committed.

## Text read
- **Main text:** the PubMed Central version (PMC8408440), including Methods, figure legends and Tables 1 to 8.
- **Supplement:** all 11 pages of the PDF (Supplementary Tables 1 to 4, Supplementary Figures 1 to 6). The PDF had no text version, so I extracted it with PyMuPDF installed in the temporary folder.
- **Code:** the paper links no analysis code. It names only EspINA, Prism 8 and Spatstat.
- **Not looked at:** the dataset's data or files. While looking up its archive description, I did see part of its file listing (names and sizes).

## Claims

| | Number |
|---|---|
| With a quote | 26 |
| Marked `inferred` (values from supplementary tables) | 6 |
| With statistics | 13 |
| With a criterion | 30 |
| With expected values | 26 |

The two claims without a criterion are settled by their expected values. The EBRAINS description names only 5 of the 8 cases and 9 of the 22 stacks, so six claims give values case by case.

## Details the paper leaves open
- **Case values:** mean over stacks, or all synapses pooled.
- **Fixation artifact:** counting frame volume with or without the correction, because the fraction per stack is not printed.
- **Total stack volume:** corrected for shrinkage or not.
- **Chi-square tests:** with or without Yates' correction. For AS:SS (asymmetric to symmetric synapses) by shape, each category is compared with all other shapes or with macular synapses.
- **Kruskal-Wallis pairwise P values:** Dunn's test, or a test on each pair alone.
- **Mann-Whitney on synapse area, AS against SS:** individual synapses or stack means.
- **Mann-Whitney on AS area, autopsy against biopsy:** case means are used as a recorded assumption, with the other units as variants.
- **Spatial randomness:** strict envelopes or ignoring the short-distance dead space; counting frame or whole stack. The Spatstat default edge correction is used as a standard choice.
- **Nearest neighbor:** neighbors inside the counting frame only, or all reconstructed synapses.
- **Disector pairs:** evenly spaced or consecutive.
- **Dendritic shafts in the size comparison:** one group, or split by presence of spines.

## Missing or inconsistent in the paper
- The size-frequency density of 1.04 comes from an earlier study, and the paper names no deposit for its images.
- The main figures were not supplied as images, so I used their legends.
- The autopsy perforated-synapse test is P = 0.028 in the Results but 0.0028 in the Figure 4 legend. Both are recorded.
- Supplementary Table 1 prints 756 AS for AB1, but its own total and Supplementary Table 3 give 576, which I used.
- The file's opening comment lists the other conflicts: two SS totals in Supplementary Table 3, the Figure 9 legend against the Results, mean density 0.60 or 0.61, two sets of volumes, and the number of disector stacks.
- I left out the comparisons with other studies' published values, and the remark that estimates vary less with more sections, because no data are shown for it.

## End of run

21 turns, 4 minutes, $1.74 at API prices, result: success.
