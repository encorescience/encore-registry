# bai-2025 · claims-check · run 52538104322

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt; cat claims/bai-2025.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/bai-2025.yaml $t; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (53.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/93d702d5-4beb-4e62-9557-c93122d564e1/tool-results/bcpqyf957.txt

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
ls paper; wc paper/*.txt; wc claims/bai-2025.yaml; for t in paper/*.txt; do echo $t; python tools/claims_check.py claims/bai-2025.yaml $t | tail -20; done; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/bai-2025.yaml"
}
```

```
1	# Claims for Bai et al. (2025), "Altering Temporal Dynamics of Sleepiness and Mood During Sleep
2	# Deprivation: Evidence from Resting-State EEG Microstates", Brain Sciences,
3	# doi:10.3390/brainsci15040423. Tested on OpenNeuro ds004902.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the published version, full text from PubMed Central (PMC12025901, JATS XML flattened),
9	# with the Methods, Table 1 and the legends of Figs. 1 to 4, and the supplement (File S1, a PDF of two
10	# pages with Figs. S1 and S2). No PDF of the main paper was supplied, so the images of Figs. 1 to 4
11	# were not seen; the bar heights of Fig. 2 (means of the microstate parameters) are not in the text and
12	# are not recorded here. The reference list is missing from the extracted text. The paper says a SET
13	# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
14	# The two quotes from the supplement are not in the main text file. They were checked with
15	# tools/claims_check.py against the reader's own copy of those two sentences from the PDF, so a second
16	# reader should compare them with the PDF.
17	#
18	# Code: the paper links no analysis code of its own. It links its toolbox, MICROSTATELAB, through the
19	# EEGLAB plugin list (accessed 11 September 2023). The toolbox was read at
20	# github.com/ThomasKoenigBern/microstates, commit af25c6e (11 September 2023, the date of access;
[... 651 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15040423.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-brainsci15040423.supp-brainsci-3557146-supplementary.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 20,198p docs/protocol.md; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f; which pdftotext; cat tools/claims_check.py | head -150
```

```
only when it believes the file misreads the paper.
- The **verifier** checks the author's work and must not be the author.

So every claim, the values it must match and how it is judged are fixed from
the paper before anyone analyses the data, and every method the analysis uses
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
[... 319 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p tb txt; timeout 120 git clone -q https://github.com/ThomasKoenigBern/microstates tb/ms 2>&1 | tail -3; cd tb/ms && git log -1 --format='%H %cd' && git log -1 --format='%H %cd' af25c6e; git log -1 --format='%H %cd' 3e142e3; ls
python3 - <<'E'
from math import sqrt
try:
  from scipy.stats import t
  def p(r,n): return 2*t.sf(abs(r)*sqrt((n-2)/(1-r*r)),n-2)
  for lo,hi,pl,ph in((.185,.195,.285,.295),(.125,.135,.475,.485),(.045,.055,.675,.685)):
    print([n for n in range(5,120) if p(hi,n)<=ph and p(lo,n)>=pl])
  print([ (n,round(p(.325,n),4),round(p(.32,n),4)) for n in range(58,68)])
  print(2*t.sf(.255,37),2*t.sf(.245,37))
except ImportError as e: print(e)
E
```

**Agent calls Bash**

```bash
grep -hiE "standard deviation|spread|10% " claims/*.yaml | grep -iE "toleran" | head -30; grep -n '—\|rather' claims/bai-2025.yaml; which pdftotext; python -c "import pypdf" ; python -c "import fitz"
```

```
3e142e326078fb189848d97def048d91704e5419 Tue Nov 4 13:47:04 2025 +0100
af25c6e6dd9bf49ca661127187aa4c20f3527135 Mon Sep 11 14:56:26 2023 -0700
3e142e326078fb189848d97def048d91704e5419 Tue Nov 4 13:47:04 2025 +0100
MICROSTATELAB The EEGLAB toolbox for resting-state microstate analysis.pdf
MicrostateAnalysisDemo.m
Templates
analysis_functions
eegplugin_microstatelab.m
pop_CheckData.m
pop_CombMSMaps.m
pop_CompareMSMaps.m
pop_DetectOutliers.m
pop_FindMSMaps.m
pop_FitMSMaps.m
pop_GetMSDynamics.m
pop_RaguMSMaps.m
pop_SaveMSParameters.m
pop_ShowIndMSDyn.m
pop_ShowIndMSMaps.m
pop_ShowMSParameters.m
[... 3 more lines not kept]
```

```
Exit code 1
    values given with a spread imply one per recording. The tolerance is that spread, whose kind is not
    as a proportion (3%), so 10% of the value is the tolerance. Reproduced when the mean is within
    index is their difference. A 10% tolerance has no meaning for a threshold of 0, so the optimum is
    registry's 10% tolerance), or when the maximum is at 0 and a rate is outside tolerance.
# Tolerances. The SEM the paper prints with each mean, or 10% where it prints none (Epac2 in FRAP).
  - s2-psf-resolution. The where field now points to the S1 Data file under paper/. The criterion now says that the expected bounds are judged as a range widened by 10% of each bound (protocol, expected), since the per-bound tolerances alone would fail the paper's own S1 Data (20x axial 6.7 to 31.1 um against 6 and 35 um). The S1 Data ranges are given.
#     beyond the sampling spread the tolerances allow.
# Tolerances. The printed standard error of each MI is its tolerance (the paper's own spread).
    Hz comes from. The 10% tolerance
    the ROI scalar under O6, with O5, O7, O8; missing ROIs under O14. The tolerance is 10% of 9
  - fig6-sign-consistency. The tolerance of 0.9 allowed only 9 while the criterion accepted 8 to 10. Set the tolerance to 1 (10% of 9 rounded to a whole combination) and gave the reason.
# Tolerances. 10% of the reported value. The SDs in the tables are the spread between patients, not
    partially reproduced when SI is below 10% and at least one of the three values is within tolerance.
#   234.087 against 229.5). Tolerances below are 10% of each mean: the ± values are the spread over
  criterion: Tolerances for pH are the per-group spreads of Supplementary Table 2, since 10% of a pH
  criterion: The mapping-rate tolerance is 2 points, since 10% of 99.51 would admit rates below the
  - fig3d-cff-variance. The expected 4.5 with tolerance 1.0 spans 3.5 to 5.5, while the criterion said 3.6 to 5.5 (the range 4 to 5 widened by 10% of each bound)
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/tb/ms
python3 -I - <<'E'
from math import *
def sf2(t,d):
  c=exp(lgamma((d+1)/2)-lgamma(d/2))/sqrt(d*pi); N=4000; h=abs(t)/N
  f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
  s=f(0)+f(abs(t))+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N))
  return 1-2*s*h/3
p=lambda r,n: sf2(r*sqrt((n-2)/(1-r*r)),n-2)
for lo,hi,pl,ph in((.185,.195,.285,.295),(.125,.135,.475,.485),(.045,.055,.675,.685)):
  print([n for n in range(5,120) if p(hi,n)<=ph and p(lo,n)>=pl])
print([(n,round(p(.325,n),4),round(p(.32,n),4)) for n in range(58,68)])
print([(n,round(p(.405,n),4)) for n in range(22,34)])
print("lapses",sf2(.255,37),sf2(.245,37), "NA",[sf2(.205,d) for d in(61,67)], [sf2(.195,d) for d in(61,67)])
for t in (2.82,3.32,3.12,2.77,3.42,2.65,3.79,4.24): print(t,round(sf2(t,64),5))
E
for c in af25c6e 3e142e3; do echo "=== $c"; git show $c:pop_FindMSMaps.m | grep -nE "MinClasses|MaxClasses|Restarts|GFPPeaks|IgnorePolarity|Normalize|MaxMaps|UseEMD|AAHC|ExpVar" | head -90; done
git show af25c6e:MicrostateAnalysisDemo.m | grep -v '^%' | head -150
git ls-tree --name-only -r af25c6e | grep -E "analysis_functions|Templates"; git show af25c6e:eegplugin_microstatelab.m | grep -n -i version
```

```
[31, 32, 33, 34, 35]
[30, 31, 32, 33, 34]
[57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89]
[(58, 0.0128, 0.0143), (59, 0.012, 0.0135), (60, 0.0113, 0.0127), (61, 0.0106, 0.0119), (62, 0.01, 0.0112), (63, 0.0094, 0.0106), (64, 0.0088, 0.0099), (65, 0.0083, 0.0094), (66, 0.0078, 0.0088), (67, 0.0073, 0.0083)]
[(22, 0.0615), (23, 0.0552), (24, 0.0496), (25, 0.0446), (26, 0.0401), (27, 0.0361), (28, 0.0325), (29, 0.0293), (30, 0.0264), (31, 0.0238), (32, 0.0215), (33, 0.0194)]
lapses 0.800135209515331 0.8078101942416326 NA [0.838254653433192, 0.8381936535780946] [0.846040988646645, 0.8459830707151547]
2.82 0.00639
3.32 0.00149
3.12 0.00271
2.77 0.00733
3.42 0.00109
2.65 0.01013
3.79 0.00034
4.24 7e-05
=== af25c6e
16:%   -> Choose k-means or AAHC for the algorithm used for clustering
17:%   -> Command line equivalent: "ClustPar.UseAAHC"
21:%   -> Command line equivalent: "ClustPar.MinClasses"
25:%   -> Command line equivalent: "ClustPar.MaxClasses"
29:%   configuration. Ignored if AAHC is selected.
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/tb/ms; for c in af25c6e 3e142e3; do echo "=== $c"; git grep -l "AssignMStates\|QuantifyMSDynamics" $c; git grep -n -E "function.*(AssignMStates|QuantifyMSDynamics|checkClustPar|ComputeMSParameters)" $c;  done; git show 3e142e3:analysis_functions/AssignMStates.m; git show 3e142e3:analysis_functions/QuantifyMSDynamics.m; git show af25c6e:pop_FitMSMaps.m | grep -nE "PeakFit|Rectify|BControl|Classes|TemplateSet|Normalize|def|b |lambda" | head -80
```

```
=== af25c6e
af25c6e:analysis_functions/fitting_functions/AssignMStates.m
af25c6e:analysis_functions/fitting_functions/QuantifyMSDynamics.m
af25c6e:pop_FitMSMaps.m
af25c6e:analysis_functions/fitting_functions/AssignMStates.m:54:function [MSClass, gfp, IndGEVs] = AssignMStates(eegdata, Maps, params, IgnorePolarity, InterpolationMatrix)
af25c6e:analysis_functions/fitting_functions/QuantifyMSDynamics.m:50:function res = QuantifyMSDynamics(MSClass, gfp, SamplingRate, TemplateInfo, IndGEVs)
af25c6e:pop_FindMSMaps.m:514:function [ClustPar, UsingDefaults] = checkClustPar(varargin)
=== 3e142e3
3e142e3:analysis_functions/fitting_functions/AssignMStates.m
3e142e3:analysis_functions/fitting_functions/QuantifyMSDynamics.m
3e142e3:pop_FitMSMaps.m
3e142e3:analysis_functions/fitting_functions/AssignMStates.m:54:function [MSClass, gfp, IndGEVs] = AssignMStates(eegdata, Maps, params, IgnorePolarity, InterpolationMatrix)
3e142e3:analysis_functions/fitting_functions/QuantifyMSDynamics.m:50:function res = QuantifyMSDynamics(MSClass, gfp, SamplingRate, TemplateInfo, IndGEVs)
3e142e3:pop_FindMSMaps.m:592:function [ClustPar, UsingDefaults] = checkClustPar(varargin)
fatal: path 'analysis_functions/AssignMStates.m' does not exist in '3e142e3'
fatal: path 'analysis_functions/QuantifyMSDynamics.m' does not exist in '3e142e3'
7:%       FitPar, 'TemplateSet', TemplateSet)
10:% "TemplateSet" as "own."
12:%   >> [EEG, CURRENTSET] = pop_FitMSMaps(ALLEEG, 1:5, 'TemplateSet', 
19:%   >> [EEG, CURRENTSET] = pop_FitMSMaps(ALLEEG, 1:5, 'TemplateSet', 
[... 64 more lines not kept]
```

**Agent**

The quotes, the t and p values, and the clustering defaults check out so far. Next are the backfitting definitions in the toolbox code, and a checker run that includes the supplement's sentences.

**Agent calls Bash**

```bash
cd $TMPDIR/tb/ms; F=analysis_functions/fitting_functions
git show af25c6e:$F/AssignMStates.m | sed -n '20,200p'; git show af25c6e:$F/QuantifyMSDynamics.m | sed -n '1,190p'; git show af25c6e:$F/SetFittingParameters.m | grep -n addParameter
echo DIFF; git diff --stat af25c6e 3e142e3 -- $F; git diff af25c6e 3e142e3 -- $F | head -80
cd 
cat > $TMPDIR/txt/supp.txt <<'E'
Based on Figure S1, it can be observed that following sleep deprivation, there was an increase in theta (4-8 Hz) energy across all frequency bands. Our findings are in agreement.
After sleep deprivation, there is an increase in the energy of theta (t = -26.23, p < 0.000).
E
python tools/claims_check.py claims/bai-2025.yaml paper/*.txt $TMPDIR/txt/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/tb/ms; git diff --ignore-space-at-eol --stat af25c6e 3e142e3 -- analysis_functions/fitting_functions; git diff --ignore-space-at-eol af25c6e 3e142e3 -- analysis_functions/fitting_functions | tail -40
cd 
cat > $TMPDIR/txt/edit.py <<'E'
p='claims/bai-2025.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''#   reported value as tolerance, as the paper gives no interval. A claim''','''#   reported value as tolerance. Table 1 and Methods 2.4 print standard deviations, but these are the
#   spread between participants, not the uncertainty of a mean, and no interval is given. A claim''')
r('''#   the Methods do not mention the correction, and the method and the family of tests are open. Readings
''','''#   the Methods do not mention the correction, and the method and the family of tests are open. The
#   p-values printed beside each t look uncorrected: t = 2.82 with 64 degrees of freedom gives p = 0.0064,
#   which (b) and (c) below would both raise to 0.013, yet "p < 0.01" is printed. Readings
''')
r('''#   components, and whether the filter came before the ICA. The manual''','''#   components, whether the filter came before the ICA, and whether the online reference FCz was put
#   back as a channel before the average reference (both allowed). The manual''')
r('''# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
''','''# file with the grand mean maps is also supplementary material; it was not supplied and not seen.
# Methods 2.2 sends the reader to "the original study" (reference 33) for details of the procedure; it
# was not supplied and not read.
''')
for f,n in((1,3),(2,5)):
    r(f'corrected: FDR (legend of Figure {f})',f'corrected: FDR, stated for the asterisks (legend of Figure {f}; P1 above)',n)
r('''  statement: Using five to seven template maps in place of four adds little global explained variance
    (from 54.6% with four to 58.9% with seven in SC, and from 60.4% to 64.6% in SD).
''','''  statement: Using five to seven template maps in place of four does not significantly increase the
    global explained variance (54.6% with four against 56.6, 57.6 and 58.9% with five, six and seven in
    SC; 60.4% against 62.3, 63.1 and 64.6% in SD) or the explained variance of any single class.
''')
r('''  criterion: Maps for 4 to 7 classes as in P3 and P4 above. The paper''','''  criterion: Maps for 4 to 7 classes as in P3 and P4 above. The three pairs of values printed for "5–7" are
    taken in order as five, six and seven classes. The paper''')
r('''    other parameters for which the paper reports no change (duration of A and D, coverage of D) are
    shown beside it.''','''    other parameters that the Results and the legend of Figure 2 leave out of the significant changes
    (duration of A and D, coverage of D) are shown beside it.''')
r('''    Median RT is the RT measure of Methods 2.3. Reproduced''','''    Median RT is the RT measure of Methods 2.3. Methods 2.6 also lists the number of lapses among the
    correlated scores, but no result is printed for it; it is shown as a variant. Reproduced''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the supplement (PDF, both pages). The toolbox settings in P4 and P6 were
    compared with MICROSTATELAB at commits af25c6e and 3e142e3 and hold.
  - Quotes of figs1-theta-cz-increase and figs2-theta-increase, compared by eye with the supplement PDF and
    word for word the same. The checker does not find them because they are not in the main text file.
  - methods-explained-variance, the statement said "adds little", which the paper does not say; it now says
    no significant increase, gives all printed values and includes the single classes. The criterion now
    says that the order of the values for five, six and seven classes is a reading.
  - P0, the reason for the 10% tolerance did not mention the standard deviations the paper prints; now it
    says why they are not used. No tolerance changed.
  - P1 and the field "corrected" of eight claims (Figures 1 and 2), the legends state FDR for the asterisks
    only, and the p printed for t = 2.82 does not fit a Benjamini-Hochberg correction; reworded.
  - P3, whether FCz was put back before the average reference is open in Methods 2.4 and was not named;
    added, with both allowed.
  - occurrence-d-no-increase, the criterion said the paper reports no change for duration of A and D and
    coverage of D; the paper only leaves them out of the significant changes. Reworded.
  - fig3c-rt-duration-b, Methods 2.6 also lists the number of lapses among the correlated scores; added as
    a variant.
  - Opening comment, the paper refers to an original study (reference 33) for details of the procedure;
    noted as not read.
  - Not settled, methods-explained-variance, the paper names no test behind "no significant increase"; the
    bound on the increase stays the registry's rule.
  - Not settled, fig2a-canonical-topographies, the paper gives no measure or template for "highly similar";
    the rule stays the registry's.
  - Not settled, P2 to P5, the six excluded participants, the manual cleaning, the clustering settings and
    the maps used for backfitting are not in the paper; the readings stand, and outcomes for the
    microstate claims rest on assumptions.
  - Not settled, figs2-theta-increase, the unit of the pairs behind t = -26.23 is not stated; both readings
    stand.
  - Not settled, the images of Figures 1 to 4 were not supplied, so what they show beyond the text and
    legends was not checked.
'''
open(p,'w').write(s)
E
python -I $TMPDIR/txt/edit.py && python tools/claims_check.py claims/bai-2025.yaml paper/*.txt; python tools/claims_check.py claims/bai-2025.yaml paper/*.txt $TMPDIR/txt/supp.txt
grep -n '—\|rather' claims/bai-2025.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/bai-2025.yaml'));print(all(isinstance(x,str) for x in d['checks'][0]['changes']),d['checks'][0]['date'],sum('asterisks' in str(s.get('corrected')) for c in d['claims'] for s in c.get('statistics',[])))"
git status --short; git diff | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/bai-2025.yaml` is ready for an attempt (`ready: true`). I corrected wording in 11 claims and the shared notes; no claim id, expected value, tolerance or p-value changed.

**Checker result**

`claims/bai-2025.yaml: 30 claims, 27 quotes, 24 statistical values, 2 problems`

The two problems are the quotes of `figs1-theta-cz-increase` and `figs2-theta-increase`. They come from the supplement PDF, which the main text file does not include. I compared both with the PDF by eye and they match word for word. With those two sentences transcribed into a second text file, the checker reports 0 problems.

**Changes, by claim**
- **`methods-explained-variance`**:
  - The statement said "adds little", which the paper does not say. It now says no significant increase, gives all the printed values, and covers the single classes.
  - The criterion now says that assigning the values to five, six and seven classes follows the printed order.
- **Eight claims from Figures 1 and 2** (`corrected` field, and note P1): the legends state FDR correction for the asterisks only. The printed "p < 0.01" for t = 2.82 does not fit a Benjamini-Hochberg correction, which gives about 0.013.
- **`occurrence-d-no-increase`**: the criterion said the paper reports no change for the duration of A and D and the coverage of D. The paper only leaves them out of the significant changes, so I reworded it.
- **`fig3c-rt-duration-b`**: Methods 2.6 also lists the number of lapses among the correlated scores, so it is added as a variant.
- **Shared notes**:
  - P0 now explains why the printed standard deviations are not used as tolerances.
  - P3 names one more open detail: whether FCz was put back before the average reference.
  - The opening comment records that the original study the paper cites for procedure details (reference 33) was not read.

The toolbox defaults and definitions cited in P4 and P6 match the MICROSTATELAB code at both cited commits. Every main finding has a claim, and none comes from outside this paper.

**What remains open**
- The paper names no test behind "no significant increase" in explained variance, and no measure or template for "highly similar" maps. Both decision rules are the registry's.
- The paper does not give the six excluded participants, the manual cleaning steps, the clustering settings or the maps used for backfitting. Outcomes for the microstate claims will rest on assumptions, and the allowed readings are listed.
- What was paired in the theta test (t = -26.23) is not stated, so both readings stand.
- The images of Figures 1 to 4 were not supplied, so I checked only their legends and the text.

## End of run

14 turns, 2 minutes, $1.12 at API prices, result: success.
