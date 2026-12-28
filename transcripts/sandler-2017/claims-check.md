# sandler-2017 · claims-check · run 51819258702

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; python tools/claims_check.py claims/sandler-2017.yaml paper/*.txt; wc paper/*.txt claims/sandler-2017.yaml
```

**Agent calls Read**

```json
{
 "file_path": "claims/sandler-2017.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Sandler et al. (2017), "Cannabinoids disrupt memory encoding by
2	# functionally isolating hippocampal CA1 from CA3", PLoS Comput Biol, doi:10.1371/journal.pcbi.1005624,
3	# on DRYAD:n410t (doi:10.5061/dryad.n410t).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The published article as served by Europe PMC (PMC5521875, open access JATS), with main
8	# text, Methods and legends of Figures 1 to 5 and S1 to S6, and the supplement "Supplementary
9	# methods" (pcbi.1005624.s001.pdf, 7 pages, called SM below). No PDF of the article was supplied, so
10	# the figures were not seen. No claim rests on a value read from a figure. The JATS text drops
11	# equation 1 of the main text; SM equation 3 gives the same model.
12	#
13	# Code. The paper links no code, so nothing below is settled by code.
14	#
15	# Data the paper used, as it reports them. 6 male Long-Evans rats, 4 to 6 months old, trained on a
16	# two-lever spatial delayed-nonmatch-to-sample (DNMS) task. Sample phase (left or right lever
17	# extended, 50% each, and pressed, the sample response), delay of 1 to 30 s with a nosepoke, then
18	# nonmatch phase (both levers, the opposite one is correct). 80 to 100 trials per daily 1 h session.
19	# 16 to 25 sessions per rat, "roughly evenly divided between control and THC sessions" (Methods,
20	# Experimental procedures). THC sessions follow 1 mg/kg i.p. THC by about 10 min; control sessions
[... 693 more lines not kept]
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

**Agent calls Bash**

```bash
wc -L paper/*.txt; awk 'NR<=260' paper/*.txt | cut -c1-6000 | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*s001.pdf $TMPDIR/sm.txt && cat $TMPDIR/sm.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^  checks\|^checks:" -A25 claims/sargolini-2006.yaml claims/zhu-2022.yaml | head -70; cat papers/datasets/sandler-2017.yaml
```

```
claims/sargolini-2006.yaml:667:checks:
claims/sargolini-2006.yaml-668-- date: 2026-10-20
claims/sargolini-2006.yaml-669-  kind: agent
claims/sargolini-2006.yaml-670-  model: claude-opus-5-5
claims/sargolini-2006.yaml-671-  ready: true
claims/sargolini-2006.yaml-672-  changes:
claims/sargolini-2006.yaml-673-  - All sources from spacing-dorsoventral on. Paragraph numbers corrected; the file counted the page break inside paragraph 3 ("postrhinal border on the one hand ...") as a new paragraph, so every later paragraph was one too high.
claims/sargolini-2006.yaml-674-  - fieldsize-dorsoventral. Expected r recomputed from the protocol rule, 0.44 to 0.94 widened by 10% of each bound is 0.396 to 1.034, so value 0.715 and tolerance 0.319 (was 0.6935 and 0.2935, which matched no rule).
claims/sargolini-2006.yaml-675-  - hd-layers. Statement now says "a large proportion ... had directional preferences", the paper's words, in place of "most ... were directionally tuned".
claims/sargolini-2006.yaml-676-  - hd-stable-trials. Statement keeps the paper's "always stable".
claims/sargolini-2006.yaml-677-  - cue-rotation-coherent. Statement keeps "always"; it said that all five cells rotated 90 degrees, but the text says so only for the head-direction cells (Fig. 3F legend), and the grid cell's rotation is only shown in the figure.
claims/sargolini-2006.yaml-678-  - speed. Statement said "most" head-direction and conjunctive cells; the paper says "nearly all" for all three classes.
claims/sargolini-2006.yaml-679-  - speed. The criterion took P < 0.001 as a per-cell threshold, but the Fig. 4B legend counts cells by positive slope ("Nearly all ... had positive slope values"), so the P < 0.001 may be a test of the count across cells. Both readings are now named.
claims/sargolini-2006.yaml-680-  - hd-colocalized-distributed. Watson's U2 test of uniformity uses angles only; the criterion now tests the directions of the mean vectors, not "direction and rate".
claims/sargolini-2006.yaml-681
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
T=paper/10.1371-journal.pcbi.1005624.txt; grep -n '^#' $T; awk 'NR>=16 && NR<=130' $T | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005624.supp-pcbi.1005624.s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for m in pypdf PyPDF2 fitz pdfplumber pdfminer; do python -c "import $m; print('$m ok')" 2>/dev/null; done; which mutool pdftotext gs qpdf
```

```
Exit code 1
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005624.txt",
 "offset": 88,
 "limit": 105
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
T=paper/10.1371-journal.pcbi.1005624.txt; sed -n '283,290p' $T
python - <<'E'
from scipy.stats import t
from math import sqrt
for r,p in [(.265,.052),(.27,.063),(.38,.007),(.30,.032),(.39,.005)]:
    print(r,p,[(n,round(2*t.sf(sqrt(r*(n-2)/(1-r)),n-2),4)) for n in range(11,22)])
E
python -c "import yaml" ; python tools/claims_check.py --help | head -20
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper and supplement are read. One calculation in the header still needs checking: the number of points implied by the printed R2 and P values.

**Agent calls Bash**

```bash
python - <<'E'
from math import *
def p(t,v):
    c=gamma((v+1)/2)/sqrt(v*pi)/gamma(v/2); N=20000; h=t/N
    f=lambda x:c*(1+x*x/v)**(-(v+1)/2)
    return 1-2*h/3*(f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N)))
def P(r,n): return p(sqrt(r*(n-2)/(1-r)),n-2)
for name,r,d,lo,hi in [('S3A .27',.27,.005,.0515,.0525),('S3A .265',.265,.0005,.0515,.0525),('3C',.27,.005,.0625,.0635),('3D',.38,.005,.0065,.0075),('4C',.30,.005,.0315,.0325),('4D',.39,.005,.0045,.0055)]:
    print(name,[(n,round(P(r+d,n),4),round(P(r-d,n),4),'OK' if P(r+d,n)<=hi and P(r-d,n)>=lo else '') for n in range(12,21)])
E
```

```
S3A .27 [(12, 0.0801, 0.0868, ''), (13, 0.0658, 0.0718, ''), (14, 0.0542, 0.0596, ''), (15, 0.0448, 0.0496, ''), (16, 0.037, 0.0413, ''), (17, 0.0307, 0.0345, ''), (18, 0.0255, 0.0288, ''), (19, 0.0212, 0.0241, ''), (20, 0.0176, 0.0202, '')]
S3A .265 [(12, 0.0864, 0.0871, ''), (13, 0.0715, 0.0722, ''), (14, 0.0593, 0.0599, ''), (15, 0.0493, 0.0498, ''), (16, 0.0411, 0.0415, ''), (17, 0.0343, 0.0347, ''), (18, 0.0286, 0.029, ''), (19, 0.024, 0.0243, ''), (20, 0.0201, 0.0203, '')]
3C [(12, 0.0801, 0.0868, ''), (13, 0.0658, 0.0718, ''), (14, 0.0542, 0.0596, ''), (15, 0.0448, 0.0496, ''), (16, 0.037, 0.0413, ''), (17, 0.0307, 0.0345, ''), (18, 0.0255, 0.0288, ''), (19, 0.0212, 0.0241, ''), (20, 0.0176, 0.0202, '')]
3D [(12, 0.0313, 0.0343, ''), (13, 0.0237, 0.0261, ''), (14, 0.0179, 0.0199, ''), (15, 0.0136, 0.0152, ''), (16, 0.0103, 0.0117, ''), (17, 0.0079, 0.009, ''), (18, 0.006, 0.0069, 'OK'), (19, 0.0046, 0.0053, ''), (20, 0.0035, 0.0041, '')]
4C [(12, 0.0626, 0.068, ''), (13, 0.0503, 0.0551, ''), (14, 0.0406, 0.0447, ''), (15, 0.0328, 0.0364, ''), (16, 0.0265, 0.0297, ''), (17, 0.0215, 0.0243, ''), (18, 0.0175, 0.0198, ''), (19, 0.0142, 0.0163, ''), (20, 0.0116, 0.0133, '')]
4D [(12, 0.0286, 0.0313, ''), (13, 0.0214, 0.0237, ''), (14, 0.0161, 0.0179, ''), (15, 0.0121, 0.0136, ''), (16, 0.0091, 0.0103, ''), (17, 0.0069, 0.0079, ''), (18, 0.0052, 0.006, 'OK'), (19, 0.004, 0.0046, 'OK'), (20, 0.003, 0.0035, '')]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/sandler-2017.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# header
r('''#   centred; (W2) -1 to +1 s, that 2 s window; (W3) -5 to +5 s, symmetric about the presentation.
''','''#   centred; (W2) -1 to +1 s, that 2 s window. (W3) -5 to +5 s, symmetric about the presentation, is
#   a sensitivity check only. The paper gives no start 5 s before the presentation, so W3 is shown
#   and does not enter an outcome.
''')if '#   centred; (W2)' in s else r('''#   centred; (W2) -1 to +1 s, that 2 s window; (W3) -5 to +5 s, symmetric about the presentation.
''','')
r('''reading is the base. Run the base throughout, then change one open detail at a time from the base;
# the full product of readings is not required.
''','''reading is the base. Run the base throughout, then change one open detail at a time from the base;
# the full product of readings is not required. When readings of an open method detail give different
# outcomes, docs/protocol.md decides (reader, step 3, and author, step 1.6). Only readings of a
# reported number count as a match under any one of them.
''')
r('''#   histogram, or over bins of the unsmoothed one. (F4)''','''#   histogram, over bins of the unsmoothed one, or over trials of the background rate (SM says only
#   that the variance is "calculated from activity 3.5-5s after sample presentation"). (F4)''')
r('''#   session, or each neuron once per condition (pooling its sessions of that condition).
''','''#   session, or each neuron once per condition (pooling its sessions of that condition). The shape
#   of the 51 bin smoothing is not given; a moving average is a standard choice.
''')
r('''#     against the mean and standard deviation of the surrogates' z. Significant when the one-sided P
#     that the true value is greater is below .0001.
''','''#     against the mean and standard deviation of the surrogates' z, taken as normal. Significant when
#     the one-sided P that the true value is greater is below .0001. SM says only that Fisher's
#     transformation was used to test whether rho lies within the surrogates; the mean, standard
#     deviation and normal form are this file's reading of that sentence. The inputs are not selected
#     again for a surrogate, since validation comes "after all input neurons were selected" (Methods,
#     Model configuration and estimation).
''')
r('''# Block T, theta power of filters (Results, Systems analysis, paragraph 4; Figure 3A and 3B, "same
#   format and analysis" as the spike train spectra of Figure 1E). Spectrum''','''# Block T, theta power of filters (Results, Systems analysis, paragraph 4; Figure 3 legend, "Same
#   format and analysis as Fig 1a", read as Figure 1E, since 1A shows behaviour and 1E shows
#   spectra). Spectrum''')
r('''correlation only at about 13 to 16 points (Figures S3A, 3C, 4C) or 17 to 19 (Figures 3D, 4D),
#   by this reader's calculation.''','''correlation only near 13 to 15 points (Figures S3A, 3C, 4C, none of which any n fits exactly)
#   or at 18 (Figures 3D, 4D), by calculation from the printed values.''')
r('''# Figure S6 describes the same panels as correlations with behaviour.
''','''# Figure S6 describes the same panels as correlations with behaviour. The Methods say the sessions
# were "roughly evenly divided between control and THC sessions", while SM says at least two no
# injection days came between drug sessions, so not every day's session can be in the count. The
# Methods say only spikes around the sample phase were used, while the Results also compare firing
# rates over the entire session.
''')
# claims
r('''areas, so the base is CA3 and CA1 neurons pooled over the entire session; CA3 alone, CA1 alone,
      and a paired Wilcoxon signed-rank test are shown as variants.''','''areas, so the base is CA3 and CA1 neurons pooled; CA3 alone, CA1 alone, and a paired Wilcoxon
      signed-rank test are shown as variants. Open, the period of the printed P. The Results name
      both the entire session and the times around the sample phase, and the Methods use only the
      latter. The base is the entire session, and Block W is a variant here and is judged in
      mfr-unchanged-by-epoch-and-cell-type.''')
r('''  depends_on:
  - fig1b-mfr-unchanged
''','''  depends_on:
  - fig1b-mfr-unchanged
  - fig1c-fewer-sample-cells
''')
r('''both is shown as a variant. Windows W2 and W3 are shown as variants.''','''both is shown as a variant. Window W2 is shown as a variant.''')
r('''in each area (the figure marks
      P < .001)''','''in each area (the
      Figure 1 legend explains the mark *** as P < .001)''')
r('''(the range 8 to 9 Hz, widened by
        10% of each bound, is 7.2 to 9.9 Hz)
      value: 8.5
      tolerance: 1.4''','''(the range 8 to 9 Hz, widened by
        10% of each bound, is 7.2 to 9.9 Hz)
      value: 8.55
      tolerance: 1.35''')
r('''significant (Figure 2A legend). The refractory''','''significant (Figure 2A legend, "1 CA1 neuron has no significant granger-causal inputs"). The
      third feedforward filter has both excitatory and inhibitory parts (Results, same paragraph),
      so the two excitatory filters are the two with the highest excitatory index. The refractory''')
r('''feedback filter first rises above zero; peaks''','''feedback filter first rises above zero, which the paper does not define; peaks''')
for g in ('first','third'):
    r(f'''  - about: {g} feedforward gPDM
      test: correlation across THC sessions (test not named)''',f'''  - about: {g} feedforward gPDM
      test: correlation across THC sessions (test not named; read from the legend of Figure S6, as the
        Results attach this P to the strength itself)''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, shared method. Said how readings of an open method detail decide an outcome (the protocol's rule), because the file gave the any-match rule for reported numbers only and left the other case unstated.
  - Header, Block W. W3 (-5 to +5 s) no longer enters an outcome; the paper gives no start 5 s before the sample presentation.
  - Header, Block F. Added the variance over trials as a reading of F3, which the supplement's wording allows, and named the shape of the 51 bin smoothing as not given.
  - Header, Block M. Marked the mean, standard deviation and normal form of the surrogate test as a reading, since the supplement says only that Fisher's transformation was used; cited the Methods for not selecting inputs again in a surrogate.
  - Header, Block T. The Figure 3 legend says "Same format and analysis as Fig 1a"; the file gave Figure 1E as if the legend said so. It is now stated as a reading.
  - Header, Block C. Recomputed the number of points that the printed R2 and P imply. Figures 3D and 4D fit n = 18; for Figures S3A, 3C and 4C no n fits exactly and the nearest are 13 to 15 (was "13 to 16" and "17 to 19").
  - Header, inconsistencies. Added the even split of sessions against the two no injection days between drug sessions, and the sample phase restriction against the entire session firing rates.
  - fig1b-mfr-unchanged. The criterion fixed the entire session without saying that the period of the printed P is open; it is now named as open.
  - mfr-unchanged-by-epoch-and-cell-type. Added the dependence on fig1c-fewer-sample-cells, whose cell selection it uses, and dropped W3 as a named variant.
  - fig1c-equal-in-ca3-and-ca1. "The figure marks P < .001" now cites the legend, as the figure was not seen.
  - fig2-example-system. Expected peak now 8.55 with tolerance 1.35, which is the stated 7.2 to 9.9 Hz (8.5 and 1.4 gave 7.1 to 9.9). Said how the two excitatory filters are told from the mixed third one, and that the paper does not define the refractory period.
  - figs6-other-feedforward-gpdms. The test entries now say that reading P = .76 and P = .60 as correlations comes from the legend of Figure S6, as the Results attach them to the strength.
  - Open. The article's figures were not available, so what the text leaves to a figure (the sign of the feedback gPDMs in Figure 4B, the points in the correlation panels, the marks in Figure 1C) could not be checked.
  - Open. The spike window, the number of Laguerre functions, the data split, the permutation, the control reference and the sessions behind the correlations are fixed by neither the paper nor the supplement, and no code is linked. Every model claim (mvar-significant-models and those that depend on it) rests on such choices.
  - Open. three-gpdms-sufficient has no rule for "sufficient" in the paper, so the criterion leaves the claim to be blocked unless the author finds a defensible one.
  - Open. Thresholds that stand in for words the paper does not quantify are this file's readings, namely "several" as three neurons (theta-rhythmic-cells), "some" as two cells (fig1d-cells-lose-sample-firing) and "almost all" as more than half of the energy (fig4a-feedforward-gpdm-shapes). The last is lenient, so the fraction must be reported.
  - Open. Rule I gives not reproduced for a weaker insignificant trend but partially reproduced for a significant one. With more sessions than the paper's P implies, R2 near .27 cannot stay insignificant, so the two trend claims (figs3a-sample-cells-behavior-trend and fig3c-feedforward-ei-behavior-trend) depend strongly on n.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/sandler-2017.yaml paper/*.txt; git status --short | head; git diff claims | head -230; grep -nE "—|\brather\b" claims/sandler-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import os
f=os.environ['TMPDIR']+'/e.py'; t=open(f).read()
t=t.replace("    global s\n","    global s\n    a,b=[re.sub(r'\\n  (?=    )','\\n',x) for x in (a,b)]\n",1)
open(f,'w').write("import re\n"+t)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/sandler-2017.yaml paper/*.txt; git diff --stat; git diff claims | grep '^[-+]' | head -170; grep -nE "—|\brather\b" claims/sandler-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,textwrap
p='claims/sandler-2017.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("or at 18 (Figures 3D, 4D), by","or at 18 (Figure 3D) and 18 to 19 (Figure 4D), by")
r("Figures 3D and 4D fit n = 18; for","Figure 3D fits n = 18 and Figure 4D n = 18 or 19; for")
head,ch=s.split("\nchecks:\n")
out=[]
for l in head.split("\n"):
    if len(l)>104:
        ind=re.match(r'#? *',l).group()
        out+=textwrap.wrap(l[len(ind):],100,initial_indent=ind,subsequent_indent=ind,break_on_hyphens=False,break_long_words=False)
    else: out.append(l)
open(p,'w').write("\n".join(out)+"\nchecks:\n"+ch)
E
python tools/claims_check.py claims/sandler-2017.yaml paper/*.txt; awk 'length>104 && !/^  - /' claims/sandler-2017.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/sandler-2017.yaml'));print(len(d['claims']),d['checks'][0]['ready'],all(isinstance(c,str) for c in d['checks'][0]['changes']))"; git diff --name-only
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is ready for an attempt (`ready: true`). I corrected the errors I could show from the paper; no claims were added or removed, and no ids changed.

**Checker:** `claims/sandler-2017.yaml: 31 claims, 31 quotes, 23 statistical values, 0 problems`

I checked all 31 claims against the main text, the legends and the supplement. The quotes, sources, p-values and expected values match the paper, except as listed below. Each main finding has a claim, and none comes from outside this paper.

**Changes to the shared method (file header)**
- **Open method details:** the header now says how they decide an outcome, following the protocol. "Any reading may match" applies only to reported numbers.
- **Spike window:** the -5 to +5 s window is not in the paper. It is now a sensitivity check that cannot affect an outcome.
- **Sample-presentation cells:** added variance over trials as a reading the supplement allows. The smoothing shape is named as not given.
- **Model significance:** the mean, standard deviation and normal form of the surrogate test are marked as a reading. The supplement says only that Fisher's transformation was used.
- **Filter spectra:** the Figure 3 legend says "Fig 1a". The file cited 1E as if the legend said so, and now marks that as a reading.
- **Correlations:** I recomputed the number of points the printed R2 and P imply. It is 18 for Figure 3D and 18 to 19 for 4D. For S3A, 3C and 4C no number fits exactly, and the nearest are 13 to 15.
- **Inconsistencies in the paper:** added two, on the session split and on which period the firing rates cover.

**Changes by claim**
- `fig1b-mfr-unchanged`: the period behind the printed P is now named as open.
- `mfr-unchanged-by-epoch-and-cell-type`: added the missing dependency on `fig1c-fewer-sample-cells`, and removed the -5 to +5 s variant.
- `fig1c-equal-in-ca3-and-ca1`: now cites the legend, since the figure was not seen.
- `fig2-example-system`: the expected peak is now 8.55 ± 1.35 Hz, which matches the stated 7.2 to 9.9 Hz range. The criterion also says how to pick the two excitatory filters, and that the refractory period is not defined in the paper.
- `figs6-other-feedforward-gpdms`: notes that treating its two P values as correlations comes from the Figure S6 legend.

**Still open**
- The article's figures were not available, so the signs in Figure 4B, the points in the correlation panels and the marks in Figure 1C are unchecked.
- Neither the paper nor the supplement fixes the spike window, number of Laguerre functions, data split, permutation unit, control reference or correlation sessions, and no code is linked. All the model claims rest on such choices.
- `three-gpdms-sufficient` has no rule in the paper and will probably be blocked.
- "Several", "some" and "almost all" are given numbers by the file, not the paper. The one for "almost all" (more than half the energy) is lenient.
- The two insignificant-trend claims, `figs3a-sample-cells-behavior-trend` and `fig3c-feedforward-ei-behavior-trend`, depend strongly on how many sessions are used.

Only the claims file was changed, and nothing was committed or pushed.

## End of run

16 turns, 2 minutes, $1.27 at API prices, result: success.
