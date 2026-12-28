# bjerke-2021 · recorder · run 52215917629

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py bjerke-2021; ls transcripts/bjerke-2021 summaries | head -40; wc attempts/bjerke-2021-01.yaml claims/bjerke-2021.yaml transcripts/bjerke-2021/*report.md
```

**Agent calls Bash**

```bash
cat claims/bjerke-2021.yaml; grep -n -i -B3 -A30 'BT8X-FN9' targets/dandisets.json | head -90
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/bbdvuej7n.txt

Preview (first 2KB):
docs/pilot-notes/abramson-2023-01.md
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/agarwal-2018-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/aksenov-2026-01.md
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
[... 16 more lines not kept]
```

```
<persisted-output>
Output too large (86KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/bv0ut67qa.txt

Preview (first 2KB):
# Claims for Bjerke, Yates, Laja, Witter, Puchades, Bjaalie & Leergaard (2021), iScience 24, 101906,
# tested on three EBRAINS datasets of derived data.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC7770605, open access JATS, flattened to
# text); Document S1 (supp-mmc1.pdf, 31 pages, with the Transparent Methods, Figures S1 to S4 and
# Tables S1 to S4); Data S1 (supp-mmc2.xlsx, the reliability counts). The main figures were not
# supplied as images, only their legends. No claim takes a value from a main figure.
# Quotes are from the article. Methods cited as "Methods" are the Transparent Methods of Document S1.
#
# Code. The paper links no analysis code. It names the tools (QuickNII 2.2, VisuAlign 0.8, ilastik
# 1.3.3, Nutil Quantifier 0.4.02, Excel) and says that the post-processing was done in spreadsheets
# shared with the derived datasets. No repository was read. No data file was opened. The titles and
# descriptions of the three datasets on the archive were read.
#
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bjerke-2021-01.yaml
```

```
<persisted-output>
Output too large (88KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/b9k4bgv5c.txt

Preview (first 2KB):
schema_version: 3
id: bjerke-2021-01
datasets:
- archive: ebrains
  id: bt8x-fn9
  version: v1
  doi: 10.25493/BT8X-FN9
  relation: primary
- archive: ebrains
  id: kr92-c33
  version: v1
  doi: 10.25493/KR92-C33
  relation: primary
- archive: ebrains
  id: tt2y-23n
  version: v1
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/bjerke-2021/*report.md
```

```
<persisted-output>
Output too large (37.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/bc1alhc0i.txt

Preview (first 2KB):
The bjerke-2021 attempt is finished through step 6. Of 57 claims, 46 are reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. `entry.py all` passes with 0 errors, and the handover package is in `executed/bjerke-2021/handover`. I have not verified my own work, and nothing is committed or pushed.

The new files are `entries/bjerke-2021/` and `attempts/bjerke-2021-01.yaml`.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption about a method the paper leaves open.

| Claims | Outcome |
|---|---|
| fig2a, mouse PV densities (10) | all reproduced |
| fig2b and fig3b, mouse CB densities and numbers (11) | all reproduced |
| fig3 and fig4, PV against CB (9) | all reproduced |
| fig5c and fig5d, rat against mouse (10) | 9 reproduced |
| fig5d-hippocampal-formation-density-difference | partially reproduced; CA2 is 42.8% lower in the rat, outside the paper's 11% to 35% |
| fig6-rat-dorsoventral-decrease * | partially reproduced; MEC, LEC and PaS hold, POR does not (p = 0.19) |
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/bbdvuej7n.txt",
 "allow_large": true
}
```

```
1	docs/pilot-notes/abramson-2023-01.md
2	docs/pilot-notes/adams-2017-01.md
3	docs/pilot-notes/agarwal-2018-01.md
4	docs/pilot-notes/aimon-2019-01.md
5	docs/pilot-notes/aksenov-2026-01.md
6	== docs/pilot-notes/abramson-2023-01.md
7	# abramson-2023, Abramson et al. 2023
8	
9	Ten claims reproduced on the dataset, three partially and three not
10	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
11	keeping cells, which the paper leaves open: all 12 combinations of its readings
12	were run, and where they differ the one whose counts are closest to the paper's
13	444 and 235 cells (acb) decides, as the claims file directs. Both verification
14	rounds agreed with all 16 outcomes and nothing was proposed after the second,
15	so there was no third round. It pins version 288013. The paper, Abramson,
16	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
17	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
18	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
19	fixed distance, and reports that distance cells are the majority in
20	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
[... 551 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/bc1alhc0i.txt",
 "allow_large": true
}
```

```
1	The bjerke-2021 attempt is finished through step 6. Of 57 claims, 46 are reproduced, 3 partially reproduced, 2 not reproduced and 6 blocked. `entry.py all` passes with 0 errors, and the handover package is in `executed/bjerke-2021/handover`. I have not verified my own work, and nothing is committed or pushed.
2	
3	The new files are `entries/bjerke-2021/` and `attempts/bjerke-2021-01.yaml`.
4	
5	## 1. Outcomes
6	
7	An asterisk marks an outcome that rests on an assumption about a method the paper leaves open.
8	
9	| Claims | Outcome |
10	|---|---|
11	| fig2a, mouse PV densities (10) | all reproduced |
12	| fig2b and fig3b, mouse CB densities and numbers (11) | all reproduced |
13	| fig3 and fig4, PV against CB (9) | all reproduced |
14	| fig5c and fig5d, rat against mouse (10) | 9 reproduced |
15	| fig5d-hippocampal-formation-density-difference | partially reproduced; CA2 is 42.8% lower in the rat, outside the paper's 11% to 35% |
16	| fig6-rat-dorsoventral-decrease * | partially reproduced; MEC, LEC and PaS hold, POR does not (p = 0.19) |
17	| fig6-rat-no-gradient-prs-per * | not reproduced; PrS decreases in all 8 readings |
18	| fig6-mouse-dorsoventral-decrease * | reproduced |
19	| fig6-mouse-no-gradient-pas * | reproduced |
20	| fig6-mouse-por-increase * | not reproduced (p = 0.44) |
[... 399 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/b9k4bgv5c.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: bjerke-2021-01
3	datasets:
4	- archive: ebrains
5	  id: bt8x-fn9
6	  version: v1
7	  doi: 10.25493/BT8X-FN9
8	  relation: primary
9	- archive: ebrains
10	  id: kr92-c33
11	  version: v1
12	  doi: 10.25493/KR92-C33
13	  relation: primary
14	- archive: ebrains
15	  id: tt2y-23n
16	  version: v1
17	  doi: 10.25493/TT2Y-23N
18	  relation: primary
19	paper: doi:10.1016/j.isci.2020.101906
20	date: 2026-12-27
[... 1665 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/c7648421-41a4-4c35-bc0e-9e33742132db/tool-results/bv0ut67qa.txt",
 "allow_large": true
}
```

```
1	# Claims for Bjerke, Yates, Laja, Witter, Puchades, Bjaalie & Leergaard (2021), iScience 24, 101906,
2	# tested on three EBRAINS datasets of derived data.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. The article as served by PubMed Central (PMC7770605, open access JATS, flattened to
7	# text); Document S1 (supp-mmc1.pdf, 31 pages, with the Transparent Methods, Figures S1 to S4 and
8	# Tables S1 to S4); Data S1 (supp-mmc2.xlsx, the reliability counts). The main figures were not
9	# supplied as images, only their legends. No claim takes a value from a main figure.
10	# Quotes are from the article. Methods cited as "Methods" are the Transparent Methods of Document S1.
11	#
12	# Code. The paper links no analysis code. It names the tools (QuickNII 2.2, VisuAlign 0.8, ilastik
13	# 1.3.3, Nutil Quantifier 0.4.02, Excel) and says that the post-processing was done in spreadsheets
14	# shared with the derived datasets. No repository was read. No data file was opened. The titles and
15	# descriptions of the three datasets on the archive were read.
16	#
17	# Data the paper used, as it reports them.
18	# - ebrains-bt8x-fn9, mouse parvalbumin (PV). Four male PVCre X Rosa26eYFP mice, 6 months old,
19	#   horizontal sections of 30 um, every fourth section stained (n = 4 throughout).
20	# - ebrains-kr92-c33, rat PV. Four female Sprague-Dawley rats, 3 months old, horizontal sections of
[... 1482 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        s=json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}).lower()
        if any(k in s for k in('bt8x','kr92','tt2y','bjerke')): print(p,json.dumps(o,indent=1)[:3500])
        for k,v in o.items(): w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
cat summaries/README.md; for f in abramson-2023 adams-2017 agarwal-2018 aimon-2019 aksenov-2026; do echo "== $f"; cat summaries/$f-01.md; done; wc -w docs/pilot-notes/a[bdgik]*-01.md; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== abramson-2023
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== agarwal-2018
None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PD
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rniIl -e 'bt8x' -e 'bjerke' targets docs/*.md | head; grep -rnoiE '.{0,300}(bt8x|bjerke-2021).{0,500}' targets | cut -c1-1200 | head -8; grep -c catalystneuro targets/dandisets.json; grep -rhi -m3 "catalystneuro" docs/agents/recorder.md; grep -L "dataset was converted by" docs/pilot-notes/*.md | wc -l; ls docs/pilot-notes/*.md | wc -l
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/ebrains_choices.yaml
targets/ebrains.json
targets/ebrains_choices.yaml:87:  - doi: 10.25493/BT8X-FN9
targets/ebrains.json:18802:   "id": "bt8x-fn9",
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/bjerke-2021-01.md <<'E'
# bjerke-2021, Bjerke et al. 2021

Forty-one claims reproduced on the datasets, two partially and two not
reproduced, and six blocked for missing data; the three claims that also use
published densities from outside the datasets (`with_inputs`) are counted
apart, with two reproduced and one partially, and so are the three rater
reliability claims, which rest on the paper's Data S1 alone (`data:
elsewhere`) and reproduced. Ten outcomes rest on an assumption: the five
gradient claims of Figure 6, two of the comparisons of Figure 7, two of the
reliability claims and `fig5d-parahippocampal-order-retained`. Both
verification rounds agreed with all 57 outcomes and nothing was proposed after
the second, so there was no third round. It pins version v1 of each of the
three datasets. The paper, Bjerke, Yates, Laja, Witter, Puchades, Bjaalie and
Leergaard (iScience 24, 101906), counts parvalbumin (PV) neurons in four mice
and four rats and calbindin (CB) neurons in five mice with the QUINT workflow,
and reports their numbers and densities per region across the mouse brain, the
PV neurons of the hippocampal and parahippocampal regions in rat against
mouse, their dorsoventral gradients, and a comparison with earlier estimates.
The claims were written from the article and its supplement, without the images
of the main figures, and the paper links no analysis code. Every claim on
numbers, densities, gradients and earlier estimates could be tested; the six
that compare QUINT with manual counts could not. All 30 claims on the mouse PV
and CB distributions (Figures 2 to 4) reproduce, with the parasubiculum the
densest region for PV at 2595.3 per mm3 and 48064.1 CB neurons in the
caudoputamen, the most of any region. They start from the authors' own section
counts, so agreement shows that the deposited counts give the printed results
and does not test the segmentation or the atlas registration. Nine of the 10
claims on rat against mouse (Figure 5) reproduce: the rat has more PV neurons
in 13 of 13 regions and the mouse the higher density in 11 of 13. The tenth is
partial because CA2 is 42.8% lower in the rat, where the paper gives 11% to 35%
for CA1 to CA3, and the parahippocampal order holds only in a looser reading,
as the postrhinal cortex (POR) is denser than both perirhinal areas in both
species. The paper judged the gradients by eye, and a Spearman test at p < 0.05
stands in for that. In the rat the decrease holds in the medial and lateral
entorhinal cortices and the parasubiculum but not in POR (p = 0.19), which
decreases once each level has at least three rats, and the presubiculum, said
to have no clear gradient, decreases in all 8 readings (rho -0.54, p = 0.0009),
though less than POR. The increase in mouse POR is not significant (p = 0.44)
and is of low confidence: 21 of 32 readings reproduce the claim by its
criterion, but 8 when both regions are judged by the same measure. Densities
are lower than those of Kim et al. (2017) in 91 of 108 regions and correlate
with them (Spearman 0.797), and four of the five printed percentages match, the
striatum giving 25.5% against 21%. The literature comparison is weak evidence
and does not support the paper's split of 19 and 13 estimates. Round 1 found
that the choice of gradient reading decides two outcomes, that levels averaged
from few animals count as much as full ones and that the 21 of 32 overstates
the support for the mouse POR claim; in reply the animals per level, rho and p
of every reading and a test with a minimum number of animals were added. Round
2 found sentences the outputs did not support, among them that the presubiculum
change is close in size to that of POR (1.16 against 1.94 times with all four
rats at every level) and that agreement with Kim et al. is mostly between
groups, which were corrected, and that assumptions were marked unevenly, after
which three more outcomes were marked. It also withdrew a round 1 point, as the
signed differences from Kim et al. do not contradict the paper's sentence. The
wording of `fig5d-parahippocampal-order-retained` and `fig7-pv-lower-than-kim`
is put to a reader in `questions/bjerke-2021.yaml`. The author's run took about
1 hour 27 minutes, much of it on the slow EBRAINS file listing, and the
notebook runs in about 3 minutes. The first full run failed after 11 minutes on
a bug in the gradient code, since fixed, and the server returned one 500 error,
so the reader now retries.

The manual counts that the paper validates QUINT against, for rat 25205 and
Mouse10, are in none of the three datasets, their primary image datasets or the
supplement, and the segmentations before erroneous objects were removed by hand
are not deposited either, which blocks six claims (major); the QUINT half can
be checked and comes close, with 960 objects against the printed 961 in the
anterior cingulate cortex. The other findings on the data are minor, and none
changes an outcome. The Hippo sheet of the mouse PV spreadsheet takes POR as
VISpor alone (mean number 1976), where the Methods define it as VISpor and
VISpl together (3167), and does not say so. The same spreadsheet corrects for
double counting with a profile diameter of 11 um where the Methods state 11.3,
which puts its values and the printed ones 0.7% higher. Mouse4, one of the six
mice of the Methods, has no derived data and no stated reason for being left
out, the archive's description speaks of four sets of sections where the files
hold five animals, and sections s367, s373 and s379 of Mouse11 have reports but
are not in its sheet. In the Mouse10 sheet one region of section s085 is
multiplied by 3 where the stated rule gives 2, and sections s199 and s205 carry
corrections with no note. The descriptors of both PV datasets give the analysed
images as 10% of the original width, where the file names and the Methods say
15%. Rat 25205 has no olfactory bulb counts, so three rows of the rat
spreadsheet average three rats while their SEM divides by the root of four. In
the paper, the range of 11% to 35% fits CA1 and CA3 only; the pixel scale is
printed as pixels per um2 where the object sizes fit um2 per pixel; the
unilateral totals of 14,836 and 15,535 for the rat medial entorhinal cortex do
not follow from the printed counts and the rat values of the Methods, which
give 10,323 and 10,808; the CB density of the midbrain trigeminal nucleus is
2209 in the text and 1585 in Table S1, which the data support; the text lists
the perirhinal areas before POR in PV density; and Table S1 prints the volume
of the medial group of the dorsal thalamus as 2.08 mm3 where the file has
2.017. Five questions are put to the paper's authors: by what rule a gradient
was judged clear and how sections of different animals were matched to a level,
how the percentage difference from Kim et al. is defined and which of their
regions make up each custom region, which 32 of the 36 literature estimates
were compared and at what limit one counts as well aligned, which hemispheres
were counted by hand and whether the manual counts can be shared, and what
measure gives the 8% to 29% between researchers.

The author's points on the protocol: it does not say how to choose when most
readings of an open method disagree with the best-supported one, and the
paper's wording was followed with the split reported; it does not say what to
do with a blocked claim that can be half tested, and the QUINT half was shown
with the claims kept blocked; the atlas-position reading has no bin width, and
the median spacing of the sections in the atlas was used; the severity guide
does not clearly cover a sheet that defines a region differently from the
paper, which was rated minor; and the rule against ": " in plain YAML text
excludes some natural wording, so the notes were reworded.
E
cat > summaries/bjerke-2021-01.md <<'E'
Most of the paper's main findings held up in this data: the distribution of parvalbumin and calbindin neurons across the mouse brain, and more but less densely packed parvalbumin neurons in the rat hippocampal region than in the mouse. These results start from the authors' own section counts, so they do not test the cell detection itself. Dorsoventral density gradients held up only in part, most likely because the paper judged them by eye and states no rule. Parvalbumin densities were generally lower than in an earlier mouse study, as reported, though the striatum differed by 25.5% against the paper's 21%. The validation against manual counts could not be tested, because those counts are not deposited.
E
wc -w docs/pilot-notes/bjerke-2021-01.md summaries/bjerke-2021-01.md
grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/bjerke-2021-01.md summaries/bjerke-2021-01.md; awk 'length>80' docs/pilot-notes/bjerke-2021-01.md; git status --short docs summaries entries attempts claims
```

```
1364 docs/pilot-notes/bjerke-2021-01.md
 116 summaries/bjerke-2021-01.md
1480 total
?? docs/pilot-notes/bjerke-2021-01.md
?? summaries/bjerke-2021-01.md
```

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/bjerke-2021-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""The other findings on the data are minor, and none
changes an outcome. The Hippo""","""The other findings on the data are minor. The
Hippo""")
r("""1 hour 27 minutes, much of it on the slow EBRAINS file listing, and the
notebook runs in about 3 minutes.""","""1 hour 27 minutes, and the notebook runs in about 3 minutes once the slow
EBRAINS file listing is done for several folders in parallel.""")
open(p,'w').write(s)
E
cat docs/pilot-notes/bjerke-2021-01.md; git status --short docs summaries
```

```
# bjerke-2021, Bjerke et al. 2021

Forty-one claims reproduced on the datasets, two partially and two not
reproduced, and six blocked for missing data; the three claims that also use
published densities from outside the datasets (`with_inputs`) are counted
apart, with two reproduced and one partially, and so are the three rater
reliability claims, which rest on the paper's Data S1 alone (`data:
elsewhere`) and reproduced. Ten outcomes rest on an assumption: the five
gradient claims of Figure 6, two of the comparisons of Figure 7, two of the
reliability claims and `fig5d-parahippocampal-order-retained`. Both
verification rounds agreed with all 57 outcomes and nothing was proposed after
the second, so there was no third round. It pins version v1 of each of the
three datasets. The paper, Bjerke, Yates, Laja, Witter, Puchades, Bjaalie and
Leergaard (iScience 24, 101906), counts parvalbumin (PV) neurons in four mice
and four rats and calbindin (CB) neurons in five mice with the QUINT workflow,
and reports their numbers and densities per region across the mouse brain, the
PV neurons of the hippocampal and parahippocampal regions in rat against
mouse, their dorsoventral gradients, and a comparison with earlier estimates.
The claims were written from the article and its supplement, without the images
of the main figures, and the paper links no analysis code. Every claim on
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/bjerke-2021-01.md'
s=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join(textwrap.fill(' '.join(x.split()),79,break_on_hyphens=False,break_long_words=False) for x in s)+'\n')
E
head -4 docs/pilot-notes/bjerke-2021-01.md; awk 'length>79' docs/pilot-notes/bjerke-2021-01.md; grep -c '' docs/pilot-notes/bjerke-2021-01.md
```

```
# bjerke-2021, Bjerke et al. 2021

Forty-one claims reproduced on the datasets, two partially and two not
reproduced, and six blocked for missing data; the three claims that also use
105
```

**Agent**

I wrote both files, `docs/pilot-notes/bjerke-2021-01.md` and `summaries/bjerke-2021-01.md`. Nothing else was changed, and nothing is committed.

`targets/dandisets.json` has no entry for these three EBRAINS datasets, so there was no `catalystneuro` field to read. The notes therefore say nothing about a CatalystNeuro conversion.

# bjerke-2021, Bjerke et al. 2021

Forty-one claims reproduced on the datasets, two partially and two not reproduced, and six blocked for missing data; the three claims that also use published densities from outside the datasets (`with_inputs`) are counted apart, with two reproduced and one partially, and so are the three rater reliability claims, which rest on the paper's Data S1 alone (`data: elsewhere`) and reproduced. Ten outcomes rest on an assumption: the five gradient claims of Figure 6, two of the comparisons of Figure 7, two of the reliability claims and `fig5d-parahippocampal-order-retained`. Both verification rounds agreed with all 57 outcomes and nothing was proposed after the second, so there was no third round. It pins version v1 of each of the three datasets. The paper, Bjerke, Yates, Laja, Witter, Puchades, Bjaalie and Leergaard (iScience 24, 101906), counts parvalbumin (PV) neurons in four mice and four rats and calbindin (CB) neurons in five mice with the QUINT workflow, and reports their numbers and densities per region across the mouse brain, the PV neurons of the hippocampal and parahippocampal regions in rat against mouse, their dorsoventral gradients, and a comparison with earlier estimates. The claims were written from the article and its supplement, without the images of the main figures, and the paper links no analysis code. Every claim on numbers, densities, gradients and earlier estimates could be tested; the six that compare QUINT with manual counts could not. All 30 claims on the mouse PV and CB distributions (Figures 2 to 4) reproduce, with the parasubiculum the densest region for PV at 2595.3 per mm3 and 48064.1 CB neurons in the caudoputamen, the most of any region. They start from the authors' own section counts, so agreement shows that the deposited counts give the printed results and does not test the segmentation or the atlas registration. Nine of the 10 claims on rat against mouse (Figure 5) reproduce: the rat has more PV neurons in 13 of 13 regions and the mouse the higher density in 11 of 13. The tenth is partial because CA2 is 42.8% lower in the rat, where the paper gives 11% to 35% for CA1 to CA3, and the parahippocampal order holds only in a looser reading, as the postrhinal cortex (POR) is denser than both perirhinal areas in both species. The paper judged the gradients by eye, and a Spearman test at p < 0.05 stands in for that. In the rat the decrease holds in the medial and lateral entorhinal cortices and the parasubiculum but not in POR (p = 0.19), which decreases once each level has at least three rats, and the presubiculum, said to have no clear gradient, decreases in all 8 readings (rho -0.54, p = 0.0009), though less than POR. The increase in mouse POR is not significant (p = 0.44) and is of low confidence: 21 of 32 readings reproduce the claim by its criterion, but 8 when both regions are judged by the same measure. Densities are lower than those of Kim et al. (2017) in 91 of 108 regions and correlate with them (Spearman 0.797), and four of the five printed percentages match, the striatum giving 25.5% against 21%. The literature comparison is weak evidence and does not support the paper's split of 19 and 13 estimates. Round 1 found that the choice of gradient reading decides two outcomes, that levels averaged from few animals count as much as full ones and that the 21 of 32 overstates the support for the mouse POR claim; in reply the animals per level, rho and p of every reading and a test with a minimum number of animals were added. Round 2 found sentences the outputs did not support, among them that the presubiculum change is close in size to that of POR (1.16 against 1.94 times with all four rats at every level) and that agreement with Kim et al. is mostly between groups, which were corrected, and that assumptions were marked unevenly, after which three more outcomes were marked. It also withdrew a round 1 point, as the signed differences from Kim et al. do not contradict the paper's sentence. The wording of `fig5d-parahippocampal-order-retained` and `fig7-pv-lower-than-kim` is put to a reader in `questions/bjerke-2021.yaml`. The author's run took about 1 hour 27 minutes, and the notebook runs in about 3 minutes once the slow EBRAINS file listing is done for several folders in parallel. The first full run failed after 11 minutes on a bug in the gradient code, since fixed, and the server returned one 500 error, so the reader now retries.

The manual counts that the paper validates QUINT against, for rat 25205 and Mouse10, are in none of the three datasets, their primary image datasets or the supplement, and the segmentations before erroneous objects were removed by hand are not deposited either, which blocks six claims (major); the QUINT half can be checked and comes close, with 960 objects against the printed 961 in the anterior cingulate cortex. The other findings on the data are minor. The Hippo sheet of the mouse PV spreadsheet takes POR as VISpor alone (mean number 1976), where the Methods define it as VISpor and VISpl together (3167), and does not say so. The same spreadsheet corrects for double counting with a profile diameter of 11 um where the Methods state 11.3, which puts its values and the printed ones 0.7% higher. Mouse4, one of the six mice of the Methods, has no derived data and no stated reason for being left out, the archive's description speaks of four sets of sections where the files hold five animals, and sections s367, s373 and s379 of Mouse11 have reports but are not in its sheet. In the Mouse10 sheet one region of section s085 is multiplied by 3 where the stated rule gives 2, and sections s199 and s205 carry corrections with no note. The descriptors of both PV datasets give the analysed images as 10% of the original width, where the file names and the Methods say 15%. Rat 25205 has no olfactory bulb counts, so three rows of the rat spreadsheet average three rats while their SEM divides by the root of four. In the paper, the range of 11% to 35% fits CA1 and CA3 only; the pixel scale is printed as pixels per um2 where the object sizes fit um2 per pixel; the unilateral totals of 14,836 and 15,535 for the rat medial entorhinal cortex do not follow from the printed counts and the rat values of the Methods, which give 10,323 and 10,808; the CB density of the midbrain trigeminal nucleus is 2209 in the text and 1585 in Table S1, which the data support; the text lists the perirhinal areas before POR in PV density; and Table S1 prints the volume of the medial group of the dorsal thalamus as 2.08 mm3 where the file has 2.017. Five questions are put to the paper's authors: by what rule a gradient was judged clear and how sections of different animals were matched to a level, how the percentage difference from Kim et al. is defined and which of their regions make up each custom region, which 32 of the 36 literature estimates were compared and at what limit one counts as well aligned, which hemispheres were counted by hand and whether the manual counts can be shared, and what measure gives the 8% to 29% between researchers.

The author's points on the protocol: it does not say how to choose when most readings of an open method disagree with the best-supported one, and the paper's wording was followed with the split reported; it does not say what to do with a blocked claim that can be half tested, and the QUINT half was shown with the claims kept blocked; the atlas-position reading has no bin width, and the median spacing of the sections in the atlas was used; the severity guide does not clearly cover a sheet that defines a region differently from the paper, which was rated minor; and the rule against ": " in plain YAML text excludes some natural wording, so the notes were reworded.

**Summary (`summaries/bjerke-2021-01.md`)**

Most of the paper's main findings held up in this data: the distribution of parvalbumin and calbindin neurons across the mouse brain, and more but less densely packed parvalbumin neurons in the rat hippocampal region than in the mouse. These results start from the authors' own section counts, so they do not test the cell detection itself. Dorsoventral density gradients held up only in part, most likely because the paper judged them by eye and states no rule. Parvalbumin densities were generally lower than in an earlier mouse study, as reported, though the striatum differed by 25.5% against the paper's 21%. The validation against manual counts could not be tested, because those counts are not deposited.

## End of run

14 turns, 1 minutes, $1.40 at API prices, result: success.
