# mandelkow-2017 · claims-check · run 53328507422

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/mandelkow-2017.yaml $f; done; grep -n "Reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/mandelkow-2017.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Mandelkow, de Zwart & Duyn, "Effects of spatial fMRI resolution on the
2	# classification of naturalistic movies", NeuroImage (2017), on OpenNeuro ds006654.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2027-01-02, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC9881349, JATS flattened to
7	# paper/10.1016-j.neuroimage.2017.08.053.txt): main text, Methods, the legends of Figures 1 to
8	# 8 and Table 1. No PDF was supplied, so no figure was seen; values shown only in a figure are
9	# not known. The supplement (Sup. Figs. 9 to 15 are cited) was not supplied. The main findings
10	# rest on Figures 1 to 8 and the Methods. The claims whose evidence is in the supplement rest
11	# here on the sentence of the main text that states the finding, and their criteria say so.
12	# They are supfig10-*, supfig11-*, supfig14-*, supfig15-*, and in part lda-above-nearest-
13	# neighbour-classifiers, pca-makes-gnb-robust and the small fROI claims.
14	# Code read: none. The paper links no repository ("implemented in house using Matlab"). It
15	# calls Mandelkow et al. (2016) the more detailed description of its classification method;
16	# that paper was not supplied and not read, and may settle details named open below.
17	# The dataset's title and description (README) on OpenNeuro were read, and none of its files.
18	#
19	# Typography lost in the text, and how it is read here: "216" and "214" voxels are 2^16 (65536)
20	# and 2^14 (16384), since the text gives the best fROI as 4 k to 16 k voxels; "73 voxels" is 7^3;
[... 558 more lines not kept]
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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2017.08.053.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -ln "^checks" claims/*.yaml | head; f=$(grep -ln "^checks" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks/,$p' $f | head -40; ls papers/datasets | grep -i mandel; cat papers/datasets/mandelkow-2017.yaml; cat tools/claims_check.py | head -80
```

```
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
claims/aerts-2018.yaml
claims/agarwal-2018.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/alagapan-2016.yaml
claims/alasfour-2024.yaml
claims/alatorre-cruz-2022.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
    events of their own are open in the Methods and were not named; added, with readings.
[... 119 more lines not kept]
```

**Agent**

The file is sound overall. I'll now make the corrections the paper supports.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/e.py <<'E'
p='claims/mandelkow-2017.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''with 8 - 2 degrees of freedom; "(HR LR)" is the difference HR - LR, and "(8.4 mm)3" is a cube.
''','''with 8 - 2 degrees of freedom; "(HR LR)" is the difference HR - LR, and "(8.4 mm)3" is a cube.
# "small (sub-optimal) fROI sizes (1024)" in the Figure 3 legend has lost a sign before 1024, most
# likely "<" or "at most".
''')
r('''#   [F] fROI sizes. "Note the log-scale": powers of two from 2^4 to 2^16 are used.
''','''#   [F] fROI sizes. The paper gives the range 16 to 2^16, a log scale, and the sizes 64, 1024 and
#       2^14. The full list is not given; powers of two from 2^4 to 2^16 are the standard choice.
''')
r('''#       subjects; (b) subjects.
''','''#       subjects; (b) subjects.
#   [H] Smoothing in the searchlight and PCA analyses. It is not stated for Figures 4, 6 and 7 or
#       Sup. Figs. 10 and 11. No smoothing is used for Figures 6 and 7 and Sup. Fig. 11, which are
#       about the high spatial frequencies that smoothing removes, and for Sup. Fig. 10, as the
#       Methods vary smoothing only afterwards, at (8.4 mm)^3. Figure 4 has two readings.
''')
r('''    bound). Partially reproduced when LR exceeds HR but a range is missed.
''','''    bound). Partially reproduced when LR exceeds HR but a range is missed. The ratio of the LR to
    the HR median is reported, for "about twice".
''')
r('''    for LR data at a smoothing above 0 and at most 4 mm (the Conclusions give 3 to 4 mm as
    optimal) with another fROI size, or when''','''    for LR data at a smoothing above 0 and at most 4 mm (the Conclusions give 3 to 4 mm as
    optimal) but not at 3 mm and 2^12 to 2^14 voxels both, or when''')
r('''    smoothing and fROI size. Open are the sizes meant, (a) 2^4 to 2^9 voxels ("well below
    1000"), or (b) 2^6 to 2^9, as 64 is the smallest size the text discusses, and the smoothing,
''','''    smoothing and fROI size. Open are the sizes meant, (a) 2^4 to 2^9 voxels ("well below
    1000"), (b) 2^6 to 2^9, as 64 is the smallest size the Results name, or (c) 2^4 to 2^10, as the
    Figure 3 legend gives 1024 with its sign lost, and the smoothing,
''')
r('''    Partially reproduced when one of the two parts holds.
- id: fig4''','''    Partially reproduced when one of the two parts holds. The highest CAs of NMC and NNC are
    reported against 100%, as "well below" has no stated size.
- id: related-classifiers-peak-near-3mm
  statement: Classifiers related to LDA also reached their highest CA around a smoothed resolution of
    3 mm, well above the 1.2 mm voxel size of the HR acquisition.
  source: Discussion, paragraph 2; Abstract, paragraph 2
  quote: both the global and local (search-light) CA achieved by LDA as well as a number of related
    classifiers peaked around a smoothed resolution of 3 mm, well above the 1.2 mm voxel size of the HR
    fMRI acquisitions in this study
  criterion: The shared pipeline for global CA, mean over runs and subjects, over the smoothing levels [E]
    and fROI sizes [F]. LDA itself is judged in fig3-peak-lr-3mm-large-froi, and local CA in the fig5
    claims. The related classifiers are not listed here, (a) NMC and NNC, those of Table 1, or (b) these and
    the Gaussian Naive Bayes classifier after PCA to 64 components, which the Results call related. Open
    also are the data, (i) the peak over HR and LR together, or (ii) the peak of each. "Around 3 mm" is
    read as 2 to 4 mm; 4 mm is the upper end of the optimum in the Conclusions, and 2 mm, as far below, is
    set here. Reproduced when, under one reading, the highest CA of every classifier is at a smoothing
    in that range, partially reproduced when that of at least one is.
- id: lda-highest-searchlight-ca
  statement: PCA-regularized LDA achieved the highest CA in local searchlight classification, as it did in
    global classification.
  source: Results, PCA, paragraph 1
  quote: Regularized LDA based on the Mahalanobis distance after dimensionality reduction by PCA achieved the
    highest CA both for global and local (SL) classification experiments.
  criterion: The global part is judged in lda-above-nearest-neighbour-classifiers. Searchlight maps (shared
    pipeline, 7^3 voxels, +-1 TR counted as correct) with LDA64 and with NMC, the two classifiers the
    paper names for searchlights, for HR and LR at the smoothing levels [E]. Open are the CA compared, (a)
    the mean over locations and subjects, or (b) the highest CA of any location, averaged over subjects,
    and the smoothing, (i) each classifier at its best level, or (ii) none. Reproduced when, under one
    reading, LDA64 is higher than NMC for both HR and LR, partially reproduced when for one of them.
- id: fig4''')
r('''  statement: Searchlight CA was almost everywhere higher for LR than for HR data, with exceptions only for
    small searchlights.
''','''  statement: Searchlight CA was almost everywhere higher for LR than for HR data, with exceptions only for
    small searchlights, under (18 mm)^3.
''')
r('''    exceptions only for small searchlight ROIs
''','''    exceptions only for small searchlight ROIs (<18 mm)3
''')
r('''(shared pipeline, +-1 TR counted as correct, no smoothing) for cubes''','''(shared pipeline, +-1 TR counted as correct, no smoothing [H]) for cubes''')
r('''    12 mm but does not rise at every step.
''','''    12 mm but does not rise at every step. The Discussion (paragraph 2) says instead that local CA by LDA
    peaked around 3 mm; the Results and the legend, which describe the figure, are followed, and the level
    of the peak is reported.
''')
r('''unsmoothed, runs concatenated in time, and the 8
    components of highest variance. Repro''','''unsmoothed [H], and the 8
    components of highest variance. How runs enter the PCA is not stated; they are concatenated in time, as
    the paper compares components across runs. Repro''')
r('''    reproduced when one part holds. The similarity between subjects''','''    reproduced when one part holds. The absolute spatial correlation of each HR component with its best match
    among the 8 LR components is reported, for "shared", which the paper judges by eye. The similarity between subjects''')
r('''    (b) the 100 most positive and the 100 most negative. In each,''','''    (b) the 100 most positive and the 100 most negative, a number set here. In each,''')
r('''as correct, no smoothing) against
    smoothness''','''as correct, no smoothing [H]) against
    smoothness''')
r('''    as 1%, which the paper uses for its other correlations. Reproduced''','''    as 1%, which the paper uses for its other correlations. The Discussion (Experimental variability,
    paragraph 1) calls these associations "mostly weak and insignificant". Reproduced''')
r('''pairs of the same resolution) and the mean CA of LDA
    (Figure 8A). Open is''','''pairs of the same resolution) and the mean CA of LDA
    (Figure 8A). The legend says median; the Results say "mean gaze similarity", so the mean over pairs is a
    second reading. Also open is''')
r('''The paper names subject 1 as the most positive and
    subject 4 as the most negative. The''','''The paper names subject 1 as the most positive and
    states its positive gaze difference (Discussion). That subject 4 is the most negative, with a negative gaze
    difference, is read from "stronger positive/negative resolution effects (HR LR) in subjects 1/4". The''')
s=s.rstrip('\n')+'''
checks:
- date: 2027-01-02
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text from PubMed Central; no figure and no supplement was available. The two
    p-values the checker does not find are in the text as "p(t1122)≪1010" and "p(t82)<1%", read as
    p far below 1e-10 and p < 0.01. The minus sign of the exponent is lost in the text.
  - Opening comment, the "(1024)" of the Figure 3 legend, which has lost its sign, was not mentioned; added.
  - Opening comment, [F], powers of two were presented as the paper's; it gives only a range, a log scale
    and some sizes, so they are now called a standard choice.
  - Opening comment, [H] is new. The smoothing behind Figures 4, 6 and 7 and Sup. Figs. 10 and 11 is not stated,
    and criteria used none without saying so; the reason is now given and the criteria of supfig10, supfig11
    and fig6 cite it.
  - tsnr-lr-twice-hr, "about twice" was in the statement and not in the criterion; the ratio is now reported.
  - fig3-peak-lr-3mm-large-froi, a peak for LR at 2 or 4 mm with a fROI of 4 k to 16 k voxels had no
    outcome; now partially reproduced.
  - fig3-hr-higher-small-froi, the criterion said 64 is the smallest size the text discusses, but the Methods
    start at 16; now "the Results name". The 1024 voxels of the Figure 3 legend are added as a reading.
  - lda-above-nearest-neighbour-classifiers, "well below 100%" was in the statement and not in the criterion;
    the highest CAs are now reported against 100%.
  - related-classifiers-peak-near-3mm, new claim; the Abstract and the Discussion state the 3 mm peak for
    related classifiers too, and only LDA had a claim.
  - lda-highest-searchlight-ca, new claim; the Results say LDA was highest for local classification too, and only
    the global part had a claim.
  - supfig10-searchlight-lr-higher, the paper's size for "small", under (18 mm)^3, was left out of the
    statement and quote; added.
  - fig5-lda-searchlight-improves-to-12mm, the Discussion contradicts the Results (local CA by LDA peaking
    around 3 mm); noted, and the Results are followed.
  - fig6-hr-only-granular-low-reproducibility-pcs, concatenating the runs was not marked as a choice; now it
    is. The components shared by HR and LR were in the statement and not in the criterion; their match
    is now reported.
  - fig7-granular-pcs-where-lr-is-better, the 100 locations of reading (b) are not from the paper; now said.
  - supfig15-motion-weakly-related-to-ca, the Discussion's "insignificant" is cited, as it supports judging
    the claim by significance.
  - fig8c-mean-gaze-similarity-correlates-with-mean-ca, the legend says median and the Results say mean gaze
    similarity; the mean is added as a reading.
  - fig8c-gaze-difference-follows-resolution-effect, the paper states the gaze difference for subject 1 only;
    the criterion now says that the part on subject 4 is read from one sentence of the Results.
  - Not settled, the supplement was not supplied, so the supfig claims, the small fROI claims and the classifier
    comparisons rest on sentences of the main text. It may fix classifiers, smoothing and sizes left open.
  - Not settled, Mandelkow et al. (2016), which the Methods call the more detailed description, was not
    supplied; it may settle [B], [C] and the variance of the GNB classifier.
  - Not settled, bounds marked in the criteria as set here (for example 90% for "almost everywhere" and for
    "broad") are not from the paper, which gives no number.
  - Not settled, the opening comment's account of the archive's description was not checked, as it is not in the
    paper.
'''
open(p,'w').write(s)
E
python $TMPDIR/e.py; python tools/claims_check.py claims/mandelkow-2017.yaml paper/*.txt; grep -n -iE "—|\brather\b" claims/mandelkow-2017.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/mandelkow-2017.yaml'));print(len(d['checks'][0]['changes']),all(isinstance(x,str) for x in d['checks'][0]['changes']),type(d['checks'][0]['date']))"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

**The claims file is ready for an attempt**, after the corrections below. Nothing is committed.

**Checker result:** `claims/mandelkow-2017.yaml: 37 claims, 37 quotes, 2 statistical values, 2 problems`

All quotes match. The two problems are p-values whose typography was lost in the text. I confirmed both by reading:
- **`p(t1122)≪1010`:** read as p far below 1e-10. The exponent's minus sign is missing in the text.
- **`p(t82)<1%`:** p < 0.01.

**New claims**
- `related-classifiers-peak-near-3mm`: the Abstract and Discussion give the 3 mm peak for related classifiers too, and only LDA had a claim.
- `lda-highest-searchlight-ca`: the Results say LDA was also best for local classification, and only the global part had a claim.

**Changes by claim**
- **Opening comment:**
  - It now notes the lost sign before "1024" in the Figure 3 legend.
  - Powers of two for the region sizes (fROI) are now called a standard choice.
  - A new item [H] says where the paper does not state the smoothing.
- `tsnr-lr-twice-hr`: the ratio is now reported.
- `fig3-peak-lr-3mm-large-froi`: a peak at 2 or 4 mm with a large fROI had no outcome; it is now partially reproduced.
- `fig3-hr-higher-small-froi`: corrected a wrong statement about the smallest size discussed, and added the 1024-voxel reading.
- `lda-above-nearest-neighbour-classifiers`: the highest accuracies are now reported against 100%.
- `supfig10-searchlight-lr-higher`: restored the paper's "<18 mm" limit to the statement and quote.
- `supfig11-searchlight-ca-correlates-with-smoothness`: now cites [H].
- `fig5-lda-searchlight-improves-to-12mm`: notes that the Discussion contradicts the Results; the Results are followed.
- `fig6-hr-only-granular-low-reproducibility-pcs`: joining the runs in time is marked as a choice, and the HR/LR component match is reported.
- `fig7-granular-pcs-where-lr-is-better`: the set of 100 locations is marked as not from the paper.
- `supfig15-motion-weakly-related-to-ca`: cites the Discussion's "insignificant".
- `fig8c-mean-gaze-similarity-correlates-with-mean-ca`: adds the mean as a second reading beside the median.
- `fig8c-gaze-difference-follows-resolution-effect`: says the part on subject 4 is inferred from one sentence.

**Still open**
- The supplement was not supplied, so the claims that rest on it are judged on main-text sentences.
- Mandelkow et al. (2016), the paper's fuller methods description, was not supplied. It may settle the runs used for voxel selection, how the PCA is fitted, and the variance of the Naive Bayes classifier.
- Several cut-offs, such as 90% for "almost everywhere" and "broad", are the claims file's own and are labelled so. The paper gives no number.
- I did not check the opening comment's account of the archive's description, since it is not in the paper.

## End of run

7 turns, 2 minutes, $0.99 at API prices, result: success.
