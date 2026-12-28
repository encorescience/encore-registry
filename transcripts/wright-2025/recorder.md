# wright-2025 · recorder · run 51828950052

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py wright-2025; ls transcripts/wright-2025 summaries | tail -40; wc attempts/wright-2025-01.yaml claims/wright-2025.yaml transcripts/wright-2025/*report.md
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/81490416-b5a4-4f89-b2bb-2ab50414866e/tool-results/bgvxt63b9.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/wright-2025-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        s=json.dumps(o)
        if ('002037' in s or '002175' in s) and not any(isinstance(v,(dict,list)) and ('002037' in json.dumps(v) or '002175' in json.dumps(v)) for v in o.values()): print(s[:4000])
        else:
            for k,v in o.items():
                if '002037' in k or '002175' in k: print(k,json.dumps(v)[:4000])
                else: w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
<persisted-output>
Output too large (87.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/81490416-b5a4-4f89-b2bb-2ab50414866e/tool-results/b2b64dug6.txt

Preview (first 2KB):
schema_version: 3
id: wright-2025-01
datasets:
- archive: dandi
  id: '002037'
  version: 0.261215.2105
  doi: 10.48324/dandi.002037/0.261215.2105
  relation: primary
- archive: dandi
  id: '002175'
  version: 0.261215.2105
  doi: 10.48324/dandi.002175/0.261215.2105
  relation: primary
paper: doi:10.3389/fnagi.2025.1505908
date: 2026-12-25
entry: wright-2025
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/wright-2025.yaml
```

```
<persisted-output>
Output too large (52KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/81490416-b5a4-4f89-b2bb-2ab50414866e/tool-results/bf95jpl40.txt

Preview (first 2KB):
# Claims for Wright, Weible, Estes and Wehr (2025), "Ketamine does not rescue plaque load or gap
# detection in the 5XFAD mouse model of Alzheimer's disease", Front. Aging Neurosci. 17:1505908,
# doi:10.3389/fnagi.2025.1505908, tested on DANDI:002037 (histology) and DANDI:002175 (behavior).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record (published 3 February 2025), paper/10.3389-fnagi.2025.1505908.txt,
# with main text, Methods, legends and Tables 1 to 5. Pages 4 to 11 of the PDF were opened to read the
# figures and tables. The paper mentions no supplement. It links no analysis code, so none was read,
# and its data availability statement names no archive.
#
# Seen of the datasets: title and description on the archive only. 002037 is described as raw
# fluorescence images from 24 5XFAD mice (acute 6 ketamine and 4 saline, chronic 7 and 7), 002175 as
# startle sessions of 5XFAD and wild-type mice, both protocols. Both say that counts may differ from
# the paper's because of mice excluded for Pde6b genotype. 002037 does not mention plaque counts,
# plaque outlines or wild-type sections; 002175 gives 30 kHz for the piezo signal, the paper 10 kHz.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/wright-2025/author-report.md
```

```
Steps 1 to 6 are done for wright-2025: entry, attempt record and handover are written. The final check gave 0 errors and the notebook ran clean in 291 s. Of 34 claims, 18 are reproduced, 4 partially reproduced, 7 not reproduced and 5 blocked. I did not verify the work, commit or push.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key result (paper's value in brackets) |
|---|---|---|
| fig1b-startle-group-effect | Reproduced (A) | p 0.019 (0.007) |
| fig1b-ketamine-raises-startle-5xfad | Reproduced (A) | p 0.006 (0.003) |
| fig1b-wt-startle-not-significant | Reproduced | p 0.085 (0.03), alpha 0.0125 |
| table1-startle-genotype-age-interaction | Reproduced | p 0.013 (0.02) |
| fig1b-saline-startle-decline | Reproduced | group means only; weak within mice |
| fig1cd-short-gaps-no-effect | Reproduced | none of 8 tests significant |
| fig1e-256ms-group-effect | Reproduced | p 0.0003 (0.0005) |
| fig1e-256ms-5xfad-deficit-worsens | Reproduced | interaction p 0.010 (0.01) |
| fig1e-256ms-no-ketamine-effect-5xfad | Reproduced | p 0.11 (0.1) |
| fig1e-256ms-wt-treatment-difference | Partial | baseline direction holds; p 0.127 (0.01) |
| fig1f-chronic-body-weight | Blocked | data missing |
| fig2-no-plaques-in-wt | Blocked | data missing |
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/*/*/tool-results); head -c 24000 $D/bgvxt63b9.txt | tail -c 22500
```

```
0.97) on 50 neuroQWERTY subjects (Group B),
and better results than clinicians. The claims were written from the version
of record; the paper has no supplement and publishes no code, and its two
display equations were lost in extraction, so how Group A was evaluated, the
form of Eq 2 and the scikit-learn version are among nine details left open.
The two Table 3 cohort claims reproduce, the analysis subset of 53 exactly
under its assumption. No reading of Table 7 comes within tolerance in any of
192 combinations under any seed: the best is 83.0% accuracy (AUC 0.90), and
only in schemes where test participants enter the fitting; with
pre-processing inside the folds accuracy is at most 58.5% (AUC 0.53). The
same biased schemes give median accuracies of 78% to 81% on random features.
The latency, ensemble, LDA, weight, single-feature and 400-word claims fail
under the every-reading rule, and the single-feature comparison cannot tell
features apart, as the ensemble is below the 62.3% of calling everyone
non-PD. Group B gives at most 75.9% accuracy and AUC 0.635 in 256
combinations under the claim seed, and the clinician and combined abstract claims fail. The two
Welch ANOVAs (Figs 7 and 9) reproduce only when P_PD is grouped by predicted
class, cut from P_PD itself, which gives a large F by construction (118 of
120 Group A readings on random features); grouped by true status they do
not, and the record says the match is not evidence. Round 1 found that
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/*/*/tool-results); tail -c +24001 $D/bgvxt63b9.txt
```

```
ecause the CO2 shrimp at 20 min are
not in the deposit. Body size, seawater chemistry, mean depth and ERG amplitude
attenuation are blocked. The transcriptomic claims were tested on the authors'
saved DESeq2 and GSEA objects in `Squid.RData`, not re-run, as R,
clusterProfiler and the authors' AnnotationForge database were not available,
so they show agreement with the authors' saved results; a new cell confirmed
that the saved DESeq2 fits use the deposited counts. `fig4a-pca` gives PC1 35.0%
and PC2 15.0%, but chronic-OA lies within the range of the control samples on
PC2 (reproduced if spread means their SD), `rnaseq-assembly` lacks the mapping
rate, and `optic-lobe-no-ion-regulation` fails on three up-regulated chronic-OA
ion transport terms. The only outside input is the TSA record's sequence count.
Two questions to a reader, on the 36 sets of Figure 4B and the heatmap counts of
Figure 4F to 4H, were answered before round 1 by adding the readings of the
deposited script to the criteria, and both claims moved from partially
reproduced to reproduced. Round 1 found that the GSEA claims were not an
independent recomputation, that the shrimp two-way ANOVA took a copied column as
data, that the fig4a outcome hinged on the undefined spread and that the fig2g
test and its variant were in the wrong order; in reply a batch-coding bug in
reading (b) of fig4a was found and fixed, and three questions went to a reader
in `questions/allen-2026.yaml` (FFT rounding in fig3c, the spread in fig4a and
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/*/*/tool-results); head -c 29000 $D/b2b64dug6.txt | tail -c 27200
```

```
where the files have 9 (1465 is male), and without it the group means follow Figures
    1B and 1E as read by eye. The files do not say why it would be excluded. This choice was made after
    the results with and without the mouse had been seen, and both are shown.
- claim: fig1b-ketamine-raises-startle-5xfad
  outcome: reproduced
  notebook: reproduce_wright_2025.ipynb
  output: claim:fig1b-ketamine-raises-startle-5xfad
  assumed: true
  notes: 5XFAD-Ket startles are larger than 5XFAD-Sal by 87 units on average, p = 0.006, eta2 = 0.109
    (paper 0.003 and 0.13), below the corrected alpha of 0.0125 in all four readings without mouse 1465
    (0.001 to 0.006). With the mouse, p is 0.040, 0.027, 0.015 and 0.009, which would be a partial reproduction
    under three of the four readings. The groups overlap at p45 (111 to 561 against 136 to 849, p = 0.65).
    The test counts the five ages of a mouse as independent. With one value per mouse p = 0.14 (7 against
    7). The mouse was left out after these results had been seen, and the match to Figure 1 used to pick
    it is partly circular as support for a claim of Figure 1.
  deviations:
  - Chronic groups of 9 WT-Ket, 7 WT-Sal, 7 5XFAD-Ket and 7 5XFAD-Sal mice. The two 5XFAD groups have
    the paper's size.
  - Assumption. The files hold eight chronic 5XFAD-Ket mice and the paper seven. Mouse 1465 is left out
    of the main analysis. It is the only chronic 5XFAD mouse with no histology, the Methods give 8 male
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/*/*/tool-results); tail -c +29001 $D/b2b64dug6.txt | head -c 29000
```

```
others. Their
    scale is corrected, but each covers four times the area at a coarser resolution and reaches further
    across the section. Variants with these fields cut to the central quarter and without the two mice
    are shown.
- claim: acute-plaque-power-analysis
  outcome: blocked
  blocked_by: methods_underspecified
  notebook: reproduce_wright_2025.ipynb
  output: claim:acute-plaque-power-analysis
  notes: The paper gives no method, power or alpha for its calculation. From the effect sizes measured
    here the readings give 94 (coverage, p = 0.05), 17 (density, p = 0.05), 192 (coverage, power 0.8)
    and 35 mice (density, power 0.8). The effect sizes printed in Table 4 give 77, 48, 157 and 98. None
    is within 62 +/- 6.2, not even with the paper's own numbers, so no reading can be said to be the paper's.
    Question for the paper's authors. Which effect size, test, alpha and power gave 62 mice?
- claim: fig5a-chronic-p120-startle
  outcome: reproduced
  notebook: reproduce_wright_2025.ipynb
  output: claim:fig5a-chronic-p120-startle
  measured: 0.182
  assumed: true
[... 419 more lines not kept]
```

**Agent calls Bash**

```bash
D=$(ls -d /home/runner/.claude/projects/*/*/tool-results); tail -c +58001 $D/b2b64dug6.txt
```

```
<persisted-output>
Output too large (30.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/81490416-b5a4-4f89-b2bb-2ab50414866e/tool-results/bmdk1qmcq.txt

Preview (first 2KB):
startle-not-significant
    agrees: true
    outcome: reproduced
    reason: p = 0.085, above 0.0125, with Ket smaller (cell 28).
    response: No change.
  - claim: table1-startle-genotype-age-interaction
    agrees: true
    outcome: reproduced
    reason: SRH p = 0.013 and genotype p = 0.68. The WT mean rises from 257 to 726, while 5XFAD goes from
      350 to 339 (cell 30).
    response: No change of outcome. The tests are now also run without the nine mice recorded as "Cdh23
      hom" (problem 9), and the interaction then has p = 0.064. This is stated.
  - claim: fig1b-saline-startle-decline
    agrees: true
    outcome: reproduced
    reason: '(a), (b) and the Ket condition hold in all 8 readings (cell 32). Support is weak: 3 of 7
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/wright-2025; wc -c transcripts/wright-2025/*report.md; cat $(ls transcripts/wright-2025/*report.md | grep -v author-report) | head -c 29000
```

```
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
 6709 transcripts/wright-2025/author-report.md
 2615 transcripts/wright-2025/author-revise-1-report.md
 2311 transcripts/wright-2025/author-revise-2-report.md
 2667 transcripts/wright-2025/claims-check-report.md
 2932 transcripts/wright-2025/claims-report.md
12360 transcripts/wright-2025/verifier-1-report.md
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,140p claims/wright-2025.yaml
```

```
#   5XFAD-Sal). Daily injections from p45 to p156; sessions at p45 and on 7 days from each of p60, p90,
#   p120 and p150.
#   Each session has 40 presentations each of a startle stimulus (100 dB, 25 ms noise burst) alone
#   ("pure startle") and preceded by a 4, 32 or 256 ms gap in 80 dB noise, ending 50 ms before it.
#   Variables used: piezo signal, trial type, session age, genotype, sex, treatment, body weight.
#   Histology: 30 um coronal sections with anti-Abeta42 and DAPI, primary auditory cortex (ACtx) and
#   caudal pontine reticular nucleus (PRNc), from 5XFAD mice (acute 13, chronic 14 by the figures).
#
# SHARED METHODS, cited in the criteria by letter. "Arithmetic" marks what was worked out from printed
# p-values and effect sizes, with eta2 = (H - k + 1)/(N - k) for Kruskal-Wallis and Z^2/N for
# Mann-Whitney. The paper does not print these formulas.
#
# (S) Session measures (Methods, Data analysis). A trial's startle is the area of the rectified piezo
#   signal in the 100 ms after startle onset. Gap detection for a gap duration is the percent reduction
#   of the session's median startle on gap trials relative to its median pure startle,
#   100 (1 - median gap / median pure). The acclimation session is left out. Open: how a session's pure
#   startle amplitude is summarised. Readings are (S1) the median over trials, as in the gap detection
#   sentence, and (S2) the mean over trials.
#
# (C) Chronic values. The Methods say baseline was collected on seven days from p45, but Figure 1A
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 2600 transcripts/wright-2025/verifier-2-report.md; grep -n "002037\|002175" targets/dandisets.json | cut -c1-300; python - <<'E'
import json,yaml
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v.strip() in('002037','002175','DANDI:002037','DANDI:002175') for v in o.values()): print(json.dumps(o,indent=1)[:5000]);return
        for k,v in o.items():
            if k in('002037','002175'): print(k,json.dumps(v,indent=1)[:5000])
            else: w(v)
    elif isinstance(o,list):
        for v in o:w(v)
w(d)
a=yaml.safe_load(open('attempts/wright-2025-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']),sum(bool(o.get('assumed')) for o in a['outcomes']))
print([o['claim'] for o in a['outcomes'] if 'Cdh23 hom' in str(o.get('deviations'))])
print([k for k in a])
for v in a['verifications']:
    print({k:x for k,x in v.items() if k!='results'}); print([r for r in v['results'] if not r['agrees']])
for k in a:
    if k not in('outcomes','findings','verifications'): print(k,a[k])
E
```

```
und" variant. |
| 6. Cell on ketamine and correlations (now 123) | Resolved. The conclusion does not use it as support. |
| 7. Bent layers | Resolved for the middle images. By eye, 1469 image 2, 1471 image 0 and 2007 image 2 still have kinked lower borders (cell 20). They enter only the variants. |
| 8. p120 session at 124 days | Resolved, apart from sentence 3 above. |
| 9. "Cdh23 hom" mice | Partly resolved. Behavior tests were rerun; histology and correlations were not. |
| 10. Uncheckable statements | Resolved by disclosure. |
| 11. Smaller samples | Resolved. |

My round-1 requests for a per-mouse table, side-image overlays, field outlines and scale checks were met in cells 20 to 22. The raw files were searched for weights in one session per mouse.

**What remains that bears on a conclusion**
1. The fig6a leave-one-out sentence is wrong, and the outcome's dependence on one mouse is not stated.
2. Histology and correlation claims have no run without the "Cdh23 hom" mice, and three behavior outcomes lack the assumption flag.
3. In the acute PRNc data, the fields of mice 1975 and 1976 cover four times the area of the others and reach further across the section (cell 22). The scale is corrected, but the larger region and coarser resolution are not mentioned in the conclusions. No variant without these two of ten mice is shown. This bears on fig4-acute-prnc-no-effect and fig6c, where 32 ms against coverage has p = 0.047.
4. fig6a and fig6c change outcome with the threshold. This is stated.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** No finding gives `versions` or `fixed_in`.

[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^summary/,$p' attempts/wright-2025-01.yaml | tail -60; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 4); do echo "== $f"; cat $f; done; head -1 docs/pilot-notes/knierim-2000-02.md; grep -n "statement:\|source:\|quote:" -A2 claims/wright-2025.yaml | grep -i "abstract" ; cat transcripts/wright-2025/claims-check-report.md | head -5
```

```
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== summaries/aimon-2019-01.md
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
== summaries/alasfour-2024-01.md
The paper's main finding, that talking and watching TV can be told apart from ECoG band power in five participants with inferior temporal high gamma decoding best, held up in 
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
for c in yaml.safe_load(open('claims/wright-2025.yaml'))['claims']: print('*',c['id'],'|',c['statement'],'|',c['source'],'|',c['quote'])
E
```

```
* fig1b-startle-group-effect | In the chronic protocol, pure startle amplitude differs among the four groups (WT-Ket, WT-Sal, 5XFAD-Ket, 5XFAD-Sal). | Results, Effects of chronic ketamine on gap detection behavior, paragraph 1; Figure 1B; Table 1, Column 1 | We observed a significant difference among these four groups for pure startle amplitude
* fig1b-ketamine-raises-startle-5xfad | Chronic ketamine increases startle amplitude in 5XFAD mice, with larger startles in 5XFAD-Ket than in 5XFAD-Sal mice. | Results, Effects of chronic ketamine on gap detection behavior, paragraph 1; Figure 1B; Table 1, Column 3 | Startles were significantly more robust for 5XFAD-Ket vs. 5XFAD-Sal mice
* fig1b-wt-startle-not-significant | In WT mice of the chronic protocol, startles appear smaller with ketamine than with saline, but the difference is not significant after correction for multiple comparisons. | Results, Effects of chronic ketamine on gap detection behavior, paragraph 1; Figure 1B; Table 1, Column 3 | WT-Ket mice appeared to have smaller startles compared with WT-Sal mice, though this difference was not significant when corrected for multiple comparisons
* table1-startle-genotype-age-interaction | Startle amplitude in the chronic protocol has no main effect of genotype but a significant interaction of genotype and age, as startles grow with age in WT and not in 5XFAD mice. | Results, Effects of chronic ketamine on gap detection behavior, paragraph 1 (continued on page 6); Figure 1B; Table 1, Column 2 and footnote a | While there was no main effect of genotype on startle responses, there was a significant interaction between genotype and age (Table 1, Column 2, SRH test), reflecting an increase in WT startles with age that was absent in 5XFAD mice
* fig1b-saline-startle-decline | 5XFAD mice given chronic saline show a progressive reduction of startle with age that is not seen in 5XFAD mice given chronic ketamine. | Results, Effects of chronic ketamine on gap detection behavio
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Eighteen claims reproduced on the dataset, five partially, six not reproduced and five blocked, three for missing data and two for underspecified methods. Nineteen outcomes rest on an assumption, most on a brightness threshold in place of the paper's hand-drawn plaque outlines, on brain regions picked by eye, on leaving out mouse 1465, or on keeping nine mice recorded as "Cdh23 hom". The first verification round agreed with all 34 outcomes but found that the cortical layers of one mouse were counted from the wrong side; the correction changed `fig4-acute-sex-effect-actx` from not reproduced to partially reproduced, and the second round agreed with all 34. Nothing was proposed after it, so there was no third round. It pins version 0.261215.2105 of both dandisets, 002037 (histology) and 002175 (behavior). The paper, Wright, Weible, Estes and Wehr, "Ketamine does not rescue plaque load or gap detection in the 5XFAD mouse model of Alzheimer's disease" (Front. Aging Neurosci. 17:1505908), gives 5XFAD and wild-type (WT) mice ketamine or saline, daily from p45 to p156 (chronic) or once after a baseline session at p119 (acute), and measures startle, the detection of 4, 32 and 256 ms gaps in noise, and Abeta42 plaques in auditory cortex (ACtx) and the caudal pontine reticular nucleus (PRNc). It reports that ketamine raises startle in chronic 5XFAD mice but does not change their gap detection deficit and has almost no effect on plaques, and that plaque load correlates inversely with gap detection. The claims were written from the version of record; the paper mentions no supplement and links no analysis code. In the chronic mice the 256 ms deficit of 5XFAD mice grows from 1.5 points at p45 to 26.1 at p150 (genotype by age p = 0.010, paper 0.01), with no effect of ketamine on it (p = 0.111, paper 0.1), and startle is larger with ketamine (p = 0.006, paper 0.003), though with one value per mouse, and not five ages counted as independent, p = 0.14. Ketamine changes no plaque measure in deep ACtx in either protocol, with little power in the acute one (6 and 4 mice). The larger plaques in PRNc under chronic ketamine are not reproduced (p = 0.48 against 0.04), which the record calls weak evidence against the paper, as size depends most on where a plaque's border is drawn. `fig3b-acute-startle-no-effect` fails on a fall in the WT saline mice alone (p = 0.036), so nothing there points to an effect of ketamine, and `fig3c-acute-32ms-genotype` misses at p = 0.060 with the paper's direction and effect size, with 23 of the paper's 29 acute mice. The genotype trend confined to acute mice fails, as chronic mice show a stronger effect at 256 ms (p = 0.009 against 0.083). The chronic ACtx correlations are both significant, with r2 0.419 and 0.388 against 0.30 and 0.35, outside tolerance, and are lost without mouse 1400; of the acute ones none is significant in ACtx and two of six are in PRNc, where the criterion asks for three, and those two depend on mice 1975 and 1976, whose fields are larger. Both body weight claims and the absence of plaques in WT mice are blocked for missing data, and the power analysis (62 mice) and the claim that ketamine does not change the correlations are blocked because the paper does not give the method. Round 1 also asked for the dependence on mouse 1465 to be stated, for the regions to be shown on the overviews and for the "Cdh23 hom" mice to be tested; in reply the same layer error was found and fixed in mouse 1983, which alone accounts for the changed outcome, and variants were added for the area of the paper's own 200X fields and without elongated, vessel-like objects. Round 2 found sentences the outputs did not support, among them that no single mouse carries the chronic ACtx coverage correlation and that four outcomes would differ without the "Cdh23 hom" mice, which were corrected; all 29 tested claims were rerun without those mice and eight differ. Before round 1 the author had fixed a segmentation error that kept slivers of the bright pial edge as plaques, after seeing the result, which moved `fig6a-chronic-actx-correlation` from not reproduced to partially reproduced, as the record states. The author's run took about 68 minutes, and the notebook ran in 291 s at first and 704 s at the end. The first entry check failed on its `imread` rule; no notebook run failed.""",
"""The behavior files hold eight chronic 5XFAD ketamine mice where the paper reports seven, and nothing says which was excluded or why (major). Mouse 1465 is the likely extra one: it has no histology, it is the ninth male chronic 5XFAD mouse where the Methods give eight, and the group means without it are closer to Figure 1. It was left out after the results had been seen both ways, and four results come out differently with it, among them the ketamine effect on startle, which would be partial. The colony genotypes for Pde6b and Cdh23 use codes without a key, so the paper's exclusions cannot be checked, and nine mice are recorded as "Cdh23 hom", which may be the excluded genotype (major). Mice of the paper are missing, at least three chronic WT and six acute mice from the behavior files and three acute 5XFAD mice from the histology; both descriptions say that counts may differ because of mice excluded for Pde6b genotype, but not which were excluded (major). The histology has no plaque counts, outlines or region borders, no sections of WT mice (all 24 mice are 5XFAD), and empty region columns for all 2976 images, and the behavior sessions have no body weight (all major). The stated pixel sizes do not agree with the images (major): a 12.5X overview pixel is stated as 8 times a 100X pixel and 16 times a 200X pixel, and registration gives 4 and 8. The scale bar of Figure 2A suggests about 0.52 um at 200X in place of 0.3225, and densities computed with the stated sizes are 2.6 times those found here. The pontine Abeta42 stacks of mice 1975 and 1976 are labelled 200X but have half the magnification of the others, so areas computed from them are off by a factor of 4 (major). The description gives 3,237 images where the files hold 2,976; in 12 of the 23 acute mice the baseline session is at 123 days and the others at 124 to 138, where the paper has 119 and 120 to 134; nine sessions have fewer than the protocol's 160 trials, down to 41, and are not flagged; and the raw signals are sampled at 30 kHz where the Methods state 10 kHz (all minor). In the paper, Figure 5A prints n = 8 for chronic 5XFAD saline mice where Figures 1 and 2 have 7, and the Methods give seven days of chronic baseline where Figure 1A, the Results and the files have one session. Eight questions are put to the paper's authors: whether mouse 1465 was left out and why, how plaques were called and how many sections and fields went into each value, which cortical layers and acute sessions enter Figure 6, the unit of the tests in Tables 1 and 3 and whether their p-values are exact, how the 62 mice were obtained, how the effect of ketamine on the correlations was assessed, which gap and test show the genotype trend of Figure 5, and what "Cdh23 hom" means. No question went to a reader.""",
"""The author's points on the protocol: two rules cover a claim with several readings, "reproduced under any" and "the outcome they all give", and Figures 5 and 6 fit both; it has no rule for a dataset with more subjects than the paper, and leaving one out was treated as an assumption with both results shown; it does not say what to do when a choice or a bug fix comes after results are seen, and both cases were disclosed; it gives no guidance on replacing manual annotation with an algorithm, and one threshold was fixed first with seven others carried through; some criteria have no partial outcome, so a claim that matches the paper's effect size is still not reproduced; a change in saline mice alone fails a claim about ketamine; "every number from the data" does not cover a scale read from a published figure, which was marked as measured outside the notebook; and the checker rejects any `imread(` call, including on images streamed from the archive, so `TiffFile(...).asarray()` was used."""]
open('docs/pilot-notes/wright-2025-01.md','w').write('# wright-2025, Wright et al. 2025\n\n'+'\n\n'.join(textwrap.fill(p,80,break_long_words=False,break_on_hyphens=False) for p in P)+'\n')
s="""The paper's main finding, that ketamine rescues neither gap detection nor plaque load in 5XFAD mice, held up in this data, as did the age-related worsening of their gap detection. Larger startles under chronic ketamine also held up, but only with one mouse, apparently not in the paper's sample, left out. The one plaque effect reported, larger plaques in the pontine reticular nucleus, did not reproduce, probably because plaques were outlined by hand in the paper and by a brightness threshold here. Plaque load tracked poorer gap detection in part in chronic mice but not reliably in acute mice, three of which are missing. The absence of plaques in wild-type mice could not be tested, as their sections are not deposited."""
open('summaries/wright-2025-01.md','w').write(s+'\n'); print(len(s.split()))
E
python $TMPDIR/n.py; grep -n -i "rather\|—\|\*\*" docs/pilot-notes/wright-2025-01.md summaries/wright-2025-01.md; wc docs/pilot-notes/{wright-2025-01,alonso-2020-01,alasfour-2024-01}.md; git status --short; tail -c 100 summaries/alasfour-2024-01.md | xxd | tail -1; cat docs/pilot-notes/wright-2025-01.md
```

```
121
  109  1435  8175 docs/pilot-notes/wright-2025-01.md
  111  1459  8254 docs/pilot-notes/alonso-2020-01.md
  102  1255  7429 docs/pilot-notes/alasfour-2024-01.md
  322  4149 23858 total
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? docs/pilot-notes/wright-2025-01.md
?? scripts
?? summaries/wright-2025-01.md
00000060: 6c79 2e0a                                ly..
# wright-2025, Wright et al. 2025
[... 108 more lines not kept]
```

**Agent**

The notes and summary are drafted. I'm fixing one attribution in the notes (which mouse's correction changed the outcome) and trimming the summary, which is 121 words, to under 120.

**Agent calls Bash**

```bash
cd $PWD; python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("were counted from the wrong side; the correction changed `fig4","were counted from the wrong side; the author then found the same error in a second mouse, 1983, and correcting it changed `fig4")
r("in reply the same layer error was found and fixed in mouse 1983, which alone accounts for the changed outcome, and variants were added","in reply these were done, and variants were added")
r("; no notebook run failed."," and passed after a change.")
r("Larger startles under chronic ketamine also held up, but only with one mouse, apparently not in the paper's sample, left out.","Larger startles under chronic ketamine held up only with one mouse, apparently not in the paper's sample, left out.")
r("The absence of plaques in wild-type mice could not be tested, as their sections are not deposited.","The absence of plaques in wild-type mice could not be tested, as no sections are deposited.")
open(p,'w').write(s)
E
python $TMPDIR/n.py; cat summaries/wright-2025-01.md; sed -n 3,18p docs/pilot-notes/wright-2025-01.md; git diff --stat; ls -la scripts .idea | head
```

```
118
The paper's main finding, that ketamine rescues neither gap detection nor plaque load in 5XFAD mice, held up in this data, as did the age-related worsening of their gap detection. Larger startles under chronic ketamine held up only with one mouse, apparently not in the paper's sample, left out. The one plaque effect reported, larger plaques in the pontine reticular nucleus, did not reproduce, probably because plaques were outlined by hand in the paper and by a brightness threshold here. Plaque load tracked poorer gap detection in part in chronic mice but not reliably in acute mice, three of which are missing. The absence of plaques in wild-type mice could not be tested, as no sections are deposited.
Eighteen claims reproduced on the dataset, five partially, six not reproduced
and five blocked, three for missing data and two for underspecified methods.
Nineteen outcomes rest on an assumption, most on a brightness threshold in place
of the paper's hand-drawn plaque outlines, on brain regions picked by eye, on
leaving out mouse 1465, or on keeping nine mice recorded as "Cdh23 hom". The
first verification round agreed with all 34 outcomes but found that the cortical
layers of one mouse were counted from the wrong side; the author then found the
same error in a second mouse, 1983, and correcting it changed
`fig4-acute-sex-effect-actx` from not reproduced to partially reproduced, and
the second round agreed with all 34. Nothing was proposed after it, so there was
no third round. It pins version 0.261215.2105 of both dandisets, 002037
(histology) and 002175 (behavior). The paper, Wright, Weible, Estes and Wehr,
"Ketamine does not rescue plaque load or gap detection in the 5XFAD mouse model
of Alzheimer's disease" (Front. Aging Neurosci. 17:1505908), gives 5XFAD and
wild-type (WT) mice ketamine or saline, daily from p45 to p156 (chronic) or once
after a baseline session at p119 (acute), and measures startle, the detection of
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 25 18:25
[... 1 more lines not kept]
```

**Agent**

I wrote both files, `docs/pilot-notes/wright-2025-01.md` and `summaries/wright-2025-01.md`, and changed nothing else. `git status` also lists some untracked names such as `.bashrc`, `.idea` and `scripts`. The two I checked, `.idea` and `scripts`, are empty device placeholders from the sandbox, and the others look the same, so they should not be committed.

`docs/pilot-notes/wright-2025-01.md`:

# wright-2025, Wright et al. 2025

Eighteen claims reproduced on the dataset, five partially, six not reproduced and five blocked, three for missing data and two for underspecified methods. Nineteen outcomes rest on an assumption, most on a brightness threshold in place of the paper's hand-drawn plaque outlines, on brain regions picked by eye, on leaving out mouse 1465, or on keeping nine mice recorded as "Cdh23 hom". The first verification round agreed with all 34 outcomes but found that the cortical layers of one mouse were counted from the wrong side; the author then found the same error in a second mouse, 1983, and correcting it changed `fig4-acute-sex-effect-actx` from not reproduced to partially reproduced, and the second round agreed with all 34. Nothing was proposed after it, so there was no third round. It pins version 0.261215.2105 of both dandisets, 002037 (histology) and 002175 (behavior). The paper, Wright, Weible, Estes and Wehr, "Ketamine does not rescue plaque load or gap detection in the 5XFAD mouse model of Alzheimer's disease" (Front. Aging Neurosci. 17:1505908), gives 5XFAD and wild-type (WT) mice ketamine or saline, daily from p45 to p156 (chronic) or once after a baseline session at p119 (acute), and measures startle, the detection of 4, 32 and 256 ms gaps in noise, and Abeta42 plaques in auditory cortex (ACtx) and the caudal pontine reticular nucleus (PRNc). It reports that ketamine raises startle in chronic 5XFAD mice but does not change their gap detection deficit and has almost no effect on plaques, and that plaque load correlates inversely with gap detection. The claims were written from the version of record; the paper mentions no supplement and links no analysis code. In the chronic mice the 256 ms deficit of 5XFAD mice grows from 1.5 points at p45 to 26.1 at p150 (genotype by age p = 0.010, paper 0.01), with no effect of ketamine on it (p = 0.111, paper 0.1), and startle is larger with ketamine (p = 0.006, paper 0.003), though with one value per mouse, and not five ages counted as independent, p = 0.14. Ketamine changes no plaque measure in deep ACtx in either protocol, with little power in the acute one (6 and 4 mice). The larger plaques in PRNc under chronic ketamine are not reproduced (p = 0.48 against 0.04), which the record calls weak evidence against the paper, as size depends most on where a plaque's border is drawn. `fig3b-acute-startle-no-effect` fails on a fall in the WT saline mice alone (p = 0.036), so nothing there points to an effect of ketamine, and `fig3c-acute-32ms-genotype` misses at p = 0.060 with the paper's direction and effect size, with 23 of the paper's 29 acute mice. The genotype trend confined to acute mice fails, as chronic mice show a stronger effect at 256 ms (p = 0.009 against 0.083). The chronic ACtx correlations are both significant, with r2 0.419 and 0.388 against 0.30 and 0.35, outside tolerance, and are lost without mouse 1400; of the acute ones none is significant in ACtx and two of six are in PRNc, where the criterion asks for three, and those two depend on mice 1975 and 1976, whose fields are larger. Both body weight claims and the absence of plaques in WT mice are blocked for missing data, and the power analysis (62 mice) and the claim that ketamine does not change the correlations are blocked because the paper does not give the method. Round 1 also asked for the dependence on mouse 1465 to be stated, for the regions to be shown on the overviews and for the "Cdh23 hom" mice to be tested; in reply these were done, and variants were added for the area of the paper's own 200X fields and without elongated, vessel-like objects. Round 2 found sentences the outputs did not support, among them that no single mouse carries the chronic ACtx coverage correlation and that four outcomes would differ without the "Cdh23 hom" mice, which were corrected; all 29 tested claims were rerun without those mice and eight differ. Before round 1 the author had fixed a segmentation error that kept slivers of the bright pial edge as plaques, after seeing the result, which moved `fig6a-chronic-actx-correlation` from not reproduced to partially reproduced, as the record states. The author's run took about 68 minutes, and the notebook ran in 291 s at first and 704 s at the end. The first entry check failed on its `imread` rule and passed after a change.

The behavior files hold eight chronic 5XFAD ketamine mice where the paper reports seven, and nothing says which was excluded or why (major). Mouse 1465 is the likely extra one: it has no histology, it is the ninth male chronic 5XFAD mouse where the Methods give eight, and the group means without it are closer to Figure 1. It was left out after the results had been seen both ways, and four results come out differently with it, among them the ketamine effect on startle, which would be partial. The colony genotypes for Pde6b and Cdh23 use codes without a key, so the paper's exclusions cannot be checked, and nine mice are recorded as "Cdh23 hom", which may be the excluded genotype (major). Mice of the paper are missing, at least three chronic WT and six acute mice from the behavior files and three acute 5XFAD mice from the histology; both descriptions say that counts may differ because of mice excluded for Pde6b genotype, but not which were excluded (major). The histology has no plaque counts, outlines or region borders, no sections of WT mice (all 24 mice are 5XFAD), and empty region columns for all 2976 images, and the behavior sessions have no body weight (all major). The stated pixel sizes do not agree with the images (major): a 12.5X overview pixel is stated as 8 times a 100X pixel and 16 times a 200X pixel, and registration gives 4 and 8. The scale bar of Figure 2A suggests about 0.52 um at 200X in place of 0.3225, and densities computed with the stated sizes are 2.6 times those found here. The pontine Abeta42 stacks of mice 1975 and 1976 are labelled 200X but have half the magnification of the others, so areas computed from them are off by a factor of 4 (major). The description gives 3,237 images where the files hold 2,976; in 12 of the 23 acute mice the baseline session is at 123 days and the others at 124 to 138, where the paper has 119 and 120 to 134; nine sessions have fewer than the protocol's 160 trials, down to 41, and are not flagged; and the raw signals are sampled at 30 kHz where the Methods state 10 kHz (all minor). In the paper, Figure 5A prints n = 8 for chronic 5XFAD saline mice where Figures 1 and 2 have 7, and the Methods give seven days of chronic baseline where Figure 1A, the Results and the files have one session. Eight questions are put to the paper's authors: whether mouse 1465 was left out and why, how plaques were called and how many sections and fields went into each value, which cortical layers and acute sessions enter Figure 6, the unit of the tests in Tables 1 and 3 and whether their p-values are exact, how the 62 mice were obtained, how the effect of ketamine on the correlations was assessed, which gap and test show the genotype trend of Figure 5, and what "Cdh23 hom" means. No question went to a reader.

The author's points on the protocol: two rules cover a claim with several readings, "reproduced under any" and "the outcome they all give", and Figures 5 and 6 fit both; it has no rule for a dataset with more subjects than the paper, and leaving one out was treated as an assumption with both results shown; it does not say what to do when a choice or a bug fix comes after results are seen, and both cases were disclosed; it gives no guidance on replacing manual annotation with an algorithm, and one threshold was fixed first with seven others carried through; some criteria have no partial outcome, so a claim that matches the paper's effect size is still not reproduced; a change in saline mice alone fails a claim about ketamine; "every number from the data" does not cover a scale read from a published figure, which was marked as measured outside the notebook; and the checker rejects any `imread(` call, including on images streamed from the archive, so `TiffFile(...).asarray()` was used.

`summaries/wright-2025-01.md`:

The paper's main finding, that ketamine rescues neither gap detection nor plaque load in 5XFAD mice, held up in this data, as did the age-related worsening of their gap detection. Larger startles under chronic ketamine held up only with one mouse, apparently not in the paper's sample, left out. The one plaque effect reported, larger plaques in the pontine reticular nucleus, did not reproduce, probably because plaques were outlined by hand in the paper and by a brightness threshold here. Plaque load tracked poorer gap detection in part in chronic mice but not reliably in acute mice, three of which are missing. The absence of plaques in wild-type mice could not be tested, as no sections are deposited.

## End of run

17 turns, 1 minutes, $1.01 at API prices, result: success.
