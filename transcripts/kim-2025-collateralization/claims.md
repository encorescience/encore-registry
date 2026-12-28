# kim-2025-collateralization · claims · run 52222415413

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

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

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2025.113089.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/kim-2025-collateralization.yaml; grep -n "kim-2025-coll" -A8 papers/keys.yaml; ls claims/kim-2025-c* questions/kim-2025-c*; git log --oneline -3; sed -n 1,80p tools/claims_check.py
```

```
total 3744
drwxr-xr-x  2 runner runner    4096 Dec 28 04:21 .
drwxr-xr-x 20 runner runner    4096 Dec 28 04:22 ..
-rw-r--r--  1 runner runner 3741103 Dec 28 04:21 10.1016-j.isci.2025.113089.supp-mmc1.pdf
-rw-r--r--  1 runner runner   81291 Dec 28 04:21 10.1016-j.isci.2025.113089.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.isci.2025.113089
title: Collateralization patterns of principal basolateral amygdala neurons delineate distinct output
  streams
datasets:
- archive: dandi
  id: '001514'
  relation: primary
46:  10.1016/j.isci.2025.113089: kim-2025-collateralization
47-  10.1016/j.isci.2026.117632: werner-2026
48-  10.1016/j.isci.2026.117712: meng-2026
49-  10.1016/j.jneumeth.2025.110467: choi-2025
50-  10.1016/j.neuroimage.2020.116705: fedele-2020
51-  10.1016/j.neuroimage.2022.119123: boran-2022
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pp; cat schemas/claims.schema.json; python - <<'E'
import os
try:
    import fitz
    d=fitz.open('paper/10.1016-j.isci.2025.113089.supp-mmc1.pdf')
    for i in (3,4,5): d[i].get_pixmap(dpi=130).save(f"{os.environ['TMPDIR']}/pp/p{i+1}.png")
except Exception as e: print(repr(e))
try:
    from scipy import stats as s
    print([ (d,round(s.f.sf(4.08,4,d),4)) for d in range(8,18)])
    for h in (12.04,10.65,5.81,9.13,10.52,6.21,7.33,6.38): print(h, s.chi2.sf(h,2))
    print(s.chi2.sf(30.29,4), s.chi2.sf(279.25,89), s.chi2.sf(91.49,17))
except Exception as e: print(repr(e))
E
which pdftoppm; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://api.dandiarchive.org/api/dandisets/001514/versions/0.250712.1457/info/ | python -c "
import json,sys
d=json.load(sys.stdin); m=d.get('metadata',d); print(m.get('name')); print(m.get('description')); print(m.get('version'))"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2025.113089.supp-mmc1.pdf",
 "pages": "4-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2025.113089.supp-mmc1.pdf",
 "pages": "7-8"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2025.113089.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pymupdf scipy 2>&1 | tail -3; mkdir -p $TMPDIR/pp; $TMPDIR/v/bin/python - <<'E'
import os,fitz
from scipy import stats as s
d=fitz.open('paper/10.1016-j.isci.2025.113089.supp-mmc1.pdf')
for i in (3,4,5): d[i].get_pixmap(dpi=170).save(f"{os.environ['TMPDIR']}/pp/p{i+1}.png")
print([(k,round(s.f.sf(4.08,4,k),4)) for k in range(8,18)])
for h in (12.04,10.65,5.81,9.13,10.52,6.21,7.33,6.38): print(h, s.chi2.sf(h,2))
print(s.chi2.sf(30.29,4), s.chi2.sf(279.25,89), s.chi2.sf(91.49,17))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper, supplement and figures are read, and the printed counts in Figures S4 and S5 reproduce the paper's percentages, which settles the denominators. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/kim-2025-collateralization.yaml <<'E'
# Claims for Kim, Huerta-Ocampo, Urena, Yamamoto & Pare (2025), iScience 28, 113089.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text of the published article as served by Europe PMC (PMC12341625, open access
# JATS, flattened), with its STAR Methods, figure legends and Table 1, and the supplement (mmc1.pdf,
# Figures S1 to S5 and Tables S1 to S3), whose figures were also read as images. The PDF of the main
# article was not supplied, so the images of Figures 1 to 8 were not seen. Figure 7's counts by BLA
# nucleus are printed in Figures S4 and S5, and Figure 3's averages are drawn again in Figure S3.
# Code: none. The paper says "This study did not report original code."
# The reader saw the archive's title and description of the dataset, and none of its files or data.
# The paper cites version 0.250712.1457 of DANDI:001514, as "all raw epifluorescence and confocal
# microscopy data used for this study".
#
# DATA THE PAPER USED
# Long-Evans rats of either sex, 300 to 350 g on delivery. Coronal sections of 80 um.
# Viral tracing: 68 rats, of which 20 with infusions confined to their targets are reported.
#   Strategy 1: AAVrg.pgk.cre in a BLA target, AAV1.CAG.FLEX.tdTomato in the BLA (tdTomato axons).
#   Strategy 2: AAVrg.pgk.cre in a BLA target, AAV1.EF1a.Flpo with AAV8.hSyn.Con/Fon.EYFP in the BLA
#   (EYFP axons, amplified with an Alexa 488 anti-GFP antibody). Retrobeads mark the retro-AAV site.
#   Rats (strategy 1 + strategy 2, Table S2): mPFC 2+2, AIC 2+2, dStr 4+2, vSBC/vHip 3+0, VMH 2+1.
#   Imaged at 4X (Keyence BZ-X810 epifluorescence), antero-posterior levels +6 to -7 mm.
#   Survival three weeks usually. Tests of AAV9.CAG.LSL.tdTomato and of 4.5 and 6 weeks are in Fig. S1.
# Retrograde tracing: 41 rats, of which 9 are reported (Table S3). FB fast blue, RR red retrobeads,
#   CTB cholera toxin subunit b (Cy5). Imaged at 20X (Olympus FV1000 confocal), three z levels 10 um apart.
#   Rat 26: CTB mPFC, RR NLOT, FB nAc.   Rat 29: FB mPFC, CTB NLOT, RR nAc.
#   Rat 31: CTB mPFC, RR NLOT, FB dStr.  Rat 32: CTB mPFC, RR NLOT, FB dStr.
#   Rat 9:  FB mPFC, RR nAc, CTB IPAC.   Rat 13: CTB mPFC, FB nAc, RR IPAC.
#   Rat 17: RR VMH, CTB CeA, FB BNST.    Rat 12: RR VMH, FB BNST.   Rat 10: CTB CeA, FB BNST.
#   Summing Figures S4 and S5 over LA, BL and BM gives the percentages of Figure 7, which identifies its
#   panels: A rat 26, B rat 32, C rat 13, D rat 17, E rat 12, F rat 10.
#
# TWO MEASURES ARE USED THROUGHOUT. Each is written out in full in one claim, and the others refer to it:
#   the axon density measure in `first-stream-common-targets`; the cell counts in `fig7a-nlot-mpfc-nac`.
#
# ARITHMETIC OF THE PAPER'S STATISTICS, computed from its printed numbers alone
#   - The Kruskal-Wallis H for infusion site (30.29, df 4) is larger than 19, the most that 20 values, one
#     per rat, can give (H is at most N - 1). It cannot be a test on one value per rat.
#   - The Friedman statistic (91.49, df 17) is larger than 85, the most that five blocks, one per infusion
#     site, can give. The blocks are not the five site averages.
#   - The per-region H values (at most 12.05) fit one value per rat in groups of 14, 3 and 3 (at most 12.39).
#   - F = 4.08 with 4 and 15 degrees of freedom (five sites, 20 rats) has p = 0.020; the paper prints
#     p = 0.028, which would need about 11 error degrees of freedom. The paper gives no error df.
#   - The Benjamini-Hochberg procedure at 0.05 on the 18 printed p-values keeps 10 regions. The paper
#     reports 7, at a threshold of 0.0052 that it attributes to a "Bonferroni-Hochberg correction".
#
# Not made into a claim: the inter-observer Pearson correlation of 0.87 (Methods, Imaging), which describes
# the reliability of the measure.
schema_version: 2
paper: doi:10.1016/j.isci.2025.113089
claims:
- id: first-stream-common-targets
  statement: Retro-AAV infusions in the mPFC, the anterior insula or the dorsal striatum each give marked
    anterograde labeling of BLA axons in a common array of targets, namely the NLOT, olfactory tubercle,
    claustrum, IPAC, ventral and dorsal striatum, and lateral anterior BNST.
  source: Results, Extensive axonal collateralization, paragraph 1; Figures 2A to 2C, 3 and S3A to S3D
  quote: Retro-AAV infusions in the mPFC ( Figure 2 A), anterior insula ( Figure 2 B), and dStr ( Figure 2
    C) resulted in marked anterograde labeling in a common array of subcortical structures ... It included
    the NLOT, 16 , 17 OT, 18 , 19 claustrum, IPAC, 20 , 21 vast territories of the ventral and dorsal
    striatum, 22 , 23 and the lateral part of the anterior BNST
  criterion: >-
    Axon density measure (Methods, Imaging; legends of Figures 3 and S3). 4X epifluorescence sections; in
    each region of interest, ImageJ detects linear structures (labeled fibers) and yields a binary image
    with the background excluded; the ratings of two observers are averaged; values are weighted by the
    intensity of the labeling in the infusion sites before averaging, because EYFP (strategy 2) is dimmer
    than tdTomato (strategy 1). Antero-posterior levels in mm from bregma are AIC, PL and IL +3.72, OT
    +1.68, nAc and Cl +1.32, BNST-L and BNST-M -0.12, NLOT -1.08, IPAC -1.20, dStr -1.32, LH -1.92, VMH
    -2.04, MD -2.28, CeA -2.76, vHip -4.80 (-6.60 for stratum lacunosum-moleculare), Ent-L -6.00, vSBC
    -6.60. Rats are the 14 with mPFC (4), AIC (4) and dStr (6) infusions (Table S2).
    Open in the paper, with the readings its text allows. Normalized intensity is (a) the fraction of the
    region covered by the binary fiber mask, as percent, or (b) the mean gray value of the masked fibers
    over the region, less background. The weighting (a) divides each rat's values by its own infusion-site
    intensity, or (b) scales strategy 2 values by the ratio of the two strategies' mean infusion-site
    intensities. The infusion site whose labeling is the weight is (a) the BLA or (b) the retro-AAV site.
    The ImageJ function, its threshold, the drawing of the regions, and the number of areas sampled (Figure
    S3 says at least 3 from at least 3 experiments) are not given either; the atlas is Paxinos and Watson,
    and boundaries come from adjacent cresyl violet sections (Methods, Tissue processing).
    Decision. The paper sets no threshold for "marked", so its own contrast is used, between these targets
    and the regions it calls unlabeled in the same paragraph (Ent-L, vHip, vSBC, VMH). Reproduced when, for
    each of the three infusion sites, the mean density in each of OT, NLOT, IPAC, Cl, nAc, dStr and BNST-L
    is above the mean in every one of those four regions. Partially reproduced when that holds for one or
    two infusion sites, or for at least four of the seven targets at all three. Values per rat are shown.
- id: first-stream-unlabeled-regions
  statement: After retro-AAV infusions in the mPFC, anterior insula or dorsal striatum, labeling is absent
    or extremely sparse in the rhinal cortices, ventral hippocampus, subiculum and VMH.
  source: Results, Extensive axonal collateralization, paragraph 1; Figures 3 and S3B to S3D
  quote: Labeling was absent or extremely sparse in the rhinal cortices, vHip, subiculum, and VMH.
  criterion: >-
    Axon density measure, its open details and the 14 rats as in first-stream-common-targets. The paper
    tests this absence with no statistic and gives no threshold for "extremely sparse". Its comparison is
    with the labeled targets of the same rats. Reproduced when, for each of the three infusion sites, the
    mean density in each of Ent-L, vHip, vSBC and VMH is below the mean in every one of OT, NLOT, IPAC, Cl,
    nAc, dStr and BNST-L. Partially reproduced when that holds for one or two infusion sites. The
    density in each region, with its SEM, is given as a fraction of the mean of the seven targets, and the
    sections are shown. The rhinal cortices are measured by the paper in Ent-L only; the perirhinal
    cortex was "not directly examined" (Results, Intersectional viral tracing strategy, paragraph 2).
- id: first-stream-cea-stria-terminalis
  statement: After infusions in the mPFC, anterior insula or dorsal striatum, the labeling seen in the
    central amygdala is largely restricted to the intra-amygdala sector of the stria terminalis.
  source: Results, Extensive axonal collateralization, paragraph 1; Figure 2, right column
  quote: Although labeling was observed in the CeA, it was largely restricted to the intra-amygdala sector
    of the stria terminalis
  criterion: >-
    The paper shows this with representative sections at the CeA level (-2.76 mm, Methods, Imaging) and no
    measure. Using the fiber mask of first-stream-common-targets, the density inside the intra-amygdala
    stria terminalis is compared with the density in the rest of the CeA, in each rat with an mPFC, AIC or
    dStr infusion. "Largely restricted" can be read as (a) more than half of the labeled fiber area of the
    CeA lies in the stria, or (b) the density is higher in the stria than outside it. Reproduced when,
    under one reading, this holds in the mean of each of the three infusion groups; partially reproduced
    when it holds in one or two. The outline of the stria is not defined in the paper and is drawn from the
    atlas and cresyl violet sections.
- id: first-stream-cortex-striatum-reciprocal
  statement: Dorsal striatal infusions also label axons in the mPFC and anterior insula, and infusions in
    either cortical site label the striatum markedly, while mPFC infusions give only weak to moderate
    labeling in the anterior insula and vice versa.
  source: Results, Extensive axonal collateralization, paragraph 2; Figures 3 and S3A to S3D
  quote: retro-AAV infusions in the striatum also resulted in anterograde labeling in the mPFC and anterior
    insula. Pointing to a degree of differentiation within the first output stream depending on where BLA
    neurons project in the prefrontal cortex, retro-AAV infusions in the mPFC resulted in weak to moderate
    anterograde labeling in in the anterior insula and vice versa. Yet, retro-AAV infusions in both of
    these cortical sites resulted in marked anterograde labeling in the striatum and reciprocally
  criterion: >-
    Axon density measure, open details and rats as in first-stream-common-targets; the mPFC is the PL and
    IL regions. No threshold is given for "weak to moderate" or "marked", so the paper's own contrast is
    used. Reproduced when (1) after dStr infusions the mean density in PL, IL and AIC is above that in each
    of Ent-L, vHip, vSBC and VMH, and (2) mean density in AIC after mPFC infusions, and in PL and IL after
    AIC infusions, is below the density in the striatum after the same infusions. "Striatum" can be read as
    (a) dStr or (b) the mean of dStr and nAc. Partially reproduced when only (1) or only (2) holds.
- id: collateral-weaker-than-infusion-site
  statement: The collateral labeling after infusions in components of the first output stream is always less
    intense than the labeling at the infusion site itself.
  source: Discussion, Differential contribution of LA, BL, and BM, paragraph 2; Discussion, The BLA
    contributes distinct output streams, paragraph 1; Figures 3 and S3
  quote: the collateral labeling seen after retro-AAV infusions in components of the first output stream
    was always of lower intensity than at the retro-AAV infusion site
  criterion: >-
    Axon density measure, open details and rats as in first-stream-common-targets, for the mPFC (PL and IL),
    AIC and dStr infusions. The paper allows two readings. (a) Within an infusion group, every other region
    has a lower mean density than the infused region, as the quoted sentence says. (b) Each of mPFC, AIC
    and dStr is labeled less when another of the three was infused than when it was itself infused, as the
    earlier paragraph says ("albeit at a lower intensity than when the infusion was done there"). Reproduced
    when one reading holds without exception for all three sites. Partially reproduced when, under the better
    reading, it holds for one or two sites. Figure S3B to S3D draws a higher mean in NLOT than in the infused
    region for all three sites, which is against reading (a); this is an inconsistency within the paper.
- id: fig4-midline-thalamus-strategy1
  statement: With the Cre-dependent strategy, midline thalamic neurons are labeled after mPFC, dorsal
    striatal and anterior insula infusions, most densely in the interanteromedial nucleus and also in the
    central medial and paraventricular nuclei.
  source: Results, Extensive axonal collateralization, paragraph 3; Figure 4A to 4C, left column
  quote: one group of non-BLA neurons was labeled in these three experiments ... midline thalamic neurons
    that were most concentrated in the interanteromedial thalamic nucleus (IAM) but were also present in
    the central medial (CMT) and paraventricular (PVT) thalamic nuclei
  criterion: >-
    Strategy 1 rats with mPFC (2), AIC (2) and dStr (4) infusions (Table S2); tdTomato-labeled cell bodies
    counted in IAM, CMT and PVT on the sections that show them. The paper gives no counts, no levels and no
    counting rule for this. "Most concentrated" can be read as (a) most cells or (b) most cells per area.
    Reproduced when labeled cell bodies are present in the midline thalamus for each of the three infusion
    sites, are found in all three nuclei, and are most concentrated in IAM under one reading. Partially
    reproduced when they are present for each infusion site and IAM is not the most concentrated, or when
    they are present for only one or two sites.
- id: fig4-no-thalamic-label-strategy2
  statement: When the reporter requires both Cre and Flp, no labeled neurons are seen in the midline
    thalamus after mPFC, dorsal striatal or anterior insula infusions.
  source: Results, Extensive axonal collateralization, paragraph 4; Figure 4A to 4C, middle column
  quote: no retrograde labeling was observed in the midline thalamus with this approach whether the
    retro-AAV was infused in the mPFC ( Figure 4 A), dStr ( Figure 4 B) or anterior insula ( Figure 4 C).
  criterion: >-
    A claim of absence that the paper judges by inspection, with no test. Strategy 2 rats with mPFC (2), AIC
    (2) and dStr (2) infusions (Table S2); EYFP-labeled cell bodies are looked for in IAM, CMT and PVT, the
    nuclei of fig4-midline-thalamus-strategy1, by the same rule and at the same levels as there. Reproduced
    when none is found in any rat. Not reproduced when any is found; the number per section is given beside
    that of the strategy 1 rats either way.
- id: fig4-collaterals-persist-strategy2
  statement: With the Cre and Flp strategy, pronounced anterograde labeling remains in the same array of
    structures, including the NLOT, nucleus accumbens, olfactory tubercle, IPAC and lateral BNST.
  source: Results, Extensive axonal collateralization, paragraph 4; Figure 4A to 4C, right column
  quote: pronounced anterograde labeling was seen in the same array of structures as in the prior
    experiments, including NLOT, nAc, OT, IPAC, and BNST-L
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets, on the six strategy 2 rats with
    mPFC, AIC and dStr infusions only, before weighting, since one strategy is looked at alone. No threshold
    is given for "pronounced". Reproduced when, for each infusion site, the mean density in each of NLOT,
    nAc, OT, IPAC and BNST-L is above the mean in every one of Ent-L, vHip, vSBC and VMH. Partially
    reproduced when that holds for one or two infusion sites, or for at least three of the five targets at
    all three.
- id: vsbc-little-collateral-labeling
  statement: After retro-AAV infusions in the ventral subiculum or ventral hippocampus, little to no
    labeling is seen in the targets of the first output stream, except in the NLOT in one of three rats.
  source: Results, Limited axonal collateralization, paragraph 2; Figures 3, 5A, S3A and S3F
  quote: After retro-AAV infusions in the vSBC or vHip, little to no labeling was observed in the targets of
    the first output stream ( Figure 5 A) except for NLOT ( Figure 3 ), a deviation seen in only one of
    three subjects
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets; the 3 vSBC/vHip rats against
    the 4 mPFC, 4 AIC and 6 dStr rats (Table S2). The paper gives no threshold for "little to no" and no
    pairwise test, so its comparison with the first output stream (Figures 3 and S3A) is used. Reproduced
    when the mean density after vSBC/vHip infusions in each of OT, IPAC, Cl, nAc, dStr, BNST-L, AIC, PL and
    IL is below the mean after mPFC, after AIC and after dStr infusions, and exactly one of the three rats
    has NLOT density above the range of its own other first-stream targets. Partially reproduced when the
    first part holds for at least five of the nine regions, or holds in full without the NLOT part.
- id: vsbc-low-in-infused-and-rhinal
  statement: After vSBC or vHip infusions, axonal labeling stays very low even in the infused regions and in
    the rhinal cortices.
  source: Results, Limited axonal collateralization, paragraph 2; Figures 3, 5E, 5F and S3F
  quote: Even in the vSBC and vHip, where the retro-AAV was infused, or in related cortical regions (rhinal
    cortices; Figures 5 E and 5F), axonal fluorescence intensity remained very low
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets. No threshold is given for "very
    low"; the paper's comparison is with the other rows of Figure 3. Reproduced when, after vSBC/vHip
    infusions, the mean density in vSBC, in vHip and in Ent-L is each below the mean density that the mPFC
    (PL and IL), AIC, dStr and VMH infusions give in their own infused region. Partially reproduced when
    that holds for one or two of the three regions. The stratum lacunosum-moleculare, which the paper sets
    apart as the sole exception, is left out of vHip in one reading and included in the other, since the
    Methods list it at its own level (-6.60 mm) and do not say which enters the vHip value of Figure 3.
- id: fig5cd-lacunosum-moleculare
  statement: Within the ventral hippocampus, vSBC or vHip infusions give substantial anterograde labeling in
    the stratum lacunosum-moleculare, the sole exception to the low labeling.
  source: Results, Limited axonal collateralization, paragraph 2; Figures 5C and 5D
  quote: The sole exception was stratum lacunosum-moleculare of the vHip where substantial anterograde
    labeling was observed after retro-AAV infusions in the vSBC ( Figures 5 C and 5D) or vHip
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets, in the 3 vSBC/vHip rats, with
    the stratum lacunosum-moleculare at -6.60 mm (Methods, Imaging) and the other vHip layers that Figure 5
    names (oriens, pyramidale, radiatum) on the same section. Reproduced when the density in the stratum
    lacunosum-moleculare is above that in each other layer in the mean of the three rats and in at least two
    of them. Partially reproduced when only the mean or only the count of rats satisfies this.
- id: vmh-intermediate-labeling
  statement: VMH infusions give more intense labeling than vSBC or vHip infusions, but generally weaker and
    more circumscribed labeling than infusions of the first output stream.
  source: Results, Limited axonal collateralization, paragraph 3; Figures 3, 5B and S3
  quote: Although retro-AAV infusions in the VMH resulted in more intense anterograde labeling than vSBC or
    vHip infusions, it was generally weaker and more circumscribed than in the first output stream
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets; 3 VMH rats, 3 vSBC/vHip rats
    and the 14 first-stream rats. The paper does not say over which regions the intensity is compared. The
    readings are (a) the mean density over all 18 regions of Figure 3 and (b) the mean over the regions that
    were not infused. "More circumscribed" is read from Figure S3A as fewer regions labeled; no threshold is
    given, so the number of the 18 regions whose mean is above half of the group's highest mean is
    given and does not decide the outcome. Reproduced when, under one reading, the VMH group mean lies
    above the vSBC/vHip mean and below the mean of each of the mPFC, AIC and dStr groups. Partially
    reproduced when only one of the two orderings holds.
- id: vmh-collaterals-md-bnst
  statement: BLA neurons that project to the VMH contribute substantial collateral projections to the
    mediodorsal thalamic nucleus and the anterior BNST.
  source: Results, Limited axonal collateralization, paragraph 3; Figures 3, 5B and S3E
  quote: BLA neurons innervating the VMH contributed substantial collateral projections to the mediodorsal
    thalamic nucleus (MD; Figures 3 and 5 B, right panel) and the anterior BNST
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets; the 3 VMH rats (Table S2). No
    threshold is given for "substantial"; the paper's contrasts are with the other regions and with the
    other infusion groups (Figure 3). Reproduced when, after VMH infusions, the mean density in MD and in
    the anterior BNST is each above the mean of the regions the paper calls little labeled in this group
    (Discussion, The BLA contributes distinct output streams, paragraph 2; targets of the first stream,
    vHip and Ent-L), and MD density is higher than after each of the other four kinds of infusion. The
    anterior BNST can be read as (a) BNST-M or (b) the mean of BNST-M and BNST-L; in both, BNST-L is left
    out of the little-labeled regions. Partially reproduced when this holds for one of MD and BNST.
- id: fig5hi-bnst-medial-vs-lateral
  statement: VMH infusions label the anteromedial BNST much more than the lateral BNST, in contrast with the
    first output stream.
  source: Results, Limited axonal collateralization, paragraph 3; Figures 5H, 5I and S3
  quote: in contrast with the first output stream, the BNST labeling was much more intense in its
    anteromedial part (BNST-M) than in BNST-L
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets, at -0.12 mm. The paper gives no
    test of the two parts against each other. Reproduced when the mean density after VMH infusions is higher
    in BNST-M than in BNST-L, in the mean and in at least two of the 3 rats, and the mean over the first
    stream is not. The first stream can be read as (a) the 14 rats pooled or (b) each of the mPFC, AIC and
    dStr groups. Partially reproduced when only the VMH part holds. The ratio of the two parts is given for
    each group.
- id: fig5g-vmh-cea-labeling
  statement: VMH infusions label the central amygdala, and unlike in the first output stream the labeling is
    not confined to the intra-amygdala sector of the stria terminalis.
  source: Results, Limited axonal collateralization, paragraph 3; Figure 5G, compared with Figure 2, right
    column
  quote: labeling was also seen in CeA but differing from the first output stream, it was not confined to
    the intra-amygdaloid sector of the stria terminalis
  criterion: >-
    The measure, the two readings and the undefined outline of first-stream-cea-stria-terminalis, on the 3
    VMH rats. Reproduced when labeled fibers are present in the CeA outside the stria terminalis and the
    group's mean share of labeled fiber area outside the stria (reading a), or ratio of density outside to
    inside (reading b), is higher than in each of the mPFC, AIC and dStr groups. Partially reproduced when it
    is higher than in one or two of them.
- id: mixed-anova-site-and-location
  statement: Collateral labeling depends on the retro-AAV infusion site and on the target location, with a
    significant interaction between the two, in a mixed-model ANOVA.
  source: Results, Limited axonal collateralization, paragraph 4
  quote: This ANOVA revealed a significant effect of infusion site (F = 4.08, df = 4, p = 0.028), of
    locations (F = 7.55, df = 17, p < 0.001), and a significant interaction between the two (F = 5.02, p <
    0.001).
  statistics:
  - about: retro-AAV infusion site
    test: mixed-model ANOVA, between-subject factor
    statistic: F = 4.08, df = 4
    p: 0.028
    n: 20 rats in five infusion groups
  - about: location
    test: mixed-model ANOVA, within-subject factor
    statistic: F = 7.55, df = 17
    p: 0.001
    p_relation: "<"
    n: 18 locations
  - about: interaction of infusion site and location
    test: mixed-model ANOVA
    statistic: F = 5.02
    p: 0.001
    p_relation: "<"
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets, for the 18 regions from OT to
    Ent-L in the 20 rats of Table S2. Mixed-model ANOVA with infusion site (mPFC, AIC, dStr, VMH, vSBC/vHip)
    between subjects and location within subjects (Results; Methods, Statistical analyses, which name
    MATLAB, two-sided tests and a threshold of 0.05). Open in the paper are the error degrees of freedom and
    whether a sphericity correction was used. The readings are (a) uncorrected and (b)
    Greenhouse-Geisser corrected. With 20 rats the error df for site would be 15, for which the
    printed F gives p = 0.020 and not 0.028; the paper does not explain this. Reproduced when both main
    effects and the interaction have p < 0.05. Partially reproduced when one or two of the three do. The F
    values are reported beside the paper's.
- id: nonparametric-site-and-location
  statement: Non-parametric tests confirm the effects of infusion site, of location and of their interaction
    on collateral labeling.
  source: Results, Limited axonal collateralization, paragraph 4
  quote: A Kruskal-Wallis test confirmed the effect of the retro-AAV injection site (H = 30.29, df = 4, p <
    0.001) while a Friedman test confirmed the influence of locations ... Another Kruskal-Wallis test
    defining the interaction subgroups as a between-subject variable confirmed the interaction between the
    injection site and location (H = 279.25, df = 89, p < 0.001).
  statistics:
  - about: retro-AAV infusion site
    test: Kruskal-Wallis
    statistic: H = 30.29, df = 4
    p: 0.001
    p_relation: "<"
  - about: location
    test: Friedman
    statistic: chi-squared = 91.49, df = 17
    p: 0.001
    p_relation: "<"
  - about: infusion site by location subgroups
    test: Kruskal-Wallis
    statistic: H = 279.25, df = 89
    p: 0.001
    p_relation: "<"
  criterion: >-
    The values of mixed-anova-site-and-location. Kruskal-Wallis across the five infusion sites; Friedman
    across the 18 locations; Kruskal-Wallis across the 90 subgroups of site and location (Results; Methods,
    Statistical analyses). The paper does not name the unit of the first test. The readings are (a) one value
    per rat and location (360 values) and (b) one mean per rat (20 values). The printed H of 30.29 cannot
    arise from 20 values, so (a) is the one the paper supports and (b) is shown as a variant. The Friedman
    blocks are the rats. Reproduced when all three tests have p < 0.05 under (a), partially reproduced when
    one or two do. The statistics are reported beside the paper's.
- id: fig3-twelve-of-eighteen-regions
  statement: Fluorescence intensity depends on the retro-AAV infusion site (VMH, vSBC, or mPFC, AIC and dStr
    together) in 12 of 18 targets at an uncorrected threshold of 0.05; the six others are IL, CeA, BNST-L,
    LH, vSBC and Ent-L.
  source: Results, Limited axonal collateralization, paragraph 5; Figure 3 legend
  quote: Using an uncorrected threshold p value of 0.05, this approach confirmed the dependence of
    fluorescence intensity on the retro-AAV infusion site in 12 of the 18 targets considered.
  statistics:
  - {about: OT, test: Kruskal-Wallis, statistic: H = 12.04, p: 0.002}
  - {about: NLOT, test: Kruskal-Wallis, statistic: H = 10.65, p: 0.0048}
  - {about: IPAC, test: Kruskal-Wallis, statistic: H = 12.01, p: 0.0025}
  - {about: AIC, test: Kruskal-Wallis, statistic: H = 11.06, p: 0.0039}
  - {about: Cl, test: Kruskal-Wallis, statistic: H = 12.05, p: 0.0024}
  - {about: PL, test: Kruskal-Wallis, statistic: H = 12.03, p: 0.0024}
  - {about: IL, test: Kruskal-Wallis, statistic: H = 5.81, p: 0.054}
  - {about: CeA, test: Kruskal-Wallis, statistic: H = 3.51, p: 0.17}
  - {about: dStr, test: Kruskal-Wallis, statistic: H = 9.13, p: 0.0104}
  - {about: nAc, test: Kruskal-Wallis, statistic: H = 10.52, p: 0.005}
  - {about: BNST-L, test: Kruskal-Wallis, statistic: H = 3.68, p: 0.159}
  - {about: BNST-M, test: Kruskal-Wallis, statistic: H = 6.21, p: 0.045}
  - {about: VMH, test: Kruskal-Wallis, statistic: H = 7.33, p: 0.026}
  - {about: MD, test: Kruskal-Wallis, statistic: H = 7.33, p: 0.026}
  - {about: LH, test: Kruskal-Wallis, statistic: H = 0.15, p: 0.93}
  - {about: vHip, test: Kruskal-Wallis, statistic: H = 6.38, p: 0.041}
  - {about: vSBC, test: Kruskal-Wallis, statistic: H = 5.79, p: 0.055}
  - {about: Ent-L, test: Kruskal-Wallis, statistic: H = 0.0037, p: 0.99}
  expected:
    quantity: targets of 18 with an effect of infusion site at uncorrected p < 0.05
    value: 12
    tolerance: 1.2
  criterion: >-
    Axon density measure and open details as in first-stream-common-targets. For each of the 18 regions, a
    Kruskal-Wallis test across three groups (Results, same paragraph), VMH (3 rats), vSBC/vHip (3) and
    mPFC, AIC and dStr together (14), on one value per rat. The paper does not state the unit; the printed H
    values fit one value per rat. Figure S3's "at least 3 sampled areas" allows a second reading, one value
    per sampled area, which is shown as well. Reproduced when the number of regions with p < 0.05 is within
    tolerance and at least 10 of the paper's 12 regions are among them. Partially reproduced when 6 or
    more of the paper's 12 are.
- id: fig3-seven-of-eighteen-corrected
  statement: After correction for multiple comparisons (p at or below 0.0052), 7 of the 18 regions still
    depend on the infusion site; by the legend's p-values these are OT, NLOT, IPAC, AIC, claustrum, PL and
    nAc.
  source: Results, Limited axonal collateralization, paragraph 5; Figure 3 legend
  quote: After applying the stringent Bonferroni-Hochberg correction ( p ≤ 0.0052), 7 of 18 regions
    remained significant.
  depends_on:
  - fig3-twelve-of-eighteen-regions
  expected:
    quantity: targets of 18 still significant after correction
    value: 7
    tolerance: 0.7
  criterion: >-
    The p-values of fig3-twelve-of-eighteen-regions. "Bonferroni-Hochberg" names no single procedure. The
    readings are (a) the threshold the paper prints, p at or below 0.0052, (b) Benjamini-Hochberg at a false
    discovery rate of 0.05, and (c) the step-up procedure of Hochberg at a family-wise 0.05. On the paper's
    own p-values (a) gives 7 and (b) gives 10, so (a) is the reading its result supports. Reproduced
    when the count under one reading is within tolerance and at least 6 of the 7 named regions are in it.
    Partially reproduced when 4 or more of the 7 named regions are significant under (a).
- id: fig6-multiple-labeled-neurons
  statement: After infusions of three retrograde tracers in the nAc, mPFC and IPAC of one rat, the BLA holds
    neurons labeled by one, by two and by all three tracers.
  source: Figure 6A to 6D and legend
  quote: Overlay of the blue, white, and red channels, revealing the presence of cells labeled by one, two,
    or three of the tracers.
  criterion: >-
    The rat with FB in nAc, CTB in mPFC and RR in IPAC, which is rat 13 in Table S3. Cells are identified as
    in fig7a-nlot-mpfc-nac. Reproduced when the BLA of this rat has at least one neuron labeled with RR and
    FB, one with RR and CTB, and one with all three, the three kinds that the legend points to. Partially
    reproduced when only some of the three kinds are found.
- id: fig7a-nlot-mpfc-nac
  statement: In one rat with tracers in the NLOT, nAc and mPFC, 25% of the BLA neurons that project to the
    NLOT also project to the mPFC, the nAc or both.
  source: Results, Retrograde tracing, paragraph 2; Figure 7A; Figure S4, top row (rat 26)
  quote: In the example of Figure 7 A for instance, 25% of NLOT-projecting BLA neurons also projected to the
    mPFC and/or nAc.
  expected:
    quantity: NLOT-labeled BLA neurons also labeled from the mPFC or nAc, rat 26
    value: 25
    tolerance: 2.5
    unit: "%"
  criterion: >-
    Cell counts (Methods, Imaging, paragraph 2; legend of Figure 7). Confocal images at 20X, three z levels
    10 um apart, of BLA sections at three levels, anterior (-1.72 to -1.92 mm), intermediate (-2.52 to
    -2.76) and posterior (-3.36 to -3.48); only cells whose whole soma lies in the section; counts summed
    over the sections and over LA, BL and BM. The percentage is the number of NLOT cells that carry one or
    both of the other tracers over all NLOT cells. Figure S4 confirms this, as its counts for rat 26 give
    639 of 2598. Rat 26 has CTB in mPFC, RR in NLOT and FB in nAc (Table S3).
    Open in the paper, with the readings its text allows. The sections are (a) three, one per level (legend
    of Figure 7), or (b) all those imaged within the three ranges ("at least one section from three
    rostrocaudal levels", Methods). Cells are counted (a) once across the three z levels or (b) in each z
    level. How a cell was detected, by eye or by software, at what intensity, and how overlap of two
    tracers in one soma was decided are not given at all. A detection choice is therefore an assumption, to
    be fixed before the overlaps are counted, applied alike to every tracer and rat, and shown with the
    result under a stricter and a looser threshold. The totals of Figure S4 serve to say how far the
    detection agrees with the paper's and are not used to tune it. Reproduced when the percentage is within
    tolerance under one reading.
- id: fig7b-nlot-mpfc-dstr
  statement: In one rat with tracers in the NLOT, dorsal striatum and mPFC, 41% of the BLA neurons that
    project to the NLOT also project to the mPFC, the dorsal striatum or both.
  source: Results, Retrograde tracing, paragraph 2; Figure 7B; Figure S4, middle row (rat 32)
  quote: in the case depicted in Figure 7 B, as many as 41% of BLA neurons projecting to NLOT also targeted
    the mPFC and/or dStr.
  expected:
    quantity: NLOT-labeled BLA neurons also labeled from the mPFC or dStr, rat 32
    value: 41
    tolerance: 4.1
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, on rat 32 (CTB in mPFC, RR in NLOT, FB in
    dStr, Table S3; 911 of 2241 cells by Figure S4). Reproduced when the percentage is within tolerance under
    one reading.
- id: nlot-collateralization-pooled
  statement: With both rats of each combination taken together, 23% (NLOT, mPFC, nAc) and 24% (NLOT, mPFC,
    dStr) of NLOT-projecting BLA neurons are double- or triple-labeled.
  source: Results, Retrograde tracing, paragraph 2
  quote: Similar results were obtained when we considered all animals together (NLOT-mPFC-nAc, 23%;
    NLOT-mPFC-dStr, 24%).
  expected:
  - quantity: NLOT-labeled BLA neurons also labeled from the mPFC or nAc, rats 26 and 29
    value: 23
    tolerance: 2.3
    unit: "%"
  - quantity: NLOT-labeled BLA neurons also labeled from the mPFC or dStr, rats 31 and 32
    value: 24
    tolerance: 2.4
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac. The cells of the two rats are summed before
    the percentage is taken. The text does not say so, and Table 1 settles it, as its pooled values (such as
    20% from 21% and 8%) are not the means of the two rats. Reproduced when both percentages are within
    tolerance under one reading, partially reproduced when one is. Each rat's percentage is given.
- id: fig7c-ipac-mpfc-nac
  statement: In one rat with tracers in the IPAC, nAc and mPFC, 46% of the BLA neurons that project to the
    IPAC also project to the mPFC, the nAc or both.
  source: Results, Retrograde tracing, paragraph 3; Figure 7C; Figure S4, bottom row (rat 13)
  quote: as many as 46% of BLA neurons projecting to IPAC also projected to mPFC and/or nAc.
  expected:
    quantity: IPAC-labeled BLA neurons also labeled from the mPFC or nAc, rat 13
    value: 46
    tolerance: 4.6
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, on rat 13 (CTB in mPFC, FB in nAc, RR in
    IPAC, Table S3; 402 of 882 cells by Figure S4). Reproduced when the percentage is within tolerance under
    one reading.
- id: ipac-collateralization-pooled
  statement: With both rats taken together, 28% of the BLA neurons that project to the IPAC also project to
    the mPFC, the nAc or both.
  source: Results, Retrograde tracing, paragraph 3
  quote: Combining the results obtained in two rats with the same combination of tracer infusion sites
    supported the same conclusion (28% of BLA neurons projecting to IPAC also targeted to mPFC and/or nAc).
  expected:
    quantity: IPAC-labeled BLA neurons also labeled from the mPFC or nAc, rats 9 and 13
    value: 28
    tolerance: 2.8
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, with the cells of rats 9 and 13 summed as
    in nlot-collateralization-pooled. Reproduced when the percentage is within tolerance under one reading.
- id: table1-first-stream-pairs
  statement: Each pair of first-stream targets shares a fraction of its BLA neurons that depends on the
    target used as the base; for example 39% of mPFC-projecting neurons also project to the nAc, and 19% of
    nAc-projecting neurons also project to the mPFC, in the rats with NLOT, nAc and mPFC tracers.
  source: Table 1, the columns that combine the two rats of each combination
  inferred: The numbers are in Table 1 only. The Results say that the table expresses the proportions on the
    basis of the other injection sites, and no sentence states them. Table 1 is flattened in the text; its
    layout (columns are the base, rows the second label) was checked against the counts of Figure S4.
  expected:
  - {quantity: "rats 26 and 29, % of NLOT cells also nAc", value: 20, tolerance: 2, unit: "%"}
  - {quantity: "rats 26 and 29, % of NLOT cells also mPFC", value: 9, tolerance: 0.9, unit: "%"}
  - {quantity: "rats 26 and 29, % of nAc cells also NLOT", value: 7, tolerance: 0.7, unit: "%"}
  - {quantity: "rats 26 and 29, % of nAc cells also mPFC", value: 19, tolerance: 1.9, unit: "%"}
  - {quantity: "rats 26 and 29, % of mPFC cells also NLOT", value: 6, tolerance: 0.6, unit: "%"}
  - {quantity: "rats 26 and 29, % of mPFC cells also nAc", value: 39, tolerance: 3.9, unit: "%"}
  - {quantity: "rats 31 and 32, % of NLOT cells also dStr", value: 20, tolerance: 2, unit: "%"}
  - {quantity: "rats 31 and 32, % of NLOT cells also mPFC", value: 6, tolerance: 0.6, unit: "%"}
  - {quantity: "rats 31 and 32, % of dStr cells also NLOT", value: 17, tolerance: 1.7, unit: "%"}
  - {quantity: "rats 31 and 32, % of dStr cells also mPFC", value: 8, tolerance: 0.8, unit: "%"}
  - {quantity: "rats 31 and 32, % of mPFC cells also NLOT", value: 13, tolerance: 1.3, unit: "%"}
  - {quantity: "rats 31 and 32, % of mPFC cells also dStr", value: 19, tolerance: 1.9, unit: "%"}
  - {quantity: "rats 9 and 13, % of IPAC cells also nAc", value: 22, tolerance: 2.2, unit: "%"}
  - {quantity: "rats 9 and 13, % of IPAC cells also mPFC", value: 11, tolerance: 1.1, unit: "%"}
  - {quantity: "rats 9 and 13, % of nAc cells also IPAC", value: 16, tolerance: 1.6, unit: "%"}
  - {quantity: "rats 9 and 13, % of nAc cells also mPFC", value: 18, tolerance: 1.8, unit: "%"}
  - {quantity: "rats 9 and 13, % of mPFC cells also IPAC", value: 10, tolerance: 1, unit: "%"}
  - {quantity: "rats 9 and 13, % of mPFC cells also nAc", value: 24, tolerance: 2.4, unit: "%"}
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, with the cells of the two rats summed.
    Triple-labeled cells count in both of their pairs, as Figure S4's counts show (rat 26, 553 of 2598 NLOT
    cells also nAc, the 21% of Table 1). Reproduced when at least 15 of the 18 percentages are within
    tolerance under one reading, partially reproduced for 9 to 14, not reproduced below 9.
- id: figs4-branching-more-in-bl
  statement: In the six rats with NLOT or IPAC tracers, the proportion of neurons with branching axons is
    higher in the basolateral nucleus than in the basomedial and lateral nuclei.
  source: Results, Retrograde tracing, paragraph 3; Figure S4
  quote: comparing the proportion of neurons with branching axons in the different BLA nuclei revealed that
    they were significantly more numerous in BL than in BM and LA (Kruskal-Wallis ANOVA, p = 0.0287;
    post-hoc Wilcoxon Signed-Rank tests BL vs. LA or BM, p = 0.0313
  statistics:
  - about: BL, BM and LA
    test: Kruskal-Wallis ANOVA
    p: 0.0287
    n: 6 rats, as "all the above cases"
  - about: BL against LA, and BL against BM
    test: Wilcoxon signed-rank
    p: 0.0313
    n: 6 rats, as "all the above cases"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, per nucleus, for rats 9, 13, 26, 29, 31 and
    32. For each rat and nucleus, the double- and triple-labeled share of the cells labeled from NLOT (rats
    26, 29, 31, 32) or IPAC (rats 9, 13) (legend of Figure S4). Kruskal-Wallis across the three nuclei on
    these values, then two-sided Wilcoxon signed-rank tests of BL against LA and against BM, paired by rat
    (Methods, Statistical analyses). An exact test on six pairs that all go one way gives p = 0.03125, the
    printed value, so BL was highest in every rat. How the borders of LA, BL and BM were drawn is given
    only as cresyl violet staining of one section in four. Reproduced when all three tests have p < 0.05 with
    BL highest. Partially reproduced when BL has the highest mean share and at least one test has p < 0.05.
- id: first-stream-cells-anterior-bl
  statement: Double- or triple-labeled neurons of the first output stream are more concentrated in the
    anterior to mid part of BL than in the caudal third of BL, in BM or in LA.
  source: Discussion, Differential contribution of LA, BL, and BM, paragraph 1
  quote: when distinct fluorescent tracers were infused in targets of the first output stream, double- or
    triple-labeled neurons were significantly more concentrated in the anterior to mid rostrocaudal extent
    of BL, than in the caudal third of BL, BM, or LA.
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, for rats 9, 13, 26, 29, 31 and 32, split by
    nucleus and level. The paper calls the difference significant and reports no test or numbers by level. The
    anterior and intermediate levels stand for "anterior to mid" and the posterior level for the caudal
    third (Methods, Imaging, paragraph 2). "Concentrated" can be read as (a) the share of NLOT or IPAC cells
    that are double- or triple-labeled, as in Figure S4, or (b) the number of double- and triple-labeled
    cells. The test is the paper's for nuclei, a two-sided Wilcoxon signed-rank test paired by rat.
    Reproduced when, under one reading, anterior and intermediate BL exceeds each of posterior BL, BM and LA
    at p < 0.05. Partially reproduced when it exceeds each in the mean but not every test is significant.
- id: fig7d-vmh-bnst-cea
  statement: In the one rat with tracers in the VMH, CeA and BNST, 37% of VMH-projecting BLA neurons also
    project to the BNST, and only 1% are also labeled from the CeA.
  source: Results, Retrograde tracing, paragraph 4; Figure 7D; Table 1; Figure S5, top row (rat 17)
  quote: In this case, 37% of BLA neurons projecting to VMH also targeted the BNST. By contrast, only 1% of
    VMH-projecting neurons were also retrogradely labeled from CeA.
  expected:
  - quantity: VMH-labeled BLA neurons also labeled from the BNST, rat 17
    value: 37
    tolerance: 3.7
    unit: "%"
  - quantity: VMH-labeled BLA neurons also labeled from the CeA, rat 17
    value: 1
    tolerance: 0.5
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, on rat 17 (RR in VMH, CTB in CeA, FB in
    BNST, Table S3; 75 and 2 of 201 VMH cells by Figure S5). The tolerance on 1% is half a percentage point,
    the rounding of the printed value, since 10% of it would be finer than the paper reports. Reproduced
    when both percentages are within tolerance under one reading, partially reproduced when one is.
- id: fig7e-vmh-bnst
  statement: In a rat with tracers in the VMH and BNST only, 35% of VMH-projecting BLA neurons also project
    to the BNST.
  source: Results, Retrograde tracing, paragraph 4; Figure 7E; Figure S5, bottom row (rat 12)
  quote: In a rat with BNST and VMH tracer infusions, 35% of BLA neurons projecting to VMH also targeted the
    BNST
  expected:
    quantity: VMH-labeled BLA neurons also labeled from the BNST, rat 12
    value: 35
    tolerance: 3.5
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, on rat 12 (RR in VMH, FB in BNST, Table S3;
    138 of 399 cells by Figure S5). Reproduced when the percentage is within tolerance under one reading.
- id: fig7f-cea-bnst
  statement: In a rat with tracers in the BNST and CeA, 8% of BNST-projecting BLA neurons are also labeled
    from the CeA.
  source: Results, Retrograde tracing, paragraph 4; Figure 7F; Figure S5, middle row (rat 10)
  quote: In a rat with tracer injections in BNST and CeA, 8% of BNST-projecting BLA neurons were also
    retrogradely labeled from CeA
  expected:
    quantity: BNST-labeled BLA neurons also labeled from the CeA, rat 10
    value: 8
    tolerance: 0.8
    unit: "%"
  criterion: >-
    Counts, readings and open details as in fig7a-nlot-mpfc-nac, on rat 10 (CTB in CeA, FB in BNST, Table S3;
    91 of 1174 cells by Figure S5). Reproduced when the percentage is within tolerance under one reading.
- id: figs5-branching-more-in-bm
  statement: Among VMH-projecting BLA neurons, those with branching axons are more numerous in the
    basomedial nucleus than in the basolateral and lateral nuclei.
  source: Results, Retrograde tracing, paragraph 4; Figure S5, top and bottom rows
  quote: given that most VMH-projecting BLA neurons are located in BM, 29 comparing the proportion of
    neurons with branching axons in the different BLA nuclei revealed that they were more numerous in BM
    than in BL and LA
  criterion: >-
    Counts and open details as in fig7a-nlot-mpfc-nac, per nucleus, for rats 12 and 17, among cells labeled
    from the VMH (legend of Figure S5). The paper reports no test. The sentence speaks of a proportion and of
    being more numerous, so the readings are (a) the double- and triple-labeled share of each nucleus's VMH
    cells, in each rat, (b) the same share with the two rats' cells summed, and (c) the number of double-
    and triple-labeled cells in each nucleus, in each rat. By Figure S5's own counts, (a) fails in rat 17
    (BL 36 of 85, BM 41 of 100), while (b) and (c) hold. Reproduced when BM is above both BL and LA under
    one reading, in both rats for (a) and (c). Partially reproduced when it is above them in one rat only.
- id: third-stream-cell-distribution
  statement: The BLA neurons of the third output stream, which project to the ventral subiculum or
    hippocampus, are spread throughout the BLA and somewhat more concentrated in the caudal part of BL and
    LA, ventrolaterally.
  source: Discussion, Differential contribution of LA, BL, and BM, paragraph 1
  quote: As to the cells contributing the third output stream, they were distributed throughout the BLA but
    somewhat more concentrated in the caudal part of BL and LA, ventrolaterally.
  criterion: >-
    The paper gives no figure, count or method for this sentence. The cells are the tdTomato-labeled cell
    bodies in the BLA of the 3 vSBC/vHip rats (strategy 1, Table S2), since no retrograde tracer was placed
    in these targets in the rats of Table S3. The levels are those of the Methods (Imaging, paragraph 2),
    with the posterior one as "caudal". "Concentrated" can be read as (a) cells per area or (b) the share of
    all labeled cells. Reproduced when labeled cells are found in LA, BL and BM and, under one reading, the
    posterior level of BL and LA together exceeds their anterior and intermediate levels, and the
    ventrolateral half of BL and LA at that level exceeds the dorsomedial half. Partially reproduced when
    only one of the two gradients holds. The spread of the BLA virus infusion also shapes this distribution
    and is shown beside it.
- id: figs1-serotype-somatic-labeling
  statement: The AAV1 Cre-dependent reporter labels few cell bodies outside the BLA whatever the survival
    time, while AAV9 labels many, and more with longer survival.
  source: Figure S1; Methods, Viruses, paragraph 2
  quote: These tests revealed that the AAV9 serotype caused a lot of tdTomato somatic labeling in cortical
    fields surrounding the amygdala and that this artifactual labeling increased with survival time. (
    Figure S1 ) By contrast, the AAV1 caused little somatic labeling outside the amygdala, irrespective of
    survival time.
  criterion: >-
    The paper shows one section for each of AAV1 and AAV9 at 3 and 4.5 weeks and gives no counts, and no
    number of rats; 6 weeks was tested as well (Methods). tdTomato-labeled cell bodies are counted in the
    cortical fields around the amygdala, on sections through the BLA infusion, by one rule for all rats.
    Reproduced when the count per section is higher with AAV9 than with AAV1 at each survival time present
    for both, and rises with survival time for AAV9. Partially reproduced when only the first part holds.
    For AAV1 "irrespective of survival time" is a statement of absence with no test in the paper; its counts
    at each time are given and do not decide the outcome.
E
python tools/claims_check.py claims/kim-2025-collateralization.yaml paper/10.1016-j.isci.2025.113089.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/kim-2025-collateralization.yaml'))['claims']
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')}, sum(len(x.get('statistics',[])) for x in c))
E
grep -nPi '—|\brather\b' claims/kim-2025-collateralization.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/kim-2025-collateralization.yaml'
s=open(p).read()
a="""    own p-values (a) gives 7 and (b) gives 10, so (a) is the reading its result supports. Reproduced"""
b="""    own p-values (a) gives 7, (b) gives 10 and (c) gives 4, so (a) is the reading its result supports. Reproduced"""
assert s.count(a)==1; s=s.replace(a,b)
a="""    has NLOT density above the range of its own other first-stream targets. Partially reproduced when the"""
b="""    has NLOT density above all of its own other first-stream targets (the paper does not define the NLOT
    "deviation"; this is read from the points of Figure S3F). Partially reproduced when the"""
assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
import yaml
c={x['id']:x for x in yaml.safe_load(s)['claims']}
P=sorted(float(x['p']) for x in c['fig3-twelve-of-eighteen-regions']['statistics'])
n=len(P)
print(n,sum(q<.05 for q in P),sum(q<=.0052 for q in P),max(k+1 for k,q in enumerate(P) if q<=.05*(k+1)/n),max(k+1 for k,q in enumerate(P) if q<=.05/(n-k)))
E
python tools/claims_check.py claims/kim-2025-collateralization.yaml paper/10.1016-j.isci.2025.113089.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kim-2025-collateralization.yaml` with 34 claims. The quote checker reports 0 problems. Nothing is committed.

**Text read**
- I read the full published article (iScience 28, 113089) as served by Europe PMC (PMC12341625), with its STAR Methods, legends and Table 1.
- I read the supplement (Figures S1 to S5, Tables S1 to S3), including its figures as images.
- The paper reports no original code. It cites dataset version 0.250712.1457.
- On the archive I read only the dataset's title and description.

**Claims**

| | Count |
|---|---|
| Claims | 34 |
| With a quote | 33 |
| Inferred (numbers only in Table 1) | 1 |
| With statistics | 4 (26 tests) |
| With expected values | 11 |
| With a criterion | 34 |

**Details the paper leaves open, with the readings named**
- **Fiber density, normalization:** area fraction or mean gray value.
- **Fiber density, weighting:** per rat or by strategy, using the labeling at the BLA or at the retro-AAV site. The ImageJ function, threshold and region outlines are not given.
- **Cell counts:** three sections or all in range, and counted once across z levels or in each. How cells and overlaps were detected is not given at all, so the author must record an assumption. All the percentage claims rest on it.
- **Qualitative terms ("marked", "sparse", "substantial"):** no thresholds are given. The criteria use the paper's own contrasts between regions or groups, and the cut-offs for partial reproduction are mine.
- **ANOVA:** with or without a sphericity correction.
- **Kruskal-Wallis tests:** the unit of analysis is not stated. The printed H for infusion site (30.29) cannot come from one value per rat.
- **"Bonferroni-Hochberg" correction:** the printed threshold gives the paper's 7 regions. On its own p-values, Benjamini-Hochberg gives 10 and Hochberg gives 4.
- **More branching in BM:** a share per rat, a pooled share, or a number of cells.

**Apparent inconsistencies in the paper, noted in the file**
- F = 4.08 with 20 rats gives p = 0.020, not the printed 0.028.
- Figure S3 shows more labeling in NLOT than at the infusion site, against the Discussion's "always of lower intensity".
- In rat 17, Figure S5's counts do not show a higher share of branching neurons in BM than in BL.

**Missing**
- The main article's PDF was not supplied, so I did not see the images of Figures 1 to 8. Figure S3 redraws the Figure 3 averages, and Figures S4 and S5 give the Figure 7 counts, so no claim was dropped for this.
- The paper gives no counts or method for the thalamic labeling, the distribution of third-stream cells, or the serotype comparison.
- It calls the anterior BL concentration significant but reports no test.

## End of run

14 turns, 4 minutes, $1.79 at API prices, result: success.
