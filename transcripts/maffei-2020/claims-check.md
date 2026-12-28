# maffei-2020 · claims-check · run 52104535153

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/maffei-2020.yaml "$f"; done; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/maffei-2020.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Maffei et al. (2020), PLoS ONE, "Sensitivity of occipito-temporal cortex, premotor
2	# and Broca's areas to visible speech gestures in a familiar language",
3	# doi:10.1371/journal.pone.0234695, on Zenodo record 4575702.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC7304574, open access JATS XML
8	# flattened to text), in paper/10.1371-journal.pone.0234695.txt, with its Methods, Results, figure
9	# legends and Table 1. The supporting information is four example video clips (AVI), one per
10	# condition; no result rests on them. No PDF was supplied, so no figure image was read; what the
11	# figures show is taken from the legends and the Results. The paper links no code. Software named:
12	# SPM12 in MATLAB R2013 (fMRI), Caret5 (display), Presentation (stimuli).
13	#
14	# Dataset: the Data Availability statement cites doi:10.5281/zenodo.3881470 ("fMRI dataset related to
15	# the study ...", published 2020-06-06). Record 4575702 is a separate Zenodo record (its own concept
16	# record, 4575701) with the same title, listed as a supplement to this paper. Both descriptions say
17	# the dataset "includes SPM analyses for the contrasts of interest described in the paper". Only the
18	# titles and descriptions were read. Whether behaviour, stimuli or first-level data are there is the
19	# author's to find; those claims are included as findings of the paper.
20	#
[... 1190 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0234695.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper; grep -l "^checks:" claims/*.yaml | head -3; for f in $(grep -l "^checks:" claims/*.yaml | head -2); do sed -n '/^checks:/,$p' $f | head -40; done; ls papers/datasets/maffei-2020.yaml && cat papers/datasets/maffei-2020.yaml; tail -c 300 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The numbers in the file match the paper. A few criteria and the statement of one claim need correcting, and I'm checking some printed statistics against each other first.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
p='claims/maffei-2020.yaml'; s=open(p).read()
def rep(cid,old,new):
    global s
    i=s.index('- id: '+cid+'\n') if cid else 0
    j=s.find('\n- id: ',i+5) if cid else s.index('schema_version')
    if j<0: j=len(s)
    b=s[i:j]; pat=r'\s+'.join(map(re.escape,old.split()))
    assert len(re.findall(pat,b))==1,(cid,old)
    b=re.sub(pat,lambda m:new,b); s=s[:i]+b+s[j:]
rep('fig1a-rendering-above-chance',"The treatment of missed trials is not stated; they are left out, and counting them as errors is shown.",
"""The
    denominator is the one the Methods give, P{C} = (correct Forward + correct Backward) / 80 per language
    and participant, so a trial without a response counts as not correct. The paper does not mention
    missed trials; the proportion with them left out is shown.""")
rep('fig1a-language-above-chance',"partially reproduced when the pooled proportion is within tolerance but not all conditions pass. Missed trials are left out, as their treatment is not stated, and counting them as errors is shown.",
"""partially
    reproduced when only one of these two holds; not reproduced otherwise. The denominator is the one
    the Methods give, 80 trials per rendering mode and participant (40 per condition), so a trial without
    a response counts as not correct. The paper does not mention missed trials; the proportions with
    them left out are shown.""")
rep('motion-energy-similar',"40 each (t(78)).","""40
    each. The t(78) means that each clip counts once, not in both rendering modes (reversing a clip does
    not change its motion energy).""")
rep('fig5a-pmvs-pmd-late-italian',"not reproduced otherwise.","""not reproduced
    otherwise. Bins 10 to 12, which the paper does not mention, are reported.""")
rep('table1-rendering-left-fgb',"but a value or a further peak does not match;","but a value does not match;")
rep('fig4h-lingual-deactivation',"while Italian Backward and Arabic Forward clips evoke similar time courses.",
"""while Italian Backward and Arabic Forward clips evoke similar time
    courses, as do Arabic Backward and Italian Forward clips.""")
rep('fig5b-pmvi-italian-forward',"quote: there was a single peak","""quote: a region that was selective for the Italian language in late bins (8 th –9 th bins) ... there
    was a single peak""")
rep('fig5b-pmvi-italian-forward',"in these bins are reported.","""in these bins are reported, as are the Forward against Backward difference over languages in bins 8
    and 9 (Results, Main effect of rendering mode, ROI analysis) and any other bin where Italian Forward
    is significantly the highest.""")
rep(None,"does not give the printed t(19) = 4.05.","""does not give the printed t(19) = 4.05.
# - Follow-up, Backward clips: d' = 0.96 +/- 0.15 gives t = 6.4, below the printed bound t(19) > 7.02,
#   and c = 0.12 +/- 0.034 gives t = 3.5, not the printed 2.95. Rounding does not explain either.
# - Preliminary experiment, d' against 0: a two-sided t(19) = 3.25 has p = 0.004, not p < 0.002.""")
rep(None,"in 5 runs of 32.","""in 5 runs of 32.
#   Clips are 2 to 4 s apart. The fMRI runs also hold null events (N = 35, 8 s each).""")
open(p,'w').write(s)
E
python - <<'E'
try:
    from scipy.stats import t
    for x in (3.25,3.32,4.05,2.95,1.28,6.15):print(x,2*t.sf(x,19))
except ImportError:
    from math import gamma,sqrt,pi
    def p(x,n=19,N=200000,U=200):
        c=gamma((n+1)/2)/sqrt(n*pi)/gamma(n/2);h=(U-x)/N
        return 2*h*sum(c*(1+(x+(i+.5)*h)**2/n)**(-(n+1)/2) for i in range(N))
    for x in (3.25,3.32,4.05,2.95,1.28):print(x,p(x))
print(.965/.145,.955/.155,.125/.0345,.115/.0345, 3.26*11/(3.26*11+209))
E
python $TMPDIR/e.py && git diff --stat && grep -n -i "rather\|—" claims/maffei-2020.yaml
```

```
3.25 0.004213718963350597
3.32 0.0035994007752616452
4.05 0.0006834998929335936
2.95 0.008221883052314286
1.28 0.2159534533584805
6.655172413793104 6.161290322580645 3.623188405797101 3.333333333333333 0.14645103324348607
 claims/maffei-2020.yaml | 32 ++++++++++++++++++++++----------
 1 file changed, 22 insertions(+), 10 deletions(-)
```

**Agent calls Bash**

```bash
cat >> claims/maffei-2020.yaml <<'E'
checks:
- date: 2026-12-27
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - fig1a-rendering-above-chance, fig1a-language-above-chance. The criteria called the treatment of missed trials open and left them out. The Methods (Behavioural data analysis) divide the correct responses by a fixed N T = 80, so a missed trial counts as not correct. That is now the main count, and leaving them out is shown as a variant.
  - fig1a-language-above-chance. The case where all conditions pass but the pooled proportion is out of tolerance had no outcome. It is now partially reproduced.
  - motion-energy-similar. The criterion did not say why there are 40 clips per language when 80 were shown. It now says that t(78) counts each clip once, not in both rendering modes.
  - fig5a-pmvs-pmd-late-italian. The paper says "only in late bins" (6 to 9) and the criterion was silent on bins 10 to 12. They are now reported, without deciding the outcome.
  - table1-rendering-left-fgb. The criterion mentioned a further peak, but Table 1 lists one peak only for this cluster. Removed.
  - fig4h-lingual-deactivation. The statement gave only one of the two similar pairs of conditions. The paper also calls Arabic Backward and Italian Forward similar. Added.
  - fig5b-pmvi-italian-forward. The quote did not contain bins 8 and 9, which the statement gives. The clause before it in the same paragraph was added. The criterion now also reports Forward against Backward in these bins, which the paper states in the rendering-mode section, and any other bin where Italian Forward is highest, since the paper speaks of a single peak.
  - Header, data. Added the interval between clips and the null events of the fMRI runs (General procedure).
  - Header, inconsistencies. Added three. The follow-up d' for Backward clips gives t = 6.4, below the printed bound of 7.02. The follow-up c for Backward clips gives t = 3.5, not 2.95. In the preliminary experiment t(19) = 3.25 has p = 0.004, not p < 0.002.
  - Checked without change. All peaks, F values and cluster sizes of Table 1, the ROI centres and their count of 12, the behavioural means, tests and p-values, F(11,209) = 11 x 19 for a participant effect, and the effect size (0.146 from F = 3.26).
  - Open. The Methods divide hits and false alarms by 80, which cannot give the negative c reported. Rates over 40 clips are an inference from that, stated in the header.
  - Open. The paper does not fix the form of the post-hoc t-tests, the numbering of the bins, the level of the small-volume correction, the extent k in the ROIs, the non-sphericity settings, or the treatment of rates of 0 or 1. The readings are listed.
  - Open. Table 1 has no interaction row for PMvi although the text cites it. Both readings of the test are in roi-interaction-pmvi.
  - Open. The paper names no atlas for the regions of Fig 2, no measure of similar time courses, and no test for the general de-activation of the lingual gyrus. The atlases, the measures, the 8 mm search for a peak and the thresholds for a partial outcome are this file's own.
  - Open. No PDF was supplied, so the panel letters of FGa, OTS and left IPS in Fig 4, and the bins marked in Figs 4 and 5, were checked against the text and legends only.
  - Open. The paper cites Zenodo record 3881470, and the registry lists 4575702. Whether the two hold the same files was not checked, as the data were not looked at.
E
python tools/claims_check.py claims/maffei-2020.yaml paper/10.1371-journal.pone.0234695.txt
python -c "
import yaml;d=yaml.safe_load(open('claims/maffei-2020.yaml'));print(len(d['claims']),all(isinstance(c,str) for c in d['checks'][0]['changes']))"
grep -n -i "rather\|—" claims/maffei-2020.yaml; git status --short; git diff | head -150
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/maffei-2020.yaml: 42 claims, 42 quotes, 42 statistical values, 0 problems`, run again after my edits.

**Ready:** yes. I recorded `ready: true` under `checks`. No claim ids or expected values changed. Every main finding has a claim, and all claims come from this paper.

**Changes, by claim**
- **`fig1a-rendering-above-chance`, `fig1a-language-above-chance`:** the Methods divide correct responses by a fixed 80 trials, so a missed trial counts as not correct. The file had left missed trials out. That is now only a variant.
- **`fig1a-language-above-chance`:** I also filled a gap. If all conditions pass but the pooled proportion is out of tolerance, the claim is partially reproduced.
- **`motion-energy-similar`:** the criterion now says that t(78) counts each clip once, not in both rendering modes.
- **`fig5a-pmvs-pmd-late-italian`:** bins 10 to 12 are now reported, because the paper says "only in late bins". They do not decide the outcome.
- **`table1-rendering-left-fgb`:** I removed a mention of a "further peak", since Table 1 lists only one.
- **`fig4h-lingual-deactivation`:** the statement now includes the second similar pair, Arabic Backward and Italian Forward.
- **`fig5b-pmvi-italian-forward`:** the quote now contains bins 8 and 9. The criterion also reports Forward against Backward there, and any other bin where Italian Forward is significantly highest.
- **Header:** I added the clip spacing, the null events and three inconsistencies in the paper:
  - The follow-up d' for Backward clips gives t = 6.4, but the paper prints t > 7.02.
  - The follow-up c for Backward clips gives t = 3.5, but the paper prints 2.95.
  - t(19) = 3.25 gives p = 0.004, but the paper prints p < 0.002.

**Still open**
- **Hit and false alarm rates:** the Methods divide these by 80, which cannot give the negative bias reported. Using 40 clips is an inference, and the header says so.
- **Methods the paper leaves unstated:** the form of the post-hoc t-tests, bin numbering, small-volume correction level, ROI cluster extent, non-sphericity settings and rates of 0 or 1. The file lists the readings for each.
- **PMvi interaction:** the text cites Table 1 for it, but the table has no such row. Both readings of the test are kept.
- **The file's own choices:** the atlases for Fig 2, the measures of similar time courses and de-activation, the 8 mm peak search and the thresholds for a partial outcome.
- **Figures:** no PDF was supplied, so I checked panel letters and marked bins only against the text and legends.
- **Dataset record:** the paper cites Zenodo 3881470, but the registry lists 4575702. I did not check whether they hold the same files.

## End of run

8 turns, 2 minutes, $1.11 at API prices, result: success.
