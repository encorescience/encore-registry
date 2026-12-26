# glassburn-2026 · claims · run 51771160414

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
ls -la . paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt; grep -rl "001510\|glassburn" --include=* . --exclude-dir=.git --exclude-dir=paper | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; head -c 1500 paper/*.txt; grep -rl "001510\|glassburn" . --exclude-dir=.git --exclude-dir=paper | head; ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/glassburn-2026.yaml papers/match/001510.yaml; grep -n -B2 -A12 '"001510"' targets/dandisets.json | head -40; pdfinfo paper/*.pdf; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt; head -150 $TMPDIR/supp.txt; grep -n "^## \|^### " paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1113-jp291809.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,900p paper/10.1113-jp291809.txt | grep -v '^$' | awk 'length<200{printf "%s | ",$0;next}{print "\n" $0 "\n"}' | sed 's/^ *//'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 900,1368p paper/10.1113-jp291809.txt | grep -v '^$' | cut -c1-150 | head -20; grep -niE "github|gitlab|zenodo|osf\.io|figshare" paper/*.txt | cut -c1-300; python3 -c "import pypdf" ; python3 -c "import fitz"; sed -n 1,60p tools/claims_check.py; ls docs; grep -n "data: elsewhere\|where:" -r claims | head -5; ls claims | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1113-jp291809.supp.pdf",
 "pages": "1-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 930,1368p paper/10.1113-jp291809.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -250; sed -n 60,200p tools/claims_check.py; tail -40 claims/okubo-2015.yaml; curl -s -m 60 https://api.dandiarchive.org/api/dandisets/001510/versions/0.260915.2135/ | python3 -c "
import json,sys
d=json.load(sys.stdin); d.pop('assetsSummary',None)
print(json.dumps({k:d.get(k) for k in ['name','description','relatedResource','license','keywords','about','protocol','acknowledgement','studyTarget']},indent=1))"
```

Result: the fetched text is not kept.

**Agent**

The full text, Methods and appendix tables are all here. The supplement is only the peer review history, which I'm reading now for method details.

**Agent calls Bash**

```bash
sed -n 1010,1200p paper/10.1113-jp291809.txt | grep -v '^$' | cut -c1-700
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1201,1368p paper/10.1113-jp291809.txt | grep -v '^$' | cut -c1-900; sed -n 250,420p schemas/claims.schema.json; ls -t claims | head -3; head -60 claims/okubo-2015.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import math
def chi(a,n,b,m,y=0):
    c,d=n-a,m-b;N=n+m
    x=N*(max(abs(a*d-b*c)-y*N/2,0))**2/((a+b)*(c+d)*n*m)
    return round(x,3),round(math.erfc(math.sqrt(x/2)),4)
def fis(a,n,b,m):
    k=a+b;C=math.comb;T=C(n+m,k);p=lambda i:C(n,i)*C(m,k-i)/T
    o=p(a);return round(sum(p(i) for i in range(max(0,k-m),min(n,k)+1) if p(i)<=o*(1+1e-9)),4)
for nm,t in dict(hi=(13,71,9,113),bw=(5,17,17,167),reb=(12,91,10,92),tacreb=(8,22,11,16),tacrebresp=(5,19,2,19),tac=(4,22,3,16),d=(2,14,3,15),v=(6,22,2,20),tacbw=(1,22,1,16),dv=(2,36,5,35)).items():
    print(nm,"chi2",chi(*t),"yates",chi(*t,1),"fisher",fis(*t))
# Fig 2: group means per ROI (Table A2) against SumSq (Table A1), 16 mice x 10 ROIs
def ss(sv,sd,nv,nd): return [round(160*((a)/4)**2) for a in (sv+sd-nv-nd, sv+nv-sd-nd, sv-nv-sd+nd)]
print("automated",ss(79.0,26.0,5.9,9.7),"manual NOS",ss(79.0,26.0,26.0,33.1),"paper 80058 24182 32291")
print("SST per-mouse total",(4*146.6+2*19.6+4*41.2+4*38.8+2*2.1+4*25.3)/2,248.8+276.5)
print("NOS manual total",(4*47.7+2*4.9+4*32.6+4*40.1+2*18+4*15.9)/2,128.6+166.9)
print("cells",22+16+13+17+11+71+113,"mice",7+2+14+27+4+6,"bw",1+1+0+1+0+17)
try:
    from scipy.stats import studentized_range as q
    for d in (16.3,20.1,3.8,53): print("tukey groups",d,round(q.sf(d/math.sqrt(1045.4/40),4,10),4))
    s=math.sqrt((10.7**2+1.4**2+9**2)/3)
    for d in (13.5,36.7,23.2): print("one-way SST dHi",d,round(q.sf(d/s,3,9),4))
except Exception as e: print(e)
E
python3 $TMPDIR/c.py; grep -n "dataset:\|^paper\|^schema" claims/zhong-2026.yaml claims/zynudheen-2026.yaml claims/zhu-2023.yaml
```

```
hi chi2 (4.433, 0.0353) yates (3.505, 0.0612) fisher 0.0597
bw chi2 (5.421, 0.0199) yates (3.748, 0.0529) fisher 0.036
reb chi2 (0.232, 0.6299) yates (0.065, 0.799) fisher 0.6565
tacreb chi2 (3.886, 0.0487) yates (2.699, 0.1004) fisher 0.0991
tacrebresp chi2 (1.576, 0.2093) yates (0.7, 0.4026) fisher 0.4048
tac chi2 (0.002, 0.9644) yates (0.0, 1.0) fisher 1.0
d chi2 (0.166, 0.6839) yates (0.0, 1.0) fisher 1.0
v chi2 (2.027, 0.1545) yates (1.062, 0.3029) fisher 0.2431
tacbw chi2 (0.054, 0.8163) yates (0.0, 1.0) fisher 1.0
dv chi2 (1.522, 0.2173) yates (0.698, 0.4034) fisher 0.2603
automated [79924, 24206, 32262] manual NOS [21068, 21068, 36120] paper 80058 24182 32291
SST per-mouse total 525.5000000000001 525.3
NOS manual total 295.5 295.5
cells 263 mice 60 bw 20
No module named 'scipy'
claims/zhong-2026.yaml:48:schema_version: 2
claims/zhong-2026.yaml:49:paper: doi:10.7554/elife.109538
claims/zynudheen-2026.yaml:49:schema_version: 2
claims/zynudheen-2026.yaml:50:dataset:
claims/zynudheen-2026.yaml:53:paper: doi:10.3389/fphys.2026.1898182
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
H = '''# Claims for Glassburn, Havener, Stangler, Marron Fernandez de Velasco & Krook-Magnuson (2026),
# "Hippocampal long-range GABAergic neurons target hippocampal-projecting cells of the
# supramammillary area", The Journal of Physiology, doi:10.1113/jp291809, tested on DANDI:001510
# ("Whole-Cell Patch-Clamp and Fluorescence Imaging of SuM Neurons in Mouse Brain Slices").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record (paper/10.1113-jp291809.txt, JATS XML of PMC13577689): main text,
# figure legends, Materials and methods, and the appendix (Tables A1 and A2, legends of Figures A1
# to A5). The only supplement is the peer review history, read in the same file; it adds no method.
# No PDF of the article was supplied, so the figures themselves were not seen: panels were read from
# their legends and the Results sentences that cite them.
#
# Code. The paper links none. It says that data and analysis are available on request and that the
# imaging files for the SypEGFP+ synapses and the slice electrophysiology are on DANDI 001510 (Data
# availability statement). It gives no dandiset version. Tests were run in MATLAB R2024b, traces
# measured in Clampfit 11.4, and puncta counted in a custom Nikon Elements pipeline that is not
# published.
#
# Data the paper describes. Adult mice of both sexes, older than P45.
# - Terminals (Figure 2). 16 mice, 4 per scheme: SST-Cre or NOS-Cre, injected in dorsal (dHi) or
#   ventral (vHi) hippocampus with one of two Cre-dependent SypEGFP viruses (phSyn1 or mDlx). Per
#   mouse one anterior (2.8 mm posterior to bregma) and one posterior (3.0 mm) SuM section, five ROIs
#   each: ipsilateral 1, 2, 6, 7; medial 3, 8; contralateral 4, 5, 9, 10. Confocal stacks, 60x,
#   0.1 um pixels, 20 um deep in 0.1 um steps.
# - Patch clamp, ChR2 across the hippocampus (Figure 3). 7 Tac1-Cre x tdTomato mice (22 Tac1+ and 16
#   Tac1- cells, 12 sections) and 2 PV-Cre mice (13 PV+ cells, 4 sections).
# - Patch clamp, ChR2 in dHi (14 mice) or vHi (27 mice), rg-mCherry in dHi or vHi (Figures 4, 5): 71
#   labelled cells (dHi to SuM->dHi 14, dHi to SuM->vHi 15, vHi to SuM->dHi 22, vHi to SuM->vHi 20)
#   and 113 non-fluorescent cells, 77 sections, 41 mice.
# - Patch clamp, firing only: 17 NOS+ cells (6 NOS-Cre mice) and 11 cells projecting to the medial
#   septum (4 mice).
# - Measured: resting potential at break-in; 500 ms current steps from -150 pA in steps of 25 or 5
#   pA, at rest and from about -60 mV; voltage clamp at -60 mV with pairs of 5 ms blue light pulses,
#   20 ms apart, every 10 s; gabazine (5 uM) in a subset. Series resistance above 30 MOhm excluded.
# - Fluorogold tracing, immunohistochemistry and intersectional tracing (Figures 1, A1, A3) are not
#   among the data the paper says it deposited. Their claims are listed with the default data.
#
# Counts that do not add up in the paper. It reports 290 patched cells from 65 mice, 22 of them
# burst-wave. The groups it names sum to 263 cells, 60 mice and 20 burst-wave cells; the other 27
# cells and 5 mice are not described. The burst-wave comparison has 184 cells (17 + 167), the
# rebound comparison 183 (91 + 92).
#
# Definitions used by the criteria. OPEN marks a detail that neither the paper nor any code fixes.
# - Response. Electrophysiology analysis, paragraph 1: light-evoked PSCs were "identified visually as
#   evoked responses with consistent onset latency after blue light pulses, repeatedly evoked on at
#   least five separate sweeps", at -60 mV. Inward and outward currents both count (Results,
#   Light-evoked inward and outward postsynaptic currents). OPEN: no amplitude threshold, latency
#   window or allowed jitter is given. Readings: (R1) the authors' own call for each cell, where the
#   dataset records it, since that call is the paper's method; (R2) a call made from the traces, an
#   evoked deflection of either sign after the light pulse on at least five sweeps at a consistent
#   latency, with the threshold and window stated as assumptions. R1 is the reading the paper best
#   supports.
# - Amplitude. Measured in averaged traces at -60 mV, absolute value, one value per responding cell;
#   "including failed release" averages all sweeps, "excluding failed release" only the sweeps with
#   an evoked current (Figure 3 legend; Electrophysiology analysis, paragraph 1). The paper does not
#   say which pulse; the first is taken, as the second serves the paired pulse ratio.
#   OPEN: how a sweep is called a failure. Readings: the authors' values where recorded; a sweep
#   with no deflection beyond the baseline noise at the cell's latency.
# - Paired pulse ratio. (A2 - A1) / (A2 + A1), amplitudes including failed release (Electrophysiology
#   analysis, paragraph 1), so depression is a value below 0.
# - Rebound firing. Action potentials "after release from a hyperpolarizing current step" (Results,
#   burst-wave section, paragraph 4). OPEN: which step and which baseline. Readings: (a) after any
#   hyperpolarizing step; (b) after the -100 pA step, the one the figures show; and, where recorded,
#   the authors' own call. Each on the recording from rest or from -60 mV.
# - Burst-wave firing. At the first positive current step evoking two or more action potentials, two
#   or more with a short interspike interval followed by an extended afterhyperpolarization
#   (Electrophysiology analysis, paragraph 1), identified by eye. OPEN: no interval or
#   afterhyperpolarization threshold. Readings: (B1) the authors' call where the dataset records it,
#   the reading the paper best supports; (B2) a call from the traces, its thresholds stated as
#   assumptions.
# - Proportions. Electrophysiology analysis, paragraph 2: Fisher's exact test when the count of
#   light-evoked PSCs is below 10, chi-square test when it is 10 or more. The printed counts give the
#   printed P values with a chi-square test without continuity correction (checked by the reader), so
#   that form is used. Threshold P < 0.05 (figure legends), two-sided.
# - MWU is the two-tailed Mann-Whitney U test (Electrophysiology analysis, paragraph 2).
# - Puncta. EGFP+ puncta in each 20 um stack, denoised, above a pixel threshold set per mouse and
#   constant across its ROIs, minimum diameter 0.10 um (Terminal quantification, paragraph 1). OPEN:
#   the denoising and the thresholds. Readings: the authors' counts per ROI where the dataset
#   records them, the reading the paper best supports; a recount from the stacks, its threshold rule
#   stated as an assumption. Automated counts are used for Figure 2D. For comparisons between SuM
#   regions the NOS-Cre counts are manual and the SST-Cre counts automated (Figure 2 legend; Terminal
#   quantification, paragraph 1).
# - Puncta ANOVA. Repeated-measures, mixed-effects ANOVA; between subjects sex, virus, mouse line,
#   injection location, and line by location; within subjects anterior against posterior and
#   ipsilateral, medial, contralateral (Terminal quantification, paragraph 2; Table A1; error df 10
#   and 20). OPEN: how the ten ROIs enter the within-subjects design. Readings: (a) the ten ROIs as
#   repeated measures, each labelled by its two factors; (b) ROIs averaged within the six cells of
#   the two factors. The between-subjects sums of squares of Table A1 follow from the group means of
#   Table A2 with ten automated values per mouse (reader's arithmetic, 79,924, 24,206 and 32,262
#   against the printed 80,058, 24,182 and 32,291), which supports (a) and the automated counts there.
#   OPEN: which NOS-Cre counts, manual or automated, enter the within-subjects rows. Both are readings.
# - Post hoc. Tukey-Kramer tests (Table A2). OPEN: the model they are taken from. Readings: (a)
#   comparisons of the fitted repeated-measures model's marginal means, by group; (b) Tukey-Kramer
#   after a one-way ANOVA on the per-mouse values of the group. Reading (a) is the one the
#   paper best supports, as Terminal quantification names post hoc testing with its ANOVA.
# - Tolerances. For a mean the paper gives with its SEM, the SEM; otherwise 10% of the value.
# - Claims of absence are judged on the paper's test alone; the values it reports are given in the
#   criterion for comparison and do not decide the outcome.
'''
C=[]
def c(id,st,src,quote=None,stats=None,exp=None,crit=None,dep=None,inf=None):
    d=dict(id=id,statement=st,source=src)
    if quote: d['quote']=quote
    if inf: d['inferred']=inf
    if stats: d['statistics']=stats
    if dep: d['depends_on']=dep
    if exp: d['expected']=exp
    if crit: d['criterion']=crit
    C.append(d)
def s(p,test,about=None,stat=None,n=None,rel=None,corr=None):
    d={}
    if about:d['about']=about
    d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
def pc(q,v): return e(q,v,round(v*.1,2),'%')
R1="Results, Inhibitory neurons from across hippocampal subregions project to the SuM, paragraph "
R2="Results, Dorsal and ventral hippocampal SST+ and NOS+ cells project to the SuM, paragraph "
R3="Results, Hippocampal inhibitory neurons target neurochemically diverse SuM cells, paragraph "
R4="Results, Hippocampal inhibitory neurons preferentially target SuM neurons which project back to the hippocampus, paragraph "
R5="Results, Light-evoked inward and outward postsynaptic currents show similar properties, paragraph 1"
R6="Results, Hippocampal inhibitory neurons preferentially target burst-wave firing neurons of the SuM, paragraph "
TK="Tukey-Kramer post hoc"; RM="repeated measures, mixed-effects ANOVA"
FI="Fisher's exact test"; CH="chi-square test"; MW="Mann-Whitney U test, two-tailed"
FG="Fluorogold-positive (FG+) cells counted in every fourth 50 um section, 14 sections per mouse, and assigned to subregion, layer and AP location with the Franklin and Paxinos atlas (Methods, Counting hippocampal cells projecting to the SuM). "

c('fig1b-fg-cells-all-subregions',"Hippocampal cells projecting to the SuM, labelled retrogradely with Fluorogold, are found in CA1, CA2, CA3 and the hilus of the dentate gyrus.",R1+"1; Figure 1A, 1B",
 "Instead we identified FG + neurons across CA1, CA2, CA3 and the DG hilus ( n = 5 mice)",
 crit=FG+"Reproduced when FG+ cells are present in all four subregions, pooled over the 5 mice; the count per mouse is reported.")
c('fig1a-fg-cells-stratum-oriens',"The hippocampal cells projecting to the SuM are especially numerous in the stratum oriens.",R1+"1; Figure 1A",
 "Hi→SuM neurons were especially numerous in the stratum oriens",
 crit=FG+"The paper gives no counts or test by layer. Reproduced when the stratum oriens holds more FG+ cells than any other layer, pooled over mice and subregions.")
c('fig1c-fg-cells-increase-posterior',"The projecting cells are spread along the anterior-posterior axis of the hippocampus, with more of them in more posterior sections.",R1+"1; Figure 1C",
 "FG + cells were distributed across the AP axis of the hippocampus, with increasing numbers found in more posterior sections",
 crit=FG+"Each point is the count in two sections at their average AP distance from bregma (Methods, same section, paragraph 2). The paper reports no test. Reproduced when the count, averaged over mice, is higher in the posterior half of the sampled range than in the anterior half and rises with posterior distance (positive rank correlation).")
c('fig1d-sst-positive-fraction',"A substantial percentage of the hippocampal cells projecting to the SuM are SST immunopositive in every subregion, from about 31% in CA3 to 57% in the dentate gyrus.",R1+"2; Figure 1D, 1E",
 "Across all hippocampal subregions, a substantial percentage of FG + Hi→SuM cells were SST immunopositive (CA1: 32.4 ± 6.5% [SD: 14.6%]; CA2: 47.3 ± 14% [SD: 31.3%]; CA3: 31.4 ± 4.2% [SD: 9.5%]; DG: 57.1 ± 3.9% [SD: 8.7%]; n = 5 mice",
 exp=[e('SST+ share of FG+ cells, '+a,v,t,'%') for a,v,t in (('CA1',32.4,6.5),('CA2',47.3,14.0),('CA3',31.4,4.2),('DG',57.1,3.9))],
 crit="Percentage of FG+ cells that are SST immunopositive, per mouse and subregion, then the mean over 5 mice (Figure 1 legend, bars are the mean across animals). Tolerances are the paper's SEM.")
c('fig1d-m2r-pv-vip-rare',"Almost none of the hippocampal cells projecting to the SuM are immunopositive for M2R or PV, and none are for VIP.",R1+"2; Figure 1D, 1E",
 "In contrast, almost no FG + Hi→SuM cells were immunopositive for M2R ... or PV ... and no FG + Hi→SuM cells were immunopositive for VIP",
 exp=[e(m+'+ share of FG+ cells, '+a,v,t,'%') for m,l in (('M2R',(('CA1',1.5,1.5),('CA2',7.9,5.9),('CA3',8.2,4.0),('DG',0.0,0.0))),('PV',(('CA1',7.4,4.1),('CA2',5.6,5.6),('CA3',6.6,1.8),('DG',0.0,0.0))),('VIP',(('all subregions',0.0,0.0),))) for a,v,t in l],
 crit="As fig1d-sst-positive-fraction, for M2R (4 mice), PV (3 mice) and VIP (3 mice). Tolerances are the paper's SEM.")
c('fig1f-inhibitory-fibres-lateral',"Inhibitory fibres from the hippocampus (mDlx-GFP) innervate the ipsilateral SuM densely, the contralateral SuM more sparsely and the medial SuM very sparsely.",R1+"3; Figure 1F",
 "we observed fibres densely innervating the ipsilateral SuM, more sparsely innervating the contralateral SuM, and showing very sparse innervation of the medial SuM",
 crit="Shown by example images of mice with AAV9-mDlx-GFP at several hippocampal sites, with no measure or test in the paper. Reproduced when GFP fibre density in SuM sections is ordered ipsilateral, contralateral, medial. The density measure is open and would be an assumption.")
c('fig2d-sst-more-than-nos',"Hippocampal SST+ cells innervate the SuM more than NOS+ cells do, as counted by SypEGFP+ puncta.",R2+"2; Figure 2D; Table A1",
 "Overall there was significantly greater innervation of the SuM by hippocampal SST + neurons, reflected as a greater number of SypEGFP+ puncta",
 [s(.001,RM,'main effect of cell type, SST+ against NOS+','F(1,10) = 76.58','8 SST-Cre and 8 NOS-Cre mice','<')],
 crit="Automated puncta counts per ROI, ten ROIs per mouse, 16 mice (Figure 2D legend; Methods, Terminal quantification). The puncta ANOVA of the header, under its readings of the within-subjects design. Reproduced when the main effect of mouse line has P < 0.05 and the SST-Cre mean is higher.")
c('fig2d-ventral-sst-densest',"Innervation of the SuM is stronger from ventral than dorsal hippocampus, and this depends on cell type, so that ventral SST+ cells give the densest innervation of the four schemes.",R2+"2; Figure 2D; Tables A1 and A2",
 "SST + vHi inhibitory projections showed the densest innervation of the SuM relative to all other schemes",
 [s(.001,RM,'main effect of region, dHi against vHi','F(1,10) = 23.13','8 dHi and 8 vHi mice','<'),
  s(.001,RM,'interaction of cell type and region','F(1,10) = 30.89','16 mice','<'),
  s(.001,TK,'SST+ vHi against each of the other three schemes',None,'4 mice per scheme','<','Tukey-Kramer')],
 [e('puncta per ROI, '+a,v,t,'puncta') for a,v,t in (('SST+ vHi',79.0,5.7),('SST+ dHi',26.0,7.1),('NOS+ dHi',9.7,2.5),('NOS+ vHi',5.9,1.6))],
 "Counts and ANOVA as in fig2d-sst-more-than-nos; each mouse's mean over its ten ROIs, then the mean over the 4 mice of a scheme (Figure 2D legend; Table A2). Tolerances are the paper's SEM. Reproduced when the four means are within tolerance, the region effect and the interaction have P < 0.05, and SST+ vHi exceeds each other scheme by Tukey-Kramer at P < 0.05 under the header's post hoc readings. Partially reproduced when SST+ vHi is highest and the interaction holds but a mean or a post hoc test fails.")
c('fig2-no-sex-effect',"Sex has no significant effect on hippocampal innervation of the SuM.",R2+"2; Table A1",
 "There was no significant effect of sex on SuM innervation",
 [s(.637,RM,'main effect of sex','F(1,10) = 0.24','8 female and 8 male mice')],
 crit="A claim of absence. The puncta ANOVA of the header on the automated counts. Reproduced when the main effect of sex has P of 0.05 or more.")
c('fig2g-anterior-posterior-similar',"Hippocampal innervation does not differ between anterior and posterior SuM, overall or for SST+ or NOS+ cells taken alone.",R2+"4; Figure 2G; Tables A1 and A2",
 "Overall we found no significant difference in hippocampal innervation of anterior vs . posterior SuM",
 [s(.607,RM,'main effect, anterior against posterior','F(1,10) = 0.28','16 mice'),
  s(.680,TK,'SST+, anterior against posterior',n='8 mice'),s(.571,TK,'NOS+, anterior against posterior',n='8 mice')],
 crit="A claim of absence. Puncta summed over the five ROIs of the anterior and of the posterior section per mouse for Figure 2G and the post hoc tests, NOS-Cre counts manual (Figure 2 legend; Terminal quantification). The puncta ANOVA and Tukey-Kramer tests of the header. Reproduced when none of the three has P < 0.05. Values for comparison, from Table A2, are 248.8 and 276.5 puncta for SST+ and 128.6 and 166.9 for NOS+, anterior and posterior.")
c('fig2hi-mediolateral-effect',"Hippocampal innervation differs across the ipsilateral, medial and contralateral SuM.",R2+"4; Figure 2H, 2I; Table A1",
 "In contrast we did find significant differences in hippocampal innervation across medial–lateral subregions of the SuM",
 [s(.001,RM,'main effect of ipsilateral, medial and contralateral SuM','F(2,20) = 92.32','16 mice; 4 ipsilateral, 2 medial and 4 contralateral ROIs per mouse','<')],
 crit="The puncta ANOVA of the header, with its readings for the within-subjects design and for the NOS-Cre counts. Reproduced when the main effect of the mediolateral factor has P < 0.05.")
HI="Average puncta per ROI in the ipsilateral (1, 2, 6, 7), medial (3, 8) and contralateral (4, 5, 9, 10) ROIs of each mouse, then over mice (Figure 2 legend; Table A2). "
c('fig2h-dorsal-medial-sparse',"Dorsal hippocampal SST+ and NOS+ cells both innervate the medial SuM more sparsely than the ipsilateral or the contralateral SuM.",R2+"4; Figure 2E, 2H; Table A2",
 "Both dHi SST + and dHi NOS + cells showed sparser innervation of medial SuM relative to both ipsilateral and contralateral SuM",
 [s(p,TK,a,n='4 mice',corr='Tukey-Kramer') for a,p in (('SST+ dHi, ipsilateral against medial',.0149),('SST+ dHi, contralateral against medial',.0438),('NOS+ dHi, ipsilateral against medial',.00543),('NOS+ dHi, contralateral against medial',.0164))],
 [e('puncta per ROI, '+a,v,t,'puncta') for a,v,t in (('SST+ dHi, ipsilateral',38.8,10.7),('SST+ dHi, medial',2.1,1.4),('SST+ dHi, contralateral',25.3,9.0),('NOS+ dHi, ipsilateral',47.7,14.3),('NOS+ dHi, medial',4.9,3.3),('NOS+ dHi, contralateral',32.6,6.9))],
 HI+"SST-Cre counts automated, NOS-Cre counts manual. Tolerances are the paper's SEM. Reproduced when the six means are within tolerance and the four Tukey-Kramer comparisons (readings in the header) have P < 0.05 with medial lower. Partially reproduced when medial is lowest for both cell types but a mean or a test fails.")
c('fig2h-dorsal-ipsi-contra-similar',"Dorsal hippocampal cells, SST+ or NOS+, innervate the ipsilateral and contralateral SuM to a similar degree.",R2+"4; Figure 2E, 2H; Table A2",
 "dorsal hippocampal projections, regardless of the cell type, showed similar innervation of ipsi- and contralateral SuM",
 [s(.574,TK,'SST+ dHi, ipsilateral against contralateral',n='4 mice'),s(.505,TK,'NOS+ dHi, ipsilateral against contralateral',n='4 mice')],
 crit="A claim of absence. "+HI+"Reproduced when neither Tukey-Kramer comparison (header) has P < 0.05. The means are those of fig2h-dorsal-medial-sparse.")
c('fig2i-ventral-sst-ipsilateral',"Ventral hippocampal SST+ cells preferentially innervate the ipsilateral SuM, over both the medial and the contralateral SuM.",R2+"4; Figure 2F, 2I; Table A2",
 "In contrast vHi SST + cells showed strong preferential innervation of ipsilateral SuM",
 [s(.001,TK,'SST+ vHi, ipsilateral against medial',None,'4 mice','<','Tukey-Kramer'),s(.001,TK,'SST+ vHi, ipsilateral against contralateral',None,'4 mice','<','Tukey-Kramer')],
 [e('puncta per ROI, SST+ vHi, '+a,v,t,'puncta') for a,v,t in (('ipsilateral',146.6,12.2),('medial',19.6,3.3),('contralateral',41.2,8.7))],
 HI+"Automated counts. Tolerances are the paper's SEM. Reproduced when the three means are within tolerance and both Tukey-Kramer comparisons (header) have P < 0.05 with ipsilateral higher. Partially reproduced when ipsilateral is highest but a mean or a test fails.")
c('tablea2-ventral-nos-no-region-preference',"Ventral hippocampal NOS+ cells show no significant difference in innervation between the ipsilateral, medial and contralateral SuM.","Table A2, NOS+ hippocampal cells, from ventral hippocampus; Figure 2F, 2I",
 inf="Read from the three non-significant comparisons in Table A2; no sentence of the Results states it.",
 stats=[s(p,TK,'NOS+ vHi, '+a,n='4 mice') for a,p in (('ipsilateral against contralateral',.199),('ipsilateral against medial',.151),('medial against contralateral',.968))],
 crit="A claim of absence. "+HI+"Manual counts. Reproduced when none of the three Tukey-Kramer comparisons (header) has P < 0.05. Values for comparison are 40.1, 18.0 and 15.9 puncta, ipsilateral, medial and contralateral.")
c('figa1e-sst-nos-overlap',"Among retrogradely labelled hippocampal cells projecting to the SuM, about half are SST+ only, about 16% NOS+ only and about a fifth both, so there are at least three neurochemical populations.",R2+"6; Figure A1C to A1E",
 "Overall the largest category of cells was solely SST immunopositive (25/51, 49.0% of all cells counted) and fewer were SST immunopositive and NOS + (10/51, 19.6% of all cells) or SST immunonegative and NOS + (8/51, 15.7% of all cells)",
 exp=[pc('FG+ cells that are '+a,v) for a,v in (('SST+ only',49.0),('SST+ and NOS+',19.6),('NOS+ only',15.7),('neither',15.7))],
 crit="51 FG+ cells pooled over 3 NOS-Cre mice, counted only where viral spread was adequate (Figure A1D, A1E legend; Methods, Counting hippocampal cells projecting to the SuM, paragraph 2).")
c('figa2c-tac1-negative-rebound',"Rebound firing is more common in Tac1- than in Tac1+ SuM cells.",R3+"1; Figure A2C",
 "Tac1 − cells more commonly displaying rebound firing (8/22, 36.4% of Tac1 + cells vs . 11/16, 68.8% of Tac1 − cells with rebound firing, χ 2 = 3.89, P = 0.0487",
 [s(.0487,CH,stat='chi-square = 3.89',n='22 Tac1+ and 16 Tac1- cells, 12 sections, 7 mice')],
 [pc('Tac1+ cells with rebound firing',36.4),pc('Tac1- cells with rebound firing',68.8)],
 "Rebound firing under the readings of the header, then the chi-square test of the header. Reproduced when both percentages are within tolerance and P < 0.05. Partially reproduced when the Tac1- share is higher but a percentage or the test fails.")
c('figa2e-tac1-rmp-similar',"Tac1+ and Tac1- SuM cells do not differ in resting membrane potential.","Figure A2E legend; "+R3+"1",
 "When comparing Tac1 + and Tac1 − neurons, there was no significant difference between populations (−61.8 ± 2.7 mV, n = 11 Tac1 + cells, vs . −62.6 ± 2.2 mV, n = 12 Tac1 − cells, P = 0.95, Mann–Whitney U test)",
 [s(.95,MW,n='11 Tac1+ and 12 Tac1- cells')],
 crit="A claim of absence. Resting potential at break-in, cells that fire at rest excluded (Figure A2E legend). Reproduced when the MWU has P of 0.05 or more. Means for comparison are -61.8 mV for Tac1+ and -62.6 mV for Tac1-.")
FR="Evoked firing rate at each current step (500 ms), from a baseline held at -60 mV; repeated-measures ANOVA with cell group between cells and current step within (Electrophysiology analysis, paragraph 2). The rate is taken as spikes over the 500 ms step, which the paper does not spell out. OPEN: the range of steps in the ANOVA. Readings: all steps shared by every cell; the positive steps only. "
c('figa2h-tac1-evoked-rate-similar',"Tac1+ and Tac1- SuM cells do not differ in their evoked firing rate across current steps.","Figure A2F to A2H legend; "+R3+"1",
 "There was no significant difference between the populations (repeated-measures ANOVA, F (1,27) = 1.23, P = 0.28)",
 [s(.28,'repeated-measures ANOVA',stat='F(1,27) = 1.23',n='15 Tac1+ and 14 Tac1- cells')],
 crit="A claim of absence. "+FR+"Reproduced when the group effect has P of 0.05 or more. The paper does not say how the 15 and 14 cells were chosen from 22 and 16; cells with recordings from -60 mV are taken.")
c('fig3j-connectivity-neurochemical',"Tac1+, Tac1- and PV+ SuM cells all receive direct hippocampal inhibition, each in about 20% of patched cells.",R3+"2 to 4; Figure 3F, 3J",
 "approximately 20% of the patched Tac1 + , Tac1 − , and PV + cells receiving hippocampal inhibitory input",
 exp=[pc(a+' cells with light-evoked IPSCs',v) for a,v in (('Tac1+',18.2),('Tac1-',18.8),('PV+',23.1))],
 crit="Cells with a response (header, R1 and R2) over cells patched, with ChR2 expressed across the hippocampus. The paper's counts are 4/22, 3/16 and 3/13. Reproduced when the three percentages are within tolerance; partially reproduced when responses occur in all three groups but a percentage is outside.")
c('fig3j-tac1-no-preference',"Hippocampal inhibition does not favour Tac1+ or Tac1- cells.",R3+"2; Figure 3J",
 "There was no preferential innervation of one population over the other, with a comparable proportion of patched Tac1 + and Tac1 − cells showing light-evoked inhibitory postsynaptic currents",
 [s(1,FI,n='22 Tac1+ and 16 Tac1- cells')],dep=['fig3j-connectivity-neurochemical'],
 crit="A claim of absence. Fisher's exact test, two-sided, on the responding cells of fig3j-connectivity-neurochemical. Reproduced when P is 0.05 or more.")
c('fig3gh-tac1-amplitude-similar',"Light-evoked IPSC amplitudes are similar in Tac1+ and Tac1- cells, with or without failed release events.",R3+"2; Figure 3G, 3H",
 "Light-evoked IPSC amplitudes were also similar between patched Tac1 + and Tac1 − cells in lateral SuM",
 [s(.857,MW,'including failed release',n='4 Tac1+ and 3 Tac1- responding cells'),s(1,MW,'excluding failed release',n='4 Tac1+ and 3 Tac1- responding cells')],
 dep=['fig3j-connectivity-neurochemical'],
 crit="A claim of absence. Amplitudes as defined in the header, compared by MWU. Reproduced when neither test has P < 0.05. Means for comparison, Tac1+ and Tac1-, are 18.0 and 20.8 pA including failures and 20.3 and 21.0 pA excluding them. With 4 and 3 cells the two-sided exact test can reach P = 0.057 at the lowest, so it cannot find a difference; the notes should say so.")
c('fig3i-paired-pulse-depression',"All light-evoked responses in Tac1+, Tac1- and PV+ cells show paired pulse depression.","Figure 3I legend; "+R3+"2",
 "All responses recorded in Tac1 + , Tac1 − , and PV + cells showed paired pulse depression",
 dep=['fig3j-connectivity-neurochemical'],
 crit="Paired pulse ratio as in the header, per responding cell. Reproduced when it is below 0 in every responding cell of the three groups; partially reproduced when it is below 0 in most. The Methods and Results give a 20 ms interval between pulses and the Figure 3I legend 25 ms, which agrees with 5 ms pulses 20 ms apart measured onset to onset.")
c('fig3e-pv-fast-spiking',"SuM PV+ cells are mostly fast-spiking, with a mean maximum firing rate of 200 Hz.",R3+"3; Figure 3E, A2I",
 "We found that the majority of SuM PV + cells are indeed fast-spiking (maximum firing: 200 ± 25 Hz [SD: 90 Hz], n = 13 cells from four sections in two mice)",
 exp=e('mean maximum firing rate of PV+ cells',200,25,'Hz'),
 crit="Maximum firing rate of each PV+ cell over its current steps (500 ms), then the mean over 13 cells. The tolerance is the paper's SEM. OPEN: how the maximum is computed. Readings: (a) the largest spike count in a step divided by 0.5 s; (b) the largest inverse interspike interval in any step. The paper gives no rate above which a cell is fast-spiking, so the word majority is not judged; the distribution over cells is reported.")
c('figa3-separate-dorsal-ventral-populations',"SuM neurons projecting to the dorsal hippocampus are largely distinct from those projecting to the ventral hippocampus.",R4+"1; Figure A3C, A3G, A3J, A3K",
 "SuM neurons projecting to the dHi were largely distinct from those projecting to the vHi; retrograde labelling from the dorsal DG resulted in strong labelled SuM innervation of the dHi but only sparse fibres in the vHi",
 crit="Shown by example images of mice with AAVrg-Flp in dorsal or ventral dentate gyrus and a Flp-dependent fluorophore in the SuM, with no measure or test. Reproduced when labelled fibres are denser in the injected pole than in the other pole in both schemes. The density measure is open and would be an assumption.")
c('figa3-dg-and-ca2-fibres',"SuM neurons labelled retrogradely from the dentate gyrus also consistently send fibres to CA2.",R4+"1; Figure A3D to A3F, A3L to A3N",
 "although we targeted retrograde AAV-Flp to the DG, we consistently saw projection fibres also to CA2",
 crit="Same mice as figa3-separate-dorsal-ventral-populations, shown by images with no measure or test. Reproduced when labelled fibres are present in CA2 of every mouse examined.")
c('fig4g-dorsal-ventral-cross-talk',"Dorsal and ventral hippocampus each inhibit both SuM cells projecting to dorsal hippocampus and SuM cells projecting to ventral hippocampus.",R4+"3; Figure 4E to 4G",
 "Moreover it does so across dorsal–ventral projection patterns, with both dorsal hippocampus and ventral hippocampus inhibiting SuM→dHi and SuM→vHi cells",
 exp=[pc(a+' cells with light-evoked IPSCs',v) for a,v in (('dHi to SuM→dHi',14.3),('dHi to SuM→vHi',20.0),('vHi to SuM→dHi',27.3),('vHi to SuM→vHi',10.0))],
 crit="Labelled (rg-mCherry) cells with a response (header, R1 and R2) over labelled cells patched, per scheme. The paper's counts are 2/14, 3/15, 6/22 and 2/20. Reproduced when the four percentages are within tolerance; partially reproduced when all four schemes have responding cells but a percentage is outside.")
c('fig4g-rates-do-not-differ-by-target',"For either source, dorsal or ventral hippocampus, the connection rate does not differ between SuM cells projecting to dorsal and to ventral hippocampus.",R4+"3; Figure 4G",
 "Interestingly there was no significant difference in the connectivity rate across profiles",
 [s(1,FI,'dHi input, SuM→dHi against SuM→vHi',n='14 and 15 cells'),s(.243,FI,'vHi input, SuM→dHi against SuM→vHi',n='22 and 20 cells')],
 dep=['fig4g-dorsal-ventral-cross-talk'],
 crit="A claim of absence. Two-sided Fisher's exact tests on the responding cells of fig4g-dorsal-ventral-cross-talk, one for each source. Reproduced when neither has P < 0.05.")
c('fig4h-bias-to-hippocampal-projecting',"Hippocampal inhibition reaches a larger share of SuM cells that project back to the hippocampus than of non-fluorescent cells of unknown projection.",R4+"4; Figure 4Hi",
 "overall hippocampal inhibition was significantly biased towards the SuM→Hi population (13/71, 18.3% of SuM→Hi cells collapsed across injection schemes displayed light-evoked IPSCs vs . only 9/113, 8.0% of non-fluorescent cells, χ 2 = 4.43, P = 0.0353, from 77 sections in 41 mice",
 [s(.0353,CH,stat='chi-square = 4.43',n='71 labelled and 113 non-fluorescent cells, 77 sections, 41 mice')],
 [pc('labelled SuM→Hi cells with light-evoked IPSCs',18.3),pc('non-fluorescent cells with light-evoked IPSCs',8.0)],
 "Cells with a response (header, R1 and R2), pooled over the four schemes; chi-square test of the header, without continuity correction. Reproduced when both percentages are within tolerance and P < 0.05 with the labelled share higher. Partially reproduced when the labelled share is higher but a percentage or the test fails. With continuity correction the paper's own counts give P = 0.061, shown as a variant.")
c('fig4g-bias-in-every-scheme',"In every viral scheme the share of cells receiving hippocampal inhibition is higher for labelled cells than for non-fluorescent cells.",R4+"4; Figure 4G",
 "For all viral vector schemes we consistently found that the proportion of cells receiving hippocampal inhibition was higher for labelled SuM→Hi cells compared to non-fluorescent cells with unknown projection identity",
 dep=['fig4h-bias-to-hippocampal-projecting'],
 crit="In each of the four schemes, the responding share of labelled cells against that of the non-fluorescent cells patched in the same scheme (Figure 4G legend). The paper reports no test per scheme. Reproduced when the labelled share is higher in all four; partially reproduced in three.")
c('fig4h-amplitude-similar',"When a response is present, IPSC amplitude does not differ between labelled and non-fluorescent cells.",R4+"4; Figure 4Hii, 4Hiii",
 "When a postsynaptic response was present, the amplitude of IPSCs was not significantly different",
 [s(.462,MW,'including failed release',n='13 labelled and 9 non-fluorescent responding cells'),s(.570,MW,'excluding failed release',n='13 labelled and 9 non-fluorescent responding cells')],
 dep=['fig4h-bias-to-hippocampal-projecting'],
 crit="A claim of absence. Amplitudes as defined in the header, compared by MWU. Reproduced when neither test has P < 0.05. Means for comparison, labelled and non-fluorescent, are 27.6 and 25.6 pA including failures and 32.1 and 29.9 pA excluding them.")
c('fig4ef-paired-pulse-depressing',"Responses in SuM cells projecting to the hippocampus typically show paired pulse depression.",R4+"3; Figure 4Eiv, 4Fiv",
 "the paired pulse responses were typically depressing",dep=['fig4g-dorsal-ventral-cross-talk'],
 crit="Paired pulse ratio as in the header, per labelled responding cell with paired pulses; one SuM→dHi cell had none (Figure 4 legend). The paper gives no count or test. Reproduced when more than half of the cells are below 0 and the median is below 0.")
c('fig4i-responses-anterior-and-posterior',"Light-evoked responses are found in both the anterior and the posterior SuM.",R4+"3; Figure 4I",
 "Light-evoked responses were recorded from neurons in both the anterior and posterior SuM",dep=['fig4h-bias-to-hippocampal-projecting'],
 crit="Positions of responding cells in the schemes of Figure 4. The paper sets no border for patched cells. Readings: the level the dataset records for the cell or section; the nearer of 2.8 mm (anterior) and 3.0 mm (posterior) from bregma, as in Terminal quantification. Reproduced when at least one responding cell lies in each.")
c('figa5c-inward-outward-latency-similar',"At -60 mV both inward and, less often, outward light-evoked currents occur, and their onset latencies do not differ.",R5+"; Figure A5A, A5C",
 "the observed light-evoked outward currents showed short latencies, with comparable onset latencies to those observed for light-evoked inward currents",
 [s(.224,MW,'onset latency, inward against outward',n='23 inward and 9 outward responses')],
 crit="A claim of absence for the latency. Responses of Figures 3 and 4 pooled (32 in all), classed by the sign of the current at -60 mV; onset latency read from the averaged trace (Electrophysiology analysis, paragraph 1). Reproduced when both signs occur and the MWU has P of 0.05 or more. Latency is taken from the start of the first light pulse; the paper does not say so, and the choice shifts all values by the same 5 ms at most and cannot change the test. Means for comparison are 4.3 ms (inward) and 4.9 ms (outward).")
c('figa5e-gabazine-blocks-all',"Gabazine abolishes every light-evoked response tested, inward and outward, so these are GABA-A currents.",R5+"; Figure A5E",
 "16/16 light-evoked responses were eliminated by gabazine application; 11 inward currents, 5 outward currents",
 exp=pc('responses eliminated by gabazine',100),
 crit="Responding cells recorded before and after gabazine (5 uM). OPEN: when a response counts as eliminated. Readings: the authors' call where recorded; no response by the definition in the header after gabazine. Reproduced when every tested response is eliminated, inward and outward; partially reproduced when at least 90% are. The number tested is reported against the paper's 16.")
c('figa5b-rmp-inward-outward-similar',"Resting membrane potential does not differ between cells with inward and with outward responses.","Figure A5B legend",
 "RMP is not different between cells with inward responses vs . outward responses",
 [s(.53,MW,n='21 inward and 9 outward responses')],dep=['figa5c-inward-outward-latency-similar'],
 crit="A claim of absence. Resting potential after break-in, responding cells of Figures 3 and 4 pooled. Reproduced when the MWU has P of 0.05 or more. Means for comparison are -66.0 mV (inward) and -63.1 mV (outward). The paper does not say why 21 of the 23 inward responses are used.")
c('figa5d-latency-amplitude-uncorrelated',"Onset latency is not correlated with response amplitude.","Figure A5D legend",
 "Onset latency is not correlated with relative amplitude of responses (Pearson's R = −0.08, n = 31 responses, P = 0.68)",
 [s(.68,'Pearson correlation',stat='R = -0.08',n='31 responses')],dep=['figa5c-inward-outward-latency-similar'],
 crit="A claim of absence. Pearson correlation of onset latency and average amplitude at -60 mV over responses. OPEN: whether amplitude is signed or absolute, and with or without failures. The paper's words relative amplitude best fit the signed value; the first reading is signed amplitude including failures, and the others are shown. Reproduced when P is 0.05 or more under the first reading. The paper has 31 responses here and 32 in Figure A5C and does not say which is left out.")
c('fig5-burst-wave-subset',"A small subset of SuM cells, 7.6%, fires in a burst-wave pattern near threshold, with a first interspike interval of about 10 ms followed by a slow afterhyperpolarization.",R6+"1; Figure 5B",
 "characterized by a short interspike interval (first interspike interval: 9.98 ± 1.30 ms [SD: 6.11 ms], n = 22 cells) followed by a slow-wave afterhyperpolarization (Venkadesh et al., 2019 ) (22/290 cells from 116 sections in 65 mice, 7.6%, of all patched SuM cells displayed a burst-wave firing pattern)",
 exp=[pc('patched SuM cells with burst-wave firing',7.6),e('mean first interspike interval of burst-wave cells',9.98,1.30,'ms')],
 crit="Burst-wave cells (header, B1 and B2) over all patched SuM cells with current steps. The first interval is that between the first two action potentials at the first positive step evoking two or more, averaged over burst-wave cells; its tolerance is the paper's SEM. Reproduced when both values are within tolerance; partially reproduced when one is.")
c('fig5-burst-wave-no-marker',"Burst-wave firing is rare in Tac1+, Tac1- and NOS+ cells and absent in PV+ cells, so none of these markers predicts it.",R6+"2",
 "Therefore of the neurochemical markers examined none were predictive of a burst-wave firing pattern",
 [s(1,FI,'Tac1+ against Tac1-',n='22 Tac1+ and 16 Tac1- cells')],
 [pc('Tac1+ cells with burst-wave firing',4.5),pc('Tac1- cells with burst-wave firing',6.3),e('PV+ cells with burst-wave firing',0,0,'%'),pc('NOS+ cells with burst-wave firing',5.9)],
 "Burst-wave cells (header) in each group; the paper's counts are 1/22, 1/16, 0/13 and 1/17. Reproduced when the four percentages are within tolerance and Fisher's exact test of Tac1+ against Tac1- has P of 0.05 or more. Partially reproduced when that test finds no difference and burst-wave firing stays below 10% in each group, but a percentage is outside.",['fig5-burst-wave-subset'])
c('fig5d-burst-wave-ventral-projecting',"Burst-wave firing occurs in SuM cells projecting to dorsal and to ventral hippocampus, in a larger share of the ventral-projecting cells, though well below half.",R6+"3; Figure 5D",
 "A notably larger percentage of SuM→vHi cells displayed a burst-wave firing pattern, but this remained well below a majority (SuM→vHi: 5/35 cells, 14.3% burst-wave firing)",
 exp=[pc('SuM→dHi cells with burst-wave firing',5.5),pc('SuM→vHi cells with burst-wave firing',14.3)],dep=['fig5-burst-wave-subset'],
 crit="Burst-wave cells (header) over labelled cells of each projection, pooled over ChR2 site; the paper's counts are 2/36 and 5/35. It reports no test. Reproduced when both percentages are within tolerance; partially reproduced when the SuM→vHi share is higher and below 50% but a percentage is outside.")
c('fig5-septal-projecting-no-burst-wave',"None of the SuM cells projecting to the medial septum fire in a burst-wave pattern.",R6+"3",
 "However none of these displayed a burst-wave firing pattern (0/11 patched SuM→MS cells)",
 exp=e('SuM→MS cells with burst-wave firing',0,0,'cells'),dep=['fig5-burst-wave-subset'],
 crit="Burst-wave cells (header) among cells labelled by rg-mCherry injected in the medial septum. Reproduced when there are none; the number of cells is reported against the paper's 11.")
c('fig5e-burst-wave-preferred',"Burst-wave cells are more likely than other SuM cells to receive hippocampal inhibition.",R6+"4; Figure 5E",
 "burst-wave cells were preferentially targeted by hippocampal inhibition compared to non-burst-wave firing cells (5/17, 29.4% of burst-wave cells displayed light-evoked IPSCs; vs 17/167, 10.2% of non-burst-wave cells displayed a light-evoked IPSC; χ 2 = 5.4, P = 0.0199)",
 [s(.0199,CH,stat='chi-square = 5.4',n='17 burst-wave and 167 other cells')],
 [pc('burst-wave cells with light-evoked IPSCs',29.4),pc('other cells with light-evoked IPSCs',10.2)],
 "Cells of the schemes of Figure 4, labelled and non-fluorescent; burst-wave cells and responses as in the header; chi-square test of the header, without continuity correction. Reproduced when both percentages are within tolerance and P < 0.05 with the burst-wave share higher. Partially reproduced when that share is higher but a percentage or the test fails. With continuity correction the paper's own counts give P = 0.053, and Fisher's exact test P = 0.036; both are shown as variants.",
 ['fig5-burst-wave-subset','fig4h-bias-to-hippocampal-projecting'])
c('fig5f-rebound-not-predictive',"Rebound firing does not predict hippocampal inhibition in the schemes with ChR2 in dorsal or ventral hippocampus.",R6+"4; Figure 5F",
 "we found that rebound spiking was not predictive of hippocampal innervation",
 [s(.630,CH,stat='chi-square = 0.23',n='91 rebound and 92 other cells')],dep=['fig4h-bias-to-hippocampal-projecting'],
 crit="A claim of absence. Cells of the schemes of Figure 4; rebound firing and responses as in the header; chi-square test of the header. Reproduced when P is 0.05 or more. Shares for comparison are 12/91 (13.2%) of rebound cells and 10/92 (10.9%) of the others. This comparison has 183 cells and the burst-wave one 184; the paper does not say which cell is left out.")
c('figa2d-rebound-not-predictive-tac1',"Rebound firing does not predict hippocampal inhibition among Tac1+ and Tac1- cells with ChR2 across the hippocampus.",R6+"4; Figure A2D",
 "There was no significant difference in innervation of these cell populations ( P = 0.405, Fisher's exact test)",
 [s(.405,FI,n='19 rebound and 19 other cells')],dep=['figa2c-tac1-negative-rebound','fig3j-connectivity-neurochemical'],
 crit="A claim of absence. Tac1+ and Tac1- cells pooled; rebound firing and responses as in the header; two-sided Fisher's exact test. Reproduced when P is 0.05 or more. Shares for comparison are 5/19 (26.3%) of rebound cells and 2/19 (10.5%) of the others.")
c('figa4k-projection-rmp-similar',"SuM cells projecting to dorsal and to ventral hippocampus do not differ in resting membrane potential.","Figure A4K legend",
 "There was no significant difference between populations (−63.3 ± 1.7 mV, n = 35 SuM→dHi cells vs . −63.9 ± 1.8 mV, n = 34 SuM→vHi cells, P = 0.86, Mann–Whitney U test)",
 [s(.86,MW,n='35 SuM→dHi and 34 SuM→vHi cells')],
 crit="A claim of absence. Resting potential at break-in of labelled cells, pooled over ChR2 site. Reproduced when the MWU has P of 0.05 or more. Means for comparison are -63.3 mV and -63.9 mV. The paper patched 36 and 35 such cells and does not say why one of each is left out; exclusion of cells firing at rest, stated for Figure A2E, is shown as a variant.")
c('figa4n-projection-evoked-rate-similar',"SuM cells projecting to dorsal and to ventral hippocampus do not differ in evoked firing rate, with or without the largest outlier.","Figure A4L to A4O legend",
 "There was no significant difference between the populations (repeated-measures ANOVA, F (1,34) = 0.03, P = 0.86)",
 [s(.86,'repeated-measures ANOVA','all cells','F(1,34) = 0.03','16 SuM→dHi and 20 SuM→vHi cells'),s(.32,'repeated-measures ANOVA','without the maximum outlier among SuM→dHi cells','F(1,33) = 1.03','15 SuM→dHi and 20 SuM→vHi cells')],
 crit="A claim of absence. "+FR+"Run on all cells and again without the SuM→dHi cell with the highest rate (Figure A4O legend). Reproduced when neither group effect has P < 0.05. The paper used a subset of 16 and 20 cells and does not say how it was chosen; labelled cells with recordings from -60 mV are taken.")

class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
D.ignore_aliases=lambda *a:True
body=yaml.dump(dict(schema_version=2,paper='doi:10.1113/jp291809',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=98)
t=H+body
assert not __import__('re').search(r'—|\brather\b',t,__import__('re').I)
open('claims/glassburn-2026.yaml','w').write(t)
for k in ('quote','statistics','criterion','expected','inferred'): print(k,sum(k in x for x in C))
ids=[x['id'] for x in C];assert len(set(ids))==len(ids) and all(d in ids for x in C for d in x.get('depends_on',[]))
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/glassburn-2026.yaml paper/10.1113-jp291809.txt; awk 'length>102' claims/glassburn-2026.yaml | head; grep -n "^  *[a-z]*: ['\"]" claims/glassburn-2026.yaml | cut -c1-110; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py';t=open(p).read()
a='''#   OPEN: which NOS-Cre counts, manual or automated, enter the within-subjects rows. Both are readings.
'''
b='''#   OPEN: which NOS-Cre counts, manual or automated, enter the within-subjects rows; both are
#   readings.
'''
assert a in t;t=t.replace(a,b)
a='''#   with no deflection beyond the baseline noise at the cell's latency.
'''
b='''#   with no deflection beyond the baseline noise at the cell's latency, the noise threshold stated
#   as an assumption.
'''
assert a in t;t=t.replace(a,b)
open(p,'w').write(t)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/glassburn-2026.yaml paper/10.1113-jp291809.txt; sed -n 95,135p claims/glassburn-2026.yaml; sed -n 640,665p claims/glassburn-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/glassburn-2026.yaml`, and the quote checker reports 0 problems. A second reader still has to check it against the paper. I did not commit anything or look at the dataset's files.

**Text read**
- I read the version of record (PMC13577689 full text): main text, legends, Methods, and the appendix (Tables A1 and A2, legends of Figures A1 to A5).
- The only supplement is the peer review history. I read it, and it adds no methods.
- The paper links no code, so nothing outside the paper settles its open details.
- On the archive I read only the dataset's title and description.

**Claims**

| | Count |
|---|---|
| Claims | 46 |
| With a quote | 45 (the other is read from Table A2 and marked `inferred`) |
| With statistics | 26 |
| With expected values | 17 |
| With a criterion | 46 |

**Details the paper leaves open, with the readings named**
- **Light-evoked response:** identified by eye, on at least five sweeps, with no threshold given. Readings are the authors' call per cell, or a call from the traces.
- **Failed release:** the authors' values, or no deflection beyond baseline noise.
- **Burst-wave firing:** no interval or afterhyperpolarization threshold. Readings are the authors' call, or a call from the traces.
- **Rebound firing:** after any hyperpolarizing step, after the −100 pA step, or the authors' call; each from rest or from −60 mV.
- **Puncta counts:** denoising and pixel thresholds are not given. Readings are the authors' counts, or a recount from the stacks.
- **Puncta ANOVA:**
  - How the ten regions of interest per mouse enter the model: as repeated measures, or averaged.
  - Which NOS-Cre counts (manual or automated) enter the within-mouse rows.
  - Which model the Tukey-Kramer tests come from: the repeated-measures model, or a one-way ANOVA.
- **PV+ maximum firing rate:** spike count per step, or the inverse of the shortest interval.
- **Evoked-rate ANOVA:** all shared current steps, or positive steps only.
- **Smaller points:** the anterior/posterior border for patched cells, when gabazine counts as having eliminated a response, and whether amplitude is signed or absolute in Figure A5D.

**What my arithmetic on the printed numbers showed**
- The printed chi-square P values match only without continuity correction. With correction, the two main targeting results give P = 0.061 (cells projecting to the hippocampus) and P = 0.053 (burst-wave cells). Both are listed as variants.
- The between-mouse rows of Table A1 fit the automated counts, not the manual ones.

**Missing or inconsistent in the paper**
- No PDF of the article was supplied, so I did not see the figures. I read the panels from their legends and the text that cites them.
- The paper reports 290 patched cells, 65 mice and 22 burst-wave cells, but the groups it names sum to 263, 60 and 20.
- It does not explain several small exclusions: 183 against 184 cells, 31 against 32 responses, 21 against 23 inward responses, and the subsets used for firing rates.
- The paper does not list the tracing and immunohistochemistry data (Figures 1, A1 and A3) among its deposited data. Those claims are included, but may turn out to be blocked.

## End of run

17 turns, 5 minutes, $2.04 at API prices, result: success.
