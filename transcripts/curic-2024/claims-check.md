# curic-2024 · claims-check · run 52057141814

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; grep -n -i -A45 "reader" docs/protocol.md | head -250; for f in paper/*.txt; do echo $f; python tools/claims_check.py claims/curic-2024.yaml $f; wc $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/curic-2024.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Curic, Ashby, McGirr & Davidsen, "Existence of multiple transitions of the critical
2	# state due to anesthetics", Nature Communications 2024, doi:10.1038/s41467-024-51399-2. Its data
3	# are in ZENODO:19013351.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
6	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader did not look at the
7	# dataset's data or files, only at its title and description on the archive.
8	#
9	# Text read: the version of record, open access JATS from Europe PMC (PMC11327335), main text and
10	# Methods, and the Supplementary Information (MOESM1, dated August 1, 2024, sections S1 to S10),
11	# both in paper/10.1038-s41467-024-51399-2.txt. The supplement's PDF was opened for Figures S2 to
12	# S13 (values printed inside the figures) and Table SII. No PDF or image of the main text was
13	# supplied, so the main figures were not seen; values printed only inside them (the Gini
14	# coefficients of Figure 4 other than quiet wakefulness, the heart rates of Figure 5) are not
15	# used. The Source Data files, the Peer Review File and the Reporting Summary were not supplied.
16	#
17	# Code read: github.com/davorcuricGit/anestheticsAnalysis at
18	# 127ec911f14348eef7351c390b6c3f62815a33da (2024-07-11), the repository of the Code availability
19	# statement (10.5281/zenodo.12690413). It is a demonstration on one recording: clustering
20	# (generateAvalanches.m, functions/), exponents and scaling relation (loadAvalanches.m), phase
[... 1052 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,700p paper/10.1038-s41467-024-51399-2.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 700,1321p paper/10.1038-s41467-024-51399-2.txt; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 126,186p docs/protocol.md; sed -n 1,90p tools/claims_check.py; grep -l "^checks:" claims/*.yaml | head -3; tail -40 $(grep -l "^checks:" claims/*.yaml | head -1)
```

```
- A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
     when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
[... 174 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-51399-2.txt",
 "limit": 135
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-51399-2.txt",
 "offset": 136,
 "limit": 570
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/davorcuricGit/anestheticsAnalysis.git code 2>&1 | tail -3; cd code && git log -1 --format='%H %cd' && git ls-files | head -60 && cat README* | head -120
```

```
127ec911f14348eef7351c390b6c3f62815a33da Thu Jul 11 12:43:37 2024 -0600
README.md
functions/avalanche.m
functions/calculateAvalanches.m
functions/embeddIntoFOV.m
functions/getActiveAdj.m
functions/getActiveNeighbours.m
functions/getActiveParentCluster.m
functions/getCurrentClusters.m
functions/labelSingleFrame.m
functions/logbinning.m
functions/loglinspace.m
functions/segmentSeries.m
functions/startAvalanche.m
functions/updateAvalanche.m
functions/updateLabels.m
generateAvalanches.m
generatePhaseSpaceRep.m
loadAvalanches.m
mask.mat
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import fitz,os
d=fitz.open('paper/10.1038-s41467-024-51399-2.supp-41467_2024_51399_MOESM1_ESM.pdf')
for i in (1,2,3,4,5,6): d[i].get_pixmap(dpi=170).save(os.environ['TMPDIR']+f'/p{i+1}.png')
" || which pdftoppm; echo $TMPDIR; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat loadAvalanches.m generatePhaseSpaceRep.m plotAvalancheProfile.m
```

```
%Sample code
%Davor Curic, 2023, Complexity Science Group, University of Calgary
%
%This code loads the avalanche analysis and calculates critical exponents
%tau, alpha, gamma, and the scaling relation
%This code requires pvcalc and plmle from the NCC toolbox
%https://github.com/nctoolbox/nctoolbox


FR = 50;

%this file is generated by 'generateAvalanches.m'
load('samplerecording_avalanches.mat')
load("mask.mat")
corticalPixels = find(mask == 1); %these are the pixels corresponding to the cortical surface

avSize = avalanches{1};
avTime = avalanches{2};


[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat generateAvalanches.m functions/calculateAvalanches.m functions/updateLabels.m functions/logbinning.m functions/getActive*.m functions/segmentSeries.m; which pdftoppm mutool gs convert; python -c "import pypdfium2" ; python -c "import pypdf"; pip --version
```

```
%Sample code
%Davor Curic, 2023, Complexity Science Group, University of Calgary
%
%This code generates avalanches with respect to a network. In this case the
%network is generated from pixels within a specified radius.
%
%This code generates avalanches with respect to a network for a sample recording. In this case the
%network is generated from pixels within a specified radius.
%
%IMPORTANT: the sample recording was too large to fit into github
%repository and has been provided in a seperate Zenodo directory. 
% Avalanches (size and durations) for all recordings with a threshold of 1 have been saved
% seperately. Both can be found at the following: 10.5281/zenodo.12725849 (DOI)

%The avalanches obtained from the recording were stored as
%samplerecording_avalanches.mat and are used in the subsequent codes. The
%sample recording can be provided upon reasonable request. 



[... 436 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-51399-2.supp-41467_2024_51399_MOESM1_ESM.pdf",
 "pages": "2-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The code read confirms the file's account of the repository at the recorded commit. Next I need to see the supplement's figures, so I'm installing a PDF renderer in the temp directory.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/pylib pymupdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/pylib python -c "
import fitz,os
d=fitz.open('paper/10.1038-s41467-024-51399-2.supp-41467_2024_51399_MOESM1_ESM.pdf')
for i in (1,2,3,4,5,6): d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/p{i+1}.png')
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'EOF'
import re
p='claims/curic-2024.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# header
r('''#   128 x 128 "is size used in the manuscript". r = 8 is taken on the 128 x 128 grid.
''','''#   128 x 128 "is size used in the manuscript". r = 8 is taken on the 128 x 128 grid. S7 (a pixel
#   collects from about 40 um) and S9 (a box of around 200 x 100 pixels) fit the 256 x 256 grid
#   instead, so r = 8 on that grid is a variant.
''')
r('''#   and alpha are the SD of the exponent across the recordings of the condition (comment in
#   loadAvalanches.m; the demonstration itself uses 5%). The error of gamma is open; readings (a)
''','''#   and alpha are open for a single recording; readings (a) the SD of the exponent across the
#   recordings of the condition (comment in loadAvalanches.m; the demonstration itself uses 5%),
#   (b) the recording's own maximum likelihood error, as Table 1 uses for awake-like ketamine. With
#   the QW SDs of 0.1 and 0.2 the code's formula gives about 0.14 for the recording of Figure S2b,
#   not the printed 0.07, which needs a smaller error of tau. The error of gamma is open; readings (a)
''')
r('''#   is that of M2. Variant; plotAvalancheProfile.m''','''#   is that of M2 for the recording (README, step 3). For the predominant isoflurane 2% and ketamine
#   100 mg/kg recordings, which have no power-law fit, Smin is open; readings (a) Smin of the
#   concatenated QW fit, (b) no size limit, which the Methods say makes "no qualitative change".
#   Variant; plotAvalancheProfile.m''')
r('''#   less than 10% dropped except the secondary somatomotor area (Methods, Spatial analysis).
''','''#   less than 10% dropped except the secondary somatomotor area (Methods, Spatial analysis). The
#   grid of the 100-pixel limits is not said; readings (a) 128 x 128, as M1, (b) 256 x 256, where
#   the same area is 25 pixels of the 128 x 128 grid.
''')
r('''#   Discussion.
schema_version''','''#   Discussion.
#   The Discussion (paragraph 9) says all low-dose anesthetics and high-dose pentobarbital satisfied
#   the scaling relation for all testable cases; the Results and Table 1 give 5/7 for ketamine
#   10 mg/kg and 2/3 for pentobarbital 80 mg/kg. The claims follow the Results.
#   S8 says the stretched exponential gave infinite values for both pentobarbital doses; Table SII
#   has a finite median, 18, at 12.5 mg/kg.
schema_version''')
# sigma
r('''in ten of twelve recordings within one
    standard error, as expected at criticality.''','''in ten of twelve recordings within one
    sigma, as expected at criticality.''')
r('''the scaling relation holds within two standard errors in every
    testable''','''the scaling relation holds within two sigma in every
    testable''')
r('''holds within two standard errors in two of
    the three''','''holds within two sigma in two of
    the three''')
r('''holds within two standard errors in all three''','''holds within two sigma in all three''')
# absence wording
r('''do not change the partial correlation
    function noticeably from quiet wakefulness.''','''cause no significant change of the
    partial correlation function from quiet wakefulness.''')
r('''for surgical-plane isoflurane does not change its
    avalanche size distribution noticeably.''','''for surgical-plane isoflurane makes no
    significant difference to its avalanche analysis.''')
# low-dose scaling
r('''    value: 0.31
    tolerance: 0.06
  criterion: As in M4 at two sigma, under each of its readings. The sentence is judged on the counts,
    6/6, 5/7 and 3/3 in Table 1; reproduced when every testable isoflurane and pentobarbital recording
    satisfies the relation and most, but not all, testable ketamine recordings do, under one reading.
    The Table 1 means are compared as well; when the counts hold and any mean is outside its tolerance
    (one SD), partially reproduced.
''','''    value: 0.31
    tolerance: 0.06
  - quantity: testable isoflurane 1% recordings in which the relation holds, of 6
    value: 6
    tolerance: 0
    unit: recordings
  - quantity: testable ketamine 10 mg/kg recordings in which the relation holds, of 7
    value: 5
    tolerance: 0
    unit: recordings
  - quantity: testable pentobarbital 12.5 mg/kg recordings in which the relation holds, of 3
    value: 3
    tolerance: 0
    unit: recordings
  criterion: As in M4 at two sigma, under each of its readings. Tolerance 0 on the counts, as 10% of each
    is under one recording. Reproduced when the three counts (6/6, 5/7 and 3/3 in Table 1) match and
    the six means are within tolerance (one SD), under one reading. Partially reproduced when the
    counts match and a mean does not, or when every testable isoflurane and pentobarbital recording and
    most testable ketamine recordings satisfy the relation but the counts differ.
''')
r('''all four means are within tolerance and the
    order QW, isoflurane, ketamine, pentobarbital holds, under one reading of the common domain.
''','''all four means are within tolerance and
    those of ketamine and pentobarbital both exceed those of QW and isoflurane, under one reading of
    the common domain. QW and isoflurane are not ordered, as the paper calls them similar.
''')
# ketamine maps
r('''  quote: Ketamine 100 mg/kg recordings exhibited''','''  quote: Ketamine 10 mg/kg recordings displayed activations in the SSp. A suppression of activation in
    the RSC and MOs was also observed ... Ketamine 100 mg/kg recordings exhibited''')
r('''  criterion: As in M9, ketamine 100 mg/kg without its awake-like recording. Reproduced when MOs holds the
    largest share of initiations of any atlas region at 100 mg/kg, and G there is the highest of all
    conditions, awake-like maps included. The low-dose part (shares in RSP and MOs below QW) is
    reported. Partially reproduced when only one of the two parts holds.
''','''  criterion: As in M9, ketamine 100 mg/kg without its awake-like recording. Three parts; (1) at 10 mg/kg,
    SSp is selected and the shares of initiations in RSP and MOs are below QW, (2) at 100 mg/kg, MOs
    holds the largest share of any atlas region, (3) G at 100 mg/kg is the highest of all conditions,
    awake-like maps included. Shares of the map's sum are an assumption, as in fig4-isoflurane-maps.
    Reproduced when all three hold, partially when one or two do.
''')
r('''that QW lacks. "Increasing"''','''that QW lacks. The share in MOs, whose coverage the paper calls greater, is reported.
    "Increasing"''')
# lognormal
r('''favours the power
    law; no sentence of the paper states the result.''','''favours the power
    law. No sentence states the result by condition; the Discussion (paragraph 1) says only that QW
    avalanches were "best described by power-law statistics".''')
r('''  - fig2c-lowdose-size-exponents
  - awake-like-exponents
''','''  - fig2c-lowdose-size-exponents
  - awake-like-exponents
  - pentobarbital-high-dose-exponents
''')
r('''each median lies between the paper's 10th and 90th percentiles (the paper's own spread); partially''',
'''each median lies between the paper's 10th and 90th percentiles (the paper's own spread), except that
    of awake-like ketamine, which has no percentiles and is judged on its sign; partially''')
# SII
r('''much worse than a
    power law in all conditions where a power law is plausible.
  source: Methods, Analysis of avalanche statistics, paragraph 2; Table SII''','''much worse than a
    power law in all conditions where a power law is plausible, and the log-normal is the closest of
    the three alternatives.
  source: Methods, Analysis of avalanche statistics, paragraph 2; Supplementary Information, S8; Table SII''')
r('''  quote: In all cases, exponential and stretched-exponentials performed significantly worse than power-law
''','''  quote: In all cases, exponential and stretched-exponentials performed significantly worse than power-law
    ... log-normal distributions were the closest to the power-law hypothesis
''')
r('''  - fig2c-lowdose-size-exponents
  criterion: >-
    The bootstrap''','''  - fig2c-lowdose-size-exponents
  - awake-like-exponents
  - pentobarbital-high-dose-exponents
  - table1-lognormal-comparison
  criterion: >-
    The bootstrap''')
r('''positive and the exponential's median exceeds the stretched exponential's wherever the latter is
    finite; partially''','''positive and larger than the log-normal's median for the same condition; the order of the two
    alternatives is reported, not judged, as the paper does not state it; partially''')
# SI
r('''(the
    tolerances are single standard errors, so a few misses are expected); partially''','''(the
    tolerances are the brackets of Table SI, whose kind of uncertainty is not said; allowing two misses
    is an assumption, made because the paper claims only that the values agree "fairly well");
    partially''')
# EI
r('''    recordings have values nearly identical to quiet wakefulness.
''','''    recordings have values nearly identical to quiet wakefulness. Pentobarbital lowers the ratio more at
    the low dose (0.78(7)) and is back at quiet wakefulness levels at the high dose (0.9(1)).
''')
r('''nearly identical to QW
''','''nearly identical to QW ... Low-dose maps suggest a greater reduction in global EI, while the
    high-dose sees an increase back to QW levels
''')
r('''partially reproduced when
    isoflurane 2% is lowest and at least four are.
''','''partially reproduced when
    isoflurane 2% is lowest and at least four are. S5 also describes local changes (low doses higher
    in the anterior, isoflurane 1% lower in the posterior, ketamine 100 mg/kg very heterogeneous)
    without a test; the maps and their Gini coefficients are shown beside Figure S8, not judged.
''')
# S13b
r('''  statement: The scaling of correlation length with window size does not differ between quiet wakefulness
    and any anesthetic condition,''','''  statement: The correlation length scales linearly with window size in every condition, and the scaling
    does not differ significantly between quiet wakefulness and any anesthetic condition,''')
r('''and the different drug conditions nor deviations
''','''and the different drug conditions nor deviations from linear scaling
''') if 'and the different drug conditions nor deviations\n' in s else r('''    QW and the different drug conditions nor deviations
''','''    QW and the different drug conditions nor deviations from linear scaling
''')
r('''The rank-sum test of M6 is shown as a variant.
''','''The rank-sum test of M6 is shown as a variant.
    No measure of linearity is given; the curves are plotted with their fits, as Figure S13a does.
''')
r('''  criterion: The paper names no test between doses. Judged with''','''  criterion: The paper names no test between doses, so the test is an assumption. Judged with''')
# new claim
new='''- id: table1-surgical-not-scale-free
  statement: Avalanche sizes in the predominant isoflurane 2% and ketamine 100 mg/kg recordings are not
    scale-free, unlike those of quiet wakefulness.
  source: Table 1 and its legend; Discussion, paragraph 7; Table SII legend
  quote: Cases in which no scale-free statistics were observed have been left blank ... Unlike surgical
    plane levels of isoflurane and ketamine, which produced non-critical dynamics (aside from AL
    recordings), pentobarbital produced potentially scale-free distributions
  depends_on:
  - fig1d-qw-size-exponent
  - surgical-two-dynamical-modes
  criterion: The search of M2 on each predominant recording (M8; N = 7 and 6). The paper's condition for a
    plausible power law is an exponent with p > 0.1 in the one-sample KS test (Table SII legend). A
    narrow enough domain can always pass, and the paper gives no least width. Readings; (a) no domain
    on the candidate grid passes, (b) no passing domain reaches Smax/Smin of 10^2.5, that is, of order
    10^3, the smallest range the paper reports for a scale-free condition. Reproduced when this holds
    for all 13 recordings under one reading; partially reproduced when it holds for most recordings of
    each drug. The widest domain of every recording is reported beside those of QW.
'''
r('- id: isoflurane-larger-radius-no-change\n',new+'- id: isoflurane-larger-radius-no-change\n')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - table1-surgical-not-scale-free. Added. That surgical-plane isoflurane and ketamine lose scale-free statistics is a headline result (Abstract, Table 1 blanks, Discussion paragraph 7) and had no claim; the two Figure 3c claims cover only the shape of the curves.
  - qw-scaling-relation, lowdose-scaling-relation, pentobarbital-high-dose-scaling, awake-like-scaling-relation. "Standard error" in the statements is now "sigma", the paper's word; Table 1 gives standard deviations.
  - lowdose-scaling-relation. The counts 6/6, 5/7 and 3/3 are now expected values, and "most, but not all" ketamine recordings, looser than the paper's five of seven, now gives only a partial reproduction.
  - fig2d-lowdose-ks-distance. The criterion required QW below isoflurane, but the paper calls the two similar; only ketamine and pentobarbital must exceed both.
  - fig2b-lowdose-pcf-unchanged, isoflurane-larger-radius-no-change. "Noticeably" is now "significant", as printed; the second no longer says the difference concerns sizes only, which the paper does not say.
  - fig4-ketamine-maps. The low-dose half of the statement was reported but not judged, and not in the quote; it is now a part of the criterion and quoted.
  - fig4-pentobarbital-maps. The criterion now reports the share in MOs, whose greater coverage the paper states.
  - table1-lognormal-comparison. The note under inferred now cites the Discussion's sentence on QW; awake-like ketamine, which has no percentiles in Table 1, is judged on its sign; dependency on the pentobarbital 80 mg/kg fits added.
  - tables2-exponential-alternatives-worse. The criterion required the exponential to do worse than the stretched exponential, which the paper does not state; replaced by the stated finding of S8 that the log-normal is the closest alternative, also added to the statement and quote. Missing dependencies added.
  - tables1-concatenated-exponents. The tolerances were called standard errors; Table SI does not say what its brackets are. The allowance of two misses is now named as an assumption.
  - figs8-anesthetic-ei-balance. The pentobarbital values were expected but absent from the statement and quote; added (S5, paragraph 2). The local changes S5 describes are named as shown, not judged.
  - figs13b-box-scaling-conditions. The statement and quote left out that no condition deviates from linear scaling; added.
  - pentobarbital-dose-independent. The test between doses is now called an assumption, as the paper names none.
  - Header M4. The error of a single recording's tau and alpha was fixed as the SD across recordings; Table 1 uses the likelihood error for awake-like ketamine, and the SDs do not give the 0.27(7) of Figure S2b, so the likelihood error is a second reading.
  - Header M9. Smin was undefined for the predominant isoflurane 2% and ketamine 100 mg/kg recordings, which have no fit, and the grid of the 100-pixel limits was not named; readings added for both.
  - Header M1. The passages of S7 and S9 that fit a 256 x 256 grid are now cited, with r = 8 on that grid as a variant.
  - Header, inconsistencies. Added the Discussion's "all testable cases" against 5/7 and 2/3 in Table 1, and S8 against Table SII on infinite values.
  - Open. The main text's figures were not supplied, so what the claims say of Figures 1 to 5 was checked against the text and legends only.
  - Open. The dose behind p = 0.004 (pentobarbital-exponent-differs-from-qw) is not named; both readings stay.
  - Open. The family of the Bonferroni-Holm correction, the common domain of the KS distance, the regularisation of the partial correlation and the rule for awake-like recordings are not given in the paper or its code; the readings in M5 to M8 stand.
  - Open. Several findings the paper judges by eye (phase-space shapes, shuffled distributions, map resemblance) are judged by operational rules of this file, named as such in the criteria.
'''
open(p,'w').write(s)
EOF
python $TMPDIR/edit.py && python tools/claims_check.py claims/curic-2024.yaml paper/*.txt; git status --short; git diff --stat; awk 'length>112 && !/^  - /' claims/curic-2024.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/curic-2024.yaml'));ids=[c['id'] for c in d['claims']]
print(len(ids),[x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids],[type(x) for x in d['checks'][0]['changes'] if not isinstance(x,str)])
E
grep -nE '—|\brather\b' claims/curic-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'EOF'
p='claims/curic-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('drug conditions nor deviations from linear scaling\n','drug conditions nor deviations\n')
r('The statement and quote left out that no condition deviates from linear scaling; added.','The statement left out that no condition deviates from linear scaling; added. The quote stops before "from linear scaling" because the text breaks "linear" across two lines.')
import textwrap
def wrap(start,end):
    global s
    i=s.index(start); j=s.index(end,i)
    body=' '.join(s[i:j].split())
    w=textwrap.wrap(body,100,initial_indent='  ',subsequent_indent='    ',break_on_hyphens=False,break_long_words=False)
    s=s[:i]+'\n'.join(w).lstrip()+'\n'+s[j:]
wrap('quote: Ketamine 10 mg/kg recordings displayed','  depends_on:')
wrap('quote: both low-dose isoflurane and ketamine largely','  depends_on:')
wrap('statement: The correlation length scales linearly','  source:')
wrap('criterion: The paper names no test between doses, so','checks:')
a=s.index('    The bootstrap and readings of table1'); b=s.index('- id: tables1-concatenated',a)
s=s[:a]+textwrap.fill(' '.join(s[a:b].split()),104,initial_indent='    ',subsequent_indent='    ',break_on_hyphens=False)+'\n'+s[b:]
open(p,'w').write(s)
EOF
python $TMPDIR/e2.py && python tools/claims_check.py claims/curic-2024.yaml paper/*.txt; git diff claims/curic-2024.yaml | grep '^[-+]' | cut -c1-170 | head -330; rm -rf $TMPDIR/code $TMPDIR/pylib $TMPDIR/p?.png $TMPDIR/e*.py
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/curic-2024.yaml` is ready for an attempt. I marked it `ready: true` and logged every change under `checks`. No claim ids changed, and nothing was committed.

**Checker:** `51 claims, 50 quotes, 5 statistical values, 0 problems` (50 claims before the check). I also read the paper's code at the recorded commit and the supplement's figures. The figure values used as expected values match.

**Changes by claim**
- **`table1-surgical-not-scale-free`**: added. The loss of scale-free statistics under surgical-plane isoflurane and ketamine is a headline result and had no claim.
- **Four scaling-relation claims**: "standard error" is now "sigma", the paper's word.
- **`lowdose-scaling-relation`**: the counts 6/6, 5/7 and 3/3 are now expected values. The criterion had accepted any "most, but not all" result for ketamine.
- **`fig2d-lowdose-ks-distance`**: no longer requires quiet wakefulness to rank below isoflurane, which the paper calls similar.
- **`fig2b-lowdose-pcf-unchanged`, `isoflurane-larger-radius-no-change`**: wording now matches the paper ("no significant").
- **`fig4-ketamine-maps`**: the low-dose half of the statement is now quoted and judged.
- **`fig4-pentobarbital-maps`**: the share of initiations in the secondary somatomotor area is now reported.
- **`table1-lognormal-comparison`**: the note on its source is corrected, and the single awake-like ketamine recording is judged on sign only.
- **`tables2-exponential-alternatives-worse`**: I replaced an ordering the paper never states with its stated finding that the log-normal is the closest alternative.
- **`tables1-concatenated-exponents`, `pentobarbital-dose-independent`**: rules that are not in the paper are now called assumptions.
- **`figs8-anesthetic-ei-balance`, `figs13b-box-scaling-conditions`**: parts of the findings missing from the statements were added.
- **Header**:
  - Added readings for the exponent errors of a single recording, the minimum avalanche size where no power law fits, and the pixel grid of the 100-pixel limits.
  - Added a 256 x 256 grid variant and two more inconsistencies within the paper.

**Still open**
- The main text's figures were not supplied, so claims on Figures 1 to 5 were checked against text and legends only.
- The paper does not name the pentobarbital dose behind p = 0.004, so both readings stay.
- The paper and code do not give these details, so the file lists the possible readings:
  - which comparisons the Bonferroni-Holm correction covers
  - the common domain for the KS distances
  - how the partial correlation is regularised
  - a numerical rule for awake-like recordings
- Findings the paper judges by eye rest on this file's own working rules, such as phase-space shapes, shuffled distributions and map resemblance.

## End of run

22 turns, 3 minutes, $1.72 at API prices, result: success.
