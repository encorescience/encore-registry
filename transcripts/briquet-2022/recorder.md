# briquet-2022 · recorder · run 52089390880

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; head -5 docs/pilot-notes/knierim-2000-02.md; ls summaries | tail -3; python tools/readme_row.py briquet-2022; ls -la transcripts/briquet-2022; wc attempts/briquet-2022-01.yaml claims/briquet-2022.yaml transcripts/briquet-2022/*.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/briquet-2022-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/briquet-2022.yaml"
}
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20844b74-3031-4f11-9524-12b86d1d6eec/tool-results/bhq08uuq5.txt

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

```
1	# Claims for Briquet, Rocher, Chatton et al. (2022), Journal of Cerebral Blood Flow & Metabolism,
2	# "Activation of lactate receptor HCAR1 down-modulates neuronal activity in rodent and human brain
3	# tissue", on Zenodo record 6372562.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
5	# protocol as stated in docs/protocol.md. The writer did not open any of the dataset's files or see
6	# any of its values. Its title and description on the archive were read. While reading the
7	# registry's own records (papers/match and targets/zenodo.json) the writer also saw part of the
8	# record's list of file names, which are named by figure panel; no criterion uses them.
9	#
10	# Text read: the published article, full text as served by Europe PMC (PMC9441721, open access
11	# JATS), with the Methods, Results and figure legends, and the supplement (supplementary methods on
12	# organotypic cultures, Supplementary Tables 1 and 2, Supplementary Figures 1 and 2; the two figures
13	# were also viewed as images). The main article's PDF was not available, so no panel of Figures 1 to
14	# 6 was seen; their values are from the legends and the Results.
15	#
16	# Code read: none. The paper links no code and has no data availability statement. It names pCLAMP
17	# 10 and Clampfit, MiniAnalysis (Synaptosoft), Metafluor, ImageJ, an unnamed "custom image analysis
18	# software" for calcium imaging, and GraphPad Prism for statistics. Only pCLAMP has a version.
19	#
20	# Data the paper used.
[... 854 more lines not kept]
```

```
1	schema_version: 3
2	id: briquet-2022-01
3	datasets:
4	- archive: zenodo
5	  id: '6372562'
6	  version: '6372562'
7	  doi: 10.5281/zenodo.6372562
8	  relation: primary
9	paper: doi:10.1177/0271678x221080324
10	date: 2026-12-27
11	entry: briquet-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1195 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "6372562",
 "path": "targets/dandisets.json",
 "output_mode": "content",
 "context": 25
}
```

```
No matches found
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20844b74-3031-4f11-9524-12b86d1d6eec/tool-results/bhq08uuq5.txt; head -c 19000 $f
```

```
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
detection of early Parkinson's Disease using multiple characteristics of
finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
time and latency features from keystrokes that 217 people with and without
PD logged at home with the Tappy app, passes them through LDA and an
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20844b74-3031-4f11-9524-12b86d1d6eec/tool-results/bhq08uuq5.txt; tail -c +19001 $f
```

```
s the paper's
code uses them (major). Five behaving flies have no behaviour file, three have
no hand annotation, and in GSB2 the groom and rest columns are all zero (major).
For GSB1 to GSB5 the preprocessed and component series hold 1.8 to 2.9 times as
many frames as the raw volumes, as the fluorescence was interpolated onto the
behaviour video's time stamps, which the dataset does not say, and the video
time stamps are not deposited (major). Four raw volume files store time in the
third axis, and every header gives voxel size 1 and time step 0 or 1; GSB1 to
GSB4 have two behaviour columns the descriptor does not describe; AOL1a, GOL5a
and GOL7 begin with the excitation light off; TDGSB2_psfproj_dff_kfAvROI.mat is
not described; and the Renaming notes head a 20x NA 1.0 group "20X_NA1.5" (all
minor). In the paper's code the lag is one sample short of the cross-correlation
lag, 10 ms at 0.01 s per sample, and the saved turning notebooks carry names
that do not match the fly they load, so which code made Figure 5 is unclear.
Two questions are put to the paper's authors: which components are the inverted
V and claw-like ones and which six GCaMP6f pairs give the 68 ms lag, and whether
the template landmarks or transform, or the region masks in each fly's space,
could be published. One question went to a reader in `questions/aimon-2019.yaml`,
whether the lag criterion is limited to GCaMP6f flies, as the paper's sentence is.

[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/briquet-2022/author-report.md; grep -rl 6372562 targets; ls -t summaries | head -3; for s in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $s"; cat $s; done
```

```
The attempt is written, locked, checked, run and handed over. The final run took 1.9 minutes with 0 errors, and nothing is committed. Of 40 claims, 35 are reproduced (4 on a stated assumption), 3 partially reproduced and 2 blocked.

This tests the authors' values per cell or sample. The record holds no recordings, so event detection was not checked.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `fig1a`, `fig1b`, `fig6a-mrna-all-human-samples` | Reproduced |
| `suppfig1-no-mrna-in-ko` | Reproduced, assumed: Cq 43.9 to 45 counts as no amplification |
| `fig2a-mrfp-two-photon` | Partial: only puncta, no clear cell bodies, in the granule cell layer |
| `fig2b-mrfp-immunostaining` | Partial: in CA3 a diffuse band is brighter than the pyramidal cells |
| `fig2c`, `fig3a`, `fig3b` | Reproduced, by eye |
| `fig4b` WT, `fig4e` WT, `fig5b`, `fig6d` (event intervals) | Reproduced |
| `fig4b` KO, `fig4e` KO (event intervals) | Reproduced, assumed: what the K-S test was run on |
| `fig4c` (2), `fig4d`, `fig4f` (2), `fig4g`, `fig5c`, `fig5d`, `fig6e`, `fig6f` | Reproduced |
| `fig4h`, `fig4i`, `fig4jk`, `fig5e`, `fig5f`, `fig6h` | Reproduced |
| `supptable2` mouse, rat, human | Reproduced |
| `suppfig2`, `discussion-calcium-increase-in-some-cells` | Reproduced |
| `fig6j-calcium-human` | Reproduced, assumed: repeated measures ANOVA |
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/briquet-2022; ls; for r in *-report.md; do [ $r = author-report.md ] || { echo "== $r"; cat $r; }; done
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20844b74-3031-4f11-9524-12b86d1d6eec/tool-results/bfr009ris.txt

Preview (first 2KB):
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
== author-revise-1-report.md
The round-1 revision is done: one outcome changed, `fig2a-mrfp-two-photon`. The entry re-ran cleanly in 106 s with 0 check errors, and the round is recorded under `verifications`. The record now has 36 claims reproduced, 2 partially reproduced and 2 blocked.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20844b74-3031-4f11-9524-12b86d1d6eec/tool-results/bfr009ris.txt; head -c 16000 $f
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
== author-revise-1-report.md
The round-1 revision is done: one outcome changed, `fig2a-mrfp-two-photon`. The entry re-ran cleanly in 106 s with 0 check errors, and the round is recorded under `verifications`. The record now has 36 claims reproduced, 2 partially reproduced and 2 blocked.

**Changes to outcomes**
- **`fig2a-mrfp-two-photon`**: changed from partially reproduced to reproduced, with low confidence and on an assumption.
  - My first box for the granule cell layer stopped short and missed a cell-sized object, 11 µm across.
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/20844b74-3031-4f11-9524-12b86d1d6eec/tool-results/bfr009ris.txt; tail -c +16001 $f; grep -n -B4 -A25 6372562 targets/zenodo.json | cut -c1-600 | head -60; grep -c catalystneuro targets/zenodo.json; python tools/readme_row.py briquet-2022; git status --short
```

```
problem 5). |
| fig6j-calcium-human | reproduced, on an assumption | Means are 2.604, 1.044 and 2.21. Repeated measures P = 0.0063, or 0.0131 with Geisser-Greenhouse (paper 0.013). The ordinary ANOVA gives 0.0511 (cell 106, problem 4). |
| discussion-calcium-increase-in-some-cells | reproduced | 6 of 27 cells = 22.2%, within 20 ± 3.7 (cell 108). |
| supptable2-passive-human | reproduced | All means match. P = 0.34, 0.56 and 0.28. Rheobase has n = 6, the other two 7 (cell 100). |

**Blocked claims, checked on the Zenodo API.** The record has 78 files, matching cell 1.
- **Kinetics:** no part is testable. The human synaptic files are only cumulative curves, frequencies and amplitudes.
- **Age and gender:** no file name suggests patient metadata. The only candidates are the human qRT-PCR workbook, its CSV copy and the README.

## B. Problems

1. **[affects a conclusion] KO detection and scale, cells 25 and 26.**
   - All three KO samples have a Cq. O9 counts any Cq as found and says the paper offers no other reading.
   - The notebook adds "above zero at the printed precision". This is reasonable (Cq about 44 to 45, roughly 4000 times below WT), but it is an assumption and decides the outcome.
   - The WT mean of 2.80 needs the worksheets' ×10,000 factor. The Methods' rescaling gives 0.915, outside tolerance. The deposited scale is defensible because it is the authors' own.
   - The claims file is also in tension with itself here: it expects KO = 0 while defining detection as any Cq.

2. **[affects a conclusion] Incomplete search for patient data, `Record.rows` and cells 9, 10, 110.**
   - `rows` reads only the first worksheet, and no sheet names are printed.
   - The human qRT-PCR workbook is 33 KB, against 9 to 12 KB for most small tables, so further sheets or embedded objects are possible.
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/briquet-2022-01.md <<'E'
# briquet-2022, Briquet et al. 2022

36 claims reproduced on the dataset, two partially reproduced, none not
reproduced and two blocked, both for missing data. Six outcomes rest on an
assumption: `suppfig1-no-mrna-in-ko`, that a Cq of 43.9 to 45 is no
amplification and that the scale is that of the deposited sheet;
`fig2a-mrfp-two-photon`, on where the granule cell layer ends;
`fig4b-sepsc-interval-ko` and `fig4e-mepsc-interval-ko`, on what the K-S test
was run on; `fig5c-sepsc-frequency-rat`, that the frequency table is right where
the event counts of the curves disagree with it; and `fig6j-calcium-human`, that
the ANOVA is a repeated measures one. The first verification round agreed with
39 of the 40 outcomes and gave `fig2a-mrfp-two-photon` as reproduced with low
confidence where the record had partially reproduced; the author took it, after
finding that the first box for the granule cell layer had missed an object 11.0
um across. The second round agreed with all 40, and no outcome was proposed
after it, so there was no third round. It pins record 6372562. The paper,
Briquet, Rocher, Chatton et al., "Activation of lactate receptor HCAR1
down-modulates neuronal activity in rodent and human brain tissue" (Journal of
Cerebral Blood Flow & Metabolism, doi:10.1177/0271678x221080324), maps HCAR1
expression in mouse brain and human cortical samples from epileptic patients,
and reports that the agonist 3Cl-HBA lowers synaptic event frequency, firing and
calcium spiking in mouse, rat and human neurons, with no effect in granule cells
of HCAR1 KO mice. The claims were written from the full text and the supplement,
without the panels of Figures 1 to 6, as the article's PDF was not available;
the paper links no code. The record holds the values behind the figures and
example images, so the claims were tested on the authors' values per cell or
sample, and by eye for the images; event detection could not be checked. sEPSC
frequency falls to 63.97% of baseline in WT mice (P = 0.0087), 72.77% in rats
(P = 0.018) and 62.54% in human neurons (P = 0.000099), and stays at 102.97% in
KO mice (P = 0.50). `fig2b-mrfp-immunostaining` is partial because a diffuse
band above the CA3 pyramidal cells is as strong as the cells or stronger, and
`fig6a-three-high-temporal-samples` because the three highest human samples
average 8.35 times the others but their region is not given. The claims that
HCAR1 levels do not correlate with age or gender and that sEPSC kinetics do not
change are blocked. Human firing (26.67 to 23.50 APs) has P = 0.035 on the
paired t test the legend names and 0.062 on a Wilcoxon test, though its
differences fail the normality test by which the paper says it chose its tests.
Round 1 found that the search for patient data was incomplete, that the KO
outcome rested on an unstated assumption and that the binned K-S test gives an
upper bound on P, the wrong direction for the KO claims; in reply the search was
extended, the assumptions were stated and the intervals were placed at random in
their bins, which gave P below 0.05 in 2 of 1000 draws for sEPSCs and in none
for mEPSCs. Round 2 found statements the outputs did not support, among them
that nothing marks the extra row of the human amplitude table, and these were
corrected or narrowed. Zenodo refused access (HTTP 403) throughout the second
revision, so the entry was not run again: the cells added in reply to round 2
have no output on the real data, and the conclusions rest on the numbers of the
previous run. One question went to a reader in `questions/briquet-2022.yaml`,
whether Figure 2(a) needs labelled cells or only signal. The author's work took
about 30 minutes, and the notebook ran in 1.9 minutes at first and 106 s after
the first revision. A parallel download that hit Zenodo's request limit, a
failed check on `imread` and an indexing error in the first full run were fixed
on the way.

The event counts read back from the rat cumulative curves disagree with the
frequency table for cells 4 (6.2 against 15.3% of baseline) and 8 (201 against
148%); on those counts the rat sEPSC frequency is 76.0% of baseline with P =
0.095, and the files cannot settle which source is right (major). The human
sEPSC amplitude table has eight rows for seven cells, and the eighth, 87.652, is
the mean of the other seven; the paper's SD (20.2) and P (0.13) are those of the
eight numbers, where the seven cells give 21.8 and 0.18. This was rated critical
and lowered to major, as it has not been shown that the row is unlabelled; if
the raw rows show no label, the rating should go back to critical. The 17 human
qRT-PCR samples have a number only, with no region, age or gender, and the
workbook links to a file with sheets of patient data that is not deposited
(major). There are no recordings, event lists or fluorescence traces, nothing on
sEPSC kinetics and no passive properties of the KO mouse cells (major). Rat
cells 10 and 11 have the same amplitude to seven digits, 73.53623% of baseline,
with different frequencies, so one may be a copy of the other (major). The other
findings on the data are minor. The age sheet has 5, 6 and 6 samples at P7, P14
and P31 where the Methods give 3, 3 and 6, in two unlabelled blocks that differ
in level, and the second block alone gives P = 0.043 where all samples together
give 0.959. Two washout values in the organotypic calcium table, 7 and 6, look
like two-digit values that lost a digit. No table of cells names the animal,
patient, slice or experiment in a column of numbers, and the 107 organotypic
cells have only 75 distinct rows. No rheobase value is a multiple of the 50 pA
step of the Methods, `f06_c_002` is a second copy of a workbook under the number
of a CSV, the calcium values and the x axis of the curves have no unit, and the
2-photon metadata give objective 20 for the dentate gyrus and CA3 where the
Methods name a 40X objective for all. In the paper, the data settle three places
where it disagrees with itself: n is 13 and not 7 in Figure 5(e), P is 0.0009
and not 0.009 in Figure 4(f), and 0.54 and not 0.0049 in Figure 5(d). The
printed WT mRNA level of 2.8 is on the scale of the deposited sheets, which the
paper does not state. The questions put to the paper's authors are what the K-S
tests were run on, and on which cells for Figure 6(d), as no reading gives the
printed 0.0005; whether the human calcium ANOVA was a repeated measures one with
the Geisser-Greenhouse correction, which gives the printed 0.013 where an
ordinary one gives 0.051; above which Cq a transcript was taken as absent; and
which source is right for rat cells 4 and 8.

The author's points on the protocol: the entry check rejects `imread` even when
the images are the dataset, and needs an exception for image data; it does not
say how to back claims judged by inspection with numbers, and regions and
thresholds chosen by eye were added and recorded as the author's own; it gives
no guidance on how reproduced differs when only the authors' derived values
exist; the criterion for the three high samples does not say which outcome
applies when one half cannot be tested, and partially reproduced was used; the
claims file's rule that any Cq counts as found contradicts the paper's "KO: 0"
for the same samples, and both were shown and the paper's assumed; no severity
example covers a summary row left among the data, which was rated critical as
closest to one unit deposited as two; and the Zenodo guide does not mention HTTP
429, for which two parallel reads with waiting and retries were used.
E
cat > summaries/briquet-2022-01.md <<'E'
The paper's main finding, that activating the lactate receptor HCAR1 dampens neuronal activity in rodent and human brain tissue, held up in this data, tested on the authors' values per cell because no recordings are deposited. The agonist lowered the frequency of excitatory synaptic events in mouse, rat and human neurons, to 63% of baseline in human cells, and had no effect in mice lacking the receptor. The rat result is less secure, because two of the deposited files disagree for two cells. The receptor's expression in mouse and human brain mostly held up, though in CA3 the pyramidal cells were not clearly the strongest signal. Links between human expression and brain region, age or gender could not be tested, because the dataset omits these details.
E
wc -w summaries/briquet-2022-01.md; grep -nE '—|–|\*\*|\brather\b' docs/pilot-notes/briquet-2022-01.md summaries/briquet-2022-01.md
python - <<'E'
import json
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='6372562': print('catalystneuro =',o.get('catalystneuro'))
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(json.load(open('targets/zenodo.json')))
E
git status --short docs summaries
```

```
126 summaries/briquet-2022-01.md
catalystneuro = []
?? docs/pilot-notes/briquet-2022-01.md
?? summaries/briquet-2022-01.md
```

**Agent calls Bash**

```bash
cat > summaries/briquet-2022-01.md <<'E'
The paper's main finding, that activating the lactate receptor HCAR1 dampens neuronal activity in rodent and human brain tissue, held up in this data, tested on the authors' values per cell because no recordings are deposited. The agonist lowered the frequency of excitatory synaptic events in mouse, rat and human neurons, to 63% of baseline in human cells, but not in mice lacking the receptor. The rat result is less secure, because two deposited files disagree for two cells. The receptor's reported expression mostly held up, though in CA3 the pyramidal cells did not clearly have the strongest signal. Links between human expression and brain region, age or gender could not be tested, because the dataset omits these details.
E
wc -w summaries/briquet-2022-01.md; cat docs/pilot-notes/briquet-2022-01.md
```

```
119 summaries/briquet-2022-01.md
# briquet-2022, Briquet et al. 2022

36 claims reproduced on the dataset, two partially reproduced, none not
reproduced and two blocked, both for missing data. Six outcomes rest on an
assumption: `suppfig1-no-mrna-in-ko`, that a Cq of 43.9 to 45 is no
amplification and that the scale is that of the deposited sheet;
`fig2a-mrfp-two-photon`, on where the granule cell layer ends;
`fig4b-sepsc-interval-ko` and `fig4e-mepsc-interval-ko`, on what the K-S test
was run on; `fig5c-sepsc-frequency-rat`, that the frequency table is right where
the event counts of the curves disagree with it; and `fig6j-calcium-human`, that
the ANOVA is a repeated measures one. The first verification round agreed with
39 of the 40 outcomes and gave `fig2a-mrfp-two-photon` as reproduced with low
confidence where the record had partially reproduced; the author took it, after
finding that the first box for the granule cell layer had missed an object 11.0
um across. The second round agreed with all 40, and no outcome was proposed
after it, so there was no third round. It pins record 6372562. The paper,
Briquet, Rocher, Chatton et al., "Activation of lactate receptor HCAR1
down-modulates neuronal activity in rodent and human brain tissue" (Journal of
Cerebral Blood Flow & Metabolism, doi:10.1177/0271678x221080324), maps HCAR1
[... 83 more lines not kept]
```

**Agent**

A reread turned up a few wordings to fix: the paper reports no drop in maximum firing for rats, and calcium imaging was done only in mouse and human tissue. I'm correcting those now.

**Agent calls Bash**

```bash
python - <<'E'
p='docs/pilot-notes/briquet-2022-01.md'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""and reports that the agonist 3Cl-HBA lowers synaptic event frequency, firing and
calcium spiking in mouse, rat and human neurons, with no effect in granule cells
of HCAR1 KO mice.""","""and reports that the agonist 3Cl-HBA lowers synaptic event frequency in mouse,
rat and human neurons, and firing and calcium spiking in mouse and human ones,
with no effect on synaptic events or firing in granule cells of HCAR1 KO mice.""")
r("""0.062 on a Wilcoxon test, though its
differences fail""","""0.062 on a Wilcoxon test, and its
differences fail""")
r("""that the KO
outcome rested""","""that the KO
mRNA outcome rested""")
r("""exception for image data; it does not
say""","""exception for image data; the protocol
does not say""")
open(p,'w').write(s)
E
awk 'length>81' docs/pilot-notes/briquet-2022-01.md; git status --short docs summaries attempts claims entries; cat summaries/briquet-2022-01.md
```

```
with no effect on synaptic events or firing in granule cells of HCAR1 KO mice. The claims were written from the full text and the supplement,
mRNA outcome rested on an unstated assumption and that the binned K-S test gives an
does not say how to back claims judged by inspection with numbers, and regions and
?? docs/pilot-notes/briquet-2022-01.md
?? summaries/briquet-2022-01.md
The paper's main finding, that activating the lactate receptor HCAR1 dampens neuronal activity in rodent and human brain tissue, held up in this data, tested on the authors' values per cell because no recordings are deposited. The agonist lowered the frequency of excitatory synaptic events in mouse, rat and human neurons, to 63% of baseline in human cells, but not in mice lacking the receptor. The rat result is less secure, because two deposited files disagree for two cells. The receptor's reported expression mostly held up, though in CA3 the pyramidal cells did not clearly have the strongest signal. Links between human expression and brain region, age or gender could not be tested, because the dataset omits these details.
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/briquet-2022-01.md'
h,*ps=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([h]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in ps])+'\n')
E
cat docs/pilot-notes/briquet-2022-01.md
```

```
# briquet-2022, Briquet et al. 2022

36 claims reproduced on the dataset, two partially reproduced, none not
reproduced and two blocked, both for missing data. Six outcomes rest on an
assumption: `suppfig1-no-mrna-in-ko`, that a Cq of 43.9 to 45 is no
amplification and that the scale is that of the deposited sheet;
`fig2a-mrfp-two-photon`, on where the granule cell layer ends;
`fig4b-sepsc-interval-ko` and `fig4e-mepsc-interval-ko`, on what the K-S test
was run on; `fig5c-sepsc-frequency-rat`, that the frequency table is right where
the event counts of the curves disagree with it; and `fig6j-calcium-human`, that
the ANOVA is a repeated measures one. The first verification round agreed with
39 of the 40 outcomes and gave `fig2a-mrfp-two-photon` as reproduced with low
confidence where the record had partially reproduced; the author took it, after
finding that the first box for the granule cell layer had missed an object 11.0
um across. The second round agreed with all 40, and no outcome was proposed
after it, so there was no third round. It pins record 6372562. The paper,
Briquet, Rocher, Chatton et al., "Activation of lactate receptor HCAR1
down-modulates neuronal activity in rodent and human brain tissue" (Journal of
Cerebral Blood Flow & Metabolism, doi:10.1177/0271678x221080324), maps HCAR1
expression in mouse brain and human cortical samples from epileptic patients,
[... 84 more lines not kept]
```

**Agent**

# briquet-2022, Briquet et al. 2022

36 claims reproduced on the dataset, two partially reproduced, none not reproduced and two blocked, both for missing data. Six outcomes rest on an assumption: `suppfig1-no-mrna-in-ko`, that a Cq of 43.9 to 45 is no amplification and that the scale is that of the deposited sheet; `fig2a-mrfp-two-photon`, on where the granule cell layer ends; `fig4b-sepsc-interval-ko` and `fig4e-mepsc-interval-ko`, on what the K-S test was run on; `fig5c-sepsc-frequency-rat`, that the frequency table is right where the event counts of the curves disagree with it; and `fig6j-calcium-human`, that the ANOVA is a repeated measures one. The first verification round agreed with 39 of the 40 outcomes and gave `fig2a-mrfp-two-photon` as reproduced with low confidence where the record had partially reproduced; the author took it, after finding that the first box for the granule cell layer had missed an object 11.0 um across. The second round agreed with all 40, and no outcome was proposed after it, so there was no third round. It pins record 6372562. The paper, Briquet, Rocher, Chatton et al., "Activation of lactate receptor HCAR1 down-modulates neuronal activity in rodent and human brain tissue" (Journal of Cerebral Blood Flow & Metabolism, doi:10.1177/0271678x221080324), maps HCAR1 expression in mouse brain and human cortical samples from epileptic patients, and reports that the agonist 3Cl-HBA lowers synaptic event frequency in mouse, rat and human neurons, and firing and calcium spiking in mouse and human ones, with no effect on synaptic events or firing in granule cells of HCAR1 KO mice. The claims were written from the full text and the supplement, without the panels of Figures 1 to 6, as the article's PDF was not available; the paper links no code. The record holds the values behind the figures and example images, so the claims were tested on the authors' values per cell or sample, and by eye for the images; event detection could not be checked. sEPSC frequency falls to 63.97% of baseline in WT mice (P = 0.0087), 72.77% in rats (P = 0.018) and 62.54% in human neurons (P = 0.000099), and stays at 102.97% in KO mice (P = 0.50). `fig2b-mrfp-immunostaining` is partial because a diffuse band above the CA3 pyramidal cells is as strong as the cells or stronger, and `fig6a-three-high-temporal-samples` because the three highest human samples average 8.35 times the others but their region is not given. The claims that HCAR1 levels do not correlate with age or gender and that sEPSC kinetics do not change are blocked. Human firing (26.67 to 23.50 APs) has P = 0.035 on the paired t test the legend names and 0.062 on a Wilcoxon test, and its differences fail the normality test by which the paper says it chose its tests. Round 1 found that the search for patient data was incomplete, that the KO mRNA outcome rested on an unstated assumption and that the binned K-S test gives an upper bound on P, the wrong direction for the KO claims; in reply the search was extended, the assumptions were stated and the intervals were placed at random in their bins, which gave P below 0.05 in 2 of 1000 draws for sEPSCs and in none for mEPSCs. Round 2 found statements the outputs did not support, among them that nothing marks the extra row of the human amplitude table, and these were corrected or narrowed. Zenodo refused access (HTTP 403) throughout the second revision, so the entry was not run again: the cells added in reply to round 2 have no output on the real data, and the conclusions rest on the numbers of the previous run. One question went to a reader in `questions/briquet-2022.yaml`, whether Figure 2(a) needs labelled cells or only signal. The author's work took about 30 minutes, and the notebook ran in 1.9 minutes at first and 106 s after the first revision. A parallel download that hit Zenodo's request limit, a failed check on `imread` and an indexing error in the first full run were fixed on the way.

The event counts read back from the rat cumulative curves disagree with the frequency table for cells 4 (6.2 against 15.3% of baseline) and 8 (201 against 148%); on those counts the rat sEPSC frequency is 76.0% of baseline with P = 0.095, and the files cannot settle which source is right (major). The human sEPSC amplitude table has eight rows for seven cells, and the eighth, 87.652, is the mean of the other seven; the paper's SD (20.2) and P (0.13) are those of the eight numbers, where the seven cells give 21.8 and 0.18. This was rated critical and lowered to major, as it has not been shown that the row is unlabelled; if the raw rows show no label, the rating should go back to critical. The 17 human qRT-PCR samples have a number only, with no region, age or gender, and the workbook links to a file with sheets of patient data that is not deposited (major). There are no recordings, event lists or fluorescence traces, nothing on sEPSC kinetics and no passive properties of the KO mouse cells (major). Rat cells 10 and 11 have the same amplitude to seven digits, 73.53623% of baseline, with different frequencies, so one may be a copy of the other (major). The other findings on the data are minor. The age sheet has 5, 6 and 6 samples at P7, P14 and P31 where the Methods give 3, 3 and 6, in two unlabelled blocks that differ in level, and the second block alone gives P = 0.043 where all samples together give 0.959. Two washout values in the organotypic calcium table, 7 and 6, look like two-digit values that lost a digit. No table of cells names the animal, patient, slice or experiment in a column of numbers, and the 107 organotypic cells have only 75 distinct rows. No rheobase value is a multiple of the 50 pA step of the Methods, `f06_c_002` is a second copy of a workbook under the number of a CSV, the calcium values and the x axis of the curves have no unit, and the 2-photon metadata give objective 20 for the dentate gyrus and CA3 where the Methods name a 40X objective for all. In the paper, the data settle three places where it disagrees with itself: n is 13 and not 7 in Figure 5(e), P is 0.0009 and not 0.009 in Figure 4(f), and 0.54 and not 0.0049 in Figure 5(d). The printed WT mRNA level of 2.8 is on the scale of the deposited sheets, which the paper does not state. The questions put to the paper's authors are what the K-S tests were run on, and on which cells for Figure 6(d), as no reading gives the printed 0.0005; whether the human calcium ANOVA was a repeated measures one with the Geisser-Greenhouse correction, which gives the printed 0.013 where an ordinary one gives 0.051; above which Cq a transcript was taken as absent; and which source is right for rat cells 4 and 8.

The author's points on the protocol: the entry check rejects `imread` even when the images are the dataset, and needs an exception for image data; the protocol does not say how to back claims judged by inspection with numbers, and regions and thresholds chosen by eye were added and recorded as the author's own; it gives no guidance on how reproduced differs when only the authors' derived values exist; the criterion for the three high samples does not say which outcome applies when one half cannot be tested, and partially reproduced was used; the claims file's rule that any Cq counts as found contradicts the paper's "KO: 0" for the same samples, and both were shown and the paper's assumed; no severity example covers a summary row left among the data, which was rated critical as closest to one unit deposited as two; and the Zenodo guide does not mention HTTP 429, for which two parallel reads with waiting and retries were used.

## Summary

The paper's main finding, that activating the lactate receptor HCAR1 dampens neuronal activity in rodent and human brain tissue, held up in this data, tested on the authors' values per cell because no recordings are deposited. The agonist lowered the frequency of excitatory synaptic events in mouse, rat and human neurons, to 63% of baseline in human cells, but not in mice lacking the receptor. The rat result is less secure, because two deposited files disagree for two cells. The receptor's reported expression mostly held up, though in CA3 the pyramidal cells did not clearly have the strongest signal. Links between human expression and brain region, age or gender could not be tested, because the dataset omits these details.

## End of run

15 turns, 1 minutes, $1.17 at API prices, result: success.
