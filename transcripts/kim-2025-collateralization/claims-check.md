# kim-2025-collateralization · claims-check · run 52224835074

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims/kim-2025-collateralization.yaml; wc paper/*.txt; grep -n -i "reader" docs/protocol.md | head -30; for f in paper/*.txt; do echo $f; python tools/claims_check.py claims/kim-2025-collateralization.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/kim-2025-collateralization.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Kim, Huerta-Ocampo, Urena, Yamamoto & Pare (2025), iScience 28, 113089.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the full text of the published article as served by Europe PMC (PMC12341625, open access
6	# JATS, flattened), with its STAR Methods, figure legends and Table 1, and the supplement (mmc1.pdf,
7	# Figures S1 to S5 and Tables S1 to S3), whose figures were also read as images. The PDF of the main
8	# article was not supplied, so the images of Figures 1 to 8 were not seen. Figure 7's counts by BLA
9	# nucleus are printed in Figures S4 and S5, and Figure 3's averages are drawn again in Figure S3.
10	# Code: none. The paper says "This study did not report original code."
11	# The reader saw the archive's title and description of the dataset, and none of its files or data.
12	# The paper cites version 0.250712.1457 of DANDI:001514, as "all raw epifluorescence and confocal
13	# microscopy data used for this study".
14	#
15	# DATA THE PAPER USED
16	# Long-Evans rats of either sex, 300 to 350 g on delivery. Coronal sections of 80 um.
17	# Viral tracing: 68 rats, of which 20 with infusions confined to their targets are reported.
18	#   Strategy 1: AAVrg.pgk.cre in a BLA target, AAV1.CAG.FLEX.tdTomato in the BLA (tdTomato axons).
19	#   Strategy 2: AAVrg.pgk.cre in a BLA target, AAV1.EF1a.Flpo with AAV8.hSyn.Con/Fon.EYFP in the BLA
20	#   (EYFP axons, amplified with an Alexa 488 anti-GFP antibody). Retrobeads mark the retro-AAV site.
[... 658 more lines not kept]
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

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 421,1155p paper/*.txt | cut -c1-6000 | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; python -c "import fitz; print(fitz.__doc__)"; pdftotext -layout paper/*supp*.pdf $TMPDIR/s.txt && cat $TMPDIR/s.txt; pdfinfo paper/*supp*.pdf; ls claims | head; grep -ln "^checks:" claims/*.yaml | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5ffdd90-3687-4fb7-aeab-1e89a4610468/tool-results/b57s38w04.txt"
}
```

```
1	DOI: 10.1016/j.isci.2025.113089
2	Version: as served by europe_pmc
3	Source: europe_pmc (PMC12341625, open access JATS)
4	Stored: 2026-12-08
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Collateralization patterns of principal basolateral amygdala neurons delineate distinct output streams
8	
9	## Summary
10	
11	The basolateral amygdala (BLA) projects to many brain regions through which it influences multiple functions. However, there is disagreement regarding the extent to which BLA axons collateralize. Using viral tracing, we found that distinct groups of BLA neurons send axon collaterals to different subsets of targets. A first group of BLA neurons projects to a hitherto underestimated combination of cortical and subcortical regions that regulate habitual or motivated behaviors, attention control, energy homeostasis, and olfactory processing. A second group of BLA neurons targets subcortical structures implicated in the genesis of defensive behaviors. By contrast, BLA neurons targeting cortical areas that support memory (hippocampus, rhinal cortices) collateralize sparingly. Overall, these results indicate that the BLA contains different clusters of neurons that contribute branching axons to distinct arrays of largely non-overlapping targets. These results impose a revision of how we conceptualize the BLA’s coordination with, and influence over, its targets.
12	
13	Subject areas: Neuroscience, Systems neuroscience, Neuroanatomy
14	
15	## Introduction
16	
17	The basolateral complex of the amygdala (BLA; including the lateral – LA, basolateral – BL, and basomedial – BM nuclei) projects to numerous cortical areas and subcortical structures (reviewed in Pitkänen 1 ). Its main cortical targets include several regions of the medial prefrontal cortex (mPFC), the insula, rhinal cortices, and several fields of the ventral hippocampus (vHip). Subcortically, the BLA sends dense projections to the ventral (nAc) 
[... 404 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e5ffdd90-3687-4fb7-aeab-1e89a4610468/tool-results/bbom4uskj.txt"
}
```

```
1	–
2	
3	CeA, VMH, BNST
4	
5	VMH, BNST
6	
7	CeA, BNST
8	
9	% based on:
10	
11	CeA
12	
13	VMH
14	
15	BNST
16	
17	% based on:
18	
19	VMH
20	
[... 716 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2025.113089.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for f in claims/allen-2026.yaml claims/andrews-2024.yaml; do grep -n -A25 "^checks:" $f; done; python -c "import pypdf" ; python -c "import pdfplumber"; python -c "import scipy; print(scipy.__version__)"; which mutool gs qpdf uv
```

```
Exit code 1
986:checks:
987-- date: 2026-11-25
988-  kind: agent
989-  model: claude-opus-5-5
990-  ready: true
991-  changes:
992-  - fig1f-blood-bicarbonate. The three Dunnett's T3 pairs were one statistics entry without their intervals. Split into one entry per pair with the 95% CIs of Supplementary Table 2.
993-  - fig2f-front-back-unchanged. The criterion said the Methods call the front zones E and F and used the halfway split without comment. The Methods name zones EF front and GH back, and give a halfway divide only for upper/lower and left/right; the front/back halfway split is now marked as an assumption.
994-  - fig2g-attack-willingness. The criterion said the deviances and AIC identify the coding of pH and time. With two terms and three groups the model is saturated, so every coding gives deviance 127.58, AIC 133.58 and ROC area 0.6992. Solved from the Fig. 2 counts, only reading (a) (nominal pH, time 90, 7, 90 days) gives the printed coefficients 2.734246 and 0.008351; it is now the main reading and (b) and (c) are variants. The printed intercept (22.364913 with z -2.163) does not follow from (a) (-22.64) and is reported, not judged.
995-  - fig2i-strike-attempts. The criterion required a majority in every group and made the overall majority a variant. The paper says "the majority of examined squids", an overall count; the overall majority is now the test and the per-group fractions are reported.
996-  - fig3d-cff-variance. The expected 4.5 with tolerance 1.0 spans 3.5 to 5.5, while the criterion said 3.6 to 5.5 (the range 4 to 5 widened by 10% of each bound). Set to 4.55 with tolerance 0.95. The source cited Discussion paragraph 8; the CFF variance sentence is in paragraph 11.
997-  - rnaseq-assembly. The statement called the assembly the optic lobe transcriptome; the Methods (RNA extraction, last paragraph) say it was built from RNA of other adult tissues and whole 1-day and 1-month squid and used to quantify the optic lobe samples. Restated, and added
[... 38 more lines not kept]
```

**Agent**

The checker passes. Next I recompute the file's arithmetic: Figure S4 and S5 counts, the p-values and the multiple-comparison readings.

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import math
def Fsf(F,a,b,n=200000):
    x=b/(b+a*F) # I_x(b/2,a/2), midpoint
    p,q=b/2,a/2; B=math.exp(math.lgamma(p)+math.lgamma(q)-math.lgamma(p+q)); h=x/n
    return sum(((i+.5)*h)**(p-1)*(1-(i+.5)*h)**(q-1) for i in range(n))*h/B
for d in (10,11,12,15): print('F',d,round(Fsf(4.08,4,d),4))
H=dict(OT=(12.04,.002),NLOT=(10.65,.0048),IPAC=(12.01,.0025),AIC=(11.06,.0039),Cl=(12.05,.0024),PL=(12.03,.0024),IL=(5.81,.054),CeA=(3.51,.17),dStr=(9.13,.0104),nAc=(10.52,.005),BNSTL=(3.68,.159),BNSTM=(6.21,.045),VMH=(7.33,.026),MD=(7.33,.026),LH=(.15,.93),vHip=(6.38,.041),vSBC=(5.79,.055),EntL=(.0037,.99))
for k,(h,p) in H.items(): print(k,p,round(math.exp(-h/2),4),end='; ')
ps=sorted(p for h,p in H.values()); m=18
print('\nunc',sum(p<.05 for p in ps),'thr',sum(p<=.0052 for p in ps),'BH',max(k for k in range(1,19) if ps[k-1]<=.05*k/m),'Hoch',max(k for k in range(1,19) if ps[k-1]<=.05/(m-k+1)))
print('Hmax',12/420*(3*4+3*25+14*13.5**2)-63)
# base total, only-mPFC, triple, only-other per nucleus LA BL BM
R={26:[(624,9,28,104),(1219,54,99,195),(755,23,26,101)],32:[(359,15,2,56),(1468,101,52,668),(414,6,2,9)],13:[(41,0,1,8),(751,35,84,239),(90,5,2,28)]}
for r,v in R.items():
    n=sum(x[0] for x in v);u=sum(sum(x[1:]) for x in v)
    print(r,u,n,round(100*u/n,1),'mPFC',round(100*sum(x[1]+x[2] for x in v)/n,1),'other',round(100*sum(x[2]+x[3] for x in v)/n,1),[round(100*sum(x[1:])/x[0],1) for x in v])
print('r17',75/201,2/201,36/85,41/100,'r12',138/399,'r10',91/1174,'sum BL,BM',37/106,178/476)
E
python -I $TMPDIR/a.py; git diff --stat -- claims; tail -c 200 claims/kim-2025-collateralization.yaml
```

```
F 10 0.0325
F 11 0.0288
F 12 0.0258
F 15 0.0196
OT 0.002 0.0024; NLOT 0.0048 0.0049; IPAC 0.0025 0.0025; AIC 0.0039 0.004; Cl 0.0024 0.0024; PL 0.0024 0.0024; IL 0.054 0.0547; CeA 0.17 0.1729; dStr 0.0104 0.0104; nAc 0.005 0.0052; BNSTL 0.159 0.1588; BNSTM 0.045 0.0448; VMH 0.026 0.0256; MD 0.026 0.0256; LH 0.93 0.9277; vHip 0.041 0.0412; vSBC 0.055 0.0553; EntL 0.99 0.9982; 
unc 12 thr 7 BH 10 Hoch 4
Hmax 12.385714285714286
26 639 2598 24.6 mPFC 9.2 other 21.3 [22.6, 28.5, 19.9]
32 911 2241 40.7 mPFC 7.9 other 35.2 [20.3, 55.9, 4.1]
13 402 882 45.6 mPFC 14.4 other 41.0 [22.0, 47.7, 38.9]
r17 0.373134328358209 0.009950248756218905 0.4235294117647059 0.41 r12 0.3458646616541353 r10 0.07751277683134583 sum BL,BM 0.3490566037735849 0.3739495798319328
 when only the first part holds.
    For AAV1 "irrespective of survival time" is a statement of absence with no test in the paper; its counts
    at each time are given and do not decide the outcome.
```

**Agent**

The numbers hold up. The corrections are mostly criteria that state something as the paper's when the paper leaves it open.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/kim-2025-collateralization.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""Tests of AAV9.CAG.LSL.tdTomato and of 4.5 and 6 weeks are in Fig. S1.
""","""AAV9.CAG.LSL.tdTomato and 4.5 and 6 weeks were also tested
#   (Methods, Viruses); Fig. S1 shows 3 and 4.5 weeks only.
""")
r("BNST-L and BNST-M -0.12, NLOT","BNST-L and BNST-M\n    (vL and dM in the Methods) -0.12, NLOT")
r("""S3 says at least 3 from at least 3 experiments) are not given either; the atlas is Paxinos and Watson,
    and boundaries come from adjacent cresyl violet sections (Methods, Tissue processing).
""","""S3 says at least 3 from at least 3 experiments) are not given either. Areal boundaries come from cresyl
    violet staining of one section in four (Methods, Tissue processing). The paper cites the atlas of Paxinos
    and Watson for the infusion coordinates only, so its use to draw the regions is an assumption.
""")
r("""The outline of the stria is not defined in the paper and is drawn from the
    atlas and cresyl violet sections.""","""The outline of the stria is not defined in the paper. The Methods
    (Tissue processing) take boundaries from cresyl violet sections; drawing it from an atlas is an
    assumption.""")
r("""earlier paragraph says ("albeit at a lower intensity than when the infusion was done there"). Reproduced
""","""earlier paragraph says ("albeit at a lower intensity than when the infusion was done there"). The paper
    does not say whether the mPFC is the mean of PL and IL or each of them, and both are run. Reproduced
""")
r("""which is against reading (a); this is an inconsistency within the paper.
""","""which is against reading (a); this is an inconsistency within the paper. Under reading (b), Figure S3C
    and S3D draw about the same mean in PL after mPFC and after dStr infusions, so PL alone may not hold.
""")
r("""The Friedman
    blocks are the rats. Reproduced""","""The paper
    does not name the Friedman blocks either. The readings are (a) the 20 rats and (b) the five site
    averages; the printed 91.49 cannot arise from five blocks (at most 85), so the rats are used and (b) is
    shown as a variant. Reproduced""")
r("when all three tests have p < 0.05 under (a), partially reproduced when\n    one or two do.","when all three tests have p < 0.05 with one value per rat and location and\n    the rats as blocks, partially reproduced when one or two do.")
r("""The paper does not state the unit; the printed H
    values fit one value per rat. Figure""","""The paper does not state the unit; the printed H
    values fit one value per rat, and Figure S3B to S3F, which "provides the exact n values" (Methods,
    Statistical analyses), draws about as many points per region as there are rats. Figure""")
r("""nucleus are more""","""nucleus are more""") if False else None
r("""Double- or triple-labeled neurons of the first output stream are more concentrated in the
    anterior""","""Double- or triple-labeled neurons of the first output stream are significantly more concentrated in the
    anterior""")
r("""cells. The test is the paper's for nuclei, a two-sided Wilcoxon signed-rank test paired by rat.
""","""cells. The test is an assumption, borrowed from the paper's comparison of nuclei (Methods, Statistical
    analyses), a two-sided Wilcoxon signed-rank test paired by rat.
""")
r("""The spread of the BLA virus infusion also shapes this distribution
    and is shown beside it.""","""The spread of the BLA virus infusion also shapes this distribution
    and is shown beside it, as those infusions were aimed at -2.1 to -3 mm (Methods, Viruses, last
    paragraph), in front of the posterior level. The legend of Figure 5A places the most intense BLA labeling
    of its vSBC example "more rostrally in the BL nucleus", which bears on the caudal gradient.""")
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Opening comment. It placed the 6 week survival test in Figure S1. The figure shows 3 and 4.5 weeks only; 6 weeks is named in the Methods (Viruses, paragraph 2). Corrected.
  - first-stream-common-targets. The criterion gave Paxinos and Watson as the atlas for drawing the regions. The Methods cite it for the infusion coordinates only and take boundaries from cresyl violet sections; its use for the regions is now marked as an assumption. Added the Methods' names for the two BNST parts (vL and dM).
  - first-stream-cea-stria-terminalis. Same correction for the outline of the stria terminalis.
  - collateral-weaker-than-infusion-site. The criterion did not say how PL and IL enter the mPFC value, which the paper leaves open and which can change reading (b), since Figure S3 draws PL about equally after mPFC and dStr infusions. Both ways are now named.
  - nonparametric-site-and-location. The criterion stated that the Friedman blocks are the rats. The paper does not name them. Now given as open, with the five site averages as the other reading, which the printed statistic rules out (at most 85 against 91.49).
  - fig3-twelve-of-eighteen-regions. Added that the points of Figure S3B to S3F, which the Methods cite for the n values, also support one value per rat.
  - first-stream-cells-anterior-bl. The statement left out that the paper calls the difference significant; added. The criterion called the Wilcoxon test the paper's; the paper names no test for this comparison by level, so it is now marked as an assumption.
  - third-stream-cell-distribution. Added two passages that bear on the caudal gradient, the infusion levels in the Methods (-2.1 to -3 mm) and the legend of Figure 5A (most intense labeling more rostral in BL after the vSBC infusion).
  - Open. The paper sets no threshold for "marked", "extremely sparse", "little to no", "very low", "substantial" or "pronounced". The criteria use contrasts between regions or infusion groups in their place, and the counts of regions or groups that make a partial result are the claims file's. In particular first-stream-unlabeled-regions is judged by the same contrast as first-stream-common-targets, which shows lower labeling and does not by itself show absence; the density as a fraction of the targets' mean has to be read with it.
  - Open. The ImageJ function and threshold, the normalization, the weighting by infusion site and the rule for detecting cells and overlaps are not in the paper. The criteria name them as open. Outcomes on densities and cell counts will rest on assumptions.
  - Open. The Methods give the inter-observer correlation "across 20 ROIs in 20 brains", while the ANOVA and Figure 3 use 18 regions. The paper does not explain the other two.
  - Open. The printed p of 0.028 for infusion site does not follow from F = 4.08 with 4 and 15 degrees of freedom (0.020). Recomputed and confirmed; the claim records what is printed.
  - Open. Without a claim, as minor. Few tdTomato cell bodies were seen outside the BLA and their location varied with the infusion site (Results, Extensive axonal collateralization, paragraph 3, no figure or count); the single-rat columns of Table 1 and its second-stream percentages on the CeA and BNST base.
  - Open. The PDF of the main article was not supplied, so Figures 1 to 8 were checked by their legends and by Figures S3 to S5 only.
  - Checked, unchanged. Every quote, p-value, statistic and expected value against the text; the 18 pooled percentages against the layout of Table 1; the counts and percentages of rats 10, 12, 13, 17, 26 and 32 recomputed from Figures S4 and S5; rats, tracers and strategies against Tables S2 and S3; the antero-posterior levels; the 12, 7, 10 and 4 regions under the uncorrected, printed, Benjamini-Hochberg and Hochberg thresholds; the largest possible H and Friedman values.
'''
open(p,'w').write(s)
E
python -I $TMPDIR/e.py && python tools/claims_check.py claims/kim-2025-collateralization.yaml paper/10.1016-j.isci.2025.113089.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/kim-2025-collateralization.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']])"; grep -n -i "—\|\brather\b" claims/kim-2025-collateralization.yaml; git diff claims | grep '^[-+]' | awk 'length>112' | cut -c1-90; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/kim-2025-collateralization.yaml: 34 claims, 33 quotes, 26 statistical values, 0 problems` (same before and after my edits).

**The file is ready for an attempt (`ready: true`).** I changed no ids, expected values, tolerances or recorded statistics. Nothing is committed.

**Changes, by claim**
- **Opening comment:** it placed the 6 week survival test in Figure S1. The figure shows 3 and 4.5 weeks; 6 weeks is only in the Methods.
- **`first-stream-common-targets`, `first-stream-cea-stria-terminalis`:** the paper cites the Paxinos and Watson atlas for infusion coordinates only. Using it to draw regions is now marked as an assumption. The first claim also gives the Methods' names for the BNST parts (vL, dM).
- **`collateral-weaker-than-infusion-site`:** the paper does not say whether mPFC means the average of PL and IL or each one. Both are now named, since the choice can change reading (b).
- **`nonparametric-site-and-location`:** the criterion stated that the Friedman blocks are the rats, but the paper does not name them. This is now open, with the five site averages as the other reading, which the printed statistic rules out.
- **`fig3-twelve-of-eighteen-regions`:** added that the points in Figure S3B to S3F support one value per rat.
- **`first-stream-cells-anterior-bl`:** the statement now says "significantly", as the paper does. The Wilcoxon test is marked as an assumption, because the paper names no test for this comparison.
- **`third-stream-cell-distribution`:** added the BLA infusion levels and the Figure 5A legend, which both bear on the caudal gradient.

**What remains open**
- **Qualitative terms:** the paper gives no thresholds for words such as "marked" or "extremely sparse". The criteria use contrasts between regions or groups, and the cutoffs for partial results are the claims file's own. `first-stream-unlabeled-regions` therefore tests lower labeling, not absence.
- **Image analysis:** the ImageJ function and threshold, normalization, weighting and cell detection rules are not in the paper. Density and count outcomes will rest on assumptions.
- **Inconsistencies in the paper:** the printed p = 0.028 does not follow from F = 4.08 with 4 and 15 degrees of freedom, which gives 0.020. The Methods mention 20 regions where the analysis uses 18.
- **Minor findings without a claim:** the few labeled cell bodies outside the BLA, the single-rat columns of Table 1, and its percentages based on CeA and BNST cells. All main findings have a claim, and every claim comes from this paper.
- **Main figures not seen:** the main article's PDF was not supplied, so I checked Figures 1 to 8 only through their legends and Figures S3 to S5.

## End of run

13 turns, 2 minutes, $1.37 at API prices, result: success.
