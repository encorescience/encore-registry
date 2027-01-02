# aubonnet-2026 · claims-check · run 53114695334

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/aubonnet-2026.yaml $f; done; grep -n -A60 "Reader" docs/protocol.md | head -200
```

**Agent calls Read**

```json
{
 "file_path": "claims/aubonnet-2026.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
2	# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
3	# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
8	# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
9	# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
10	# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
11	# value printed inside those figures was not. Claims resting on them record the paper's stated
12	# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
13	#
14	# Code. None is linked ("Analysis scripts are available from the corresponding author upon
15	# reasonable request"), so none was read. No data file of either dataset was looked at.
16	#
17	# Data the paper used, as it reports them. 138 people from the two OpenNeuro datasets (versions
18	# 1.0.1 of each), retrieved November 29, 2023: 78 with first-episode psychosis (FEP; 23 female) and
19	# 60 controls (CTR; 26 female). FEP is split into medicated (51) and unmedicated (27, being 14
20	# drug-free and 13 drug-naive, Table S1). One 5 min resting EEG with eyes open per person, 60-channel
[... 1341 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 103,290p docs/protocol.md
```

```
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
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,175p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s && cd $TMPDIR/s && unzip -qo paper/*.docx && ls -la word/media; (which pandoc libreoffice; python -c "import docx,PIL") ; python -I - <<'E'
import re
from xml.etree import ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R=E.parse('word/document.xml').getroot()
rel={r.get('Id'):r.get('Target') for r in E.parse('word/_rels/document.xml.rels').getroot()}
def t(e):
    s=''
    for x in e.iter():
        if x.tag==W+'t' or x.tag.endswith('/math}t'): s+=x.text or ''
        if x.tag.endswith('}blip'):
            s+='[IMG %s]'%[rel.get(v) for v in x.attrib.values()]
    return s
for b in R.find(W+'body'):
    if b.tag==W+'tbl':
        for r in b.iter(W+'tr'): print(' | '.join(t(c) for c in r.iter(W+'tc')))
    else:
        s=t(b)
        if s.strip(): print(s)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10548-026-01249-9.txt",
 "offset": 10,
 "limit": 240,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cp $TMPDIR/s/word/media/*.png $TMPDIR/; echo $TMPDIR; cat papers/datasets/aubonnet-2026.yaml; grep -n -B3 -A8 "checks:" claims/*.yaml | grep -v aubonnet | head -60
```

```
/tmp/claude-1001
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1007/s10548-026-01249-9
title: 'What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis'
datasets:
- archive: openneuro
  id: ds003947
  relation: primary
- archive: openneuro
  id: ds003944
  relation: primary
claims/abadchi-2020.yaml-906-    all between VSD and iGluSnFR (MUA AI of bundled ripples, and the shares of single ripples in HPC
claims/abadchi-2020.yaml-907-    QR1 and in HPC QR4); partially reproduced when only some or none of the three are and no other
claims/abadchi-2020.yaml-908-    is; not reproduced when any other is.
claims/abadchi-2020.yaml:909:checks:
claims/abadchi-2020.yaml-910-- date: 2026-12-27
claims/abadchi-2020.yaml-911-  kind: agent
claims/abadchi-2020.yaml-912-  model: "claude-opus-5-6"
claims/abadchi-2020.yaml-913-  ready: true
[... 52 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10548-026-01249-9.txt",
 "offset": 250,
 "limit": 75,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image4.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image7.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image9.png"
}
```

Result: no output.

## Prompt

[Image: original 2812x1374, displayed at 2000x977. Multiply coordinates by 1.41 to map to original image.]

Result: no output.

**Message**

[Image: original 2618x1434, displayed at 2000x1095. Multiply coordinates by 1.31 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/image2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/aubonnet-2026.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""#    strength, clustering coefficient and CPL per window, then mean, SD and coefficient of variation
#    (CV, SD over mean) over the windows of a state.
""","""#    strength, clustering coefficient and CPL per window, then mean, SD and coefficient of variation
#    (CV, SD over mean) over the windows of a state. The Methods name SD and CV for the graph metrics
#    only; the CV of GCP is taken from the Results and Figures S3 and S5.
""")
r("""# in medicated FEP (BNS 3 CPL and BIZB, r = -0.6, p = 0.0208) that the text does not mention.
""","""# in medicated FEP (BNS 3 CPL and BIZB, r = -0.6, p = 0.0208) that the text does not mention. (7) The
# notes under Figures S5, S6 and S10 say that without outliers the correlation "remained not significant",
# while those figures show significant correlations in unmedicated FEP; the notes do not say which group
# they mean. (8) The legend of Figure S9 names SANS ANA for the top and bottom left GCP panels; its title
# and the axes of every panel say SANS AVA, which the claims follow.
""")
r("""  statement: No other state or graph metric differs between FEP and controls; in particular the states'
    coverage and occurrence are alike in both groups.
""","""  statement: Apart from the coefficient of variation of CPL in BNS 1, no state or graph metric differs
    significantly between FEP and controls, coverage and occurrence of the states included.
""")
r("""  quote: these five states were observed in both groups without significant differences in coverage
""","""  quote: Among all BNS and graph theory metrics analyzed, the only significant difference between FEP
    and CTR was a lower coefficient of variation of CPL in BNS 1 for FEP ... these five states were observed
    in both groups without significant differences in coverage
""")
r("""    S11 includes 3; both are shown. Reproduced when the maximum is at k = 5 under one combination. The
""","""    S11 includes 3; both are shown. Table S4 lists 11 criteria and the legend inside Figure S11A ten,
    without the SV index, so each combination is run (e) with all 11 and (f) without SV. Reproduced when
    the maximum is at k = 5 under one combination. The
""")
r("""    of them do. The text also names explained variance, but no figure or number shows which state's;
    it is reported, not judged.
""","""    of them do. The text also names explained variance, but no figure or number shows which state's;
    it is reported, not judged. The result without BIZB points beyond 1.5 IQR from the quartiles, which
    the note under Figure S5 mentions, is a variant.
""")
r("""    0.05. Partially reproduced when at least half of them do. The result without points beyond 1.5 IQR,
    which a note under the figure mentions, is a variant.
  depends_on:
  - fig3-bns-topography
  datasets:
  - openneuro-ds003947
  - openneuro-ds003944
- id: figs5-gcp-cv""","""    0.05. Partially reproduced when at least half of them do. The result without BIZB points beyond 1.5
    IQR from the quartiles, which the note under Figure S6 mentions, is a variant.
  depends_on:
  - fig3-bns-topography
  datasets:
  - openneuro-ds003947
  - openneuro-ds003944
- id: figs5-gcp-cv""")
r("""The result without points beyond 1.5 IQR,
    which a note under the figure mentions, is a variant.
""","""The result without
    points beyond 1.5 IQR from the quartiles in the CPL of BNS 3 and 4, which the note under Figure S10
    mentions, is a variant.
""")
a=s.index("  criterion: Shared pipeline, steps P1 to P6, then PCA"); b=s.index("  datasets:",a)
s=s[:a]+"""  criterion: Shared pipeline, steps P1 to P6, then PCA over the 138 people and the participation ratio
    of the eigenvalues (Appendix 1), in its standard form, the square of their sum over the sum of their
    squares. The paper does not list the 91 metrics; the legend of Figure S2 calls them dynamic, so static
    metrics are left out. The paper's text and figures support up to 16 per state (mean, SD and CV of
    strength, clustering coefficient and CPL; GCP, its CV and, by analogy, its SD; explained variance,
    coverage, duration, occurrence). The readings are (a) these 16 per state plus total explained variance,
    81 in all; (b) the same with SD and CV of duration, 91 in all. The two added in (b) are this file's
    guess to reach 91 (18 per state for five states, plus one), not the paper's. Scaling is not stated
    either, so each is run on (c) z-scored metrics, the usual choice for mixed units, and (d) unscaled
    ones. Reproduced when all three values are within tolerance under one combination; partially reproduced
    when two are. Either outcome rests on an assumption about the list of metrics.
"""+s[b:]
r("""- id: dynamic-medicated-unmedicated-no-difference
""","""- id: unmedicated-lacks-medicated-differences
  statement: The two differences of medicated FEP from controls, in total explained variance and in the
    coefficient of variation of CPL in BNS 2, are not found between unmedicated FEP and controls.
  source: Discussion, Subgroup Analysis, Group Differences, paragraph 2
  quote: This finding was not observed when comparing unmedicated FEP with CTR or the whole FEP group
  statistics:
  - about: total explained variance
    test: two-sample permutation t-test, 10,000 permutations
    p: 0.05
    p_relation: '>'
    n: 27 unmedicated FEP and 60 CTR
  - about: CV of CPL in BNS 2
    test: two-sample permutation t-test, 10,000 permutations
    p: 0.05
    p_relation: '>'
    corrected: maximum-statistic FWER across BNS
    n: 27 unmedicated FEP and 60 CTR
  criterion: Shared pipeline, steps P1 to P7, with states matched as in fig3-bns-topography. A claim of
    absence. Reproduced when neither metric has p < 0.05 (corrected over states for the CV of CPL) in
    unmedicated FEP against CTR; not reproduced when either does. The size of both differences is given.
    The same absence in the whole FEP group is judged in dynamic-no-other-group-difference.
  depends_on:
  - fig3-bns-topography
  datasets:
  - openneuro-ds003947
  - openneuro-ds003944
- id: dynamic-medicated-unmedicated-no-difference
""")
s=s.rstrip('\n')+"""
checks:
- date: 2027-01-01
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Read against the full text and the supplement, with Figures S1 to S11 as images. The p-values the checker does not find in the main text were each confirmed in Tables S1 to S3 and Figures S3 to S10.
  - Header P6. Says that the Methods name SD and CV for graph metrics only, and that the CV of GCP comes from the Results and Figures S3 and S5.
  - Header, discrepancies. Added (7), the outlier notes that say "remained not significant" under figures with significant correlations, and (8), the legend of Figure S9 that names ANA where the axes say AVA.
  - dynamic-no-other-group-difference, statement and quote. The quote covered coverage only, so the Results sentence on the only significant difference was added; "alike" said more than an absence of significant differences, and "no other" did not say other than what.
  - figs11-five-states, criterion. Added the readings with 11 criteria (Table S4) and with the ten of the Figure S11A legend (no SV index), since the choice can move the maximum.
  - figs5-gcp-bizb-unmedicated, criterion. Added the outlier variant that the note under Figure S5 describes.
  - figs6-graph-bizb-unmedicated and figs10-graph-ava-unmedicated, criteria. The outlier variant now names the variable each note gives, BIZB for Figure S6 and the CPL of BNS 3 and 4 for Figure S10.
  - figs2-pca-dimensionality, criterion. It said the Methods name 16 metrics per state, but they give no SD or CV of GCP, and the SD and CV of duration used to reach 91 are in no source; both are now marked as such. The participation ratio formula was ambiguous and is now spelled out as the standard form.
  - unmedicated-lacks-medicated-differences. New claim. The Discussion states this absence, and the paper's conclusion of distinct signatures by medication status rests on it; no claim covered it.
  - Not settled. Main Figures 2 to 8 were not supplied, so the p and r values printed in them, if any, are not recorded and their claims carry only the bound 0.05.
  - Not settled. fig8a-graph-bns5-alogia, fig8b-graph-bns5-attention and fig8b-temporal-bns4-attention. The text names neither the metrics nor, for BNS 5, the signs; the criteria infer them from the section's "same directional pattern" and say so. An image of Figure 8 would settle this and the group of the BNS 5 and ATT correlations.
  - Not settled. The Results also report graph metrics of most BNS correlating with ANA, and explained variance with BIZB, in unmedicated FEP, but no figure or number says which states, so neither has a claim of its own.
  - Not settled. The list of 91 metrics, the ICLabel rule, the ASR settings, source orientation, the wPLI phase estimate and the k-means input are in no source; the header names the readings.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py
# precise S9 legend wording: only top row says ANA
python - <<'E'
p='claims/aubonnet-2026.yaml'; s=open(p).read()
a="names SANS ANA for the top and bottom left GCP panels; its title\n# and the axes of every panel say SANS AVA, which the claims follow."
assert a in s
s=s.replace(a,"names SANS ANA for its top row; its title and the axes of\n# every panel say SANS AVA, which the claims follow.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/aubonnet-2026.yaml paper/*.txt | grep -v "VALUE NOT FOUND"
python tools/claims_check.py claims/aubonnet-2026.yaml paper/*.txt | grep -c "VALUE NOT FOUND"
git status --short; git diff | grep '^+' | grep -nE "—|rather"; ls tools | head -50
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `aubonnet-2026` is **ready for an attempt**, and the last check entry says `ready: true`.

**Checker result:** `claims/aubonnet-2026.yaml: 44 claims, 41 quotes, 120 statistical values, 93 problems`

All 93 problems are "VALUE NOT FOUND", and no quote or validation problems remain. They are supplement values, which the checker cannot see because it reads only the main text. I checked them by eye against Tables S1 to S3 and the images of Figures S3 to S10, and all match.

**Changes by claim**
- **Header:**
  - P6 now says the Methods name SD and CV for the graph metrics only. The CV of GCP comes from the Results and Figures S3 and S5.
  - Two discrepancies in the paper are added: the outlier notes that say "remained not significant", and the Figure S9 legend that names ANA where the axes say AVA.
- **`dynamic-no-other-group-difference`:** the quote supported coverage only, so I added the Results sentence on the only significant difference. The statement no longer says the groups are "alike".
- **`figs11-five-states`:** added readings with 11 criteria (Table S4) and with 10 (the figure's legend, which lacks the SV index).
- **`figs5-gcp-bizb-unmedicated`:** added the outlier variant from the figure's note.
- **`figs6-graph-bizb-unmedicated`, `figs10-graph-ava-unmedicated`:** the outlier variant now names the variable each note gives.
- **`figs2-pca-dimensionality`:** the SD and CV of duration, used to reach 91 metrics, are now marked as a guess and not the paper's. The ambiguous participation ratio formula is spelled out.
- **`unmedicated-lacks-medicated-differences` (new):** the Discussion says the medicated group's differences from controls are not found in unmedicated FEP. No claim covered this.

**Still open**
- **Main Figures 2 to 8 were not supplied.** Any p or r values printed in them are not recorded, and those claims carry only the 0.05 bound.
- **The three Figure 8 claims rest on inference.** The text does not name the metrics or, for BNS 5, the signs. The text and legend also disagree on which group shows the BNS 5 and attention correlations. An image of Figure 8 would likely settle this.
- **Two reported findings have no claim of their own:** graph metrics with ANA, and explained variance with BIZB, both in unmedicated FEP. The paper does not say which states they involve.
- **Several methods are in no source:** the list of 91 metrics, the ICLabel rule, ASR settings, source orientation, the wPLI phase estimate and the k-means input. The file names the readings to run.
- **Figure S12 was not opened**, because it is an EMF file I could not render. Figure S1C does confirm that pericalcarine cortex is in "Other".

## End of run

23 turns, 2 minutes, $1.24 at API prices, result: success.
