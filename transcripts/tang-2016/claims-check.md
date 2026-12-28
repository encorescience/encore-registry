# tang-2016 · claims-check · run 51877871026

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; python tools/claims_check.py claims/tang-2016.yaml paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/tang-2016.yaml
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (49.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3f011652-86a0-4912-8c54-2680f42abf85/tool-results/bjkra117t.txt

Preview (first 2KB):
# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
# text). The article lists no supplement. The stored text drops the equation of the orientation and
# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
# here is from the text, legends or tables.
#
# Code: the article links no code repository. The archive's description of the dataset mentions sample
# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
# author who reads it should follow the Methods where they speak, use the code where they are silent, and
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/tang-2016.yaml",
 "allow_large": true
}
```

```
1	# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
2	# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
3	# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
9	# text). The article lists no supplement. The stored text drops the equation of the orientation and
10	# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
11	# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
12	# here is from the text, legends or tables.
13	#
14	# Code: the article links no code repository. The archive's description of the dataset mentions sample
15	# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
16	# author who reads it should follow the Methods where they speak, use the code where they are silent, and
17	# show the code's choice as a variant where they disagree (protocol, Reader, step 2).
18	#
19	# Data the paper used: extracellular recordings from the LGN of 20 adult (2 to 4 months) female C57Bl/6
20	# mice under isoflurane with chlorprothixene, 28 penetrations, 16-channel NeuroNexus arrays
[... 913 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; python tools/claims_check.py claims/tang-2016.yaml paper/*.txt; grep -n -i "reader" docs/protocol.md | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0146017.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "^checks:" claims/*.yaml | head -5; f=$(grep -l "^checks:" claims/*.yaml | head -1); grep -A25 "^checks:" $f; grep -n -i check -A12 schema/*claims* | head -80; cat papers/datasets/tang-2016.yaml
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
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
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how t
[... 12 more lines not kept]
```

**Agent**

The checker passes. The stored text drops Eq. 6, so I'll check it, and the garbled Eqs. 1 to 5, against the publisher's XML, where the author says they were read.

**Agent calls Bash**

```bash
d=$(mktemp -d); curl -sSL -m 60 -o $d/p.xml "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0146017&type=manuscript"; ls -l $d; python3 -I - $d/p.xml <<'E'
import re,sys
t=open(sys.argv[1],encoding='utf8').read()
for m in re.findall(r'<disp-formula.*?</disp-formula>',t,re.S):
    print(re.sub(r'\s+',' ',m)[:3000]);print('---')
E
```

Result: the fetched text is not kept.

**Agent**

All six equations match the publisher's XML. The file is in good shape, so I'm only making corrections the paper supports.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/tang-2016.yaml'
t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
r('''# among the 4 of 189 undriven units (Discussion).
''','''# among the 4 of 189 undriven units (Discussion). Rounding differs in two places, the upper quartiles of DSI and
# OSI (0.1261 and 0.2060 in Results, 0.12 and 0.20 in the Figure 8 legend) and the lower quartile of low50 (1.07 in
# Results, 1.08 in Table 2).
''')
r('''    noise movie (Results, paragraph 5; Methods, Data analysis), that is the sign of the centre. The lag of
    the average is not given; the lag of the largest absolute response is a standard choice. If the
''','''    noise movie (Results, paragraph 5; Methods, Data analysis), that is the sign of the centre. The
    Discussion (ON/OFF centre-surround receptive fields, paragraph 1) words it as the firing to bright stimuli
    at the centre of the receptive field, citing the same Figure 1B. The lag of the average is not given and
    can change the sign of a cell; the lag of the largest absolute response is an assumption, not the
    paper's. If the
''')
r('''    is not stated; the whole trial is the standard choice. Bounds''','''    is not stated; the whole trial is an assumption, in line with the 7 s responses of Figure 6A and 6B. Bounds''')
r('''ranging from 0.15 to 1.78, about twice the
    value of an earlier study.
  source: Figure 7E; Results, Contrast sensitivity, paragraph 3
''','''ranging from 0.15 to 1.78, almost
    twice the 0.47 +/- 0.05 spikes/s of an earlier study.
  source: Figure 7E; Results, Contrast sensitivity, paragraph 3; Discussion, Summary of findings, paragraph 1;
    Discussion, Contrast tuning, paragraph 1
''')
r('''    itself or (b) the rate above b. The gain is printed''','''    itself or (b) the rate above b; under (a) a unit whose baseline b exceeds 20% of its response at full
    contrast has no such point, and the number of such units is reported. The gain is printed''')
r('''    itself or (b) the rate above b. The Figure 7F''','''    itself or (b) the rate above b; under (a) a unit whose baseline b exceeds 50% of its response at full
    contrast has no C50, and the number of such units is reported. The Figure 7F''')
r('''    response, for which no detection rule is given; the first 50 ms bin of the histogram (the bin of Figure
    9A) with the largest rise after stimulus onset is a standard choice.''','''    response, for which no detection rule is given; taking the 50 ms bin of the histogram (the bin of Figure
    9A) with the largest rise after stimulus onset is an assumption, not the paper's.''')
r('''printed means of Figure 10C, 10D and 10F, chosen before this test is read, and the other readings are
    shown.''','''printed means of Figure 10C, 10D and 10F, chosen before this test is read, and the other readings are
    shown. That way of choosing is this file's, not the paper's, so the outcome rests on an assumption if the
    readings disagree.''')
r('''  criterion: A claim of absence of a difference, for which the paper prints no test. The Methods (Statistics)
    fix''','''  criterion: The paper says that the two groups overlap, and prints no test and no measure of overlap. Reading
    this as the absence of a significant difference is an assumption, since groups that differ can still
    overlap; whether the interquartile ranges of the two groups overlap is shown as a variant for each
    measure. The Methods (Statistics) fix''')
r('''  criterion: These 7 cells do not''','''  criterion: The legend of Figure 11H calls the right panel "linear cells"; the Results cite it for the non-linear
    ones, which are the cells counted here. These 7 cells do not''')
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header. Added two places where the paper prints different roundings (DSI and OSI upper quartiles, Results against the Figure 8 legend; low50 lower quartile, Results against Table 2). No expected value changes.
  - on-off-proportions. Added the Discussion's own wording of ON and OFF (firing to bright stimuli at the centre), which the criterion left out. The lag of the spike-triggered average was called a standard choice, but it can change a cell's sign and the paper gives none, so it is now named an assumption.
  - sf-well-fitted. The whole-trial rate was called the standard choice; the paper does not state it and it can change the count, so it is now named an assumption, with the 7 s responses of Figure 6 as its support.
  - fig7e-contrast-gain. "About twice" is now "almost twice", with the earlier value 0.47 +/- 0.05; the Discussion says "almost a two-fold increase". The source now cites the two Discussion passages the comparison comes from.
  - fig7e-contrast-gain, fig7f-c50. Under the reading of amplitude as the fitted rate itself, a unit with a high baseline never falls to 20% or 50% of its response at full contrast; the criteria now say so and ask for the number of such units.
  - fig9c-mostly-transient. The rule for finding response onset was called a standard choice; the paper gives none and it can change the index, so it is now named an assumption.
  - fig10e-high50-comparable. The rule for choosing among readings (best match to Figure 10C, 10D and 10F) is not in the paper; the criterion now says it is this file's.
  - on-off-overlap-size-rates. The criterion called the finding a claim of no difference, but the paper says only that the groups overlap. That reading is now named an assumption, and overlap of the interquartile ranges is added as a variant.
  - fig11h-nonlinear-regions. Noted that the Figure 11H legend calls the panel "linear cells" while the Results cite it for non-linear cells.
  - No change. Equations 1 to 6 as given in the header and in fig1e-circular-fields were compared with the publisher's XML and match; the stored text garbles or drops them.
  - Open. The paper does not explain 4 non-linear cells in Figure 6C against 7 in the Results on Figure 11H, nor 58 against 57 units for temporal frequency.
  - Open. The meaning of response amplitude, the units entering Figure 10C to 10F, the contrast unit of the gain, the grey period used for the spontaneous rate and the scaling of F1 are not given; the criteria name the readings.
  - Open. The four contrast response types have no rule in the paper, so fig7ad-contrast-response-types may be blocked as methods_underspecified.
  - Open. No figure image was available, so findings shown only in a figure were checked against legends and text alone. The sample MATLAB code in the dataset was not opened.
'''
open(p,'w',encoding='utf8').write(t)
E
python3 $TMPDIR/e.py && python tools/claims_check.py claims/tang-2016.yaml paper/*.txt; git status --short; grep -nP '\x{2014}|\brather\b' claims/tang-2016.yaml; git diff | grep '^[-+]' | head -90
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/tang-2016.yaml: 43 claims, 43 quotes, 8 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes (`ready: true`). I found no wrong expected value, statistic or quote. Every main finding has a claim, and no claim comes from outside this paper. No claim ids changed.

**Changes, by claim**
- **Header:** added two places where the paper rounds differently: the DSI and OSI upper quartiles (Results against the Figure 8 legend), and the low50 lower quartile (Results against Table 2).
- **`on-off-proportions`:** added the Discussion's own wording of ON and OFF. The lag of the spike-triggered average is now an assumption, not a "standard choice", because it can change a cell's sign.
- **`sf-well-fitted`, `fig9c-mostly-transient`:** the whole-trial rate and the response-onset rule are now named as assumptions, because the paper gives neither.
- **`fig7e-contrast-gain`:** "about twice" is now "almost twice the 0.47 +/- 0.05" of the earlier study, with the Discussion passages cited.
- **`fig7e-contrast-gain`, `fig7f-c50`:** the criteria now cover units whose baseline is too high to have a 20% or 50% point.
- **`fig10e-high50-comparable`:** the rule for choosing among readings is now marked as this file's, not the paper's.
- **`on-off-overlap-size-rates`:** the paper says only that the groups "overlapped considerably". Reading that as no significant difference is now named an assumption, with quartile overlap shown as a variant.
- **`fig11h-nonlinear-regions`:** noted that the legend calls the panel "linear cells", while the Results cite it for non-linear cells.

The stored text drops Eq. 6 and garbles the others, so I compared all six equations with the publisher's XML. They match the file.

**Still open**
- The paper does not explain 4 against 7 non-linear cells, or 58 against 57 temporal frequency units.
- The paper does not define several details, so the criteria list the possible readings:
  - response amplitude
  - the units behind Figure 10C to 10F
  - the contrast unit of the gain
  - the spontaneous period
  - the scaling of F1
- The four contrast response types have no rule in the paper, so `fig7ad-contrast-response-types` may end up blocked as `methods_underspecified`.
- No figure images were available, so figure-only findings were checked against legends and text. I did not open the dataset or its sample MATLAB code.

Nothing was committed or pushed.

## End of run

10 turns, 2 minutes, $0.98 at API prices, result: success.
