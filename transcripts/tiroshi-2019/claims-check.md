# tiroshi-2019 · claims-check · run 49215549645

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i tiroshi; cat claims/tiroshi-2019.yaml; grep -n "Reader" -A40 docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i -E "tiroshi|1006782"; cat claims/tiroshi-2019.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/tiroshi-2019.yaml"
}
```

```
1	# Claims for Tiroshi & Goldberg (2019), PLoS Computational Biology, "Population dynamics and
2	# entrainment of basal ganglia pacemakers are shaped by their dendritic arbors",
3	# doi:10.1371/journal.pcbi.1006782, on CRCNS snr-1.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, open access (PMC6382172), from the Europe PMC JATS full text:
8	# main text, Materials and methods, figure legends, Table 1 and the legends of S1 to S3 Figs. The
9	# supplement S1 Appendix (pcbi.1006782.s004.docx, the XPPAUT code of the phase model) was read in
10	# full. S1 to S3 Figs are figures (EPS) whose legends are in the text. No PDF was supplied and no
11	# figure page was opened; no number below is read from a figure.
12	# Missing from the text read. The display equations (Eq 1 to Eq 9) are dropped by the JATS
13	# extraction. Their content is described in words, and Eq 5 is given in code form in S1 Appendix,
14	# but the closed forms of Eq 2 (the band-illumination phase shift fitted in Fig 2E and Table 1),
15	# Eq 3 and Eq 4 (the iterative map and perturbed period), Eq 6 and Eq 7 (Fourier series of the
16	# triangular PRC), Eq 8 (the Fokker-Planck PSTH model fitted in Fig 4C) and Eq 9 (the double
17	# exponential) are not in it. The claims that need them say so; the author takes them from the
18	# version of record's typeset article.
19	#
20	# Code read. None is linked for the analysis. The Methods say data were analysed with custom
[... 528 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/tiroshi-2019.yaml paper/10.1371-journal.pcbi.1006782.txt; wc -c paper/10.1371-journal.pcbi.1006782.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1006782.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1006782.txt",
 "offset": 204,
 "limit": 310
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i -E "toleran|threshold|open|10%|partial" docs/protocol.md | head -60
```

```
25:comes from the paper. Where the paper leaves a method open, the choice made is
48:`paper/`: the main text, the Methods, and the supplement. Read the text; open
63:open and the code settles it, follow the code and say so. Where they disagree,
71:Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
85:     reader check the statement against the paper without opening it. For a
100:     numbers the attempt must match, with tolerances, stay in `expected`.
101:     Record only tests whose result is the finding. A significance threshold
106:   - `expected`: each reported number the claim rests on, with a tolerance.
108:     interval, or the stated spread); otherwise 10% of the reported value.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
122:     bins, thresholds, what a measure is compared with) is taken from the
125:     treating a detail as open.
138:     criterion names the test and threshold the paper used. The claim is
179:the paper's and are results, not thresholds; that every part of every
219:1. List the dataset's files and read its metadata from the archive. Open a
266:     their notes say how the partial link bears on them. A label that
320:   a window, a threshold, what a measure is compared with), take it from the
343:     notes (what is open, the passages that bear on it, how the readings
469:   - When a threshold or criterion is a choice, show how the result changes
493:near a threshold can move when a random split changes.
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 60,
 "limit": 140
}
```

```
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
65	variant. When more sources disagree (the Methods, the analysis code, the
66	stimulus software), the Methods come first, then the paper's analysis code,
67	then other software.
68	
69	### 3. Write the claims file
70	
71	Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
72	says which text was read (the version of record or a preprint version, and the
73	supplement), and describes the data the paper used: the subjects, sessions,
74	conditions and measured variables, as the paper reports them, so that the
75	author can find them in the dataset.
76	
77	   - One claim per finding, at the level of a figure panel or a reported
78	     number when the full text is available. Cover the paper's main findings,
79	     including those the dataset cannot test.
[... 120 more lines not kept]
```

**Agent**

The checker flags 8 p-values as not found. All 8 are in the text, printed as "1.2·10 −6" and similar, so they are format misses, not errors. I've read the full paper. Now making the corrections.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='claims/tiroshi-2019.yaml'
s=open(p).read()
def rep(a,b,count=1):
    global s
    n=s.count(a)
    assert n==count,(a,n)
    s=s.replace(a,b)
rep("""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 5; Figure
    2C and 2E""","""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 4; Figure
    2C and 2E""")
rep("""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 5; Figure
    2F""","""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 4; Figure
    2F""")
rep("""  source: S1 Fig legend; Results, Investigating the electrotonic properties of SNr dendrites,
    paragraph 5""","""  source: S1 Fig legend; Results, Investigating the electrotonic properties of SNr dendrites,
    paragraph 4""")
rep("""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 6; Table 1;""","""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 5; Table 1;""")
rep("""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 6
""","""  source: Results, Investigating the electrotonic properties of SNr dendrites, paragraph 5
""")
rep("""four fitted parameters are within tolerance under one reading; partially reproduced when the
    rho values are and the full-field rho exceeds the proximal by a factor of 5 or more.""","""four fitted parameters are within tolerance under one reading; partially reproduced when both
    rho values are within tolerance and a tau is not.""")
rep("""Eq 9 (missing from the text; read as A(exp(-t/tau_decay) - exp(-t/tau_rise)) from pulse onset,
    the form of ref 47), giving""","""Eq 9 (missing from the text read; the author takes its form from the typeset article, and
    A(exp(-t/tau_decay) - exp(-t/tau_rise)) from pulse onset is only a provisional reading), giving""")
rep("""edges excluded as the paper explains
    negative values there by jitter. The 0.1 and 0.9 bounds are chosen here. Reproduced when this
    holds in both conditions and the mean PRC peaks after phase 0.5.""","""edges excluded as the paper explains
    negative values there by jitter. The 0.1 and 0.9 bounds are chosen here. Reproduced when this
    holds in both conditions and the mean PRC peaks after phase 0.5 (a bound chosen here; the paper
    describes the shape only as rising, peaking and falling to zero near 1, with fitted peaks of
    0.763 and 0.831).""")
rep("""paper shows one example cell) and the mean locking phase of locked trials lies between 0.5
    and 0.66, the range the paper reports for current injection and full-field light.""","""paper shows one example cell) and the mean locking phase of locked trials lies in 0.45 to 0.66,
    the paper's range for the example cell ("close to 0.5", Results paragraph 5; "around phase
    0.6", Fig 5J and 5L legend) widened by 10% of each bound.""")
rep("""holds only.
- id: fig5-current-entrainment""","""holds only. The sigma values are reported against their values; they are not required.
- id: fig5-current-entrainment""")
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -2 | xargs -I{} sh -c 'sed -n "/^checks:/,\$p" {} | head -20'
```

```
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and pooled readings are named.
  - Open. Eq 1 and Eq 2 were lost in extracti
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/tiroshi-2019.yaml <<'EOF'
checks:
- date: 2026-12-14
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Checker. The eight p-values it reported as not found (1.2e-6 twice, 1.1e-4, 8.15e-5, 2.13e-7, 1.32e-4, 1.5e-3, 9.2e-4) are all in the text, printed as "1.2·10 −6" and the like; confirmed by reading. All quotes match.
  - fig2e-phase-shift-full-field-larger, fig2f-amplitude-comparable, figs1-voltage-independence. Source cited paragraph 5 of the section; the quoted sentences are in paragraph 4 ("The current measured with a patch electrode..."), the figure legend not being a paragraph.
  - table1-cable-fit, figs1-rho-minus60. Source cited paragraph 6; the fit and the -60 mV estimate are in paragraph 5 ("In order to estimate the electrotonic properties...").
  - table1-cable-fit. The partial outcome required the full-field rho to exceed the proximal by a factor of 5, a number not in the paper (it gives about 9) and implied anyway when both rho are within tolerance; it now reads both rho within tolerance and a tau not.
  - fig3c-rise-time-larger-full-field. The form of Eq 9 was attributed to ref 47, which was not read; Eq 9 is lost in extraction. The criterion now says the author takes the form from the typeset article and the double exponential given is a provisional reading.
  - fig3d-prc-type-one. The requirement that the mean PRC peak after phase 0.5 was presented as if from the paper; it is now marked as a bound chosen here, with the paper's fitted peaks given.
  - fig4c-psth-peak-delayed. The criterion was silent on the sigma values listed under expected; it now says they are reported, not required, as fig3d does for A and C.
  - fig5-current-entrainment. The locking phase range 0.5 to 0.66 was called the range the paper reports for current injection and full-field light; no such range is in the paper. It is now the example cell's "close to 0.5" (Results) to "around phase 0.6" (Fig 5J and 5L legend), widened by 10% of each bound (0.45 to 0.66).
  - Open. Eq 2, 3, 4, 6, 7, 8 and 9 are lost in the extraction and no PDF was supplied; the criteria that use them depend on the author reading the typeset article.
  - Open. fig2f-amplitude-comparable is a claim of absence for which the paper names no test; the RST (the paper's practice for across-condition comparisons in Figs 3C and 4B) and the Spearman correlation for the amplitude-phase relation are choices of this file.
  - Open. fig4b-rates-similar-across-conditions does not say which steady-state window decides the outcome when the two readings disagree.
  - Open. The fig1b theoretical result (band-illumination phase bounded, point-illumination phase growing linearly with distance) has no claim; it is a property of the model equations, not a finding tested on data.
EOF
python tools/claims_check.py claims/tiroshi-2019.yaml paper/10.1371-journal.pcbi.1006782.txt | tail -1; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/tiroshi-2019.yaml | grep -n "  - .*: " ; grep -c "—" claims/tiroshi-2019.yaml; grep -ci "rather" claims/tiroshi-2019.yaml
```

```
0
0
```

**Agent**

I checked the file against the full paper and fixed what was wrong. It is ready for an attempt (`ready: true`).

**Checker result:** `claims/tiroshi-2019.yaml: 17 claims, 17 quotes, 11 statistical values, 8 problems`. All 8 problems are p-values flagged "VALUE NOT FOUND". Each one is in the text, just printed as "1.2·10 −6" and the like, which the checker doesn't match. Every quote matches word for word.

**Changes, by claim:**
- **fig2e-phase-shift-full-field-larger, fig2f-amplitude-comparable, figs1-voltage-independence:** the source said paragraph 5. The quoted sentence is in paragraph 4, since the figure legend isn't a paragraph.
- **table1-cable-fit, figs1-rho-minus60:** the source said paragraph 6; it is paragraph 5.
- **table1-cable-fit:** the "partially reproduced" rule required the full-field rho to be at least 5 times the proximal one. That number isn't in the paper (it says about 9 times), and it follows anyway when both rho values are within tolerance. The rule now reads: both rho values within tolerance, and a tau outside it.
- **fig3c-rise-time-larger-full-field:** the formula for Eq 9 was credited to ref 47, which was never read. The criterion now says the author takes the formula from the typeset article, and the double exponential given is only a provisional reading.
- **fig3d-prc-type-one:** the rule that the PRC peaks after phase 0.5 read as if it came from the paper. It is now marked as a bound chosen by this file.
- **fig4c-psth-peak-delayed:** the criterion said nothing about the two sigma values listed as expected. It now says they are reported but not required.
- **fig5-current-entrainment:** the locking range 0.5 to 0.66 was described as a range the paper reports; no such range is in the paper. It is now built from the paper's example cell ("close to 0.5", "around phase 0.6"), widened by 10% at each end, giving 0.45 to 0.66.

The other claims check out: statistics, expected values, tolerances and the methods they cite. Every main finding has a claim, and none draws on another paper.

**Still open (recorded in `checks`):**
- Equations 2, 3, 4, 6, 7, 8 and 9 were lost when the text was extracted, and there is no PDF. The claims that use them depend on the author reading the typeset article.
- **fig2f-amplitude-comparable** says there is no difference, but the paper names no test for it. The RST and the Spearman correlation are this file's choices.
- **fig4b-rates-similar-across-conditions** doesn't say which steady-state window decides the outcome if the two windows disagree.
- The theory result in Fig 1B (phase bounded for band illumination, growing with distance for a point) has no claim. It comes from the model equations, not from data.

Nothing was committed or pushed.

## End of run

13 turns, 2 minutes, $1.05 at API prices, result: success.
