# brondi-2020 · claims-check · run 49516989682

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i brondi; cat claims/brondi-2020.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i brondi; python tools/claims_check.py claims/brondi-2020.yaml paper/brondi-2020.txt 2>&1 | tail -30; wc -l claims/brondi-2020.yaml paper/brondi-2020.txt; grep -n "Reader" -A40 docs/protocol.md | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; sed -n 83,200p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt 2>&1 | tail -30; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/brondi-2020.yaml"
}
```

```
1	# Claims for Brondi, Moroni, Vecchia, Molano-Mazón, Panzeri & Fellin (2020), Cell Reports 30,
2	# "High-Accuracy Detection of Neuronal Ensemble Activity in Two-Photon Functional Microscopy Using
3	# Smart Line Scanning", doi:10.1016/j.celrep.2020.01.105, on EBRAINS 74DX-JVC
4	# (doi:10.25493/74DX-JVC, "Recordings of mice layer IV barrel cortex activity using two-photon
5	# functional microscopy and Smart Line Scanning").
6	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
7	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
8	#
9	# Text read. The version of record: the open access JATS text from Europe PMC (PMC7043026; Summary,
10	# Introduction, Results, Discussion, STAR Methods, figure legends of Figures 1 to 7), and the
11	# Supplemental Information, Document S1 (mmc1.pdf, legends of Figures S1 to S9), as extracted into
12	# the same text file after the main text. Document S2 (mmc2.pdf) is the article plus supplement and
13	# added nothing. No figure page was opened (no renderer was available); no number below is read
14	# from a figure. The statistics of Figures S2 and S5 to S9 are from the supplementary legends.
15	#
16	# Code read. None. The paper links no analysis code; its Data and Code Availability statement says
17	# "The dataset/code supporting the current study are available from the corresponding author on
18	# request." Analyses used a custom MATLAB GUI (unpublished), NoRMCorre, CaImAn-MATLAB, FluoroSNNAP
19	# (Miller et al., 2014, ensembles) and a genetic-algorithm travelling salesman solver (Key Resources
20	# Table). Every method detail below is from the STAR Methods, the figure legends or the supplement,
[... 934 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/brondi-2020.yaml",
 "offset": 955
}
```

```
955	    p: 9.0e-6
956	  - about: awake, air puff, original rate
957	    test: unpaired t test
958	    p: 2.0e-8
959	  - about: awake, air puff, downsampled
960	    test: unpaired t test
961	    p: 6.0e-8
962	  criterion: Events per the Methods (open detail T) on dF/F0 of each ROI; rate as events per ROI per
963	    minute, averaged over ROIs per acquisition (the paper gives no unit; events per acquisition per
964	    minute is run as a variant). Downsampling as in fig6de-ensemble-rate-downsampled. Each comparison
965	    with the legend's test at 0.05. Reproduced when SLS is higher in every testable comparison the
966	    legend reports significant and the anesthetized spontaneous SLS 0 to 20 Hz comparison at the
967	    original rate is not significant; partially when at least half hold.
968	- id: figs8ab-coactivity-threshold
969	  statement: The coactivity threshold for ensemble detection is lower with SLS than with raster
970	    scanning, in anesthetized and awake mice, during spontaneous and evoked activity.
971	  source: Results, High-Accuracy Mapping of Neural Ensembles in Awake Mice, paragraph 1; Figure S8A
972	    and S8B, left panels
973	  quote: The coactivity threshold (left panels in Figures S8 A and S8B) was lower
974	  statistics:
[... 202 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "limit": 400
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk '{print NR": "length($0)}' paper/*.txt | sort -t: -k2 -n -r | head -20; grep -n "^[A-Z][A-Za-z ]\{3,60\}$" paper/*.txt | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "limit": 84
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "offset": 85,
 "limit": 50
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.01.105.txt",
 "offset": 135,
 "limit": 75
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '320,452p' paper/10.1016-j.celrep.2020.01.105.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/86d19ecb-2e0c-4bae-8f41-873641500bca/tool-results/bz2wbr574.txt"
}
```

```
1	URL: https://www.moleculardevices.com
2	## Lead Contact and Materials Availability
3	Further information and requests for resources and reagents should be directed to and will be fulfilled by the Lead Contact, Tommaso Fellin ( [removed: an e-mail address] ). This study did not generate new unique reagents.
4	## Experimental Model and Subject Details
5	## Mice
6	All experiments were carried out according to the guidelines of the European Communities Council Directive and approved by the Istituto Italiano di Tecnologia (IIT) Animal Health Regulatory Committee and by the National Council on Animal Care of the Italian Ministry of Health (authorization #34/2015-PR). Animals used in this study were obtained by crossing B6;C3-Tg(Scnn1a-cre)3Aibs/J (JAX #009613, called Scnn1a-cre line) with C57BL/6J mice (Charles River, Calco, Italy), or, for Figure S1, with B6;129S6- Gt(ROSA)26Sor tm14(CAG-TdTomato)Hze /J (JAX #007908, tdTomato line). All transgenic strains were purchased from the Jackson Laboratory (Bar Harbor, USA). Animals were housed in individually ventilated cages under a 12-hr light:dark cycle. A maximum of five animals per cage was allowed. Access to food and water was ad libitum . Data included in the present work come from a total of 16 animals (both sexes).
7	## Method Details
8	## Viral injections
9	AAV1.Syn.Flex.GCaMP6s.WPRE.SV40 was purchased from the University of Pennsylvania Viral Vector Core. Viral injections were performed on postnatal days 30-33 (P30–P33). Animals were anesthetized with 2% isoflurane/0.8% oxygen, placed into a stereotaxic apparatus (Stoelting Co, Wood Dale, IL), and maintained on a warm platform at 37°C for the whole duration of the anesthesia. After scalp incision, two small holes were drilled on the skull above the somatosensory cortex at stereotaxic coordinates [-1.2, −2] mm from bregma in the antero-posterior direction and [2.8, 3] mm in the lateral direction to lower the micropipette into the tissue (pipette depth: 0.3 - 0.4 mm from the
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '453,720p' paper/10.1016-j.celrep.2020.01.105.txt | grep -v '^\s*$' | tr '\n' ' ' | fold -w 4000 -s
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "data\b\|checks\|ready\|kind" tools/claims_check.py | head -30; ls claims | head; grep -l "^  data:" claims/*.yaml | head; grep -h -A12 "^checks:" claims/*.yaml | head -40; cat papers/datasets/brondi-2020.yaml
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
18:import unicodedata
35:    s = unicodedata.normalize("NFKC", html.unescape(s))
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/alasfour-2024.yaml
claims/allen-2026.yaml
claims/amjad-2025.yaml
claims/andrews-2024.yaml
claims/arbabi-2023.yaml
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'))
import pprint
c=s.get('\$defs',s.get('definitions',{}))
print(list(c.keys()))
" ; grep -n '"data"' -A12 schemas/claims.schema.json | head -40
```

```
['expected', 'statistic']
138:          "data": {
139-            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
140-            "enum": [
141-              "dataset",
142-              "with_labels",
143-              "with_inputs",
144-              "elsewhere"
145-            ]
146-          },
147-          "where": {
148-            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
149-            "type": "string",
150-            "minLength": 1
--
192:                "data": {
193-                  "const": "elsewhere"
194-                }
195-              },
196-              "required": [
[... 13 more lines not kept]
```

**Agent**

The checker passes (37 claims, 0 problems). After reading the paper and supplement, I found a handful of points to correct. Making the edits now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "  statement: Compared with raster scanning, SLS increased the SNR of calcium signals by about 60% on\n    average and the probability of detecting calcium events over the population by about 36%.",
 "new_string": "  statement: Compared with raster scanning, SLS increased the SNR of calcium signals by about 60% on\n    average and the probability of detecting calcium events over the population by about 36%, during\n    spontaneous and whisker-evoked activity."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    (a) the 360 cells of Figure 5D and 5E, as the ratio of the mean SLS value to the mean raster\n    value minus 1; (b) the same cells, as the mean of per-cell ratios minus 1; (c) for detection,\n    the difference of the fractions of responsive cells, in percentage points. Signal SNR and\n    responsiveness as in the Methods (open detail S for the trace). Reproduced when, under one\n    reading, both values are within tolerance; partially reproduced when one is.",
 "new_string": "    (a) the 360 cells of Figure 5D and 5E, as the ratio of the mean SLS value to the mean raster\n    value minus 1; (b) the same cells, as the mean of per-cell ratios minus 1; (c) for detection,\n    the difference of the fractions of responsive cells, in percentage points; (d) since the\n    sentence covers spontaneous as well as whisker-evoked activity and Figure 5 holds evoked\n    activity only, for detection the relative increase of the calcium event rate of Figure 7A and\n    7B (as fig7ab-event-rate), at the original rate. Signal SNR and responsiveness as in the\n    Methods (open detail S for the trace). Reproduced when, under one reading, both values are\n    within tolerance; partially reproduced when one is."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    mean and SD over FOVs. Reproduced when both means are within tolerance and the cytoplasm mean\n    exceeds the nuclear mean in every FOV.",
 "new_string": "    mean and SD over FOVs. Reproduced when both means are within tolerance and the cytoplasm mean\n    exceeds the nuclear mean; whether this holds in every FOV is reported."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent**

Now fig2e (the 182-pixel "box" reading).

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "  statement: In 94% of cells (571 of 604) the ROI SNR rises with the number of pixels added in order\n    of SNR and peaks (5.0 +/- 1.8) at 48 +/- 32 pixels, out of a box of 182 +/- 36 pixels about 11.8\n    um wide.",
 "new_string": "  statement: In 94% of cells (571 of 604) the ROI SNR rises with the number of pixels added in order\n    of SNR and peaks (5.0 +/- 1.8) at 48 +/- 32 pixels, the average total ROI surface being 182 +/- 36\n    pixels, in boxes of side 11.8 +/- 0.7 um."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "  - quantity: box surface\n    value: 182",
 "new_string": "  - quantity: average total ROI surface (as printed, not defined)\n    value: 182"
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    side are centred by hand, an assumption. Reproduced when, under one reading, all values are within\n    tolerance.",
 "new_string": "    side are centred by hand, an assumption. The \"average total ROI surface\" is not defined; the\n    reading taken is the pixel count of the box, but a box of 11.8 +/- 0.7 um side at 0.77 um per\n    pixel holds about 207 to 262 pixels (235 at the mean), mostly above 182 +/- 36, so the paper's own\n    numbers may not fit this reading. Reproduced when, under one reading, the fraction, peak SNR,\n    pixels at the peak and box side are within tolerance; the surface is reported, and required only\n    when the box reading fits it."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "pixels at the peak and box side are within tolerance; the surface is reported, and required only\n    when the box reading fits it.",
 "new_string": "pixels at the peak and box side are within tolerance; the surface is reported and not required,\n    its definition being open."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    the semiautomatic method; colocalization as the Methods (Colocalization analysis) define it. The\n    absence of a difference in pixel number is judged on the paper's F-test (variance ratio, as named)\n    at 0.05; the means and the difference are reported.",
 "new_string": "    the semiautomatic method; colocalization as the Methods (Colocalization analysis) define it. The\n    absence of a difference in pixel number is judged on the paper's \"F-test\" at 0.05, which the text\n    does not define; the Methods (Quantification and Statistical Analysis) say \"Fisher's exact test\n    was used to compare set of pixels selected in long versus short t-series\". Readings (a) Fisher's\n    exact test on the selected and unselected pixel counts of each long series against its short\n    series, (b) a variance-ratio F-test on the 8 and 32 pixel counts. The means and the difference\n    are reported."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    do not define it); readings (a) mean plus 3 SD of pixels in dark grid regions, (b) mean plus 2 SD.\n    Reproduced when the count falls with each 0.77 um step, each step significant by paired t at 0.05\n    across the 4 sequences. Needs the grid acquisitions.",
 "new_string": "    do not define it); readings (a) mean plus 3 SD of pixels in dark grid regions, (b) mean plus 2 SD.\n    The unit of the paired t test is not given; with 4 sequences (3 degrees of freedom) p values down\n    to 7E-12 are hardly attainable, so readings (c) pairs over the 100 border regions (mean over\n    sequences), (d) pairs over the 400 region and sequence combinations, (e) pairs over the 4\n    sequences. Reproduced when, under one reading, the count falls with each 0.77 um step, each step\n    significant by paired t at 0.05. Needs the grid acquisitions."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": true,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    n: 4 sequences of 10,000 SLS",
 "new_string": "    n: not stated; 100 border regions in 4 sequences of 10,000 SLS"
}
```

```
The file claims/brondi-2020.yaml has been updated. All occurrences were successfully replaced.
```

**Agent calls Edit**

```json
{
 "replace_all": true,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "    n: 38 raster and 31 SLS modules or acquisitions in total",
 "new_string": "    n: 38 raster and 31 SLS acquisitions from 6 anesthetized and 2 awake mice, in total"
}
```

```
The file claims/brondi-2020.yaml has been updated. All occurrences were successfully replaced.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "  criterion: Modules at the number giving 50% VAF per FOV. The sparseness formula",
 "new_string": "  criterion: Modules at the number giving 50% VAF per FOV. The legend counts acquisitions (38 raster,\n    31 SLS), so one value per acquisition; how the indices of its modules are combined is not given,\n    readings the mean and the median over modules. The sparseness formula"
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "  - quantity: firing rate, fourth hour\n    value: 0.29\n    tolerance: 0.08\n    unit: Hz\n  criterion:",
 "new_string": "  - quantity: firing rate, fourth hour\n    value: 0.29\n    tolerance: 0.08\n    unit: Hz\n  - quantity: identified cells per FOV, first hour\n    value: 83\n    tolerance: 28\n  - quantity: identified cells per FOV, fourth hour\n    value: 83\n    tolerance: 28\n  - quantity: filled cells per FOV, first hour\n    value: 2\n    tolerance: 1\n  - quantity: filled cells per FOV, fourth hour\n    value: 2\n    tolerance: 1\n  criterion:"
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/brondi-2020.yaml",
 "old_string": "segmentation, filled cells by eye. Reproduced when no test is significant and the rates are within\n    tolerance; the differences are reported.",
 "new_string": "segmentation, filled cells by eye. Reproduced when no test is significant and the rates and counts\n    are within tolerance; the differences are reported."
}
```

```
The file claims/brondi-2020.yaml has been updated successfully.
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  cat >> claims/brondi-2020.yaml <<'EOF'
checks:
- date: 2026-12-15
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - intro-sls-gain. The Introduction gives the gains "during spontaneous and whisker-evoked activities", but the criterion drew only on Figure 5, which holds evoked activity alone; the statement now says so and reading (d), the event rate increase of Figure 7A and 7B, was added.
  - fig2b-cytoplasm-higher-snr. The criterion required the cytoplasm mean to exceed the nuclear mean in every FOV; the paper reports only means and SDs over 8 FOVs, so this condition was made up. It now requires the means in tolerance and the cytoplasm mean higher, and reports the per-FOV result.
  - fig2e-snr-peak. The statement and expected called the 182 +/- 36 pixels a box surface; the paper says "average total ROI surface" and does not define it, and a box of 11.8 um side at 0.77 um per pixel holds about 235 pixels, outside 182 +/- 36. The value is now named as printed, the box reading is stated with this mismatch, and the surface is reported, not required.
  - figs2-pixel-selection-stable. The criterion read the Results' "F-test" as a variance-ratio test, but the Methods (Quantification and Statistical Analysis) say Fisher's exact test was used to compare pixel sets in long against short t-series. Both are now named as readings.
  - figs5-repeated-scans-reliable. The criterion paired the t test over the 4 sequences, which the legend does not state and which hardly yields p = 7E-12 with 3 degrees of freedom. The pairing unit is now open, readings over border regions, region and sequence combinations, or sequences; the n of the statistics says it is not stated.
  - figs9f-module-sparseness. The n read "modules or acquisitions"; the Figure S9F legend says acquisitions, from 6 anesthetized and 2 awake mice, so n was corrected and the criterion names how the module indices of an acquisition are combined (mean or median) as open.
  - photodamage-none. The cell counts the paper gives for the first and fourth hour (83 +/- 28 identified, 2 +/- 1 filled) were missing from expected; added with the stated SDs.
  - Open, not settled. The archive describes one raster example; the SLS against raster comparisons (fig5d, fig5e, fig6 to fig7, figs8, figs9, svm, intro-sls-gain) may be untestable. Open details S, T and E of the header, the AR(2) fitting, the random control of Figure 3F, the event amplitude normalization and the sparseness formula remain open as the criteria name them.
  - Open, not settled. figs1-layer4-expression and figs4, figs5 and figs6abc need histology, galvo signals, grid, pollen and slice acquisitions that the dataset may not hold.
EOF
python tools/claims_check.py claims/brondi-2020.yaml paper/10.1016-j.celrep.2020.01.105.txt; grep -n ': .*: ' claims/brondi-2020.yaml | grep -v '^[0-9]*:#' | grep -v 'quote: "' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  git status --short; grep -n "—\|rather" claims/brondi-2020.yaml | head
```

```
M claims/brondi-2020.yaml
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
?? scripts
```

**Agent**

The claims file is ready for an attempt (`ready: true`). I made seven corrections from the paper and recorded them under `checks`. Nothing was committed or pushed.

**Checker result:** `claims/brondi-2020.yaml: 37 claims, 37 quotes, 116 statistical values, 0 problems`. It gave the same line before and after my edits.

**Changes, by claim**
- **intro-sls-gain:** the Introduction says the ~60% and ~36% gains hold "during spontaneous and whisker-evoked activities", but the criterion drew only on Figure 5, which is evoked activity alone. The statement now includes both kinds of activity, and I added a reading that uses the event-rate increase from Figure 7A and 7B.
- **fig2b-cytoplasm-higher-snr:** the criterion required the cytoplasm SNR to exceed the nuclear SNR in every one of the 8 FOVs. The paper reports only means and SDs, so that condition was made up. It now requires the means within tolerance and the cytoplasm mean higher; the per-FOV result is reported only.
- **fig2e-snr-peak:** the file called the 182 ± 36 pixels a "box surface". The paper calls it "average total ROI surface" and never defines it. A box of 11.8 µm side at 0.77 µm per pixel holds about 235 pixels, outside 182 ± 36. The value is now named as printed, the mismatch is stated, and the value is reported but no longer required.
- **figs2-pixel-selection-stable:** the criterion read the Results' "F-test" as a variance-ratio test. The Methods say Fisher's exact test was used to compare pixel sets in long against short t-series, so both are now listed as readings.
- **figs5-repeated-scans-reliable:** the criterion paired the t tests over the 4 sequences. The legend does not say this, and with 3 degrees of freedom a p of 7E-12 is hardly attainable. The pairing unit is now open, with three readings: border regions, region-by-sequence combinations, or sequences. The `n` field now says the unit is not stated.
- **figs9f-module-sparseness:** `n` read "modules or acquisitions"; the legend says acquisitions, and I corrected it. The criterion now names as open how the module values within an acquisition are combined (mean or median).
- **photodamage-none:** I added the reported cell counts for the first and fourth hour (83 ± 28 identified cells, 2 ± 1 filled cells) to the expected values.

**Still open (recorded in the entry)**
- **Missing raster data:** the archive describes only one raster example. All the SLS-versus-raster claims may therefore be untestable: Figures 5D/5E, 6, 7, S8 and S9, the decoding claim, and intro-sls-gain.
- **Missing hardware and histology data:** Figures S1, S4, S5 and S6A–C need histology, galvo signals, grid, pollen and slice recordings that the dataset may not hold.
- **Method details the paper leaves open:** the criteria name readings for each. They are:
  - which trace the signal SNR uses;
  - the event time-to-peak bound;
  - the ensemble detection details;
  - how the AR(2) model is fitted;
  - the random-pixel control in Figure 3F;
  - how event amplitude is normalized;
  - the sparseness formula.

Every main finding has a claim, and none comes from outside this paper.

## End of run

34 turns, 3 minutes, $1.78 at API prices, result: success.
