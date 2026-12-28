# dominguez-alvaro-2019 · claims · run 52169587934

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 20,
 "limit": 180
}
```

```
20	  only when it believes the file misreads the paper.
21	- The **verifier** checks the author's work and must not be the author.
22	
23	So every claim, the values it must match and how it is judged are fixed from
24	the paper before anyone analyses the data, and every method the analysis uses
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
[... 160 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0140-19.2019.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; python3 -I - <<'E'
import zipfile,re,glob
for f in sorted(glob.glob('paper/*.docx')):
    x=zipfile.ZipFile(f).read('word/document.xml').decode()
    print('=====',f)
    x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>',' / ',x)
    print(re.sub(r'<[^>]+>','',x))
E
```

**Agent calls Bash**

```bash
grep -rl "QDQJ-V0Z\|dominguez" --include=* . 2>/dev/null | grep -v "^./.git/" | head; ls claims | head -80
```

Result: not kept, because it reads the paper's text.

```
./entries/garcia-dominguez-2024/README.md
./entries/garcia-dominguez-2024/reproduce_garcia_dominguez_2024.ipynb
./entries/garcia-dominguez-2024/entry.yaml
./questions/garcia-dominguez-2024.yaml
./targets/ebrains_choices.yaml
./targets/ebrains.json
./papers/keys.yaml
./attempts/garcia-dominguez-2024-01.yaml
./transcripts/nardo-2022/author-revise-3.md
./transcripts/match/ebrains-qdqj-v0z/paper-match.md
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
agarwal-2018.yaml
aimon-2019.yaml
aksenov-2026.yaml
alagapan-2016.yaml
alasfour-2024.yaml
ali-2023.yaml
allen-2026.yaml
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def walk(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'QDQJ-V0Z' in v for v in o.values()): print(json.dumps(o,indent=1)[:5000]); return
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
E
grep -n -B2 -A8 -i "QDQJ" targets/ebrains_choices.yaml papers/keys.yaml | cut -c1-900; ls papers/datasets | grep dominguez; head -90 claims/cano-astorga-2021.yaml
```

```
{
 "id": "qdqj-v0z",
 "kg_id": "cbe4dcac-3fb5-4499-aeec-94f43ed50483",
 "name": "Densities and 3D distributions of synapses using FIB/SEM imaging in the human neocortex (Trans entorhinal cortex, TEC)",
 "url": "https://search.kg.ebrains.eu/instances/cbe4dcac-3fb5-4499-aeec-94f43ed50483",
 "doi": "10.25493/QDQJ-V0Z",
 "published_version": "v1",
 "latest": true,
 "versions": [
  "10.25493/QDQJ-V0Z"
 ],
 "released": "2020-03-06",
 "license": "Creative Commons Attribution Non Commercial 4.0 International",
 "description": "Synapses have been identified, segmented and quantified in the human neocortex (trans entorhinal cortex, TEC) with 3D electron microscopy (FIB-SEM). Layer II of the TEC has been studied. 5 cases have been used (AB1, AB2, IF10, M16 and M17) to achieve a total of 15 valid images stacks. Data obtained include the number of asymmetric and symmetric synapses, their sizes and their spatial distribution. The distribution of their post-synaptic targets has also been determined.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-d00021_FIBSEM-HumanTEC-layer2_pub/DataDescriptor_FIBSEM-HumanTEC-layer2.pdf",
 "asset_count": 97,
 "size_gb": 0.6274,
 "data_standards": [
  "Excel",
  "no extension",
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
try:
    from scipy.stats import chi2_contingency as c
except ImportError:
    import math
    def c(t,correction=False):
        R=[sum(r) for r in t];C=[sum(x) for x in zip(*t)];N=sum(R);s=0
        for i,r in enumerate(t):
            for j,o in enumerate(r):
                e=R[i]*C[j]/N; d=abs(o-e)
                if correction: d=max(0,d-.5)
                s+=d*d/e
        df=(len(R)-1)*(len(C)-1)
        p=math.erfc(math.sqrt(s/2)) if df==1 else math.erfc(math.sqrt(s/2))+math.sqrt(2*s/math.pi)*math.exp(-s/2)
        return s,p
def pr(n,A,B,names):
    print(n,'omni',[float('%.4g'%x) for x in c([A,B],correction=False)[:2]])
    for i,k in enumerate(names):
        t=[[A[i],sum(A)-A[i]],[B[i],sum(B)-B[i]]]
        print('  ',k,[['%.4g'%x for x in c(t,correction=y)[:2]] for y in (False,True)], 'AS share %.4f'%(A[i]/(A[i]+B[i])))
T=['head','neck','aspiny','spiny'];S=['mac','perf','horse','frag']
CA=[825,7,278,286];CS=[8,1,43,60];AA=[579,8,323,243];AS=[9,1,42,50]
pr('ctrl target ASvSS',CA,CS,T);pr('AD target',AA,AS,T);pr('AS ctrl v AD',CA,AA,T)
print('shafts',c([[564,832],[566,587]],correction=False)[:2]);print('SS',c([CS,AS],correction=False)[:2])
a=[2145,302,98,16];b=[106,5,16,0];x=[1558,221,101,35];y=[110,8,1,0]
pr('ctrl shape',a,b,S);pr('AD shape',x,y,S);pr('AS shape ctrl v AD',a,x,S)
print(2561+127+1915+119, 1396+112+1153+102)
for A,B in((CA,CS),(AA,AS)):
    n=sum(A)+sum(B);print([round(100*v/n,2) for v in A+B],round(100*(A[2]+A[3])/n,2),round(100*(B[2]+B[3])/n,2),round(100*(A[0]+B[0]+A[1]+B[1])/n,2))
E
```

```
ctrl target ASvSS omni [117.1, 3.318e-25]
   head [['113.2', '1.962e-26'], ['111.1', '5.634e-26']] AS share 0.9904
   neck [['0.301', '0.5832'], ['0', '1']] AS share 0.8750
   aspiny [['21.13', '4.292e-06'], ['20.04', '7.578e-06']] AS share 0.8660
   spiny [['64.19', '1.13e-15'], ['62.33', '2.901e-15']] AS share 0.8266
AD target omni [71.3, 2.245e-15]
   head [['64.48', '9.748e-16'], ['62.83', '2.254e-15']] AS share 0.9847
   neck [['0.1081', '0.7423'], ['0', '1']] AS share 0.8889
   aspiny [['7.872', '0.005021'], ['7.247', '0.007104']] AS share 0.8849
   spiny [['40.89', '1.611e-10'], ['39.34', '3.555e-10']] AS share 0.8294
AS ctrl v AD omni [27.11, 5.57e-06]
   head [['20.13', '7.244e-06'], ['19.77', '8.732e-06']] AS share 0.5876
   neck [['0.3996', '0.5273'], ['0.1384', '0.7099']] AS share 0.4667
   aspiny [['22.99', '1.627e-06'], ['22.54', '2.053e-06']] AS share 0.4626
   spiny [['0.1329', '0.7154'], ['0.09954', '0.7524']] AS share 0.5406
shafts (19.314432243892526, 1.1086519393954765e-05)
SS (0.5135107251456728, 0.9159132948761544)
ctrl shape omni [29.28, 1.951e-06]
   mac [['0.007566', '0.9307'], ['0', '1']] AS share 0.9529
   perf [['7.38', '0.006595'], ['6.624', '0.01006']] AS share 0.9837
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/gen.py <<'E'
import yaml
HEAD = '''# Claims for Dominguez-Alvaro, Montero-Crespo, Blazquez-Llorca, DeFelipe & Alonso-Nanclares (2019),
'''
HEAD = '''# Claims for Dominguez-Alvaro et al. (2019), "3D Electron Microscopy Study of Synaptic Organization of
# the Normal Human Transentorhinal Cortex and Its Possible Alterations in Alzheimer's Disease",
# eNeuro, doi:10.1523/eneuro.0140-19.2019. Dataset: EBRAINS 10.25493/QDQJ-V0Z.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the article as served by PubMed Central (PMC6620390, open access JATS, flattened to
# text): main text, Methods, legends, Tables 1 to 6 and the review synthesis. Supplement read: the
# four extended data tables (2-1, 2-2, 2-3, 4-1; DOCX). No PDF was supplied, so the figures were not
# seen; their legends were read. Movie 1 was not seen.
#
# Code: the paper links no analysis code. It names EspINA 2.1.9
# (http://cajalbbp.cesvima.upm.es/espina/) for segmentation and measurement, and GraphPad Prism 5.00
# and SPSS v24 for the tests. No code was read.
#
# Data the paper used (as it reports them). Neuropil of Layer II of the human transentorhinal cortex
# (TEC), autopsy tissue, postmortem delay under 4 h. Five control cases: AB1 (male, 45), AB2
# (female, 53), IF10 (male, 66), M16 (male, 40), M17 (male, 36). Five Alzheimer's disease (AD)
# cases: IF1 (female, 80), IF2 (female, 94), IF6 (male, 85), VK11 (female, 87), VK22 (female, 86).
# Three FIB/SEM stacks per case, 30 in all; 5 nm/pixel in xy, 20 nm sections, 2048 x 1536 pixels, 149
# to 472 sections. 4722 synapses inside the counting frames. Per synapse: type (asymmetric AS,
# symmetric SS), shape (macular, perforated, horseshoe-shaped, fragmented), postsynaptic target
# (spine head, spine neck, aspiny dendritic shaft, spiny dendritic shaft, or unknown), and the area,
# perimeter and curvature of the synaptic apposition surface (SAS).
# The dataset's title and description on EBRAINS name the five control cases only (15 stacks), with
# numbers, sizes, spatial distribution and postsynaptic targets of AS and SS. The claims below are the
# paper's, on both groups; which of them the dataset can test is the author's to find.
#
# Methods shared by many claims, with their sources.
#
# Synapses counted. Methods, Synaptic 3D analysis, last paragraph: those inside an unbiased 3D
# counting frame or touching an acceptance plane, not those outside or touching an exclusion plane.
# Shape claims use all of them (2561 AS and 127 SS in controls, 1915 and 119 in AD, 4722 in all).
# Target claims use the subset whose target was identified unambiguously (1396 and 112, 1153 and 102);
# targets labelled "unknown" are left out (same section, and Results, Control, paragraph 1).
#
# Pooling. Percentages are of synapses pooled over cases: the counts of Tables 2 and 4 are the sums of
# the case counts of Tables 2-1 and 4-1. Tables 3 and 5 do not say what the SEM is over. It is read as
# over synapses, because the Kruskal-Wallis P values (< 0.0001) cannot be reached with five case
# values per group.
#
# Chi-square (X2). Methods, Statistical analysis: an omnibus test on a 2 x 4 table, then 2 x 2 tables.
# Table 2-3 shows the form of the 2 x 2 tables: one category against all others, by the two groups.
# Continuity correction is not mentioned. The paper's printed values settle it: from its own counts,
# the omnibus test without correction gives the printed 117.06, and the 2 x 2 tests with Yates'
# correction give the printed P = 0.7099 (AS on spine necks), 0.024 (horseshoe-shaped AS) and 0.039
# (macular AS), where without it they give 0.527, 0.020 and 0.036. So 2 x 2 tests use Yates'
# correction, and the uncorrected test is shown as a variant.
# Significance level: not stated. The paper calls X2 P values of 0.024 and 0.039 not significant and
# writes "p > 0.01" for them, so 0.01 is its level for X2; it writes p > 0.05 for Mann-Whitney tests
# and p > 0.01 for Kolmogorov-Smirnov tests.
#
# Kruskal-Wallis (KW). Methods, Statistical analysis: KW for SAS size within a group, by shape or by
# target. The paper gives one bound per result and names no post hoc test, so how it compared two
# categories is open. Readings: (a) KW over all the categories, then Dunn's multiple comparisons
# (not named in the paper; the usual companion of KW in Prism), (b) KW on the two categories alone.
#
# Shrinkage. Methods, Tissue preparation: area factor 0.933 (area after over area before processing).
# Tables 3 and 5 are "corrected for shrinkage factor". Corrected area = measured area / 0.933; the
# direction agrees with the printed corrected volumes (149 sections of 2048 x 1536 pixels are 234.4
# um3 measured, 260.2 printed). The factor for the perimeter is not given. Open; readings (a) measured
# / sqrt(0.933), the linear factor the area factor implies, (b) no correction. Curvature is a ratio
# and needs none. The correction cannot change a rank test within these data. Values that the data
# files may already hold corrected are to be recognised from the files' own labels.
#
# Curvature. The paper calls it "curvature (ratio)" and takes it from EspINA (Morales et al., 2013)
# without a formula. EspINA's value is used as given, larger being more curved.
#
# Tolerances: the SEM where the paper prints one, but never less than the printed rounding (0.005 for
# curvature); otherwise 10% of the value.
#
# Slips and conflicts in the paper that affect the values below.
# - Table 3 prints 14,5013 nm2 for AS on spine heads in controls; 145,013 is meant.
# - KW for curvature by target is p < 0.001 in the Results and p < 0.0001 in the Figure 6 legend.
# - AS on spine necks in AD are printed as 0.7% of all synapses; the counts give 8 / 1255 = 0.64%.
#   0.7% is their share of AS.
# - SS on dendritic shafts in controls are 6.8% in the Results and 6.7% in Table 6.
# - The Discussion says the human TEC had the lowest percentage of AS on spines; Table 6 prints 55.2%
#   for it and 54.9% and 53.0% for the monkey striate cortex.
# - The Discussion calls VK11 (46.9% of AS on spine heads) similar to controls, whose range in Table
#   2-1 is 48.7 to 74.5%.
# - Both SS groups are said to show smaller macular than perforated and horseshoe-shaped synapses. This
#   holds for area and perimeter; mean curvature in AD is 0.06 macular and 0.03 perforated.
'''
C=[]
def ex(q,v,t=None,u=None):
    d=dict(quantity=q,value=v,tolerance=round(abs(v)*.1,6) if t is None else t)
    if u: d['unit']=u
    return d
def pc(q,v,t=None): return ex(q,v,t,'%')
def st(test,p,rel='<',about=None,n=None,statistic=None):
    d={}
    if about: d['about']=about
    d['test']=test
    if statistic: d['statistic']=statistic
    d['p']=p
    if rel: d['p_relation']=rel
    if n: d['n']=n
    return d
def add(id,statement,source,quote=None,inferred=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    if inferred: d['inferred']=inferred
    for f in('statistics','expected','criterion','data','depends_on'):
        if f in k: d[f]=k[f]
    C.append(d)
X='χ2'
CT='Results, Distribution of postsynaptic targets, Control'
AT='Results, Distribution of postsynaptic targets, AD'
CS='Results, The shape and size of the synaptic junctions, Control'
AS='Results, The shape and size of the synaptic junctions, AD'
nC='1396 AS and 112 SS'; nA='1153 AS and 102 SS'
nCs='2561 AS and 127 SS'; nAS='2561 control and 1915 AD AS'
CELL='Percentages of the pooled synapses with an identified target (Table 2; the counts are the sums of the case counts in Table 2-1).'
SH='Percentages of the pooled synapses inside the counting frames (Table 4; the counts are the sums of the case counts in Table 4-1).'
YATES="with Yates' correction, which the paper's printed P values imply (opening comment); without it as a variant"

# --- targets, control
add('table2-control-as-targets','In control cases 59.1% of asymmetric synapses (AS) are on spine heads and 0.5% on spine necks; 40.4% are on dendritic shafts (19.9% aspiny, 20.5% spiny).',
 CT+', paragraphs 1 and 2; Table 2',
 'we observed that 59.1% of AS were established on spine heads and 0.5% on spine necks. The remaining AS were established on dendritic shafts: 40.4% (19.9% on aspiny dendritic shafts and 20.5% on spiny shafts',
 expected=[pc('control AS on spine heads',59.1),pc('control AS on spine necks',.5),pc('control AS on dendritic shafts',40.4),pc('control AS on aspiny dendritic shafts',19.9),pc('control AS on spiny dendritic shafts',20.5),ex('control AS with an identified target',1396,u='synapses')],
 criterion=CELL+' Reproduced when every expected value is within tolerance.')
add('table2-control-ss-targets','In control cases 92% of symmetric synapses (SS) are on dendritic shafts (53.6% spiny, 38.4% aspiny), 7.1% on spine heads and 0.9% on spine necks.',
 CT+', paragraph 2; Table 2',
 '92% were established on dendritic shafts (53.6% on spiny dendritic shafts and 38.4% on aspiny shafts). That is, the majority of SS target dendritic shafts, and a small percentage of SS were established on spine heads (7.1%) and spine necks (0.9%',
 expected=[pc('control SS on dendritic shafts',92),pc('control SS on spiny dendritic shafts',53.6),pc('control SS on aspiny dendritic shafts',38.4),pc('control SS on spine heads',7.1),pc('control SS on spine necks',.9),ex('control SS with an identified target',112,u='synapses')],
 criterion=CELL+' Reproduced when every expected value is within tolerance.')
add('table2-1-control-cases','In each control case the most frequent single target of AS is the spine head (48.7 to 74.5% of the case\'s AS), and most SS are on dendritic shafts.',
 'Extended Data Table 2-1',
 inferred='Read from the rows for AB1, AB2, IF10, M16 and M17 of Extended Data Table 2-1. No sentence states the values of the control cases; the Discussion cites the table for interindividual variability.',
 expected=[pc(f'{c} AS on spine heads',v) for c,v in(('AB1',60.7),('AB2',53.2),('IF10',48.7),('M16',58.6),('M17',74.5))],
 criterion='For each case, synapses with an identified target pooled over its three stacks, as in Table 2-1. Reproduced when every expected value is within tolerance and, in each case, spine heads are the largest of the four target categories for AS and more than half of the SS are on dendritic shafts.')
add('table2-2-control-type-target-association','In control cases the type of synapse (AS or SS) and the type of postsynaptic target are associated.',
 CT+', paragraph 3; Extended Data Table 2-2',
 'showing that there is an association between the type of synapses and the type of postsynaptic target',
 statistics=[st('χ2 test, 2 × 4 contingency table',.0001,n=nC,statistic='Pearson-χ2 = 117.06; df = 3')],
 expected=[ex('Pearson chi-square, df = 3',117.06)],
 criterion='Pearson chi-square without correction on the 2 x 4 table of synapse type by spine head, spine neck, aspiny shaft and spiny shaft (Table 2-2). Reproduced when p < 0.0001 and the statistic is within tolerance; partially reproduced when p < 0.0001 only.')
add('control-as-prefer-spine-heads','In control cases AS have a significant preference for spine heads, where 99.0% of the synapses are AS and 1.0% SS.',
 CT+', paragraph 3; Extended Data Table 2-3',
 'We found that AS had a significant preference for spine heads: 99.0% of AS and only 1.0% of SS were established on spine heads',
 statistics=[st('χ2 test, 2 × 2 contingency table',.0001,n=nC)],
 expected=[pc('AS share of control synapses on spine heads',99.0),pc('SS share of control synapses on spine heads',1.0)],
 criterion=f'Chi-square on synapse type by spine head against all other targets (Table 2-3), {YATES}. Reproduced when p < 0.0001, AS on spine heads exceed the count expected from the marginal totals, and both shares are within tolerance; partially reproduced when the test and direction hold but a share does not.')
add('control-ss-prefer-shafts','In control cases SS have a significant preference for dendritic shafts, both aspiny (86.6% AS and 13.4% SS) and spiny (82.7% AS and 17.3% SS).',
 CT+', paragraph 3; Extended Data Table 2-3',
 'By contrast, the SS showed a significant preference for dendritic shafts ... both in aspiny dendritic shafts (receiving 86.6% AS and 13.4% SS) and spiny dendritic shafts (receiving 82.7% AS and 17.3% SS)',
 statistics=[st('χ2 test, 2 × 2 contingency tables',.0001,n=nC)],
 expected=[pc('AS share of control synapses on aspiny shafts',86.6),pc('SS share of control synapses on aspiny shafts',13.4),pc('AS share of control synapses on spiny shafts',82.7),pc('SS share of control synapses on spiny shafts',17.3)],
 criterion=f'Two chi-square tests, synapse type by aspiny shaft against all other targets and by spiny shaft against all other targets (Table 2-3), {YATES}. Reproduced when both have p < 0.0001 with more SS than expected from the marginal totals, and the shares are within tolerance; partially reproduced when that holds for one kind of shaft, or when the tests hold but a share does not.')
add('fig4-control-type-by-target','Of all control synapses with an identified target, 54.7% are AS on spine heads, 37.4% AS on dendritic shafts, 6.8% SS on dendritic shafts and 0.5% SS on spine heads; spine necks receive few (0.5% AS, 0.1% SS). Overall about 56% are on spines and 44% on shafts.',
 CT+', paragraphs 3 and 4; Figure 4',
 'we found that 54.7% were AS targeting spine heads, 37.4% were AS on dendritic shafts, 6.8% corresponded to SS on dendritic shafts, and 0.5% were SS on spine heads ( Fig. 4 ). However, few synapses targeted spine necks (0.5% of AS and 0.1% of SS',
 expected=[pc('control AS on spine heads, of all synapses',54.7),pc('control AS on dendritic shafts, of all synapses',37.4),pc('control SS on dendritic shafts, of all synapses',6.8),pc('control SS on spine heads, of all synapses',.5),pc('control AS on spine necks, of all synapses',.5),pc('control SS on spine necks, of all synapses',.1,.05),pc('control synapses on spines, of all synapses',56),pc('control synapses on dendritic shafts, of all synapses',44)],
 criterion='The denominator is all AS and SS with an identified target together (1508 in Table 2-2). Reproduced when every expected value is within tolerance (for 0.1%, the printed rounding).')
D5='The text does not say whether the percentages are of synapses on spine heads or of spine heads. Readings: (a) of synapses, a head with two synapses counting twice; (b) of spine heads. The printed values fit whole numbers of synapses under (a): '
add('fig5-control-single-multiple','On control spine heads most synapses are single AS (94.5%); 5.5% are multiple synapses, 3.6% as two AS and 1.9% as one AS and one SS.',
 CT+', paragraph 5; Figure 5',
 'the majority of synapses were single AS (94.5%). The remaining 5.5% were multiple synapses, which were found on the spine heads in different combinations as follows: 3.6% comprised two AS, with 1.9% comprising one AS and one SS',
 expected=[pc('control single AS on spine heads',94.5),pc('control multiple synapses on spine heads',5.5),pc('control two AS on one spine head',3.6),pc('control one AS and one SS on one spine head',1.9)],
 criterion=D5+'787, 30 and 16 of the 833 synapses on control spine heads. Reproduced when all four values are within tolerance under one reading. It needs to be known which synapses share a spine head. The Figure 5 legend leaves out combinations under 1%.')
K='Kruskal-Wallis test on the AS curvature values of single synapses (Methods, Statistical analysis). Which groups were compared is open. Readings: (a) KW over spine heads, spine necks and dendritic shafts, the groups of Table 3 and Figure 6, then Dunn\'s comparison of heads with shafts; (b) KW on spine heads and dendritic shafts alone. Dendritic shafts are aspiny and spiny together, as in Table 3. Reproduced when the mean is higher on spine heads and p < 0.001 (the weaker of the two bounds the paper prints) for heads against shafts under both readings; partially reproduced when the direction holds with p < 0.05 only. '
def curv(g,a,src,q,n,h,s,th,ts):
    add(f'fig6-{a}-curvature-by-target',f'In {g} the mean SAS curvature of AS is significantly higher on spine heads than on dendritic shafts.',src,q,
     statistics=[st('Kruskal-Wallis test',.001,about='as given in the Results',n=n),st('Kruskal-Wallis test',.0001,about='as given in the Figure 6 legend',n=n)],
     expected=[ex(f'mean SAS curvature, {a} AS on spine heads',h,th),ex(f'mean SAS curvature, {a} AS on dendritic shafts',s,ts)],
     criterion=K+'The expected means are reported beside the test.')
curv('control cases','control',CT+', paragraph 6; Table 3; Figure 6','In the case of the AS, the mean SAS curvature of synapses targeting spine heads was significantly higher than in synapses targeting dendritic shafts','825 AS on spine heads and 564 on dendritic shafts (Table 2)',.05,.04,.005,.005)
def t3(a,rows,g,inf):
    e=[]
    for lab,ar,ase,pe,pse,cu,cse in rows:
        e+=[ex(f'mean SAS area, {a} {lab}',ar,ase,'nm2'),ex(f'mean SAS perimeter, {a} {lab}',pe,pse,'nm'),ex(f'mean SAS curvature, {a} {lab}',cu,max(cse,.005))]
    return e
R3="Means over synapses, shrinkage corrected as in the opening comment; for the perimeter, readings (a) divided by sqrt(0.933) and (b) uncorrected. Tolerance is the printed SEM, or 10% where one synapse gives an SEM of 0, and at least 0.005 for curvature. Reproduced when every expected value is within tolerance, the perimeters under one reading; partially reproduced when at least half are."
add('table3-control-sas-by-target','Mean area, perimeter and curvature of the SAS of control AS and SS on spine heads, spine necks and dendritic shafts are those of Table 3; for example, AS on spine heads measure 145,013 nm2 and AS on dendritic shafts 115,703 nm2.',
 'Table 3, control rows',inferred='Numbers from Table 3. The text states only the curvature result for AS and gives no sentence for the other values.',
 expected=t3('control',[('AS on spine heads',145013,4103,1877,38,.05,.001),('SS on spine heads',81295,12011,1380,138,.05,.01),('AS on spine necks',82219,23461,1413,255,.04,.004),('SS on spine necks',19199,1919.9,627.7,62.77,.04,.004),('AS on dendritic shafts',115703,2845,1613,24,.04,.001),('SS on dendritic shafts',76129,4299,1442,51,.06,.005)],0,0),criterion=R3)

# --- targets, AD
add('table2-ad-as-targets','In AD cases 50.2% of AS are on spine heads and 0.7% on spine necks; 49.1% are on dendritic shafts (28.0% aspiny, 21.1% spiny).',
 AT+', paragraph 1; Table 2','50.2% of AS were established on spine heads and 0.7% on spine necks. The remaining AS (49.1%) were established on dendritic shafts: 28.0% on aspiny dendritic shafts and 21.1% on spiny shafts',
 expected=[pc('AD AS on spine heads',50.2),pc('AD AS on spine necks',.7),pc('AD AS on dendritic shafts',49.1),pc('AD AS on aspiny dendritic shafts',28.0),pc('AD AS on spiny dendritic shafts',21.1),ex('AD AS with an identified target',1153,u='synapses')],
 criterion=CELL+' Reproduced when every expected value is within tolerance.')
add('table2-ad-ss-targets','In AD cases 90.2% of SS are on dendritic shafts (49.0% spiny, 41.2% aspiny), 8.8% on spine heads and 1.0% on spine necks.',
 AT+', paragraph 1; Table 2','90.2% of SS targeted dendritic shafts (49.0% on spiny dendritic shafts and 41.2% on aspiny shafts). A small percentage of SS were established on spine heads (8.8%) and spine necks (1.0%',
 expected=[pc('AD SS on dendritic shafts',90.2),pc('AD SS on spiny dendritic shafts',49.0),pc('AD SS on aspiny dendritic shafts',41.2),pc('AD SS on spine heads',8.8),pc('AD SS on spine necks',1.0),ex('AD SS with an identified target',102,u='synapses')],
 criterion=CELL+' Reproduced when every expected value is within tolerance.')
add('ad-as-prefer-spine-heads','In AD cases AS have a significant preference for spine heads, where 98.5% of the synapses are AS and 1.5% SS.',
 AT+', paragraph 2','We found that AS had a significant preference for spine heads: 98.5% of AS versus only 1.5% of SS',
 statistics=[st('χ2 test, 2 × 2 contingency table',.0001,n=nA)],
 expected=[pc('AS share of AD synapses on spine heads',98.5),pc('SS share of AD synapses on spine heads',1.5)],
 criterion=f'As for control-as-prefer-spine-heads (the paper says the same analysis was used). Chi-square on synapse type by spine head against all other targets, {YATES}. Reproduced when p < 0.0001, AS on spine heads exceed the count expected from the marginal totals, and both shares are within tolerance; partially reproduced when the test and direction hold but a share does not.')
add('ad-ss-prefer-shafts','In AD cases SS have a significant preference for dendritic shafts (spiny 82.9% AS and 17.1% SS; aspiny 88.5% AS and 11.5% SS).',
 AT+', paragraph 2','By contrast, the SS showed a significant preference for dendritic shafts ... with 82.9% of AS and 17.1% of SS on dendritic spiny shafts, and 88.5% of AS and 11.5% of SS on aspiny dendritic shafts',
 statistics=[st('χ2 test, 2 × 2 contingency tables',.0001,n=nA)],
 expected=[pc('AS share of AD synapses on spiny shafts',82.9),pc('SS share of AD synapses on spiny shafts',17.1),pc('AS share of AD synapses on aspiny shafts',88.5),pc('SS share of AD synapses on aspiny shafts',11.5)],
 criterion=f'The single P value does not say which table it is for. Readings: (a) synapse type by all dendritic shafts against spines; (b) aspiny shafts and spiny shafts each against all other targets, as in Table 2-3. Chi-square {YATES}. Reproduced when p < 0.0001 with more SS than expected from the marginal totals under one reading, and the shares are within tolerance. From the counts of Table 2, (b) gives p = 0.007 for aspiny shafts, so the printed bound fits (a), or spiny shafts alone.')
add('fig4-ad-type-by-target','Of all AD synapses with an identified target, 46.1% are AS on spine heads, 45.1% AS on dendritic shafts, 7.3% SS on dendritic shafts and 0.7% SS on spines; spine necks receive few (0.7% AS, 0.1% SS).',
 AT+', paragraph 3; Figure 4','in AD samples, 46.1% of the synapses were AS targeting spine heads, 45.1% were AS on dendritic shafts, 7.3% corresponded to SS located on dendritic shafts and 0.7% to SS on spines ( Fig. 4 ). Similar to observations with the control cases, there were few synapses targeting spine necks (0.7% for AS and 0.1% for SS',
 expected=[pc('AD AS on spine heads, of all synapses',46.1),pc('AD AS on dendritic shafts, of all synapses',45.1),pc('AD SS on dendritic shafts, of all synapses',7.3),pc('AD SS on spines, of all synapses',.7),pc('AD AS on spine necks, of all synapses',.7),pc('AD SS on spine necks, of all synapses',.1,.05)],
 criterion='The denominator is all AS and SS with an identified target together (1153 + 102). "SS on spines" is read as (a) spine heads, as in the control sentence, or (b) heads and necks. Reproduced when every expected value is within tolerance (for 0.1%, the printed rounding), the SS on spines under one reading.')
add('fig5-ad-single-multiple','On AD spine heads most synapses are single AS (90.6%) and 0.2% single SS; 9.2% are multiple, 6.5% as two AS, 1.7% as one AS and one SS and 1.0% as two AS and one SS.',
 AT+', paragraph 4; Figure 5','The majority of synapses established on spine heads were single AS (90.6%) and the least frequent type was single SS (0.2%) on a spine head. The remaining 9.2% were multiple synapses ... 6.5% comprised two AS, with 1.7% comprising one AS and one SS, and 1.0% comprising two AS and one SS',
 expected=[pc('AD single AS on spine heads',90.6),pc('AD single SS on spine heads',.2,.05),pc('AD multiple synapses on spine heads',9.2),pc('AD two AS on one spine head',6.5),pc('AD one AS and one SS on one spine head',1.7),pc('AD two AS and one SS on one spine head',1.0)],
 criterion=D5+'533, 1, 38, 10 and 6 of the 588 synapses on AD spine heads. Reproduced when all values are within tolerance (for 0.2%, the printed rounding) under one reading. It needs to be known which synapses share a spine head.')
curv('AD cases','AD'.lower(),AT+', paragraph 5; Table 3; Figure 6','In the case of the AS, the mean SAS curvature ratio of synapses targeting spine heads was significantly higher than that found in synapses targeting dendritic shafts','579 AS on spine heads and 566 on dendritic shafts (Table 2)',.05,.04,.005,.005)
add('table3-ad-sas-by-target','Mean area, perimeter and curvature of the SAS of AD AS and SS on spine heads, spine necks and dendritic shafts are those of Table 3; for example, AS on spine heads measure 135,310 nm2 and AS on dendritic shafts 119,272 nm2.',
 'Table 3, Alzheimer rows',inferred='Numbers from Table 3. The text states only the curvature result for AS and gives no sentence for the other values.',
 expected=t3('AD',[('AS on spine heads',135310,4762,1815,47,.05,.002),('SS on spine heads',50292,12137,1014,128,.06,.01),('AS on spine necks',61658,13211,1150,119,.05,.005),('SS on spine necks',55339,5533.9,1269,126.9,.11,.011),('AS on dendritic shafts',119272,3335,1638,32,.04,.001),('SS on dendritic shafts',78687,5885,1280,50,.06,.005)],0,0),criterion=R3)

# --- control v AD targets
nT='1396 control and 1153 AD AS'
add('fig7-ad-fewer-as-on-spine-heads','In AD patients significantly fewer AS target spine heads than in control cases (50.2% against 59.1%).',
 AT+', paragraph 7; Figure 7','For AS, in AD patients there were significantly less synapses targeting spine heads compared to control cases',
 statistics=[st('χ2 test, 2 × 2 contingency table',.001,n=nT)],
 expected=[pc('control AS on spine heads',59.1),pc('AD AS on spine heads',50.2)],
 criterion=f'Chi-square on group (control, AD) by spine head against all other targets, AS only, {YATES}. The omnibus 2 x 4 test is reported first, as the Methods say. Reproduced when p < 0.001 with a lower share in AD.')
add('fig7-ad-more-as-on-shafts','In AD patients significantly more AS target dendritic shafts than in control cases (49.1% against 40.4%).',
 AT+', paragraph 7; Figure 7','By contrast, we observed that significantly more synapses targeted dendritic shafts in AD patients',
 statistics=[st('χ2 test, 2 × 2 contingency table',.001,n=nT)],
 expected=[pc('control AS on dendritic shafts',40.4),pc('AD AS on dendritic shafts',49.1)],
 criterion=f'Chi-square on group by dendritic shaft (aspiny and spiny together, as the text and the Figure 7 legend put it) against spines, AS only, {YATES}. Reproduced when p < 0.001 with a higher share in AD. The tests for aspiny and for spiny shafts alone are shown as variants.')
add('fig7-spine-necks-no-difference','The proportion of AS targeting spine necks does not differ between AD patients and control cases.',
 AT+', paragraph 7; Figure 7','No differences were found regarding synapses targeting spine necks',
 statistics=[st('χ2 test, 2 × 2 contingency table',.7099,None,n=nT)],
 criterion="A claim of absence, judged on the paper's test, chi-square with Yates' correction (the form that gives the printed 0.7099 from the counts of Table 2) on group by spine neck against all other targets, AS only, at the level 0.01 the paper uses for chi-square. Reproduced when p > 0.01; the two percentages are reported.")
add('fig7-ss-targets-similar','The distribution of SS over postsynaptic targets shows no apparent difference between AD patients and control cases.',
 'Figure 7 legend; Table 2','Data from SS shows no apparent differences between groups',
 expected=[pc('control SS on spine heads',7.1),pc('AD SS on spine heads',8.8),pc('control SS on dendritic shafts',92),pc('AD SS on dendritic shafts',90.2)],
 criterion='The paper ran no test, as it judged the SS too few (AD, paragraph 7), so the claim is descriptive. Reproduced when the four percentages are within tolerance. The chi-square test the paper used for AS is shown for information and does not decide.')
add('sas-size-by-target-control-vs-ad','SAS area, perimeter and curvature do not differ between control and AD samples, in value or in frequency distribution.',
 AT+', paragraph 6; Figure 6','The analysis of SAS features to compare between control and AD samples showed no differences between groups (MW, p > 0.05). Likewise, frequency distribution analysis of SAS did not reveal significant differences',
 statistics=[st('Mann-Whitney U test',.05,'>',about='SAS features, control against AD'),st('Kolmogorov-Smirnov test',.01,'>',about='SAS frequency distributions, control against AD')],
 criterion="A claim of absence, judged on the paper's tests. Unpaired Mann-Whitney at 0.05 and Kolmogorov-Smirnov at 0.01, for area, perimeter and curvature. Two-sided, as the paper states no direction (its sidedness is not given). Two details are open. Synapses compared, readings (a) AS of each target of Figure 6 and Table 3 (spine heads, necks, dendritic shafts) separately, (b) all AS with an identified target together. Unit, readings (i) the synapse, which the frequency distributions of Figure 6 imply for the KS test, (ii) the mean of each case, for the MW test only. Reproduced when no test finds a difference under any reading, not reproduced when one does under all; when readings disagree the adopted one is an assumption. Group means are reported.")
add('ad-interindividual-variability','Among AD patients the share of AS on spine heads varies widely. IF6, VK11 and IF1 are similar to control cases, and VK22, with the highest Braak/CERAD stage (V/C), has the lowest share.',
 'Discussion, Synaptic targets in AD, paragraph 3; Extended Data Table 2-1','it is important to note that there was a high interindividual variability (Extended Data Table 2-1 ). Two AD patients (IF6, VK11) ... showed values of synapses targeting spine heads similar to control cases. By contrast, one AD patient (VK22) classified with the highest Braak/CERAD stage (V/C) presented the lowest number of synapses targeting spine heads ... one AD patient (IF1), classified as Braak/CERAD stage IV/B, showed values of synapses targeting spine heads similar to control cases',
 expected=[pc(f'{c} AS on spine heads',v) for c,v in(('IF1',59.9),('IF2',45.7),('IF6',56.8),('VK11',46.9),('VK22',25.8))],
 criterion='For each case, AS with an identified target pooled over its stacks, as in Table 2-1. The paper gives no measure of similarity. Reproduced when the five percentages are within tolerance and VK22 is the lowest of all ten cases. "Number" is read as (a) the percentage or (b) the count; VK22 is lowest in both in Table 2-1.')

# --- cross species
add('table6-cross-species-pattern','In the human TEC, as in monkey striate, cat visual and rat somatosensory cortex, AS on spines are the most frequent, followed by AS on dendritic shafts, SS on dendritic shafts and SS on spines. The human TEC has the largest share of AS on shafts and the smallest of SS on spines.',
 'Discussion, Synaptic targets in control cases, paragraph 2; Table 6','there is a general pattern in all cortical areas and species: AS located on spines predominate, followed by AS located on dendritic shafts, SS located on dendritic shafts, and, finally, SS located on spines ... the proportions of AS on shafts and SS on spines were largest and lowest, respectively, in the human TEC',
 expected=[pc('human TEC AS on spines',55.2),pc('human TEC AS on dendritic shafts',37.4),pc('human TEC SS on dendritic shafts',6.7),pc('human TEC SS on spines',.61)],
 criterion='Human percentages are of all control synapses with an identified target, spines being heads and necks together (Table 6). The other species come from published tables, as Table 6 prints them (AS on spines, AS on shafts, SS on shafts, SS on spines): monkey layer II-III 54.9, 27.7, 11.4, 6.0 and all layers 53.0, 30.0, 11.9, 5.1 (Beaulieu et al., 1992); cat layer II 71.2, 13.3, 10.8, 4.7 and all layers 66.4, 17.6, 10.6, 5.3 (Beaulieu and Colonnier, 1985); rat all layers 73.0, 12.9, 9.3, 4.8 (Micheva and Beaulieu, 1996). Reproduced when the human values are within tolerance, follow the order stated, and are the largest for AS on shafts and the smallest for SS on spines. The sentence that the TEC had the lowest AS on spines disagrees with Table 6 and is not part of the claim.',
 data='with_inputs')

# --- shapes
L=('macular','perforated','horseshoe-shaped','fragmented')
def shp(g,t,v,n): return [pc(f'{g} {t} {s}',x,0.05 if x==0 else None) for s,x in zip(L,v)]+[ex(f'{g} {t} reconstructed',n,u='synapses')]
add('table4-control-as-shapes','Most control AS are macular (83.8%), followed by perforated (11.8%), horseshoe-shaped (3.8%) and fragmented (0.6%).',
 CS+', paragraph 1; Table 4','In control cases, 2561 AS were identified and fully reconstructed in 3D. The majority of these were macular (83.8%), followed by perforated synapses (11.8%). Relatively few were horseshoe-shaped (3.8%), and much fewer still were fragmented synapses (0.6%',
 expected=shp('control','AS',(83.8,11.8,3.8,.6),2561),criterion=SH+' Reproduced when every expected value is within tolerance.')
add('table4-control-ss-shapes','Most control SS are macular (83.5%), followed by horseshoe-shaped (12.6%) and perforated (3.9%); none is fragmented.',
 CS+', paragraph 1; Table 4','The majority were macular-shaped (83.5%), followed by horseshoe-shaped (12.6%). The least frequent type was the perforated (3.9%) and no fragmented SS were found',
 expected=shp('control','SS',(83.5,3.9,12.6,0.0),127),criterion=SH+' Reproduced when every expected value is within tolerance (for fragmented, 0.0% as printed).')
add('table4-1-control-cases','In each control case most AS are macular (79.0 to 88.8%), and perforated AS are the second most frequent shape (7.4 to 15.6%).',
 'Extended Data Table 4-1',inferred='Read from the rows for AB1, AB2, IF10, M16 and M17 of Extended Data Table 4-1. No sentence states the values of single cases.',
 expected=[pc(f'{c} AS {s}',v) for c,m,p in(('AB1',79.3,13.9),('AB2',88.5,7.4),('IF10',84.3,13.3),('M16',88.8,7.8),('M17',79.0,15.6)) for s,v in(('macular',m),('perforated',p))],
 criterion='For each case, AS inside the counting frames pooled over its three stacks, as in Table 4-1. Reproduced when every expected value is within tolerance and perforated is the second most frequent shape in every case.')
add('fig1c-control-horseshoe-more-in-ss','In control cases horseshoe-shaped synapses are significantly more frequent among SS than among AS (86.0% of them are AS and 14% SS, against 95.3% and 4.7% of macular synapses).',
 CS+', paragraph 2; Figure 1C','in the case of horseshoe-shaped synapses, the proportion of AS was significantly lower (86.0% were AS and 14% SS ... indicating that the horseshoe-shaped synapses were more frequent among SS than AS',
 statistics=[st('χ2 test, 2 × 2 contingency table',.0001,n=nCs)],
 expected=[pc('AS share of control horseshoe-shaped synapses',86.0),pc('SS share of control horseshoe-shaped synapses',14)],
 criterion=f'Chi-square on synapse type by horseshoe-shaped against all other shapes, {YATES}. The 2 x 2 form is that of Table 2-3, which the paper says it used again for shape. The omnibus 2 x 4 test is reported first. Reproduced when p < 0.0001 with a higher share of horseshoe-shaped synapses among SS and both shares within tolerance; partially reproduced when the test and direction hold but a share does not.')
add('fig1c-control-type-share-by-shape','In control cases AS make up 95.3% of macular, 98.4% of perforated and 100% of fragmented synapses.',
 CS+', paragraph 2; Figure 1C','We found that 95.3% of macular synapses were AS and 4.7% were SS. This proportion was slightly different in perforated synapses (98.4% AS and 1.6% SS) ... Regarding the fragmented synapses, 100% were AS',
 expected=[pc('AS share of control macular synapses',95.3),pc('SS share of control macular synapses',4.7),pc('AS share of control perforated synapses',98.4),pc('SS share of control perforated synapses',1.6),pc('AS share of control fragmented synapses',100,0)],
 criterion='Shares of the pooled synapses of each shape (Table 4). The paper reports no test for these. Reproduced when every expected value is within tolerance and no fragmented synapse is SS.')
KS_="Kruskal-Wallis tests on the values of single AS, for area, perimeter and curvature, over the four shapes of Table 5 and Figure 8 (Methods, Statistical analysis). How macular was compared with each other shape is open. Readings: (a) Dunn's comparisons after the four-group test; (b) a KW test on macular and the other shape alone. Reproduced when, for all three measures, the four-group test has p < 0.0001, macular has the smallest mean, and macular differs from each other shape at p < 0.05 under both readings; partially reproduced when this holds for one or two measures. The paper states no level for pairs; 0.05 is the level it prints for Mann-Whitney tests. The expected means (shrinkage corrected; perimeter under the two readings of the opening comment) are reported beside the tests and do not decide."
def kws(a,g,src,q,rows,n):
    add(f'fig8-{a}-macular-as-smaller',f'In {g} the mean SAS area, perimeter and curvature of macular AS are all significantly smaller than those of perforated, horseshoe-shaped and fragmented AS.',src,q,
     statistics=[st('Kruskal-Wallis test',.0001,n=n)],expected=t3(a if a=='control' else 'AD',rows,0,0),criterion=KS_)
kws('control','control cases',CS+', paragraph 3; Table 5; Figure 8','In the case of the AS, the mean SAS area, perimeter and curvature ratio of macular synapses were all significantly smaller than in perforated, horseshoe-shaped and fragmented synapses',
 [('macular AS',88272,1283,1352,11,.04,.001),('perforated AS',264960,6606,2914,58,.07,.003),('horseshoe-shaped AS',262251,13757,3725,163,.09,.007),('fragmented AS',360245,34068,3735,435,.14,.025)],'2145 macular, 302 perforated, 98 horseshoe-shaped and 16 fragmented AS (Table 4)')
SSc='The paper ran no test, as the SS were too few. Judged on means over synapses for area and perimeter, the measures of size; the text does not say whether curvature is meant, so it is reported and does not decide. Reproduced when the macular mean is below the perforated and the horseshoe-shaped means for both measures; partially reproduced when it holds for one measure. The expected means (shrinkage corrected; perimeter under the two readings of the opening comment) are reported beside it.'
def ssm(a,g,src,q,rows): add(f'table5-{a}-macular-ss-smaller',f'In {g} macular SS tend to be smaller than perforated and horseshoe-shaped SS, as for AS; the paper did not test this.',src,q,expected=t3(a if a=='control' else 'AD',rows,0,0),criterion=SSc)
ssm('control','control cases',CS+', paragraph 3; Table 5','Although we observed the same tendency in the case of SS (smaller macular synapses than perforated and horseshoe-shaped synapses), only five perforated synapses and 16 horseshoe-shaped ones were found, and therefore, statistical analysis was not applied',
 [('macular SS',70960,3764,1306,40,.05,.005),('perforated SS',108320,22066,2080,279,.07,.016),('horseshoe-shaped SS',88466,13204,1876,153,.06,.011)])
add('table4-ad-as-shapes','Most AD AS are macular (81.4%), followed by perforated (11.5%), horseshoe-shaped (5.3%) and fragmented (1.8%).',
 AS+', paragraph 1; Table 4','The majority of these synapses were macular-shaped (81.4%), followed by perforated synapses (11.5%), horseshoe-shaped (5.3%), and only 1.8% were fragmented synapses',
 expected=shp('AD','AS',(81.4,11.5,5.3,1.8),1915),criterion=SH+' Reproduced when every expected value is within tolerance.')
add('table4-ad-ss-shapes','Most AD SS are macular (92.5%), followed by perforated (6.7%) and horseshoe-shaped (0.8%); none is fragmented.',
 AS+', paragraph 1; Table 4','The majority were macular (92.5%), followed by perforated (6.7%). The least frequent type was the horseshoe-shaped (0.8%), and similar to the observations with control cases, fragmented SS were not found in AD patients',
 expected=shp('AD','SS',(92.5,6.7,.8,0.0),119),criterion=SH+' Reproduced when every expected value is within tolerance (for fragmented, 0.0% as printed).')
add('fig1d-ad-type-share-by-shape','In AD cases AS make up 93.4% of macular, 96.5% of perforated, 99.0% of horseshoe-shaped and 100% of fragmented synapses.',
 AS+', paragraph 2; Figure 1D','we found that 93.4% of macular synapses were AS and 6.6% were SS. This proportion was slightly different in perforated synapses (96.5% AS and 3.5% SS) and horseshoe-shaped synapses (99.0% AS and 1.0% SS). Regarding the fragmented synapses, 100% were AS',
 expected=[pc('AS share of AD macular synapses',93.4),pc('SS share of AD macular synapses',6.6),pc('AS share of AD perforated synapses',96.5),pc('SS share of AD perforated synapses',3.5),pc('AS share of AD horseshoe-shaped synapses',99.0),pc('SS share of AD horseshoe-shaped synapses',1.0),pc('AS share of AD fragmented synapses',100,0)],
 criterion='Shares of the pooled synapses of each shape (Table 4). The paper reports no test for these. Reproduced when every expected value is within tolerance and no fragmented synapse is SS.')
add('fig1b-ad-more-fragmented-as','Fragmented AS are significantly more frequent in AD patients than in control cases (1.8% against 0.6%).',
 AS+', paragraph 3; Figure 1B','For AS the results indicated that, in AD patients, fragmented synapses were more frequent than in control cases',
 statistics=[st('χ2 test, 2 × 2 contingency table',.001,n=nAS)],
 expected=[pc('control AS fragmented',.6),pc('AD AS fragmented',1.8)],
 criterion=f'Chi-square on group by fragmented against all other shapes, AS only, {YATES}. The omnibus 2 x 4 test is reported first. Reproduced when p < 0.001 with a higher share in AD.')
add('fig1b-other-shapes-not-different','The proportions of macular, perforated and horseshoe-shaped AS do not differ significantly between AD patients and control cases, though horseshoe-shaped are slightly more and macular slightly less frequent in AD.',
 AS+', paragraph 3; Figure 1B','This difference was not significant regarding macular, perforated and horseshoe synapses ... but we observed a slightly higher number in horseshoe synapses ... and slightly fewer number in macular synapses',
 statistics=[st('χ2 test, 2 × 2 contingency tables',.01,'>',about='macular, perforated and horseshoe-shaped AS, control against AD',n=nAS),st('χ2 test, 2 × 2 contingency table',.024,None,about='horseshoe-shaped AS, control against AD',n=nAS),st('χ2 test, 2 × 2 contingency table',.039,None,about='macular AS, control against AD',n=nAS)],
 criterion="A claim of absence, judged on the paper's test and level. Chi-square with Yates' correction (the form that gives the printed 0.024 and 0.039 from the counts of Table 4) on group by each shape against all others, AS only, at 0.01. Reproduced when p > 0.01 for all three shapes, with the share of horseshoe-shaped AS higher and of macular AS lower in AD; partially reproduced when the tests hold but a direction does not. At 0.05 two of the three would be significant; this is reported.")
kws('ad','AD cases',AS+', paragraph 4; Table 5; Figure 8','In the case of the AS, the mean SAS area, perimeter and curvature of macular synapses were, as occurred in control cases, significantly smaller than in perforated, horseshoe-shaped and fragmented synapses',
 [('macular AS',91162,1689,1367,14,.04,.001),('perforated AS',259540,7942,2879,73,.07,.003),('horseshoe-shaped AS',237778,9524,3568,127,.08,.006),('fragmented AS',303922,21783,2985,210,.13,.014)],'1558 macular, 221 perforated, 101 horseshoe-shaped and 35 fragmented AS (Table 4)')
ssm('ad','AD cases',AS+', paragraph 4; Table 5','Although we observed the same tendency in the case of SS (smaller macular synapses than perforated and horseshoe-shaped synapses), the number of these synapses was not sufficient to perform a robust statistical analysis',
 [('macular SS',59436,3156,1224,42,.06,.005),('perforated SS',123147,14857,1776,129,.03,.006),('horseshoe-shaped SS',115312,11531.2,2431,243.1,.07,.007)])
add('fig8-as-size-control-vs-ad','The SAS area, perimeter and curvature of AS do not differ between control cases and AD patients, in value or in frequency distribution.',
 AS+', paragraph 4; Table 5; Figure 8','SAS features of AS such as the area, perimeter and the curvature were compared between the two groups, with no significant differences observed between control cases and AD patients (MW, p > 0.05). Likewise, frequency distribution analysis did not reveal significant differences',
 statistics=[st('Mann-Whitney U test',.05,'>',about='SAS area, perimeter and curvature of AS, control against AD'),st('Kolmogorov-Smirnov test',.01,'>',about='SAS frequency distributions of AS, control against AD')],
 criterion="A claim of absence, judged on the paper's tests. Unpaired Mann-Whitney at 0.05 and Kolmogorov-Smirnov at 0.01, for area, perimeter and curvature of AS. Two-sided, as the paper states no direction (its sidedness is not given). Two details are open. Synapses compared, readings (a) all AS together, as the sentence puts it, (b) the AS of each shape of Figure 8 and Table 5 separately. Unit, readings (i) the synapse, which the frequency distributions of Figure 8 imply for the KS test, (ii) the mean of each case, for the MW test only. Reproduced when no test finds a difference under any reading, not reproduced when one does under all; when readings disagree the adopted one is an assumption. Group means are reported.")
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
body=yaml.dump(dict(schema_version=2,paper='doi:10.1523/eneuro.0140-19.2019',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=98)
open('claims/dominguez-alvaro-2019.yaml','w').write(HEAD+body)
import collections
print(len(C),*[(k,sum(k in c for c in C)) for k in('quote','inferred','statistics','expected','criterion')])
for c in C:
    t=' '.join([c['statement'],c['source'],c.get('criterion',''),c.get('inferred','')])
    if '—' in t or '–' in t or 'rather' in t.lower().split(): print('STYLE',c['id'])
E
head -c 0 claims/dominguez-alvaro-2019.yaml 2>/dev/null; python3 $TMPDIR/w/gen.py && python3 tools/claims_check.py claims/dominguez-alvaro-2019.yaml paper/10.1523-eneuro.0140-19.2019.txt; grep -n "^dataset" claims/*.yaml | wc -l; grep -c "" claims/dominguez-alvaro-2019.yaml; sed -n 80,150p claims/dominguez-alvaro-2019.yaml; grep -niE "rather|—" claims/dominguez-alvaro-2019.yaml; git status --short; cat papers/datasets/dominguez-alvaro-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The draft passes the quote checker. One thing to fix: the Table 5 means are attached to test claims that don't judge them. I'm moving them into their own claims, the way Table 3 is handled.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('gen.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r(" The expected means (shrinkage corrected; perimeter under the two readings of the opening comment) are reported beside the tests and do not decide.\""," The means themselves are judged in the Table 5 claims.\"")
r(" The expected means (shrinkage corrected; perimeter under the two readings of the opening comment) are reported beside it.'"," The means themselves are judged in the Table 5 claims.'")
r("n=n)],expected=t3(a if a=='control' else 'AD',rows,0,0),criterion=KS_)","n=n)],criterion=KS_); T5.setdefault(a,[]).extend(rows)")
r("src,q,expected=t3(a if a=='control' else 'AD',rows,0,0),criterion=SSc)","src,q,criterion=SSc); T5.setdefault(a,[]).extend(rows); t5(a)")
r("def kws(","""T5={}
def t5(a):
    g,row,x=('control','control','88,272 nm2 for macular and 264,960 nm2 for perforated AS') if a=='control' else ('AD','Alzheimer','91,162 nm2 for macular and 259,540 nm2 for perforated AS')
    add(f'table5-{a}-sas-by-shape',f'Mean area, perimeter and curvature of the SAS of {g} AS and SS of each shape are those of Table 5; for example, the area is {x}.',f'Table 5, {row} rows',
     inferred='Numbers from Table 5. The text states only which shapes are smaller and gives no sentence for the values.',expected=t3(g,T5[a],0,0),criterion=R3)
def kws(""")
r("The expected means are reported beside the test.","The two means are also to be within tolerance of the expected values; if they are not, the claim is at most partially reproduced.")
open('gen.py','w').write(s)
E
cd - >/dev/null; python3 $TMPDIR/w/gen.py && python3 tools/claims_check.py claims/dominguez-alvaro-2019.yaml paper/10.1523-eneuro.0140-19.2019.txt; grep -n -A12 "id: table5" claims/dominguez-alvaro-2019.yaml; grep -niE "rather|—" claims/dominguez-alvaro-2019.yaml; rm -r $TMPDIR/w
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/dominguez-alvaro-2019.yaml` with 42 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Main text:** the PubMed Central version (PMC6620390), with Methods, legends and Tables 1 to 6.
- **Supplement:** all four extended data tables (2-1, 2-2, 2-3, 4-1).
- **Not seen:** no PDF was supplied, so I read the figure legends but not the figures. I did not see Movie 1.
- **Code:** the paper links no analysis code, only the EspINA, Prism and SPSS software, so I read none.

**Claims**

| | Count |
|---|---|
| Total | 42 |
| With a quote | 36 |
| Marked `inferred` (values given only in tables) | 6 |
| With statistics | 17 (23 values) |
| With expected values | 34 |
| With a criterion | 42 |

The EBRAINS description names only the five control cases. The Alzheimer's (AD) and control-against-AD claims are included, but the dataset may not be able to test them. The cross-species claim (Table 6) also needs published values from other papers, so it is `with_inputs`.

**Settled from the paper's own numbers**
- **Chi-square correction:** the Methods don't mention one. The printed P values 0.7099, 0.024 and 0.039 match the 2 x 2 tests only with Yates' correction. The 2 x 4 statistic, 117.06, matches without it.
- **Chi-square significance level:** 0.01, because the paper calls 0.024 and 0.039 not significant.

**Left open, with the readings named**
- **Kruskal-Wallis comparisons between two categories:** either all categories followed by Dunn's test, or the two categories alone. The paper does not name Dunn's test.
- **Shrinkage correction of the perimeter:** either divided by sqrt(0.933), or uncorrected.
- **Single and multiple synapses per spine head (Figure 5):** percentages either of synapses or of spine heads. The printed values fit synapses.
- **Synapse size, control against AD:** either all asymmetric synapses together or split by category, and for the Mann-Whitney test either per synapse or per case. The paper doesn't say whether the tests are two-sided, so I used two-sided.
- **Symmetric synapses' preference for shafts in AD:** the single P value is either for all shafts together or for each kind. It does not fit aspiny shafts alone.
- **"SS on spines" in AD (Figure 4):** either spine heads alone, or heads and necks.
- **Curvature:** the paper gives no formula, so EspINA's value is used as it stands.
- **SEM in Tables 3 and 5:** the paper doesn't say what it is taken over. I read it as over synapses.

**Missing from the paper**
- Sample sizes for the means in Tables 3 and 5.
- A list of which synapses share a spine head, which the Figure 5 claims need.
- Any measure of "similar" for the comparison of individual AD cases with controls.

The file's opening comment also lists the paper's internal slips, such as "14,5013" in Table 3 and a Discussion sentence that disagrees with Table 6.

## End of run

14 turns, 4 minutes, $1.47 at API prices, result: success.
