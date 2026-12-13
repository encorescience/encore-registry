# coen-cagli-2015 · claims-check · run 49174458086

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i coen; cat claims/coen-cagli-2015.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/coen-cagli-2015.yaml paper/coen-cagli-2015.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls -la paper/; wc -l claims/coen-cagli-2015.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/coen-cagli-2015.yaml paper/10.1038-nn.4128.txt; echo EXIT $?
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/coen-cagli-2015.yaml"
}
```

```
1	# Claims for Coen-Cagli, Kohn & Schwartz (2015), "Flexible gating of contextual influences in
2	# natural vision", Nature Neuroscience 18, 1648-1655, doi:10.1038/nn.4128, on CRCNS data set pvc-8
3	# (doi:10.6080/K0SB43P8).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
5	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
6	#
7	# Text read: the accepted author manuscript (PMC4624479, NIHMS721927), JATS XML flattened to text
8	# under paper/: main text, Methods and figure legends; the supplementary .doc (legends and text of
9	# Supplementary Figures 1 to 7); the Supplementary Information PDF (Supplementary Table 1 and
10	# Supplementary Modeling 1 and 2); and the Nature Neuroscience reporting checklist (supplement 3),
11	# which names the test and n for each figure. The version of record was not read. The data set's
12	# description (paper/pvc-8.data-description.txt) was read only to know what it holds; no claim
13	# comes from it.
14	#
15	# Code: the paper links none. The reporting checklist says "Custom Matlab code was used to analyze
16	# the data and to train the Bayesian model" and "The custom code can be provided upon request". The
17	# only link in the supplement is the natural image database used to train the Bayesian model
18	# (http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip), which is data, not code.
19	# So every method below comes from the Methods, legends, supplement and checklist alone.
20	#
[... 848 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c paper/10.1038-nn.4128.txt; grep -n "" paper/10.1038-nn.4128.txt | head -5; awk '{print length}' paper/10.1038-nn.4128.txt | sort -n | tail -1; wc -l paper/10.1038-nn.4128.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes (25 claims, 0 problems). Now reading the paper to verify each claim.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "limit": 500
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk '{print NR": "length}' paper/10.1038-nn.4128.txt | awk -F': ' '$2>300' | head -80; grep -n "^==\|^#\|^[A-Z][a-z ]*$" paper/10.1038-nn.4128.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "offset": 111,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.txt",
 "offset": 240,
 "limit": 170
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "with_inputs\|elsewhere\|^data\|  data" docs/protocol.md | head -20; grep -n -i "standard.zip\|EM \|expectation\|checklist\|207 neurons times\|Custom Matlab" paper/10.1038-nn.4128.txt | head; ls paper | grep -i check; pdftotext paper/10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf - 2>/dev/null | grep -n -i -B2 -A4 "207\|126\|91 \|test\|permutation" | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import fitz
d=fitz.open('paper/10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf')
print('\n'.join(p.get_text() for p in d))" 2>&1 | grep -v '^\s*$' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  which pdftotext mutool qpdf; python -c "import pypdf" 2>&1; python -c "import pdfminer" 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfminer
ModuleNotFoundError: No module named 'pdfminer'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.4128.supp-NIHMS721927-supplement-3.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 401,1400p paper/10.1038-nn.4128.txt | grep -v '^\s*[A-Za-z]\?\s*$' | awk 'length>25' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1000,2859p paper/10.1038-nn.4128.txt | grep -v '^\s*[A-Za-z]\?\s*$' | awk 'length>25' | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 100,330p docs/protocol.md
```

```
numbers the attempt must match, with tolerances, stay in `expected`.
     Record only tests whose result is the finding. A significance threshold
     used to select or count units, cells or pairs ("238 of 288 neurons were
     better fit, p < 0.05") is a method, not a result, and is left out.
     Leave the field out when the paper reports no test or interval for the
     finding.
   - `expected`: each reported number the claim rests on, with a tolerance.
     Use the paper's own uncertainty when it gives one (a confidence
     interval, or the stated spread); otherwise 10% of the reported value.
     For a reported range ("2 to 13%"), the claim holds inside the range
     widened by 10% of each bound. Give the reason for any other tolerance.
   - `criterion`: how the claim will be judged, for any claim that is not
     settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 40,100p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rn "elsewhere\|with_inputs\|\"where\"\|'where'" tools/*.py schemas 2>/dev/null | head -20; ls; grep -rln "data: none\|no_data" claims | head
```

```
tools/build_site.py:427:                "where": known.get(o["claim"], {}).get("where"),
tools/build_site.py:639:    data["outcome_counts_with_outside_data"] = outcome_counts(data["attempts"], "with_inputs")
tools/build_site.py:640:    data["outcome_counts_elsewhere"] = outcome_counts(data["attempts"], "elsewhere")
tools/build_site.py:755:    data from elsewhere ("with_inputs"), those on data the paper deposited in another archive
tools/build_site.py:756:    ("elsewhere"), and the registry's checks that the dataset is the paper's data ("link"), which are
tools/build_site.py:765:    # Names for the dandiset's own codes taken from elsewhere (`with_labels`) count as the dandiset.
tools/build_site.py:845:            ("with_inputs", "1 claim that also uses data from outside the dataset",
tools/build_site.py:847:            ("elsewhere", "1 claim on data the paper deposited in another archive",
tools/build_site.py:1180:            "elsewhere": sum(sum(outcome_counts(atts, g).values()) for g in ("with_inputs", "elsewhere")) if atts else None,
tools/build_site.py:1720:    """The section of a paper's page with its badges and the code to show one elsewhere."""
tools/build_site.py:1744:    """The section of a page with its badge and what to paste to show it elsewhere, as HTML and as Markdown (for a
tools/build_site.py:1760:    """The section of a page with its badges and what to paste to show one elsewhere, as HTML and as Markdown (for
tools/build_site.py:1874:            "elsewhere": sum(sum(outcome_counts(live, g).values()) for g in ("with_inputs", "elsewhere")) if live else None,
tools/build_site.py:2052:    elif o.get("data") == "with_inputs":
tools/build_site.py:2054:    elif o.get("data") == "elsewhere":
tools/build_site.py:2055:        tags += f'<span class="tag">data in {e(o.get("where") or "another archive")}</span>'
tools/build_site.py:3828:    "with_labels": "The test uses the dataset with names for its own codes taken from elsewhere. It counts as the "
tools/build_
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -n -A8 '"data"\|"where"\|"inferred"\|"checks"' schemas/claims*.json | head -80
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
98:          "inferred": {
99-            "description": "For a finding with no quote: why the statement is the author's reading and not a sentence of the paper, e.g. 'Numbers from Supplementary Table 1; no sentence states them.'",
100-            "type": "string",
101-            "minLength": 1
102-          },
103-          "expected": {
104-            "description": "The reported numbers the claim rests on, each with a tolerance: one, or a list.",
105-            "oneOf": [
106-              {
--
138:          "data": {
139-            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
140-            "enum": [
141-              "dataset",
142-              "with_labels",
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat paper/pvc-8.data-description.txt | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "    frequency\" windowed to 1 degree or 6.7 degrees (Figure 1 legend), averaged over the 4 phases.\n    The size series (1 cyc/deg) has no 1 deg size, so the readings are (a) large = the 6.25 deg",
 "new_string": "    frequency\" windowed to 1 degree or 6.7 degrees (Figure 1 legend). How the 4 phases enter is\n    not stated; the readings are responses averaged over the 4 phases, or the phase giving the\n    largest small-grating response. The size series (1 cyc/deg) has no 1 deg size, so the readings are (a) large = the 6.25 deg"
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "    the Methods' rule (bootstrap t-tests, 25,000 samples, on logarithms) the readings are (a) an\n    unpaired two-sided bootstrap t-test of the log trial responses, image pair against preferred\n    grating pair, on the log of the trial-resampled MR ratio; (b) a bootstrap of trials giving a\n    95% interval of log NMR that excludes 0.",
 "new_string": "    the Methods' rule (bootstrap t-tests, 25,000 samples, on logarithms) the readings are (a) a\n    two-sided bootstrap t-test of log NMR against 0, resampling the trials of each of the four\n    responses (image small and large, grating small and large); (b) a bootstrap of trials giving\n    a 95% interval of log NMR that excludes 0."
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "    that likelihood corrected for the sampling error of the means. How the dominant RF\n    orientation is found and the surround filter distance (proportional to RF size, slight\n    overlap) are not given numerically; a standard choice (the orientation with the largest\n    quadrature energy among the four, and a distance of one filter diameter) is used and\n    recorded. Reproduced when a reading gives a mean within tolerance.",
 "new_string": "    that likelihood corrected for the sampling error of the means. Which held-out responses are\n    scored is open; the Results speak of predicting responses to large images and the Methods\n    hold out a pair of large and small images, so the readings are (e) the held-out large image\n    only and (f) both held-out images. How the dominant RF orientation is found is not given; a\n    standard choice (the orientation with the largest quadrature energy among the four) is used\n    and recorded. The surround filter distance is not given numerically; the Methods fix it as\n    proportional to RF size, with slight overlap with the RF and a surround extent 2 to 3 times\n    the RF's, which allows centre distances between 0.5 and just under 1 filter diameter; 0.75\n    diameter is used and 0.5 and 0.9 are run as variants. Reproduced when a reading gives a mean\n    within tolerance."
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "  - quantity: mean MR, heterogeneous, strong drive\n    value: 0.68\n    tolerance: 0.068\n  - quantity: mean MR, heterogeneous, weak drive\n    value: 0.58\n    tolerance: 0.058\n  depends_on:\n  - fig3a-surround-drive\n  - fig6a-homogeneous-more-suppressive\n  criterion: Strong against weak drive within each class, as in fig3a-surround-drive. The order of\n    \"0.68 vs. 0.58\" is read as strong then weak, as in the sentence before; the other order is\n    shown as a variant. Whether the split is made within each class or over all images is open;\n    both are run, with each split of fig3a-surround-drive. The direction of the one-sided test\n    for heterogeneous images is not stated; the side the means point to is used and recorded.\n    Reproduced when, under a reading, the four means are within tolerance and both tests give\n    p within an order of magnitude of the reported values or below.",
 "new_string": "  - quantity: mean MR, heterogeneous, strong drive\n    value: 0.58\n    tolerance: 0.058\n  - quantity: mean MR, heterogeneous, weak drive\n    value: 0.68\n    tolerance: 0.068\n  depends_on:\n  - fig3a-surround-drive\n  - fig6a-homogeneous-more-suppressive\n  criterion: Strong against weak drive within each class, as in fig3a-surround-drive. The\n    reporting checklist (Fig. 3b) names the test for all three pairs, p < 4 x 10^-5, p < 4 x\n    10^-5 and p = 0.002, as a bootstrap paired t-test \"for modulation ratio at high surround\n    drive smaller than at low surround drive\". A one-sided p = 0.002 in that direction requires\n    the strong-drive MR to be the smaller, so \"0.68 vs. 0.58\" for heterogeneous images is read\n    as weak then strong (strong 0.58, weak 0.68); the text's order (strong 0.68, weak 0.58) is\n    shown as a variant. Whether the split is made within each class or over all images is open;\n    both are run, with each split of fig3a-surround-drive. Reproduced when, under a reading, the\n    four means are within tolerance and both one-sided tests (strong below weak) give p within\n    an order of magnitude of the reported values or below."
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "    location-based gains; Lp norm; free exponents), fit and cross-validated as in\n    fig2-standard-model. Reproduced",
 "new_string": "    location-based gains; Lp norm; free exponents), fit and cross-validated as in\n    fig2-standard-model. The location-based gains (ends, sides, diagonals) and the replaced\n    surround term are equations lost from the extracted text; they are read as three free gains\n    multiplying the energies of the three location groups, and this reading is recorded.\n    Reproduced"
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "  criterion: From the added experiment of Supplementary Figure 5 (10 white noise images and 10\n    natural images with phase-scrambled surround, each at 6.7 deg and windowed to 1 deg). MR as",
 "new_string": "  criterion: From the added experiment of Supplementary Figure 5 (10 white noise images, at 6.7\n    deg and windowed to 1 deg; and the 10 experimental images most often inferred homogeneous,\n    with and without a phase-scrambled surround, whose large size the legend does not give, read\n    as the large size used in that animal). MR as"
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/coen-cagli-2015.yaml",
 "old_string": "  data: elsewhere\n  where: natural image database of the Schwartz lab, http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip\n    (named in Supplementary Modeling 1)\n  criterion: A property of the trained MGSM alone, with no recordings. The MGSM is trained by EM\n    on patches of the named database with a neuron's filters; the map of the posterior over\n    center and surround energies is compared with the heuristic's map. The paper gives no\n    number for the agreement; reproduced when the two maps' 0.5 contours separate the same\n    regions for most of the plane, judged by the fraction of grid points classified alike\n    (above 0.9 is read as reasonable, a threshold recorded as chosen here).",
 "new_string": "  data: elsewhere\n  where: no data; an analytic computation from Supplementary Modeling 2 (Eq. S8), with no\n    recordings and no images\n  criterion: A property of the MGSM posterior alone, computed in Supplementary Modeling 2 for the\n    simplified case of identity (diagonal) covariances and equal prior probabilities of\n    homogeneous and heterogeneous images, with 16 filters (8 quadrature pairs) in the center and\n    16 in the surround (Supplementary Figure 4a); no trained MGSM and no recordings enter. The\n    posterior map over center and surround energies from Eq. S8 is compared with the map of the\n    heuristic S (product of the energies over their sum, with exponents). The exponents and the\n    condition on them are equations lost from the extracted text, so they are open; exponents\n    are searched as the paper did (\"We searched manually\"), and the values used are recorded.\n    The paper gives no number for the agreement; reproduced when the two maps' 0.5 contours\n    separate the same regions for most of the plane, judged by the fraction of grid points\n    classified alike (above 0.9 is read as reasonable, a threshold recorded as chosen here)."
}
```

```
The file claims/coen-cagli-2015.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -n 209,260p schemas/claims.schema.json; grep -n -A12 "^checks:" claims/*.yaml | head -30
```

```
"checks": {
      "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "ready"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person"
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat >> claims/coen-cagli-2015.yaml <<'EOF'
checks:
- date: 2026-12-13
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig3b-drive-within-class. The reporting checklist (Fig. 3b) names the test for all three pairs as a one-sided bootstrap paired t-test of MR at high drive smaller than at low drive, with p = 0.002 for heterogeneous images; that p requires the strong-drive MR to be the smaller, so the heterogeneous expected values were swapped (strong 0.58, weak 0.68), the text's order kept as a variant, and the claim that the test's direction is not stated was removed.
  - fig2-standard-model. The surround distance of one filter diameter contradicted the Methods (slight overlap with the RF, surround extent 2 to 3 times the RF), which allow 0.5 to just under 1 diameter; now 0.75 with 0.5 and 0.9 as variants. Added the open choice of which held-out responses are scored (large image only, as the Results say, or the held-out pair, as the Methods hold out), which the readings of fig5b-flexible-better and the claims depending on it inherit.
  - supp-modeling-heuristic. Supplementary Modeling 2 computes the Supplementary Figure 4 map from Eq. S8 with identity covariances, equal priors and 16 center and 16 surround filters, not from an MGSM trained on the image database; criterion rewritten, and where no longer names the database, since the claim uses no data. The exponents of the heuristic and their condition are equations lost from the text and are named as open.
  - fig1b-grating-correlation. Averaging the grating responses over the 4 phases was asserted without a source; now named as open, with the preferred phase as the other reading.
  - fig1c-significant-weaker. Reading (a) of the per-case test was garbled (an unpaired test of trial responses applied to a ratio); restated as a two-sided bootstrap test of log NMR against 0 with the trials of the four responses resampled.
  - supp-fig1-center-model. The location-based variant's gains are equations lost from the extracted text; named as open, read as three free gains per location group.
  - supp-fig5-noise-and-scrambling. The criterion gave 6.7 deg for the phase-scrambled images, which the legend does not state; now says so, and names the images as the 10 most often inferred homogeneous (legend).
  - Open. Every homogeneity claim (fig3b, fig5b, fig6, fig7, homogeneity-beats-drive, supp-table1, supp-fig2, supp-fig3) rests, in the paper, on an MGSM trained on the outside Schwartz lab image database, yet only supp-fig7-grating-filters is marked with_inputs; whether the others should be is not settled here (the dataset description says the deposit holds the per-image posteriors, P_HOMOG, which is for the author to confirm).
  - Open. The inclusion test that selects the 126 neurons, the per-case test of fig1c, the significance threshold of figs 6b and 7e, and the inclusion rule of supp-fig7 (an equation lost from the text) remain unstated in the paper; the readings named in the criteria stand.
  - Checked and unchanged. All quotes, p-values and intervals (checker, 0 problems); the Supplementary Table 1 values; the checklist's n and tests for Figs 1b to 7e (p = 6 x 10^-11 for Fig. 1b, within the recorded p < 0.0001); the main findings each have a claim, and none comes from outside the paper.
EOF
python tools/claims_check.py claims/coen-cagli-2015.yaml paper/10.1038-nn.4128.txt; grep -n "—\|rather" claims/coen-cagli-2015.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/coen-cagli-2015.yaml'))
def walk(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,p+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,p+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(p, x[:80])
walk(d)
EOF
git status --short
```

```
M claims/coen-cagli-2015.yaml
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

**Checker result:** `claims/coen-cagli-2015.yaml: 25 claims, 25 quotes, 40 statistical values, 0 problems`. I ran it before and after my edits and got the same result both times.

**Changes, by claim**
- **fig3b-drive-within-class:** I swapped the heterogeneous means to strong 0.58 and weak 0.68. The reporting checklist says the Fig. 3b test is one-sided, testing whether MR at high drive is smaller than at low drive, and gives p = 0.002 for heterogeneous images. That p is only possible if the strong-drive MR is the smaller one. The text's order is kept as a variant, and I removed the line saying the test's direction is not stated.
- **fig2-standard-model:** The criterion put the surround filters one filter diameter from the RF center. That contradicts the Methods, which call for slight overlap and a surround 2 to 3 times the RF. The criterion now uses 0.75 diameter, with 0.5 and 0.9 as variants. I also added an open reading: score only the held-out large image (as the Results say) or the whole held-out pair (as the Methods hold out). The claims that depend on fig2 inherit this.
- **supp-modeling-heuristic:** Supplementary Modeling 2 computes the Supp. Fig. 4 map from Eq. S8 with identity covariances, equal priors and 16+16 filters. It is not a trained MGSM, so I rewrote the criterion. `where` now says the claim uses no data, where it previously pointed to the image database. The heuristic's exponents are an equation missing from the text, so they are named as open.
- **fig1b-grating-correlation:** The criterion averaged grating responses over the 4 phases without a source. That is now an open reading, with the preferred phase as the alternative.
- **fig1c-significant-weaker:** Reading (a) of the per-case test was garbled. It now reads as a two-sided bootstrap test of log NMR against 0.
- **supp-fig1-center-model:** The location-based gains are equations missing from the text. They are now named as open and read as three free gains.
- **supp-fig5-noise-and-scrambling:** The criterion said the phase-scrambled images were shown at 6.7 deg, which the legend does not state. It now says so, and names the images as the 10 most often inferred homogeneous.

**Open**
- The `data` field is inconsistent. Every homogeneity claim depends on an MGSM the paper trained on an outside image database, but only supp-fig7 is marked `with_inputs`. The dataset description says the deposit includes the per-image homogeneity probabilities (P_HOMOG), so the author should settle this.
- The paper leaves these unstated, and the criteria list possible readings for each:
  - the inclusion test that selects the 126 neurons;
  - the per-case test in Fig. 1c;
  - the significance threshold for Figs. 6b and 7e;
  - the supp-fig7 inclusion rule (an equation missing from the text).

All quotes, statistics and Supp. Table 1 values check out. Each main finding has a claim, and none comes from outside the paper.

**Ready:** yes (`ready: true` in the `checks` entry). I changed only the claims file and committed nothing.

## End of run

34 turns, 4 minutes, $1.92 at API prices, result: success.
