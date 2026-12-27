# baier-2025 · claims-check · run 52145077155

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls . paper claims; wc paper/*; wc claims/baier-2025.yaml; grep -n -A60 '## Reader\|# Reader' docs/protocol.md; python tools/claims_check.py claims/baier-2025.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/baier-2025.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Baier et al. (2025), "The neural basis of species-specific defensive behaviour in
2	# Peromyscus mice", Nature, doi:10.1038/s41586-025-09241-2. Tested on Dryad doi:10.5061/dryad.q2bvq83xc.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, full text from PubMed Central (PMC12422964, JATS XML flattened):
8	# Results, Discussion, Methods, the legends of Figs. 1 to 5 and of Extended Data Figs. 1 to 10. The
9	# supplement under paper/ is the Nature Reporting Summary (three pages, read as rendered pages); it
10	# adds no result. Supplementary Videos 1 to 17 were not seen, only their captions. The figure images
11	# were not available, so a value printed only inside a panel is not recorded. This concerns the
12	# P-values of Fig. 5j, 5k and 5n and of Extended Data Fig. 7d, which the legends do not give.
13	#
14	# Code: not read. The Code availability statement puts the code in the same Dryad deposit as the data,
15	# and the reader does not open the dataset's files. No other repository is linked. Every method below
16	# is from the Methods and the legends. The deposited code may settle details named open here; the
17	# author should read it and say where it does.
18	# What the reader saw of the dataset: its title, and two lines of the registry's listing
19	# (targets/dryad.json) with its size and the name of one file, Code.zip. No file was opened. The
20	# Reporting Summary says the deposit holds "the source data necessary to replicate key panels of
[... 1263 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 103,330p docs/protocol.md; fold -s -w 4000 paper/*.txt | wc; head -c 24000 paper/*.txt
```

**Agent calls Bash**

```bash
head -c 52000 paper/*.txt | tail -c 28000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 80000 paper/*.txt | tail -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 108000 paper/*.txt | tail -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 136000 paper/*.txt | tail -c 28000; grep -n "^checks" -A25 claims/a*.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 13000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24500 paper/*.txt | tail -c 11500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 128,260p docs/protocol.md
```

```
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
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 124000 paper/*.txt | tail -c 16000; echo; echo ======; grep -n "^## " paper/*.txt | tail -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 140000 paper/*.txt | tail -c 16000; grep -l "^checks" claims/*.yaml | head -3; f=$(grep -l "^checks" claims/*.yaml | head -1); grep -n "^checks" -A25 $f
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '419,425p;427,433p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '435,441p;443,449p;451,457p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '459,526p' paper/*.txt | awk 'length>0' | cut -c1-9000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*.pdf - 2>/dev/null | head -230; python -c "
from scipy.stats import chi2_contingency as c, fisher_exact
for n,t in dict(e32=[[10,17],[12,29]],f32=[[16,11],[28,13]],e72=[[24,1],[6,22]],e100=[[25,2],[22,10]],hut=[[21,7],[6,20]],nohut=[[17,6],[1,19]],se=[[12,12],[1,18]],sf=[[5,19],[15,4]],c7=[[7,18],[16,6]],hutdir=[[7,18],[14,8]]).items(): print(n,c(t)[1],c(t,correction=False)[1])
for k in range(4,10): print(k,c([[k,25-k],[16,6]])[1],c([[k,25-k],[16,6]],correction=False)[1])
import math
# wald
b=math.log(14/8)-math.log(7/18);se=math.sqrt(1/14+1/8+1/7+1/18);print('wald',math.erfc(abs(b/se)/2**.5))
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '467,473p' paper/*.txt; sed -n '475,481p' paper/*.txt | head -3; sed -n '483,489p;515,521p' paper/*.txt; pdftotext -v 2>&1 | head -1; python -c "import fitz" ; python -c "import pypdf"; which mutool pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import math
def chi(t,y):
    (a,b),(c,d)=t;n=a+b+c+d;x=abs(a*d-b*c)-(min(n/2,abs(a*d-b*c)) if y else 0)
    s=n*x*x/((a+b)*(c+d)*(a+c)*(b+d));return math.erfc(math.sqrt(s/2))
T=dict(e32=[[10,17],[12,29]],f32=[[16,11],[28,13]],e72=[[24,1],[6,22]],e100=[[25,2],[22,10]],hut=[[21,7],[6,20]],nohut=[[17,6],[1,19]],se=[[12,12],[1,18]],sf=[[5,19],[15,4]],hutdir=[[7,18],[14,8]])
for n,t in T.items(): print(n,'%.3g %.3g'%(chi(t,1),chi(t,0)))
for k in range(4,10): print(k,'%.3g %.3g'%(chi([[k,25-k],[16,6]],1),chi([[k,25-k],[16,6]],0)))
b=math.log(14/8)-math.log(7/18);se=math.sqrt(1/14+1/8+1/7+1/18);print('wald',math.erfc(abs(b/se)/2**.5))
E
sed -n 1,60p tools/claims_check.py; grep -n "baier" -r papers/datasets targets/dryad.json 2>/dev/null | cut -c1-300 | head; ls schemas
```

```
e32 0.685 0.503
f32 0.615 0.446
e72 2.1e-07 4.55e-08
e100 0.0521 0.0234
hut 0.000399 0.000137
nohut 2.05e-05 4.9e-06
se 0.00454 0.00151
sf 0.00049 0.000148
hutdir 0.0309 0.0142
4 0.000284 8.68e-05
5 0.000856 0.000286
6 0.00231 0.000836
7 0.00563 0.00221
8 0.0126 0.00532
9 0.0261 0.0118
wald 0.016682093161707212
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

[... 62 more lines not kept]
```

**Agent**

The paper is read in full, and most claims hold so far. I still need to check a few derived numbers and the Reporting Summary before editing.

**Agent calls Bash**

```bash
python - <<'E'
import math
def chi(a,m,b,n):
    A,B,C,D=a,m-a,b,n-b;N=m+n;x=max(abs(A*D-B*C)-N/2,0)
    s=N*x*x/((A+B)*(C+D)*(A+C)*(B+D));return math.erfc(math.sqrt(s/2))
print('100% froze P=.0177')
for a in range(0,28):
  for b in range(0,33):
    try:p=chi(a,27,b,32)
    except ZeroDivisionError: continue
    if b/32>a/27 and abs(p-.0177)<.00006: print(a,b,p)
print('72% froze P~2e-7')
for a in range(0,26):
  for b in range(0,29):
    try:p=chi(a,25,b,28)
    except ZeroDivisionError: continue
    if b/28>a/25 and 1.5e-7<=p<2.5e-7: print(a,b,p)
print('hut freeze .007, nohut .009; escapes 21/28,6/26; 17/23,1/20')
for (m,n,t) in ((28,26,.007),(23,20,.009)):
  for a in range(m+1):
    for b in range(n+1):
      try:p=chi(a,m,b,n)
      except ZeroDivisionError: continue
      if b/n>a/m and abs(p-t)<.0005: print(m,n,a,b,round(p,4))
E
sed -n 1,200p schemas/claims.schema.json | grep -n '"[a-z_]*": {' | head -60; grep -n -i dryad.q2bvq83xc -r papers targets -l | head; grep -n "DocumentID\|/Filter" -a paper/*.pdf | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-025-09241-2.supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/baier-2025.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""  (VGluT2, Gad1, NeuN) with FOS in three exposed mice per species and three controls.
""","""  (VGluT2, Gad1, NeuN) with FOS in three exposed and three control mice per species (72 sections, 7
#   excluded).
""") if False else None
r("""#   (VGluT2, Gad1, NeuN) with FOS in three exposed mice per species and three controls.
""","""#   (VGluT2, Gad1, NeuN) with FOS in three exposed and three control mice per species, 72 sections of
#   which 7 were excluded (see fig3i-dpag-inhibitory for the controls).
""")
r("""#   escapes is not counted as freezing. The printed counts never exceed the cohort when added (16 + 10
#   of 27, 28 + 12 of 41, 5 + 12 of 24, 15 + 1 of 19), which fits (b); the text says that 73% of the Pp
#   that escaped at 100% first froze, which keeps (a) possible.
""","""#   escapes is not counted as freezing. For Fig. 2a the printed numbers settle (b). At 100% contrast,
#   with 27 Pm and 32 Pp and the test of P2, only 1 Pm and 10 Pp freezing give P = 0.0177, and 10 is the
#   number of Pp that did not escape; under (a) at least 16 Pp would count, since 73% of the 22 that
#   escaped first froze. The counts printed at 32% (16 + 10 of 27, 28 + 12 of 41) and for the sound
#   (5 + 12 of 24, 15 + 1 of 19) also fit (b). So (b) decides for Fig. 2a and (a) is a variant. For the
#   other panels the paper does not say; both are run and (b) is the one the paper best supports.
""")
r("""# Values of the paper that do not agree with each other, kept as printed: controls in Fig. 3b are 4 Pp
""","""# Values of the paper that do not agree with each other, kept as printed: the FOS experiment used 21 Pm
# and 66 Pp in Methods (Animal usage), and Fig. 3b shows 19 Pm and 42 Pp; controls in Fig. 3b are 4 Pp
""")
r("""# cannot differ by less than one. No claim was written for Extended Data Figs. 4d, 4e, 6h and 8b to
# 8d, for which the paper states no finding.
""","""# cannot differ by less than one. No claim was written for Extended Data Figs. 4d, 4e, 6h and 8b to
# 8d, for which the paper states no finding, nor for the comparison of the species' control mice along
# the anterior-posterior axis (Extended Data Fig. 3c, 3e and 3g), which the text does not discuss.
""")
r("""    Freezing over the five looms, both readings of P1, chi-squared test between species at each contrast
    (P2). Judged by P0.""","""    Freezing over the five looms, chi-squared test between species at each contrast (P2). Reading (b) of
    P1 decides, since the printed P at 100% fits it alone; reading (a) is shown as a variant. Judged by
    P0.""")
r("""    P0.
- id: fig2a-intermediate-contrast""","""    P0. For freezing, reading (b) of P1 decides.
- id: fig2a-intermediate-contrast""")
r("""    As ed3n-dmsc-both-types-active, in the dPAG (P5). Whether the nine control sections are per species or
    in all is not clear from the legend; the sections labelled as controls of a species are used where
    the label exists, else all nine. Judged by P0.""","""    As ed3n-dmsc-both-types-active, in the dPAG (P5). The nine control sections are per species. Methods
    give 72 sections with 7 excluded, and the legend's sections add up to the remaining 65 only so (6 + 8
    + 9 + 9 for VGluT2, 7 + 8 + 9 + 9 for Gad1). Each species is compared with its own controls. Judged
    by P0.""")
r("""    Relative to dPAG neurons in general, inhibitory neurons of looming-exposed P. maniculatus are
    activated about 1.5-fold more often than expected, unlike in P. polionotus, while excitatory neurons
    do not differ between the species.""","""    Relative to dPAG neurons in general, inhibitory neurons of looming-exposed P. maniculatus are
    activated about 1.5-fold more often than expected. This enrichment differs between the species for
    inhibitory neurons and not for excitatory neurons.""")
r("""    A selectivity index from maximum firing rates gives the same species difference in the dPAG.
""","""    A selectivity index from maximum firing rates gives a similar species difference in the dPAG. In each
    species the index does not differ between the superficial and deep superior colliculus, and differs
    between the dPAG and the superficial layer.
""")
r("""    behaviour and by the stimulus differs between the species.
""","""    behaviour and by the stimulus differs between the species, and so does the difference between the
    running and stimulus weights.
""")
r("""    behaviour coefficient; whether Fig. 4h does is open, and both are readings. KS test of the
    difference between species.""","""    behaviour coefficient; whether Fig. 4h does is open, and both are readings. The second measure is the
    running weight minus the stimulus weight of the cells of Fig. 4g (Extended Data Fig. 5h legend). KS
    test of each measure between species.""")
r("""    differently with running speed and with the concurrent stimulus, and in P. polionotus it does not.
""","""    differently with running speed and with the concurrent stimulus, and in P. polionotus it does not.
    The same holds in the superficial superior colliculus; in the deep layers both species differ.
""")
r("""    locomotion; Spontaneous locomotion-activity correlation). The coefficient""","""    locomotion; Spontaneous locomotion-activity correlation). Recordings under all light conditions enter
    (Methods, Visual stimuli monitor set-up). The coefficient""")
r("""    Looming selectivity index (Pl - Pd)/(Pl + Pd) from""","""    All recorded cells of the panel (Extended Data Fig. 6c, 6e). Looming selectivity index
    (Pl - Pd)/(Pl + Pd) from""")
r("""    when the median index is above zero in both species and in every mouse. The KS""","""    when the median index is above zero in both species and in every mouse; this rule is the registry's,
    since the paper gives none for "strong preference". The KS""")
r("""    speed above 0.1 to below 0.05; Methods, Locomotion events). Two-sample""","""    speed above 0.1 to below 0.05; Methods, Locomotion events). The threshold on z for stops is open.
    Methods give z > 2 for Fig. 4 and say that analyses with a threshold of 4 are in Extended Data Fig. 6,
    whose legend names 4 for escapes (6i) and none for stops; readings are z > 2 and z > 4. Two-sample""")
r("""    1 and slower""","") if False else None
r("""    5k are not in the text.""","""    5k are not in the text. That P. maniculatus accelerate more often with power is judged in
    fig5i-opto-acceleration and is not tested again here.""")
r("""    come first, so (a) is the main result. KS""","""    come first, so (a) is the main result. A baseline of 1 s is a variant that the legend says gives
    similar results (Extended Data Fig. 9g; acceleration P = 5e-5 and 0.367, deceleration P = 0.004 and
    1e-8, P. maniculatus then P. polionotus). KS""")
r("""    species (P = 0.747 and 0.907), and with the slope neither (P = 0.201 and 0.989); these are reported
    as variants, since the text calls the difference robust.""","""    species (P = 0.747 and 0.907), and with the slope neither (P = 0.201 and 0.989). Deceleration differs
    in both species with the plain index (P = 4e-10 and 5e-10) and only in P. maniculatus with the slope
    (P = 5e-5 and 0.605). These are reported as variants, since the text calls the difference robust.""")
r("""    In the chemogenetic experiment control P. maniculatus escape earlier than control P. polionotus.
""","""    In the chemogenetic experiment control P. maniculatus escape earlier and with greater vigour than
    control P. polionotus.
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, P1, fig2a-low-contrast and fig2a-freezing-by-contrast, criterion. Whether a mouse that escapes also counts as freezing was left open. The printed numbers settle it for Fig. 2a. With 27 and 32 mice and the corrected test, only 1 and 10 freezing mice give the printed P = 0.0177, and 10 is the number of P. polionotus that did not escape. Mice that escape are not counted; the other reading is a variant.
  - fig3i-dpag-inhibitory, criterion, and header. The file called it unclear whether the nine control sections are per species, and allowed pooling them. Methods give 72 sections less 7, and the legend's numbers add up to 65 only with nine controls per species. Pooling was removed, and the header now says three control mice per species.
  - ed3p-inhibitory-enrichment, statement. "Unlike in P. polionotus" said more than the paper, which gives the 1.5-fold for P. maniculatus and a test between species. Reworded to that.
  - ed5e-selectivity-firing-rate, statement. It gave only the species difference, while the criterion judges five tests. The comparisons between areas were added, and "the same" became "similar", the paper's word.
  - fig4h-explained-variance, statement and criterion. The second recorded P (Extended Data Fig. 5h) is of the difference between running and stimulus weights, which neither the statement nor the criterion described. Added.
  - ed5-periescape-correlations, statement. The four recorded tests on the superior colliculus were not in the statement. Added.
  - fig4i-spontaneous-escape, criterion. Added that recordings under all light conditions enter, from Methods (Visual stimuli monitor set-up).
  - ed6-visual-responses-similar, criterion. Named the cells (Extended Data Fig. 6c, 6e) and marked the rule on medians as the registry's, since the paper gives none.
  - ed6-spontaneous-stops, criterion. It took z > 2 from Fig. 4. Methods say the analyses with a threshold of 4 are in Extended Data Fig. 6, and the legend gives none for stops, so both are now readings.
  - fig5jk-laser-power, criterion. The statement says "more often" and the criterion did not test it. It now points to fig5i-opto-acceleration, which does.
  - ed9-adjusted-speed-index, criterion. Added the 1 s baseline (Extended Data Fig. 9g) and the deceleration results with the plain index and the slope. The slope does not separate ChR2 from sham in P. polionotus (P = 0.605), which bears on "robust" and was left out.
  - fig5n-control-species-difference, statement. Added "and with greater vigour", which the quoted sentence says.
  - Header. Added the disagreement on the number of mice in the FOS experiment (21 and 66 in Methods, 19 and 42 in Fig. 3b), and named Extended Data Fig. 3c, 3e and 3g among the panels without a claim.
  - The ten P-values the checker does not find are printed as "4*10 -5" and the like in the Extended Data legends. Each was read there and is right.
  - Not settled, all claims. The paper's code is in the Dryad deposit and was not read, by the reader or in this check. It may settle details named open here.
  - Not settled, fig5jk-laser-power, fig5n-control-species-difference, fig5n-cno-delays-escape, fig5n-cno-freezing-unchanged and ed7d-aav-excitatory. Their P-values are printed only in panels, which were not available.
  - Not settled, P1. The time window for counting escape and freezing outside Extended Data Fig. 1e and 1f, and whether escaping mice can count as freezing outside Fig. 2a. Both stay as readings.
  - Not settled, P6. The paper does not name the correction for multiple comparisons in the recordings, nor how P-values as small as 1e-12 came from 5,000 resamples.
  - Not settled, fig2-threshold-twofold. The paper does not say how it obtained "approximately twofold", so the two readings and the interpolation are the registry's.
  - Not settled, ed5-periescape-correlations and fig4h-explained-variance. The legends do not say which distributions the P-values of Extended Data Fig. 5k, 5o and 5s compare, nor which area the cells of Fig. 4g and 4h come from.
  - Not settled, no claim. The Results say that in the FOS experiment P. maniculatus escaped more frequently and faster than P. polionotus. The paper gives no test or number for it, and the species difference in escape is covered by the claims on Fig. 2.
"""
open(p,'w',encoding='utf-8').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/baier-2025.yaml paper/*.txt; grep -nP "—|\brather\b" claims/baier-2025.yaml; awk 'length>104 && !/^  - /' claims/baier-2025.yaml | head; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/baier-2025.yaml'));print(len(d['claims']),all(isinstance(c,str) for c in d['checks'][0]['changes']))"; git diff | grep '^[-+]' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/baier-2025.yaml: 60 claims, 60 quotes, 136 statistical values, 10 problems`

All 60 quotes match. The 10 problems are P-values printed as "4*10 −5" and similar in the Extended Data legends, a form the checker does not know. I read each one there and it is right.

**The file is ready for an attempt** (`ready: true`). No claim was added or removed, and no ID, expected value or recorded statistic changed.

## Changes
- **P1, `fig2a-low-contrast`, `fig2a-freezing-by-contrast`:** the file left open whether a mouse that escapes also counts as freezing. The printed numbers settle this for Fig. 2a. Only 1 of 27 and 10 of 32 freezing mice give P = 0.0177, and 10 is the number of *P. polionotus* that did not escape. Escaping mice are therefore not counted, and the other reading is a variant.
- **`fig3i-dpag-inhibitory`:** the nine control sections are per species. The 72 sections less 7 excluded match the legend's numbers only that way, so the option to pool them is gone.
- **`ed3p-inhibitory-enrichment`:** the statement went beyond the paper ("unlike in *P. polionotus*") and is reworded.
- **`ed5e-selectivity-firing-rate`, `fig4h-explained-variance`, `ed5-periescape-correlations`:** the statements now cover all the tests that are judged. The `fig4h` criterion now describes its second measure, the running weight minus the stimulus weight.
- **`fig4i-spontaneous-escape`:** recordings under all light conditions enter, as the Methods say.
- **`ed6-visual-responses-similar`:** the cells are named, and the decision rule is marked as the registry's.
- **`ed6-spontaneous-stops`:** z > 4 is added as a reading beside z > 2.
- **`fig5jk-laser-power`:** "more often" now points to `fig5i-opto-acceleration`, where it is judged.
- **`ed9-adjusted-speed-index`:** the 1 s baseline and the deceleration results are added. With the slope measure, ChR2 does not differ from sham in *P. polionotus* (P = 0.605).
- **`fig5n-control-species-difference`:** "with greater vigour" is added, from the quoted sentence.
- **Header:** it now notes that the FOS mouse counts disagree (21 and 66 in Methods, 19 and 42 in Fig. 3b). It also lists Extended Data Fig. 3c, 3e and 3g as having no claim.

## Still open
- The paper's code is only in the Dryad deposit and was not read. It may settle some of the points below.
- The P-values for Fig. 5j, 5k and 5n and Extended Data Fig. 7d are printed only in the panels, which were not available.
- The paper does not state:
  - the window for counting escape and freezing in most panels
  - whether escaping mice can count as freezing outside Fig. 2a
  - the multiple-comparison correction for the recordings
  - how "approximately twofold" was obtained
  - which distributions Extended Data Fig. 5k, 5o and 5s compare
  - which area the cells in Fig. 4g and 4h come from
- The Results say *P. maniculatus* escaped more often and faster in the FOS experiment, but give no test or number. It has no claim, and this is recorded under `checks`.

## End of run

22 turns, 3 minutes, $1.78 at API prices, result: success.
