# feng-2021 · claims-check · run 52989375820

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt claims/feng-2021.yaml; python tools/claims_check.py claims/feng-2021.yaml paper/*.txt; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/feng-2021.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Feng, Gan, Yi, Ell, Roark, Wang, Wong & Chandrasekaran (2021), "Neural dynamics
2	# underlying the acquisition of distinct auditory category structures", NeuroImage,
3	# doi:10.1016/j.neuroimage.2021.118565. Data in OpenNeuro ds003764.
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-31, protocol as stated in docs/protocol.md.
7	#
8	# Text read: paper/10.1016-j.neuroimage.2021.118565.txt, the paper as served by PubMed Central
9	# (PMC8785192, an author manuscript, flattened from JATS). It holds the main text, the Methods, the
10	# legends of Figures 1 to 6 and Table 1. No PDF or figure image was supplied, so nothing is read off a
11	# plot. The figure legends stand under the heading "Supplementary Material" in the text, but they are
12	# those of the main figures.
13	#
14	# Not supplied and not read: the supplement (NIHMS1769641-supplement-Supplementary_Material.docx,
15	# Figures S1 to S6). Europe PMC did not serve it. It holds the RDM construction (S1), the behavioural
16	# RSA fits (S2), diagrams and detailed results of the strategy models (S3), the feedback maps (S4), the
17	# sound maps (S5) and the inverted-U variants (S6). The main findings, their statistics and the Methods
18	# are in the main text, so claims were written. The claims whose maps are only in the supplement
19	# (figs4a, figs4b, figs5a, figs5b, figs5cd) and brsa-increases-over-blocks rest on the sentences of the
20	# Results. The results of the inverted-U variants (Figure S6B) are not stated in the text and have no
[... 1017 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; ls paper; python tools/claims_check.py claims/feng-2021.yaml paper/*.txt | tail -5; grep -n -i -A60 'Reader' docs/protocol.md | head -330
```

**Agent calls Bash**

```bash
head -c 45000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +45001 paper/*.txt | head -c 50000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2021.118565.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 145,175p docs/protocol.md; grep -n -A12 '^checks' claims/a*.yaml | head -80; git status --short | head
```

```
the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
     its own findings, from its analysis of those data. Its findings on
     recordings of its own, or on other data, are `data: elsewhere` when they
     are public and blocked as `data_missing` when not; the claims the
     reused dataset can test are the ones the attempt is about.

[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
from math import log,sqrt
def sols(t): return [(a,b,180-a-b) for a in range(1,179) for b in range(1,180-a) if abs(((a-60)**2+(b-60)**2+(120-a-b)**2)/60-t)<.001]
A,B=sols(25.733),sols(70.533);n=0
for a in A:
  for b in B:
    f=lambda i,j:log(a[i]/a[j])-log(b[i]/b[j]); s=lambda i,j:sqrt(1/a[i]+1/a[j]+1/b[i]+1/b[j])
    if abs(f(0,1)-2.718)<.0015 and abs(f(0,2)-2.239)<.0015: print(a,b,f(1,2),s(0,1),s(0,2),s(1,2))
print(len(A),len(B),1359/27,738/27)
try:
  from scipy.stats import f as F
  P={k:F.sf(k,5,348) for k in (9.41,5.15,4.90,4.76,3.58,2.94,2.51)}
  l=sorted([9.41,5.15,4.90,4.76,3.58,3.58,2.94,2.51],reverse=True)
  for m in (18,12,6): print(m,[(k,round(P[k]*m/(i+1),4)) for i,k in enumerate(l)])
  print(P)
except ImportError as e: print(e)
E
grep -n -i 'github\|osf\|openneuro\|code avail\|data avail' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
from math import lgamma,exp,log
def pdf(x,a=5,b=348):
  return exp(a/2*log(a/b)+(a/2-1)*log(x)-(a+b)/2*log(1+a*x/b)-lgamma(a/2)-lgamma(b/2)+lgamma((a+b)/2))
def sf(x):
  n=20000;h=(60-x)/n
  return h/3*sum((1 if i in(0,n) else 4 if i%2 else 2)*pdf(x+i*h) for i in range(n+1))
l=[9.41,5.15,4.90,4.76,3.58,3.58,2.94,2.51]
for m in (18,12,6): print(m,[(k,round(sf(k)*m/(i+1),4)) for i,k in enumerate(l)])
print("block over 6",[(k,round(sf(k)*6/(i+1),4)) for i,k in enumerate([9.41,4.90,3.58])])
print("inter over 6",[(k,round(sf(k)*6/(i+1),4)) for i,k in enumerate([5.15,4.76,3.58,2.94,2.51])])
E
```

```
18 [(9.41, 0.0), (5.15, 0.0013), (4.9, 0.0014), (4.76, 0.0014), (3.58, 0.013), (3.58, 0.0108), (2.94, 0.0333), (2.51, 0.0673)]
12 [(9.41, 0.0), (5.15, 0.0009), (4.9, 0.001), (4.76, 0.001), (3.58, 0.0086), (3.58, 0.0072), (2.94, 0.0222), (2.51, 0.0449)]
6 [(9.41, 0.0), (5.15, 0.0004), (4.9, 0.0005), (4.76, 0.0005), (3.58, 0.0043), (3.58, 0.0036), (2.94, 0.0111), (2.51, 0.0224)]
block over 6 [(9.41, 0.0), (4.9, 0.0007), (3.58, 0.0072)]
inter over 6 [(5.15, 0.0009), (4.76, 0.001), (3.58, 0.0072), (2.94, 0.0194), (2.51, 0.0359)]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/feng-2021.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""# - N3. All printed peaks lie on one 3 mm grid except two. The y of 34 for the L.STG in the slope analysis
#   fits the grid and the region only as -34. The z of -13 for L.MOG fits the grid as 13, so its sign may
#   be wrong; the text gives no second value.
""","""# - N3. All printed peaks lie on one 3 mm grid except one. The y of 34 for the L.STG in the slope analysis
#   fits the grid and the region only as -34. The two cluster sizes of that analysis, 1,359 and 738 mm3,
#   are not whole multiples of 27 mm3, so the 3 mm voxel size is an inference from the peaks and not a
#   value the paper gives.
""")
r("""(-30, -85, -13; see header note N3 on its z) and""","""(-30, -85, 13) and""")
r("""#   not say which make the IFG; the readings are all three, or the opercular and triangular parts.
""","""#   not say which make the IFG; the readings are all three, or the opercular and triangular parts. The
#   atlas is cited as Rolls et al., 2015, the revised AAL (AAL2), so that version is used.
""")
r("""within
    tolerance under one reading. Partially reproduced when both increases hold at p < 0.05 but a mean
    is out of tolerance.""","""within
    tolerance under one reading. Partially reproduced when both increases hold at p < 0.05 but a test
    has p of 0.001 or more or a mean is out of tolerance.""")
r("""    significant for response time). Reproduced when neither""","""    significant for response time). The readings of O1 and O2 apply as in accuracy-main-effect-block, and
    each is shown. Reproduced when neither""")
r("""    The perceptual dissimilarity matrices of the II and RB structures are almost identical (r = 0.97).""",
"""    The perceptual dissimilarity matrices of the II and RB structures are correlated almost at the
    ceiling (r = 0.97).""")
r("""    against the accuracy over the same two blocks. The coefficient is not named; the readings are (a)
    Pearson and (b) Spearman. No correction""","""    against categorization accuracy. The text does not say over which blocks the accuracy is taken; the
    readings are (c) the same two blocks, as the correlations are given per block pair "across training
    blocks", or (d) all six blocks, as it is called "individual learning success". The coefficient is not
    named; the readings are (a) Pearson and (b) Spearman. No correction""")
r("""    under one reading all four correlations""","""    under one combination of readings all four correlations""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - fig6a-rb-decreasing and header N3. The L.MOG peak was given as z = -13 and the paper was said to have a possible sign error. Table 1 prints z = 13, so the peak is corrected and the remark removed.
  - Header N3. Added that the cluster sizes of the slope analysis (1,359 and 738 mm3) are not multiples of 27 mm3, so the 3 mm voxel size is an inference from the peaks and not a value of the paper.
  - Header, ROI analysis. Added the atlas version, since the Methods (Univariate activation analysis, last paragraph) cite Rolls et al., 2015, for AAL. That this is the AAL2 revision is general knowledge, as the text supplied has no reference list.
  - fig1c-accuracy-increases, criterion. Both increases at p < 0.05 with a p of 0.001 or more and all means within tolerance had no outcome; it is now partially reproduced.
  - accuracy-no-group-difference, criterion. It did not say that the open details O1 and O2 apply; added.
  - rdm-ii-rb-correlation, statement. "Almost identical" said more than the paper, which calls the correlation "almost at the ceiling"; reworded.
  - fig4c-ii-brain-behaviour, criterion. Accuracy over the same two blocks was stated as the paper's method, but the text does not say which blocks the accuracy covers; now open with two readings. The claims fig4c-ii-correlation-grows and fig4c-rb-no-brain-behaviour use the same correlations.
  - Checked without change, header N1 and N2. The strategy counts are the only ones that give both chi-square values and the first two regression coefficients, and the q values follow from a Benjamini-Hochberg correction over 18 tests.
  - Not settled, the supplement (Figures S1 to S6) was not supplied. The regions of figs5b-sound-activation-decreases-ii are read from the Discussion, and the maps behind the figs4 and figs5 claims could not be checked.
  - Not settled, fig3c-roi-interaction. The paper calls the putamen significant at q = 0.067 and gives no threshold that allows it; the uncorrected p < 0.05 for that region is this file's choice.
  - Not settled, fig3c-roi-main-effect-block. The paper says the decrease holds in both groups but also that frontoparietal activation increased in RB learners, so the change per group is reported and does not decide.
  - Not settled, the voxel threshold of every map but Figure 5, the factorial model, the searchlight radius and the way two blocks are combined (O5 to O8) are not in the text. The readings named are kept.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/feng-2021.yaml paper/*.txt; grep -n -i 'rather\|—' claims/feng-2021.yaml; git diff --stat; python -c "
import yaml;d=yaml.safe_load(open('claims/feng-2021.yaml'));print(d['checks'][0]['date'],all(isinstance(c,str) for c in d['checks'][0]['changes']))"
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt (`ready: true`).** I corrected one misread value and a few smaller points. The statements, sources, statistics and expected values otherwise match the paper.

**Checker result:** `claims/feng-2021.yaml: 39 claims, 39 quotes, 47 statistical values, 0 problems` (same before and after my edits)

**Changes**
- **`fig6a-rb-decreasing` and header N3:** the L.MOG peak was given as z = -13, with a remark that the paper might have a sign error. Table 1 prints z = 13, so I corrected the peak and removed the remark.
- **Header N3:** the slope analysis cluster sizes (1,359 and 738 mm³) are not multiples of 27 mm³. The 3 mm voxel size is now described as inferred from the peaks, not given by the paper.
- **Header, ROI analysis:** I added the atlas version, AAL2. The paper cites Rolls et al., 2015; that this is AAL2 is general knowledge, and the check entry says so.
- **`fig1c-accuracy-increases`:** increases at p < 0.05 but not p < 0.001, with all means in tolerance, had no outcome. That case is now partially reproduced.
- **`accuracy-no-group-difference`:** the criterion now says that open details O1 (trials without a response) and O2 (random effects) apply.
- **`rdm-ii-rb-correlation`:** "almost identical" said more than the paper, so it now reads "correlated almost at the ceiling".
- **`fig4c-ii-brain-behaviour`:** the paper does not say which blocks the accuracy covers. This is now open, with two readings: the same two blocks, or all six. It also affects the two other Figure 4C claims.

**Coverage:** each main finding has a claim, and none comes from outside this paper. The strategy counts (N1) and the FDR correction over 18 tests (N2) hold when recomputed.

**Still open**
- **Supplement:** Figures S1 to S6 were not supplied. The `figs4` and `figs5` claims rest on the Results text, and the regions of `figs5b-sound-activation-decreases-ii` are read from the Discussion.
- **Putamen interaction:** the paper calls it significant at q = 0.067 without a threshold that allows it. Uncorrected p < 0.05 is this file's choice.
- **Block effect in the ROIs:** the paper reports decreases in both groups, but also increasing frontoparietal activation in RB learners. The change per group is reported and does not decide the outcome.
- **Imaging methods:** the paper leaves four details open, and the file names readings for each:
  - the voxel threshold for every map except Figure 5
  - the factorial model
  - the searchlight radius
  - how two blocks are combined

Nothing was committed or pushed.

## End of run

11 turns, 2 minutes, $1.01 at API prices, result: success.
