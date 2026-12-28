# neyhart-2024 · claims · run 51760245418

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; grep -rl "001176" --include=* . 2>/dev/null | grep -v "^./.git/" | head
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cbc31f80-a71f-4ceb-bf3d-f0efe9700364/tool-results/bpowevuic.txt; grep -n "^#" $f; tail -60 $f; awk '/^## .*[Rr]eader/{p=1} p&&/^## /&&!/[Rr]eader/{p=0} p' $f | head -c 28000
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls -la paper
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 216 more lines not kept]
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/neyhart-2024.yaml papers/match/001176.yaml; head -c 45000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +45001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2024.114808.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sSL https://zenodo.org/api/records/13362427 | head -c 4000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p sup code; curl -sSL -m 120 -o sup/s.zip -w '%{http_code} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11755675/supplementaryFiles?includeInlineImage=true"; file sup/s.zip; unzip -l sup/s.zip | head -40; curl -s https://zenodo.org/api/records/13362427 | python3 -c "
import json,sys
for f in json.load(sys.stdin)['files']: print(f['key'],f['size'],f['links']['self'])"; git clone -q https://github.com/reimerlab/wiener_deconv code/wd; git -C code/wd log --format='%H %ad %s' | head; ls -laR code/wd | grep -v .git/ | head -40
```

**Agent calls Bash**

```bash
cat tools/get_papers.sh | head -60; grep -n -A12 "celrep.2024.114808" papers/manifest.yaml; grep -il "supplement.*\(not\|missing\)" claims/*.yaml | head; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
s=json.dumps(d)
i=s.find('001176'); print(s[max(0,i-1500):i+1500])
E
```

Result: the fetched text is not kept.

```
#!/usr/bin/env bash
# Copy a dataset's papers from the private paper store into a directory.
#
#   PAPERS_DEPLOY_KEY=... [ENCORE_PAPERS_REPO=owner/name] tools/get_papers.sh FOLDER[,FOLDER...] DEST [DOI]
#
# With DOI, only that paper's files (its text, PDF and supplements, named by the DOI) and the datasets' data
# descriptors: a dataset's folder also holds the papers of the others tested on it, which this run is not about
# (a paper that reuses a dataset shares the folder with the paper the data were published with).
#
# Several folders, for a paper on several datasets: the store files papers under the datasets they came with.
#
# Used by the workflows that run in the `papers` environment (docs/pipeline.md). The key and the
# store's checkout are deleted before it returns. Fails when the store has no full text for the
# dataset: the paper must be supplied first.
set -euo pipefail
dandiset=$1; dest=$2; doi=${3:-}
tmp=$(mktemp -d); key="$tmp/key"; store="$tmp/store"
trap 'rm -rf "$tmp"' EXIT
printf '%s\n' "$PAPERS_DEPLOY_KEY" > "$key"; chmod 600 "$key"
export GIT_SSH_COMMAND="ssh -i $key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/wd; cat README.md causal_deconv.py deconv.py; python3 -I - test_deconv.ipynb <<'E'
import json,sys
for c in json.load(open(sys.argv[1]))['cells']:
    print('##',c['cell_type']); print(''.join(c['source'])[:2500])
    for o in c.get('outputs',[]):
        print('OUT',''.join(o.get('text',[]))[:500])
E
```

````
#### ```wiener_deconv```: Wiener deconvolution methods for estimating concentration dynamics from fluorescence traces

##### Noncausal Wiener deconvolution (```deconv.py```)
These are functions for computing Wiener deconvolution and denoised reconstruction of a 1D (e.g. fluorescence) time-series as in ref. 1. Here, concentrations are estimated using a time-domain representation of the
impulse response for the fluorophore. The noise spectrum is assumed to be flat.

This code also includes a method for estimating the regularization parameter W based on desired absolute error. 

##### Test notebook (```test_deconv.py```)
Notebook for testing the noncausal deconvolution method.

##### Fluorescence data (```fluorescence_detrended.csv```)
Detrended fluorescence data for use in the test notebook.

##### Causal Wiener deconvolution (```causal_deconv.py```)
Causal Wiener deconvolution was also implemented following the derivation in ref. 2. These methods were not used in ref. 1 but are included here for research purposes. 

#### References
1) Neyhart, E et al. (2024; accepted) Cortical acetylcholine dynamics are predicted by cholinergic axon activity and behavior state. Cell Reports.
2) Lindell, Elisabeth. (2004) "On the Influence of Sensor Dynamics in Estimation of Reactor Noise Signals." 
[... 247 more lines not kept]
````

**Agent calls Bash**

```bash
grep -ihn -A3 "supplement.*\(not among\|not given\|missing\|not under\|not available\|not supplied\|not in\)" claims/*.yaml | head -60
curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22acetylcholine%20dynamics%20are%20predicted%20by%20cholinergic%20axon%20activity%22&format=json&pageSize=10" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result']: print({k:r.get(k) for k in('id','source','pmcid','doi','title','isOpenAccess','hasSuppl','inEPMC')})"
curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11755675/fullTextXML" | grep -o '<supplementary-material.\{0,600\}' | head; 
curl -s -m 60 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC11755675"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/sup; curl -s -m 60 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC11755675" | tr '>' '>\n' | grep -E "PMC117|Error" | head -30; curl -s -m 100 -o s1.pdf -w '%{http_code} %{size_download}\n' "https://pmc-oa-opendata.s3.amazonaws.com/PMC11755675.1/NIHMS2031306-supplement-1.pdf"; file s1.pdf; which pdftotext pdftoppm
```

Result: the fetched text is not kept.

**Agent**

The open PMC bucket has the supplement and the figures, so I can read both directly.

**Agent calls Bash**

```bash
cd $TMPDIR/sup; md5sum s1.pdf; for i in 2 3 4 5 6 7 8; do curl -s -O "https://pmc-oa-opendata.s3.amazonaws.com/PMC11755675.1/nihms-2031306-f000$i.jpg"; done; ls -l; python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import PIL;print('pil')"; pip download pymupdf 2>&1 | tail -1; pip --version
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install pymupdf; mkdir -p scr; cat > scr/x.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]); out=sys.argv[2]
t=''
for i,p in enumerate(d):
    t+=f'\n=== page {i+1}\n'+p.get_text(); p.get_pixmap(dpi=110).save(f'{out}/p{i+1}.png')
open(out+'/supp.txt','w').write(t); print(t)
E
v/bin/python -I scr/x.py sup/s1.pdf sup; pwd
```

**Agent calls Bash**

```bash
ls -d $TMPDIR/sup; git status --short
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
/tmp/claude-1001/v/lib/python3.13/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(

=== page 1
Cell Reports, Volume 43
Supplemental information
Cortical acetylcholine dynamics are predicted
by cholinergic axon activity and behavior state
Erin Neyhart, Na Zhou, Brandon R. Munn, Robert G. Law, Cameron Smith, Zakir H.
Mridha, Francisco A. Blanco, Guochuan Li, Yulong Li, Ming Hu, Matthew J.
McGinley, James M. Shine, and Jacob Reimer

=== page 2
 
 
Supplemental Fig. 1 – Run qualities, peak ∆F/F, and distances per quartile/quintile for Figures 2, 4 & 5, Related to 
Figures, 2, 4, & 5 
(µm) 
[... 106 more lines not kept]
```

```
/tmp/claude-1001/sup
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

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0003.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0004.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0005.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0006.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0007.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0008.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0002.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/sup; curl -s -O "https://pmc-oa-opendata.s3.amazonaws.com/PMC11755675.1/nihms-2031306-f0001.jpg"; ls -l nihms-2031306-f0001.jpg; grep -v '^ *$' docs/archives.md | grep -n -i "supplement" | head -5
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/p5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/p7.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/nihms-2031306-f0001.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/neyhart-2024.yaml <<'EOF'
# Claims for Neyhart et al. (2024), Cell Reports 43, 114808, tested on DANDI:001176.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md. The reader did not look at the dataset's data or files.
#
# Text read. The version of record as PMC11755675 (paper/10.1016-j.celrep.2024.114808.txt, main
# text, STAR Methods, legends). paper/ holds no PDF and no supplement. The figures (nihms-2031306
# f0001 to f0007) and the supplement (NIHMS2031306-supplement-1.pdf, md5
# 89f48c79965d35934634ded68c6d4777, Figures S1 to S7 with legends) were read from the open PMC
# bucket (pmc-oa-opendata, PMC11755675.1). The supplementary videos were not watched. Medians
# printed over the box plots are in the figures only; a criterion or an expected quantity says
# "printed in the figure" when a value comes from there. Findings stated only in the supplement
# are marked `inferred`, as the text under paper/ does not hold its sentences.
#
# Code read. Zenodo 10.5281/zenodo.13362427, the same project as github.com/reimerlab/wiener_deconv
# (read at commit 1408ad40f30a3045edb5739d994796ed4d5c2c76). It holds only the Wiener deconvolution
# (deconv.py, causal_deconv.py, a test notebook and one example trace). There is no code for the
# event detection, the peri-event measures, the statistics, the coherence, the axon-to-ACh model
# (MATLAB) or the LSTM, so what the Methods leave open there stays open.
#
# Data the paper used.
# - 34 mice in all. Wild-type mice with GRAB-ACh3.0 in visual (VIS), somatosensory (SS) or motor
#   (MO) cortex. Run analysis: VIS 751 runs, 53 ROIs, 14 mice; SS 289 runs, 26 ROIs, 6 mice; MO 206
#   runs, 19 ROIs, 5 mice. Dilation analysis: VIS 6,254 dilations, 44 ROIs; SS 4,335, 20 ROIs; MO
#   3,069, 15 ROIs. The LSTM used 104 recordings from 24 mice.
# - 5 ChAT-cre mice (1 ChAT-cre, 4 delta-neo) with GCaMP8s in basal forebrain (HDB) axons and rACh1.0
#   in VIS, imaged together: 194 runs from 20 ROIs; 1,525 dilations from 16 ROIs; 23 recordings for
#   the distance analysis; 25 recordings for the axon-to-ACh model.
# - ACh puffs under isoflurane (4 mice in the Methods, 3 in Figure 1C) and hemodynamic controls with
#   the mutant sensor (4 mice).
# - Measured per recording: mean fluorescence in a mask (one or two channels), pupil radius (eye
#   video at 20 fps), treadmill speed. Head-fixed, in darkness, spontaneous behavior.
#
# Shared methods, cited by label in the criteria. All from the STAR Methods unless said.
# M1 Running (Locomotion and pupillometry). Treadmill speed with a 0.5 s median filter; running is
#    a speed of at least 1 cm/s for at least 1 s; periods less than 3 s apart are joined.
#    Quiescence is the recording without the running periods and 3 s around them.
# M2 Pupil (same section). Radius lowpass filtered at 1 Hz, in mm. A dilation is a period of
#    increasing radius longer than 1 s with an average speed above 0.02 mm/s; events with more than
#    15% NaNs are dropped, and peri-dilation events with NaNs in the radius trace are excluded.
# M3 Fluorescence (Peri-dilation, peri-run, and peri-spike traces). First 20 s dropped; 4th-order
#    polynomial subtracted; 1 Hz lowpass (2 Hz for Figure 5B); dF/F with F the 20 min non-causal
#    rolling 5th percentile. Traces with negative baseline, or with a range over 5 times their 5th
#    percentile, are discarded. VIS GRAB-ACh scans at 100 um depth or deeper are excluded
#    (Characterization of and control for hemodynamic artifact).
# M4 Peri-event traces (same section as M3, and Quantification). The mean of the pre-event window is
#    subtracted and the trace is in percent; mean and SEM are over events. The windows are those of
#    the figure axes: runs 5 s before to 5 s after onset (2B, 2C, 4B) or to 20 s after (2D, 2F, 4C,
#    4D), offsets 5 s before to 15 s after, dilations 2 s each side, spikes 0.5 s each side.
# M5 Statistics (Quantification). Events are the sample; Kruskal-Wallis on medians, p < 0.05.
#    No correction for the pairwise comparisons is stated, so none is applied; pairwise tests are
#    two-group Kruskal-Wallis tests.
# M6 Deconvolution (GRAB-ACh deconvolution; deconv.py). Non-causal Wiener deconvolution with a
#    kernel exp(-t/0.58 s), the regularization set per scan where the absolute reconstruction error
#    of the standardized trace is 10% of its maximum. Order: detrend, deconvolve, filter, dF/F. The
#    Methods print F(F)/(F(k) + lambda^2); deconv.py uses conj(K)/(K conj(K) + W), W from 0 to 20 in
#    200 steps. The printed form is the main reading and the code's a variant. For rACh the Methods
#    give 580 ms because the rACh kinetics were unpublished; the code has 245 ms for rACh, a variant.
#    The Figure 6A legend calls the filter causal; the code's README says the causal version was not
#    used in the paper.
#
# Details the paper leaves open, with the readings its text allows. A criterion that names one is
# tested under each reading.
# O1 Time of rise. Never defined. (a) the time of the minimum of the peri-event trace in the window
#    of M4 (the printed medians fall at the troughs of the mean traces in Figures 3C, 4F and 5B, so
#    the figures favor this one); (b) the last upward crossing of the pre-event baseline before the
#    trace's maximum; (c) the time of the steepest rise in the window.
# O2 Peak ("max dF/F"). The legends say the peak "during running" for runs. (a) the maximum of the
#    baseline-subtracted trace from run onset to run offset; (b) the maximum from 0 to 20 s after
#    onset, the plotted window. For dilations (a) the maximum from 0 to 2 s after onset, the plotted
#    window; (b) the maximum from onset to the end of the dilation.
# O3 Decay tau. An exponential fitted to the first 10 s after run offset (Figure 2E legend). (a) with
#    a free constant offset, as the traces fall below zero; (b) decaying to zero. How failed fits
#    were treated is not said; fits that do not converge or give tau <= 0 are dropped (a standard
#    choice, count reported).
# O4 Matching across areas. By "mean run speed", "total run duration" or "dilation magnitude",
#    procedure not given. (a) each event of the area with fewest is paired with the nearest unused
#    event of each other area, keeping the closest matches up to the reported n; (b) equal numbers
#    drawn per bin of the matched variable, to the reported n where possible (seed fixed, a
#    standard choice, repeated over 100 seeds with the median outcome taken).
# O5 Which runs enter the quartiles. The bins hold about 402 (2D), 322 (2C), 202 (2E) and 128 to 130
#    (4C, 4D) runs, fewer than the 751 and 194 of Figures 2A and 4A, and no rule is given. (a) all
#    runs of Figure 2A or 4A; (b) runs whose pre-onset window (or, for 2E, post-offset window) holds
#    no running; (c) runs with 15 s of quiescence before onset (2E, after offset), the rule the
#    Results give for Figure 2B. For 2C and 2E, runs shorter than 5 s are left out, as the measure
#    uses 5 s of running. The counts and the quartile edges printed in Figure S1 are reported next
#    to each reading.
# O6 Dilation magnitude. Not defined. (a) the radius change from start to end of the dilation; (b)
#    the maximum radius change in the 2 s after onset.
# O7 Spread. The paper writes "a +/- b" without saying whether b is an SD or an SEM.
#
# Points where the paper disagrees with itself, kept in the notes of the claims concerned.
# - The Discussion says dilation-linked ACh increases were larger in VIS than in anterior areas;
#   Figure 3D prints the smallest median in VIS (2.16, 2.46 and 3.56). The claim follows the figure.
# - Results, 1.03 s and 4.4 times (Figure 4B); the printed medians give 1.01 s and 4.9 times. Results,
#   "about 200 ms" (Figure 4F); the printed medians give 150 ms.
# - Results, "tau_r ~ 12 s" for the decay is a misprint for tau_d (Figure 5F prints tau_d = 12).
#
# Not written as claims: the remark that males and females did not differ in the size of
# run- or dilation-triggered GRAB-ACh (no numbers or test shown), and Figure S3E (correlation with
# run speed), which the text does not discuss.
#
# Rules for "partially reproduced" are this file's own grading, not the paper's.
schema_version: 2
paper: doi:10.1016/j.celrep.2024.114808
claims:
- id: fig1c-ach-puffs
  statement: Under anesthesia, puffs of 10 uM, 100 uM and 1 mM ACh increase GRAB-ACh fluorescence in
    vivo, while puffs of 1 uM ACh, cortex buffer and 100 uM norepinephrine decrease it.
  source: Results, Experimental setup and in vivo sensor validation, paragraph 1; Figure 1C
  quote: We observed strong increases in GRAB-ACh fluorescence with 10 μM, 100 μM, and 1 mM ACh
    concentrations ... Puffs of ACh-free cortex buffer and 100 μM norepinephrine resulted in mild
    decreases in GRAB-ACh fluorescence ... puffs of 1 μM ACh also resulted in a decrease in fluorescence
  criterion: The mean fluorescence in the circular mask of 50 um radius over the pipette tip (Motion
    correction and selection of ROIs; the text prints mm), as dF/F aligned to puff onset and offset
    with the pre-puff mean subtracted (M4). Puffs per group in the figure are 10 (1 mM), 11 (100 uM), 5
    (10 uM), 18 (1 uM), 15 (buffer) and 5 (norepinephrine). The paper reports no test. Reproduced when
    the mean at puff offset is above zero by more than its SEM for 10 uM, 100 uM and 1 mM and below
    zero by more than its SEM for the other three; partially reproduced when the three increases hold
    and one or two decreases do not.
- id: fig1ef-ach-tracks-pupil-and-running
  statement: In an example VIS recording, ACh rises with spontaneous running and the accompanying
    large pupil dilations, and follows the small dilations and constrictions of the pupil during
    quiet wakefulness.
  source: Results, Experimental setup and in vivo sensor validation, paragraph 2; Figure 1E and 1F
  quote: we observed strong increases in ACh levels that tracked spontaneous locomotion periods and the
    accompanying large pupil dilations ... we observed a high correlation between spontaneous ACh
    fluctuations and small dilations and constrictions of the pupil
  criterion: Shown in one unidentified example with no number, so it is judged over the VIS GRAB-ACh
    recordings with the paper's own cross-correlation (Coherence and cross-correlation) of unfiltered
    radius and detrended fluorescence, peak within 2 s of zero lag, for full scans and for quiescence
    (M1). Reproduced when the median peak correlation over recordings is positive in both and at
    least three quarters of recordings have a positive peak in both (a threshold set here, as the paper gives none for
    "high"); partially reproduced when this holds for full scans only.
- id: fig1h-axons-more-phasic
  statement: Basal forebrain axon activity is more transient and phasic than ACh activity, and both
    track running and pupil size.
  source: Results, Experimental setup and in vivo sensor validation, paragraph 3; Figure 1H
  quote: We observed that BF axon activity was more transient and phasic than ACh activity, but both
    closely tracked locomotion periods and pupil size
  criterion: Shown as an example trace with no measure of "phasic". The paper's own quantities stand
    for it. Phasic is judged by fig4b-axon-decays-faster (faster decay after running), and tracking by
    the run-triggered and dilation-triggered means of both signals (M1 to M4), each of which must rise
    above its pre-event minimum by more than the SEM. Reproduced when all hold; partially reproduced
    when the tracking holds and the decay difference does not.
  depends_on:
  - fig4b-axon-decays-faster
- id: fig2a-run-onset-offset
  statement: In VIS, SS and MO, ACh rises shortly before run onset and declines more slowly back to
    baseline after run offset.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2A
  quote: we observed a similar general pattern across all three areas ... a large increase right before
    run onset and a slower decline back to baseline after run offset
  criterion: All runs per area (M1), onset- and offset-triggered mean dF/F (M3, M4). In each area,
    (1) the mean trace at run onset is above its value 5 s before onset by more than the SEM, (2) it
    rises further after onset, (3) after offset it falls, and (4) the fall is slower than the rise,
    taken as the time to fall halfway from the level at offset to the lowest mean within 15 s being
    longer than the time taken to rise halfway from the pre-onset minimum to the peak. The half times are a
    standard choice, as the paper gives no measure for "slower". Reproduced when (1) to (3) hold in
    all three areas and (4) in at least two; partially reproduced when (1) to (3) hold in two areas.
- id: fig2b-rise-time-similar
  statement: For isolated runs matched by speed, ACh begins to rise about 0.96 s before run onset,
    with no significant difference in the timing between VIS, SS and MO.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2B
  quote: We found that ACh activity began to increase 0.96 ± 0.1 s before run onset ... While the onset
    timing was similar across all three brain areas
  statistics:
  - about: median rise time across VIS, SS and MO
    test: Kruskal-Wallis test
    p: 0.718
    n: 83 runs in each area
  expected:
  - quantity: rise time relative to run onset, mean of the three area medians
    value: -0.96
    tolerance: 0.1
    unit: s
  criterion: Runs with at least 15 s of quiescence before onset (Results), matched across areas by mean
    speed in the first 5 s of running (Figure 2B legend) to 83 per area (O4). Rise time per run (O1) and
    a Kruskal-Wallis test over the areas (M5). The absence is reproduced when p >= 0.05 and the value
    is within tolerance (the paper's own spread); partially reproduced when p >= 0.05 and only the
    value fails; not reproduced when p < 0.05. The absence is judged under O1 (a) and O4 (a), with the
    other readings shown. The number can be read as (i) the mean of the area medians, which the
    printed medians (-1.06, -0.85 and -0.97) give, or (ii) the median over all matched runs.
- id: fig2b-offset-decay-by-area
  statement: After isolated runs, ACh decays with a constant of about 5.8 s, and the decay is
    significantly longer in VIS than in SS or MO.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2B
  quote: declined after running with a decay constant of 5.8 ± 2.3 s ( Figure 2B ). While the onset timing
    was similar across all three brain areas, offset decay was significantly longer in the VIS than in
    the SS or MO
  statistics:
  - about: median decay tau across VIS, SS and MO
    test: Kruskal-Wallis test
    p: 0.004
    n: 58 runs in each area
  - about: VIS against SS
    test: Kruskal-Wallis test
    p: 0.001
  - about: VIS against MO
    test: Kruskal-Wallis test
    p: 0.042
  - about: SS against MO
    test: Kruskal-Wallis test
    p: 0.191
  expected:
  - quantity: decay tau, mean of the three area medians
    value: 5.8
    tolerance: 2.3
    unit: s
  - quantity: median decay tau, VIS (printed in the figure)
    value: 8.13
    tolerance: 0.81
    unit: s
  - quantity: median decay tau, SS (printed in the figure)
    value: 4.18
    tolerance: 0.42
    unit: s
  - quantity: median decay tau, MO (printed in the figure)
    value: 5.12
    tolerance: 0.51
    unit: s
  criterion: Runs with at least 15 s of quiescence after offset (Results), matched by mean speed in the
    last 5 s of running (Figure 2B legend) to 58 per area (O4); tau per run (O3); Kruskal-Wallis over
    areas and per pair (M5). Reproduced when the overall test and VIS against SS and VIS against MO have
    p < 0.05 with the VIS median longest, and the four values are within tolerance (the paper's spread
    for the first, 10% for the others). Partially reproduced when the overall test is significant with
    the VIS median longest but a pair or a value fails.
- id: fig2c-rise-time-not-speed-dependent
  statement: In VIS, the time at which ACh starts to rise does not depend on run speed.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2C
  quote: The timing of the initial ACh rise (within the first 5 s of running) was not dependent on run
    speed
  statistics:
  - about: median rise time across run speed quartiles
    test: Kruskal-Wallis test
    p: 0.629
    n: 80 to 81 VIS runs in each bin
  criterion: VIS runs (O5) in quartiles of mean speed in the first 5 s of running (Figure 2C legend);
    rise time per run in the window of 5 s before to 5 s after onset (O1); Kruskal-Wallis over the four
    bins (M5). A claim of absence, reproduced when p >= 0.05 and not reproduced when p < 0.05, judged
    under O1 (a) and the O5 reading whose count is nearest 322, with the others shown. The bin medians
    are given next to the printed ones (-0.89, -1.06, -0.89 and -0.53 s) and the quartile edges next to
    those of Figure S1 (3.15, 6.91 and 17.06 cm/s).
- id: fig2d-peak-by-run-speed
  statement: In VIS, faster runs come with larger ACh increases, with all pairs of run speed quartiles
    different.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2D
  quote: we observed a clear relationship between run speed and duration and the magnitude of ACh
    changes, with faster and longer run periods leading to larger ACh increases than slower and shorter
    run periods
  statistics:
  - about: median peak dF/F across run speed quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 100 to 101 VIS runs in each bin
  - about: every pair of quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: median peak dF/F, speed quartile 1 (printed in the figure)
    value: 8.34
    tolerance: 0.83
    unit: "%"
  - quantity: median peak dF/F, speed quartile 2 (printed in the figure)
    value: 14.27
    tolerance: 1.43
    unit: "%"
  - quantity: median peak dF/F, speed quartile 3 (printed in the figure)
    value: 17.24
    tolerance: 1.72
    unit: "%"
  - quantity: median peak dF/F, speed quartile 4 (printed in the figure)
    value: 27.22
    tolerance: 2.72
    unit: "%"
  criterion: VIS runs (O5) in quartiles of mean speed over the entire run (Figure 2D legend); peak dF/F
    per run (O2); Kruskal-Wallis over bins and per pair (M5). Reproduced when the overall test has p <
    0.05, the medians rise from quartile 1 to 4, every pair has p < 0.05 and the medians are within
    tolerance. Partially reproduced when the overall test is significant and quartile 4 exceeds
    quartile 1 but a pair, the order or a value fails. Edges in Figure S1 are 2.37, 5.39 and 12.94 cm/s.
- id: fig2d-peak-by-run-duration
  statement: In VIS, the shortest runs come with smaller ACh increases than longer runs; the three
    longer duration quartiles do not differ from each other.
  source: Figure 2D legend; Results, Changes in ACh levels surrounding periods of locomotion
  quote: binning by run duration, 1 vs. 2, 1 vs. 3, and 1 vs. 4 p < 0.001 ; all other pairs not significant
  statistics:
  - about: median peak dF/F across run duration quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 99 to 100 VIS runs in each bin
  - about: quartile 1 against each of 2, 3 and 4
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: median peak dF/F, duration quartile 1 (printed in the figure)
    value: 7.9
    tolerance: 0.79
    unit: "%"
  - quantity: median peak dF/F, duration quartile 2 (printed in the figure)
    value: 16.94
    tolerance: 1.69
    unit: "%"
  - quantity: median peak dF/F, duration quartile 3 (printed in the figure)
    value: 18.48
    tolerance: 1.85
    unit: "%"
  - quantity: median peak dF/F, duration quartile 4 (printed in the figure)
    value: 16.18
    tolerance: 1.62
    unit: "%"
  criterion: As fig2d-peak-by-run-speed, with quartiles of total run duration. Reproduced when the
    overall test and quartile 1 against each other quartile have p < 0.05 with quartile 1 lowest, no
    other pair has p < 0.05, and the medians are within tolerance. Partially reproduced when quartile 1
    is significantly lower than each other quartile but another pair differs or a value fails. Edges in
    Figure S1 are 6.02, 10.82 and 18.73 s.
- id: fig2e-decay-not-modulated
  statement: In VIS, the decay time of ACh after running does not depend on run speed, run duration or
    the ACh level at the end of the run.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2E
  quote: Run speed, duration, and magnitude of ACh response in the final 5 s of running did not have a
    significant effect on decay time
  statistics:
  - about: median tau across quartiles of speed in the last 5 s of running
    test: Kruskal-Wallis test
    p: 0.181
    n: 50 to 51 VIS runs in each bin
  - about: median tau across quartiles of run duration
    test: Kruskal-Wallis test
    p: 0.478
    n: 50 to 51 VIS runs in each bin
  - about: median tau across quartiles of mean dF/F in the last 5 s of running
    test: Kruskal-Wallis test
    p: 0.475
    n: 50 to 51 VIS runs in each bin
  criterion: VIS runs (O5) in quartiles of each of the three variables, defined as in the Figure 2E
    legend; tau per run fitted to the first 10 s after offset (O3); one Kruskal-Wallis test per
    variable (M5). A claim of absence, judged under O3 (a) and the O5 reading whose count is nearest
    202, with the others shown. Reproduced when all three tests have p >= 0.05, partially reproduced
    when two do, not reproduced otherwise. Printed medians, quartiles 1 to 4, are 4.66, 7.32, 6.46 and
    5.93 s (speed), 4.86, 7.75, 6.95 and 6.20 s (duration), 5.45, 5.52, 7.61 and 6.30 s (dF/F).
- id: fig2f-area-peak-matched-speed
  statement: With runs matched by speed, the peak ACh increase is higher in SS and MO than in VIS, and
    does not differ between SS and MO.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2F
  quote: was significantly higher in the SS and MO than in the VIS when matching by run speed
  statistics:
  - about: median peak dF/F across areas, matched by run speed
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 150 runs in each area
  - about: VIS against SS, and VIS against MO
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  - about: SS against MO
    test: Kruskal-Wallis test
    p: 0.389
  expected:
  - quantity: median peak dF/F, VIS (printed in the figure)
    value: 9.62
    tolerance: 0.96
    unit: "%"
  - quantity: median peak dF/F, SS (printed in the figure)
    value: 13.32
    tolerance: 1.33
    unit: "%"
  - quantity: median peak dF/F, MO (printed in the figure)
    value: 14.73
    tolerance: 1.47
    unit: "%"
  criterion: Runs matched across areas by mean speed over the entire run (Figure 2F legend) to 150 per
    area (O4); peak dF/F per run (O2); Kruskal-Wallis overall and per pair (M5). Reproduced when the
    overall test and VIS against SS and VIS against MO have p < 0.05 with VIS lowest, SS against MO has
    p >= 0.05, and the medians are within tolerance. Partially reproduced when VIS is significantly
    lower than at least one of the two areas but another part fails.
- id: fig2f-area-peak-matched-duration
  statement: With runs matched by duration, the peak ACh increase is higher in MO than in SS or VIS,
    and does not differ between VIS and SS.
  source: Results, Changes in ACh levels surrounding periods of locomotion; Figure 2F
  quote: significantly higher in the MO than in the SS or VIS when matching by run duration
  statistics:
  - about: median peak dF/F across areas, matched by run duration
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 150 runs in each area
  - about: VIS against MO
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  - about: SS against MO
    test: Kruskal-Wallis test
    p: 0.012
  - about: VIS against SS
    test: Kruskal-Wallis test
    p: 0.11
  expected:
  - quantity: median peak dF/F, VIS (printed in the figure)
    value: 10.04
    tolerance: 1.0
    unit: "%"
  - quantity: median peak dF/F, SS (printed in the figure)
    value: 10.47
    tolerance: 1.05
    unit: "%"
  - quantity: median peak dF/F, MO (printed in the figure)
    value: 14.84
    tolerance: 1.48
    unit: "%"
  criterion: As fig2f-area-peak-matched-speed, with runs matched by total run duration. Reproduced when
    the overall test and MO against VIS and MO against SS have p < 0.05 with MO highest, VIS against SS
    has p >= 0.05, and the medians are within tolerance. Partially reproduced when MO is significantly
    higher than at least one of the two areas but another part fails.
- id: figs2b-dilation-durations
  statement: During quiescence, the median dilation lasts 1.55 s and the median constriction 1.75 s, and
    73% of dilations last 2 s or less.
  source: Figure S2B
  inferred: Read from the supplement (Figure S2B and its legend); no sentence of the main text states
    these numbers.
  expected:
  - quantity: median dilation duration
    value: 1.55
    tolerance: 0.16
    unit: s
  - quantity: median constriction duration
    value: 1.75
    tolerance: 0.18
    unit: s
  - quantity: dilations lasting 2 s or less
    value: 73
    tolerance: 7.3
    unit: "%"
  criterion: Dilations and constrictions as in M2, during quiescence (M1). Which recordings are pooled is
    not said; the readings are (a) all recordings of the three areas and the axon recordings, and (b)
    the GRAB-ACh recordings alone. Reproduced when the three values are within tolerance under one
    reading; partially reproduced when two are.
- id: fig3a-ach-tracks-dilations
  statement: During quiescence, ACh rises with small pupil dilations in VIS, SS and MO, and the rise
    precedes the dilation.
  source: Results, Changes in ACh levels surrounding dilation events during quiescence; Figure 3A
  quote: We found that ACh fluctuations during quiet wakefulness were tightly tracked by small pupil
    dilations ... cortical ACh levels are correlated with and precede pupil dilation
  criterion: Dilations (M2) during quiescence (M1) in each area, dilation-triggered mean dF/F in the 2 s
    each side of onset (M3, M4). In each area the mean trace has its minimum before dilation onset and
    then rises to a maximum after onset that exceeds the minimum by more than the SEM. Reproduced when
    this holds in all three areas, partially in two.
- id: fig3b-coherence-quiescence
  statement: During quiescence, ACh is coherent with pupil size in all three areas, with a broad peak
    below 0.1 Hz.
  source: Figure 3B and its legend; Results, Changes in ACh levels surrounding dilation events during
    quiescence
  quote: Mean coherence between pupil radius and ACh in different brain areas during quiescence. Across
    areas, coherences exhibited a broad peak at lower frequencies (<0.1 Hz)
  criterion: Coherence as in the Methods (Coherence and cross-correlation), unfiltered radius with NaNs
    interpolated and unfiltered detrended fluorescence, discrete prolate spheroidal windows of 1 min
    (1,200 samples, so 20 Hz), overlap 1,100, half-bandwidth 4, averaged over recordings per area. How
    quiescent stretches were windowed is not said; the readings are (a) windows wholly inside
    quiescence, (b) the quiescent samples joined end to end. Reproduced when in each area the
    mean coherence is highest below 0.1 Hz and its mean there exceeds that between 0.1 and 1 Hz;
    partially reproduced when this holds in two areas. The figure's peak heights, about 0.55 to 0.63,
    are read by eye and are shown for comparison only.
- id: figs3a-coherence-full-scans
  statement: ACh is also highly coherent with pupil size in all three areas when periods of running
    are included.
  source: Results, Changes in ACh levels surrounding dilation events during quiescence; Figure S3A
  quote: ACh activity was highly coherent with pupil size across brain regions, both during quiescence (
    Figure 3B ) and when including periods of locomotion ( Figure S3A )
  criterion: As fig3b-coherence-quiescence, over full recordings. The paper sets no threshold for "highly".
    Reproduced when in each area the mean coherence below 0.1 Hz exceeds that of the same recordings
    with the radius circularly shifted (a standard control, chosen here), and exceeds the mean between
    0.1 and 1 Hz; partially reproduced when this holds in two areas. The figure reads about 0.65 at the
    lowest frequencies.
- id: fig3c-peak-by-dilation-size
  statement: In VIS, larger dilations come with larger ACh increases, with all pairs of magnitude
    quartiles different.
  source: Results, Changes in ACh levels surrounding dilation events during quiescence; Figure 3C
  quote: we found that larger dilation periods were accompanied by larger ACh increases
  statistics:
  - about: median peak dF/F across dilation magnitude quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 1,563 to 1,564 VIS dilations in each bin
  - about: every pair of quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: median peak dF/F, magnitude quartile 1 (printed in the figure)
    value: 1.48
    tolerance: 0.15
    unit: "%"
  - quantity: median peak dF/F, magnitude quartile 2 (printed in the figure)
    value: 1.8
    tolerance: 0.18
    unit: "%"
  - quantity: median peak dF/F, magnitude quartile 3 (printed in the figure)
    value: 2.37
    tolerance: 0.24
    unit: "%"
  - quantity: median peak dF/F, magnitude quartile 4 (printed in the figure)
    value: 3.42
    tolerance: 0.34
    unit: "%"
  criterion: All VIS dilations during quiescence (M1, M2) in quartiles of magnitude (O6); peak dF/F per
    dilation (O2, M4); Kruskal-Wallis overall and per pair (M5). Reproduced when the overall test and
    every pair have p < 0.05, the medians rise from quartile 1 to 4 and are within tolerance. Partially
    reproduced when the overall test is significant and quartile 4 exceeds quartile 1 but another part
    fails.
- id: fig3c-lag-by-dilation-size
  statement: In VIS, larger dilations have a shorter lag between the ACh rise and dilation onset.
  source: Results, Changes in ACh levels surrounding dilation events during quiescence; Figure 3C
  quote: larger dilation periods were accompanied by larger ACh increases as well as a shorter lag between
    ACh rise and dilation onset
  statistics:
  - about: median rise time across dilation magnitude quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 1,563 to 1,564 VIS dilations in each bin
  - about: every pair of quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: median rise time, magnitude quartile 1 (printed in the figure)
    value: -0.35
    tolerance: 0.05
    unit: s
  - quantity: median rise time, magnitude quartile 2 (printed in the figure)
    value: -0.3
    tolerance: 0.05
    unit: s
  - quantity: median rise time, magnitude quartile 3 (printed in the figure)
    value: -0.25
    tolerance: 0.05
    unit: s
  - quantity: median rise time, magnitude quartile 4 (printed in the figure)
    value: -0.2
    tolerance: 0.05
    unit: s
  criterion: As fig3c-peak-by-dilation-size, with the rise time per dilation (O1) in the 2 s each side of
    onset. The tolerance is one sample at the 20 Hz of the pupil video, the step of the printed medians,
    as 10% would be finer than the sampling. Reproduced when the overall test and every pair have p <
    0.05, the medians move toward onset from quartile 1 to 4 and are within tolerance. Partially
    reproduced when the overall test is significant and quartile 4 rises later than quartile 1 but
    another part fails.
- id: fig3d-lag-by-area
  statement: With dilations matched by magnitude, the ACh rise leads dilation onset by less in VIS than
    in SS and MO, which do not differ.
  source: Results, Changes in ACh levels surrounding dilation events during quiescence; Figure 3D
  quote: our results suggest that dilation-linked ACh increases had a shorter lag in the VIS
  statistics:
  - about: median rise time across areas
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 3,069 dilations in each area
  - about: VIS against SS, and VIS against MO
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  - about: SS against MO
    test: Kruskal-Wallis test
    p: 0.617
  expected:
  - quantity: median rise time, VIS (printed in the figure)
    value: -0.25
    tolerance: 0.05
    unit: s
  - quantity: median rise time, SS (printed in the figure)
    value: -0.35
    tolerance: 0.05
    unit: s
  - quantity: median rise time, MO (printed in the figure)
    value: -0.35
    tolerance: 0.05
    unit: s
  criterion: Dilations during quiescence matched across areas by magnitude (O4, O6) to 3,069 per area, the
    MO total; rise time per dilation (O1); Kruskal-Wallis overall and per pair (M5). The tolerance is
    one sample at 20 Hz, as in fig3c-lag-by-dilation-size. Reproduced when the overall test and VIS
    against SS and VIS against MO have p < 0.05 with VIS closest to onset, SS against MO has p >= 0.05,
    and the medians are within tolerance. Partially reproduced when VIS is significantly closer to
    onset than at least one area but another part fails.
- id: fig3d-peak-by-area
  statement: With dilations matched by magnitude, the size of the ACh increase differs between all three
    areas (printed medians, VIS lowest and MO highest).
  source: Results, Changes in ACh levels surrounding dilation events during quiescence; Figure 3D
  quote: the magnitude of this increase differed significantly across all three areas
  statistics:
  - about: median peak dF/F across areas
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 3,069 dilations in each area
  - about: every pair of areas
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: median peak dF/F, VIS (printed in the figure)
    value: 2.16
    tolerance: 0.22
    unit: "%"
  - quantity: median peak dF/F, SS (printed in the figure)
    value: 2.46
    tolerance: 0.25
    unit: "%"
  - quantity: median peak dF/F, MO (printed in the figure)
    value: 3.56
    tolerance: 0.36
    unit: "%"
  criterion: As fig3d-lag-by-area, with peak dF/F per dilation (O2). Reproduced when the overall test and
    every pair have p < 0.05, the order is VIS, SS, MO from low to high, and the medians are within
    tolerance. Partially reproduced when the overall test is significant but a pair, the order or a
    value fails. The Discussion (paragraph 3) says instead that these increases were larger in VIS than
    in the anterior areas, against Figure 3D; the direction found is to be reported against both.
- id: fig4a-axons-precede-ach
  statement: In simultaneous recordings, axon activity changes before ACh both at the onset and at the
    offset of running.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 1; Figure 4A
  quote: we observed that changes in axon activity preceded changes in ACh activity both at the onset and
    offset of running
  criterion: All runs of the axon recordings (194 from 20 ROIs in the paper), onset- and offset-triggered
    mean dF/F of both signals (M1, M3, M4). The panel has no test. Reproduced when the mean axon trace
    reaches half of its rise from pre-onset minimum to peak earlier than the mean ACh trace, and after
    offset falls halfway to its lowest value within 15 s earlier than the ACh trace (half times are a
    standard choice); partially reproduced when one of the two holds.
- id: fig4b-axon-rises-earlier
  statement: Around isolated runs, axon activity starts to rise about 1.03 s before ACh.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 1; Figure 4B
  quote: we found that axon activity began increasing 1.03 s before the rise in ACh
  statistics:
  - about: median rise time, axons against ACh
    test: Kruskal-Wallis test
    p: 0.019
    n: 78 runs from 19 ROIs
  expected:
  - quantity: lead of the axon rise over the ACh rise
    value: 1.03
    tolerance: 0.1
    unit: s
  - quantity: median rise time, ACh (printed in the figure)
    value: -0.43
    tolerance: 0.05
    unit: s
  - quantity: median rise time, axons (printed in the figure)
    value: -1.44
    tolerance: 0.14
    unit: s
  criterion: Runs of the axon recordings with no running in the 15 s before onset (Results); rise time per
    run and signal in the 5 s each side of onset (O1); Kruskal-Wallis between the signals (M5). The
    tolerance for the ACh median is one sample at 20 Hz. The lead can be read as (i) the difference of
    the two medians, 1.01 s in the figure, or (ii) the median or (iii) the mean of the per-run
    differences. Reproduced when p < 0.05 with axons earlier, and the lead and both medians are within tolerance;
    partially reproduced when p < 0.05 with axons earlier but a value fails.
- id: fig4b-axon-decays-faster
  statement: After isolated runs, ACh sensor fluorescence decays about 4.4 times as slowly as axon
    activity.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 1; Figure 4B
  quote: GRAB-ACh fluorescence decayed 4.4 times as slow as the GCaMP axon activity after running
  statistics:
  - about: median decay tau, axons against ACh
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 38 runs from 19 ROIs
  expected:
  - quantity: ratio of ACh to axon decay tau
    value: 4.4
    tolerance: 0.44
  - quantity: median decay tau, ACh (printed in the figure)
    value: 8.81
    tolerance: 0.88
    unit: s
  - quantity: median decay tau, axons (printed in the figure)
    value: 1.81
    tolerance: 0.18
    unit: s
  criterion: Runs of the axon recordings with no running in the 15 s after offset (Results); tau per run
    and signal (O3); Kruskal-Wallis between the signals (M5). The sensor is rACh, though the sentence
    says GRAB-ACh. The ratio can be read as (i) the ratio of the medians, 4.9 in the figure, (ii) the
    median of per-run ratios or (iii) the ratio of the means. Reproduced when p < 0.05 with ACh slower,
    and the ratio and both medians are within tolerance; partially reproduced when p < 0.05 with ACh
    slower but a value fails.
- id: fig4c-peaks-by-run-speed
  statement: Faster runs come with larger increases of both axon activity and ACh.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 2; Figure 4C
  quote: When binning by average run speed, we found that faster runs resulted in a larger increase in axon
    activity as well as ACh measured with the fluorescent sensor
  statistics:
  - about: median peak axon dF/F across speed quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 32 to 33 runs in each bin
  - about: median peak ACh dF/F across speed quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 32 to 33 runs in each bin
  expected:
  - quantity: median peak axon dF/F, speed quartile 1 (printed in the figure)
    value: 26.45
    tolerance: 2.65
    unit: "%"
  - quantity: median peak axon dF/F, speed quartile 4 (printed in the figure)
    value: 91.05
    tolerance: 9.1
    unit: "%"
  - quantity: median peak ACh dF/F, speed quartile 1 (printed in the figure)
    value: 4.47
    tolerance: 0.45
    unit: "%"
  - quantity: median peak ACh dF/F, speed quartile 4 (printed in the figure)
    value: 20.58
    tolerance: 2.06
    unit: "%"
  criterion: Runs of the axon recordings (O5) in quartiles of mean run speed; peak dF/F per run and signal
    (O2); Kruskal-Wallis per signal (M5). Reproduced when both tests have p < 0.05, quartile 4 exceeds
    quartile 1 in both signals and the values are within tolerance; partially reproduced when that
    holds without the values, or for one signal. The other printed medians are 31.98 and 56.40 (axons)
    and 4.29 and 6.35 (ACh); pairwise tests are reported. Edges in Figure S1 are 1.15, 1.57 and 2.31
    cm/s.
- id: fig4d-peaks-by-run-duration
  statement: Longer runs come with larger increases of both axon activity and ACh.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 2; Figure 4D
  quote: longer runs resulted in higher-magnitude axon and GRAB-ACh activity
  statistics:
  - about: median peak axon dF/F across duration quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 32 runs in each bin
  - about: median peak ACh dF/F across duration quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 32 runs in each bin
  expected:
  - quantity: median peak axon dF/F, duration quartile 1 (printed in the figure)
    value: 18.31
    tolerance: 1.83
    unit: "%"
  - quantity: median peak axon dF/F, duration quartile 4 (printed in the figure)
    value: 89.85
    tolerance: 8.99
    unit: "%"
  - quantity: median peak ACh dF/F, duration quartile 1 (printed in the figure)
    value: 3.21
    tolerance: 0.32
    unit: "%"
  - quantity: median peak ACh dF/F, duration quartile 4 (printed in the figure)
    value: 10.44
    tolerance: 1.04
    unit: "%"
  criterion: As fig4c-peaks-by-run-speed, with quartiles of run duration. The other printed medians are
    41.33 and 60.08 (axons) and 5.41 and 9.60 (ACh). Edges in Figure S1 are 2.90, 6.00 and 11.04 s.
- id: fig4e-ach-peak-lags-with-duration
  statement: The longer the run, the later the ACh peak comes after the axon peak of the same run.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 2; Figure 4E,
    left
  quote: For longer run periods, the peak in ACh activity occurred significantly later than the peak in axon
    activity for that same run period
  statistics:
  - about: time of ACh peak after axon peak across duration quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 32 runs in each bin
  expected:
  - quantity: median lag, duration quartile 1 (printed in the figure)
    value: 1.09
    tolerance: 0.11
    unit: s
  - quantity: median lag, duration quartile 2 (printed in the figure)
    value: 2.76
    tolerance: 0.28
    unit: s
  - quantity: median lag, duration quartile 3 (printed in the figure)
    value: 3.64
    tolerance: 0.36
    unit: s
  - quantity: median lag, duration quartile 4 (printed in the figure)
    value: 10.39
    tolerance: 1.04
    unit: s
  criterion: The runs and duration bins of fig4d-peaks-by-run-duration; per run, the time of the ACh
    maximum minus that of the axon maximum; Kruskal-Wallis over bins (M5). The window searched for the
    maxima is not given. Figure 4E shows peaks before onset and after offset, so it is wider than the
    run; the readings are (a) 5 s before to 20 s after onset, the window of Figure 4D, and (b) 5 s
    before onset to 15 s after offset, the windows of Figure 4B. Reproduced when p < 0.05, the medians
    rise from quartile 1 to 4 and are within tolerance; partially reproduced when p < 0.05 and quartile
    4 exceeds quartile 1 but another part fails.
  depends_on:
  - fig4d-peaks-by-run-duration
- id: fig4e-peak-location-in-run
  statement: Axon activity peaks early in the run (4.8% of its length) and ACh just after its end
    (110.4%).
  source: Figure 4E legend, right; Results, Temporal relationship between ACh and cholinergic axon
    activity, paragraph 2
  quote: Axon traces peaked early, at 4.8% of the run (median across axons), whereas ACh signals peaked
    later, at 110.4% of the run
  expected:
  - quantity: median location of the axon peak in the run
    value: 4.8
    tolerance: 0.48
    unit: "% of run"
  - quantity: median location of the ACh peak in the run
    value: 110.4
    tolerance: 11.0
    unit: "% of run"
  criterion: Peak times as in fig4e-ach-peak-lags-with-duration (same two windows), as a percentage of the
    run with 0 at onset and 100 at offset (legend). The median can be over (i) runs, as the axis of the
    histogram counts, or (ii) ROIs, after a median per ROI ("median across axons"). Reproduced when both
    values are within tolerance under one reading; partially reproduced when the axon peak falls in the
    first quarter of the run and the ACh peak after its end (bounds set here) but a value fails.
  depends_on:
  - fig4e-ach-peak-lags-with-duration
- id: fig4f-axon-rise-leads-at-dilation
  statement: Around dilations during quiescence, axon activity starts to rise about 200 ms before ACh.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 3; Figure 4F
  quote: With respect to dilation onset, axon activity began increasing about 200 ms before ACh sensor
    activity
  statistics:
  - about: median rise time, axons against ACh
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 1,525 dilations from 16 ROIs
  expected:
  - quantity: lead of the axon rise over the ACh rise
    value: 0.2
    tolerance: 0.05
    unit: s
  - quantity: median rise time, ACh (printed in the figure)
    value: -0.3
    tolerance: 0.05
    unit: s
  - quantity: median rise time, axons (printed in the figure)
    value: -0.45
    tolerance: 0.05
    unit: s
  criterion: Dilations during quiescence of the axon recordings (M1, M2); rise time per dilation and signal
    (O1); Kruskal-Wallis between the signals (M5). The tolerance is one sample at 20 Hz; the printed
    medians themselves give 0.15 s. The lead is read as (i) the difference of the medians, (ii) the median or (iii) the mean of
    the per-dilation differences. Reproduced when p < 0.05 with axons earlier and all values are within
    tolerance; partially reproduced when p < 0.05 with axons earlier but a value fails.
- id: fig4g-peaks-by-dilation-size
  statement: Larger dilations come with larger increases of both axon activity and ACh.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 3; Figure 4G
  quote: larger dilations resulted in a significantly larger magnitude of both axon and ACh sensor
    fluorescence
  statistics:
  - about: median peak axon dF/F across dilation magnitude quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 381 to 382 dilations in each bin
  - about: median peak ACh dF/F across dilation magnitude quartiles
    test: Kruskal-Wallis test
    p: 0.001
    p_relation: "<"
    n: 381 to 382 dilations in each bin
  expected:
  - quantity: median peak axon dF/F, magnitude quartile 1 (printed in the figure)
    value: 32.43
    tolerance: 3.24
    unit: "%"
  - quantity: median peak axon dF/F, magnitude quartile 4 (printed in the figure)
    value: 43.58
    tolerance: 4.36
    unit: "%"
  - quantity: median peak ACh dF/F, magnitude quartile 1 (printed in the figure)
    value: 0.7
    tolerance: 0.07
    unit: "%"
  - quantity: median peak ACh dF/F, magnitude quartile 4 (printed in the figure)
    value: 1.57
    tolerance: 0.16
    unit: "%"
  criterion: The dilations of fig4f-axon-rise-leads-at-dilation in quartiles of magnitude (O6); peak dF/F
    per dilation and signal (O2); Kruskal-Wallis per signal (M5). Reproduced when both tests have p <
    0.05, quartile 4 exceeds quartile 1 in both and the values are within tolerance; partially
    reproduced when that holds without the values, or for one signal. The other printed medians are
    34.24 and 37.74 (axons) and 0.89 and 1.23 (ACh).
- id: figs3d-ach-pupil-crosscorrelation
  statement: Outside running, ACh has a higher cross-correlation with pupil size than axon activity has.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 3; Figure S3D
  quote: These smaller changes in ACh had a higher cross-correlation with pupil size than did axon activity
    ( Figure S3D )
  expected:
  - quantity: median peak cross-correlation with pupil during quiescence, ACh (printed in Figure S3D)
    value: 0.379
    tolerance: 0.038
  - quantity: median peak cross-correlation with pupil during quiescence, axons (printed in Figure S3D)
    value: 0.145
    tolerance: 0.015
  criterion: Cross-correlation as in the Methods (Coherence and cross-correlation), unfiltered traces,
    radius with NaNs interpolated and fluorescence detrended, both normalized, peak within 2 s of zero
    lag, one value per scan. No test is reported. Judged during quiescence, joined end to end or
    averaged over quiescent stretches (not said, both shown). Reproduced when the ACh median exceeds the
    axon median and both are within tolerance; partially reproduced when only the order holds. Also
    printed and to be shown, full scans 0.469 against 0.210, and the smallest quartile of dilations and
    constrictions 0.372 against 0.260. Median lags are -0.150 s (ACh) and -0.850 s (axons) in quiescence.
- id: figs3bc-coherence-axons-and-ach
  statement: ACh is most coherent with pupil size below 0.1 Hz and axon activity between 0.1 and 1 Hz,
    both during quiescence and over full scans.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 3; Figures
    S3B and S3C
  quote: while rACh exhibited peak coherence with pupil size at lower frequencies (<0.1 Hz), both during
    quiescence and when accounting for running periods, cholinergic axon activity was most coherent with
    pupil size between 0.1 and 1Hz
  criterion: Coherence with the parameters and the two quiescence readings of fig3b-coherence-quiescence,
    for the axon and the rACh channel, averaged over scans. Reproduced when the mean coherence peaks
    below 0.1 Hz for rACh and between 0.1 and 1 Hz for axons, in both full scans and quiescence (four
    peaks); partially reproduced when three of the four hold.
- id: figs4-coherence-around-running
  statement: During quiescence axons and pupil are coherent near 0.5 Hz, while lower frequencies are
    more prominent when running periods are included.
  source: Results, Temporal relationship between ACh and cholinergic axon activity, paragraph 3; Figure S4
  quote: During quiescence we observed increased ~0.5 Hz coherence between axon and pupil, consistent with
    the timescale of pupil oscillations during resting periods, but lower frequencies encompassing the
    seconds-long running elevations in ACh were more prominent when running periods were included in the
    analysis
  criterion: Time-resolved coherence of axon activity and pupil with the parameters of the Methods, aligned
    to run onset from 30 s before to 30 s after (Figure S4B) and averaged over scans. The window that
    Figure S4 used is not given; (a) the 1 min window of the Methods, (b) a 10 s window, as the
    frequency bins of about 0.1 Hz in Figure S4 suggest. The band for "~0.5 Hz" is not given; it is read
    as 0.3 to 0.6 Hz, the bright band of the figure. Reproduced when the mean coherence in that band is higher 30 to 15 s
    before run onset than 0 to 15 s after it, and the share of ACh and pupil coherence below 0.1 Hz is
    larger in full scans than in quiescence; partially reproduced when one of the two holds.
- id: fig5b-ach-falls-with-distance
  statement: Spike-triggered rACh responses are weaker the farther the pixels are from the nearest axon.
  source: Results, Spatial relationship between ACh and cholinergic axons and temporal modeling, paragraph 1;
    Figure 5B
  quote: we found that stronger rACh responses were observed closer to the nearest axon ( Figure 5B ), with
    weaker responses from more distant pixels (monotonic decrease, Spearman’s rank correlation coefficient
    = −0.066, p < 0.001 )
  statistics:
  - test: Spearman rank order correlation
    statistic: rho = -0.066
    p: 0.001
    p_relation: "<"
    n: 6,747 spikes from 23 recordings
  expected:
  - quantity: Spearman correlation of response with distance bin
    value: -0.066
    tolerance: 0.0066
  - quantity: response in distance bin 1 relative to bin 0 (printed in the figure)
    value: -71.82
    tolerance: 7.2
    unit: "%"
  - quantity: response in distance bin 5 relative to bin 0 (printed in the figure)
    value: -80.75
    tolerance: 8.1
    unit: "%"
  criterion: Needs rACh fluorescence per distance bin, so either the movies or traces of the six ROIs (bin 0
    the axon mask; bins 1 to 5 split at 3.32, 6.69, 11.00 and 17.38 um, Figure S1). Spikes are samples
    at or above the 96th percentile of the axon trace deconvolved with a non-negative matrix
    factorization algorithm (Methods, reference 55; its parameters are not given, so the algorithm's
    defaults are used and said to be so), kept when no other spike falls within 0.5 s (legend). rACh as
    in M3 with the 2 Hz filter, 0.5 s each side of the spike. The response is dF/F at the time of the
    bin 0 peak (legend). The correlation is over spikes and bins, taken (a) over bins 1 to 5, the bins
    the figure's bracket spans, or (b) over bins 0 to 5. Reproduced when the mean response falls from
    each bin to the next, the correlation is negative with p < 0.05 and the values are within tolerance;
    partially reproduced when the correlation is negative with p < 0.05 but the order or a value fails.
- id: fig5b-rise-time-same-across-distance
  statement: The time of the spike-triggered rACh rise does not differ between distance bins, with a
    median of -0.2 s in every bin.
  source: Figure 5B legend, bottom right
  quote: time of spike-triggered rACh rise. Median value for every bin is −0.2 s
  expected:
  - quantity: median rise time in every distance bin
    value: -0.2
    tolerance: 0.05
    unit: s
  criterion: The spikes and traces of fig5b-ach-falls-with-distance; rise time per spike and bin (O1); a
    Kruskal-Wallis test over bins (M5). The figure marks the comparison "n.s." without a p-value. A
    claim of absence, judged under O1 (a), reproduced when p >= 0.05 and each median is within
    tolerance (one sample at 20 Hz); partially reproduced when p >= 0.05 and a median fails; not
    reproduced when p < 0.05.
  depends_on:
  - fig5b-ach-falls-with-distance
- id: fig5d-example-prediction
  statement: In an example recording, the model driven by axon activity predicts rACh with a correlation
    of 0.97.
  source: Results, Spatial relationship between ACh and cholinergic axons and temporal modeling, paragraph 2;
    Figure 5D
  quote: Pearson correlation ρ = 0.97 between observed and predicted rACh
  expected:
  - quantity: Pearson correlation in the example recording
    value: 0.97
    tolerance: 0.097
  criterion: The model of fig5g-axon-model-accuracy. The example recording is not identified, so the best
    recording is taken (0.97 is also the highest point of Figure 5G). Reproduced when its correlation is
    within tolerance.
  depends_on:
  - fig5g-axon-model-accuracy
- id: fig5g-axon-model-accuracy
  statement: Across recordings, a model with a sigmoid and an exponential rise and decay predicts rACh from
    axon activity with a mean correlation of 0.8 and explains about 60% of its variance.
  source: Results, Spatial relationship between ACh and cholinergic axons and temporal modeling, paragraph 2;
    Figure 5G
  quote: Across all recordings, the algorithm could accurately predict rACh fluorescence ( ρ ¯ = 0.8 ± 0.2 ;
    Figure 5G ) and explain a significant amount of the rACh variance ( ρ ¯ 2 = 0.6 ± 0.2 )
  expected:
  - quantity: mean Pearson correlation over recordings
    value: 0.8
    tolerance: 0.2
  - quantity: mean squared correlation over recordings
    value: 0.6
    tolerance: 0.2
  criterion: Methods, Axonal to ACh predictive modeling. Axon dF/F passes through a sigmoid with shift theta
    and slope sigma, is convolved with a normalized release function of amplitude A, rise tau_r and
    decay tau_d, then with exp(-t/0.58 s) of unit area. The five parameters are fitted per recording by
    an interior-point search of 150 iterations minimizing the RMSE to the recorded rACh, and accuracy is
    measured on the fitted recording. The sigmoid is printed with an ambiguous exponent and is read as
    1/(1 + exp(-(F - theta)/sigma)), as the Methods' description of theta requires. Not given are (1) the
    scaling, axon dF/F from 0 to 1 (axis of Figure 5C and 5E), taken as (a) minimum to maximum per
    recording or (b) division by the maximum ("% of max", Figure 5D), and (2) the starting values and
    bounds, for which several starts are run and the lowest RMSE kept (a standard choice). Filtering is
    as in M3. The tolerance is the paper's spread. Reproduced when both means are within tolerance.
- id: fig5ef-axon-model-parameters
  statement: The fitted model has a sigmoid shifted to the right, a near-instant release and a decay over
    about 12 s.
  source: Results, Spatial relationship between ACh and cholinergic axons and temporal modeling, paragraph 2;
    Figure 5E and 5F
  quote: Overall, we found that the optimization algorithm predicted a slightly right-shifted sigmoidal (i.e.,
    more calcium required for a response; Figure 5E ) and a rapid release ( τ r ∼ 0 ) with decay over
    seconds ( τ r ∼ 12 s ; Figure 5F )
  expected:
  - quantity: decay time tau_d
    value: 12
    tolerance: 5
    unit: s
  - quantity: sigmoid shift theta (printed in the figure)
    value: 0.6
    tolerance: 0.1
  - quantity: sigmoid slope sigma (printed in the figure)
    value: 0.13
    tolerance: 0.09
  criterion: The fits of fig5g-axon-model-accuracy, parameters averaged over recordings (25 from 5 mice in
    the paper). The tolerance is the paper's spread as printed in the figure. Reproduced when the three
    means are within tolerance and the mean tau_r is below 0.1 s, a bound set here for "~0" (the figure
    prints 0.002 s); partially reproduced when tau_d is within tolerance and one other part fails.
  depends_on:
  - fig5g-axon-model-accuracy
- id: fig6b-puff-deconvolved
  statement: Deconvolving the response to an ACh puff gives a faster rise and return to baseline than the
    sensor trace shows.
  source: Results, Deconvolution of GRAB-ACh sensors; Figure 6B
  quote: Applying this deconvolution approach to ACh puffs (as in Figure 1 ) yielded the expected faster rise
    and return to baseline of [ACh] compared with the GRAB-ACh sensor
  criterion: A 100 uM puff trace deconvolved as in M6. Shown for one puff that is not identified, so all
    100 uM puffs are used. Reproduced when the deconvolved trace reaches its peak earlier than the
    sensor trace, and falls to half its peak earlier, in the mean over puffs; partially reproduced when
    one of the two holds.
- id: fig6d-running-little-changed
  statement: Deconvolution does not substantially change the timing of the ACh rise before running or of
    the decay after it.
  source: Figure 6D legend; Results, Deconvolution of GRAB-ACh sensors
  quote: Deconvolution does not substantially alter the timing of ACh increases before running or decay after
    running
  criterion: All runs in VIS recordings (legend), onset- and offset-triggered GRAB-ACh and deconvolved ACh
    (M1, M3, M4, M6). No test or number is reported. A claim of absence with no test in the paper, so
    the paper's own test for timing (Kruskal-Wallis on medians, M5) is applied to rise time (O1) and
    tau (O3) between the two traces, an assumption. Reproduced when neither differs with p < 0.05,
    partially when one does, not reproduced when both do. The size of each difference is given beside
    the sensor's 0.58 s off time.
- id: fig6f-dilation-sooner
  statement: Around dilations in VIS, deconvolved ACh rises and peaks sooner than GRAB-ACh fluorescence.
  source: Figure 6F legend; Results, Deconvolution of GRAB-ACh sensors
  quote: Deconvolved ACh rises and peaks sooner than is indicated by GRAB-ACh fluorescence
  criterion: All VIS dilations during quiescence, mean dilation-triggered GRAB-ACh and deconvolved ACh in
    the 2 s each side of onset (M1 to M4, M6). Reproduced when the mean deconvolved trace has both its
    minimum before the rise and its later maximum earlier than the mean GRAB-ACh trace; partially
    reproduced when one is earlier. Magnitudes are not compared, as the legend says.
- id: fig6g-order-preserved
  statement: After deconvolving both signals, axon activity still precedes ACh around dilations, by a
    similar lag.
  source: Figure 6G legend; Results, Deconvolution of GRAB-ACh sensors
  quote: After deconvolution, the order of axon activity and ACh activity revealed in previous experiments is
    preserved
  criterion: Dilations of the axon recordings during quiescence; rACh deconvolved as in M6 (0.58 s, with
    0.245 s as the code's variant) and axon GCaMP deconvolved. How the GCaMP trace was deconvolved here is
    not said; the readings are (a) the non-negative factorization of the spike analysis (Methods,
    reference 55) and (b) the Wiener method of M6 with a GCaMP8s decay the paper does not state, which
    is run only if a decay time is sourced and named as an assumption. Reproduced when the minimum before
    the rise comes earlier in the mean deconvolved axon trace than in the mean deconvolved ACh trace.
    The lag before and after deconvolution is reported for the "similar" lag of the Results.
- id: fig6h-spike-sooner
  statement: Around spikes in the axon trace, deconvolved ACh rises and peaks sooner than the sensor
    fluorescence.
  source: Figure 6H legend; Results, Deconvolution of GRAB-ACh sensors
  quote: Again, deconvolved ACh rises and peaks sooner than what is indicated by GRAB-ACh fluorescence
  criterion: All spikes (45,669 in the paper) defined as in fig5b-ach-falls-with-distance (96th percentile of
    the deconvolved axon trace) but without the isolation rule, as the larger count implies; rACh and
    deconvolved ACh (M6), with a 1 Hz lowpass (left panel) and unfiltered (right panel). Reproduced when
    the mean deconvolved trace has both its minimum and its later maximum earlier than the mean rACh
    trace in the filtered version; partially reproduced when one is earlier. The unfiltered version is
    shown.
- id: methods-lambda-by-state
  statement: The regularization parameter chosen for deconvolution is slightly larger for entire scans than
    for stationary periods, by 11.3% on average.
  source: STAR Methods, GRAB-ACh deconvolution, Deconvolution, last paragraph
  quote: Although this ‘optimal’ value of lambda was slightly larger computed over entire scans vs.
    stationary-only periods ( p < 10 − 10 ; Wilcoxon test), the size of this difference was fairly small
    (mean ... 11.3%)
  statistics:
  - test: Wilcoxon test
    p: 1.0e-10
    p_relation: "<"
  expected:
  - quantity: mean difference in lambda, entire scans against stationary periods
    value: 11.3
    tolerance: 1.13
    unit: "%"
  criterion: Lambda per scan as in M6, once on the entire trace and once on its quiescent samples (M1), and
    a Wilcoxon signed-rank test over scans. In the code's form the parameter W stands where lambda
    squared stands in the Methods, so the difference is read for (a) lambda and (b) W. Reproduced when
    p < 0.05 with entire scans larger and the mean difference is within tolerance; partially reproduced
    when only the value fails.
- id: fig7b-lstm-training-accuracy
  statement: An LSTM given pupil size, running speed and their derivatives reproduces GRAB-ACh in the
    training recordings with a mean correlation of 0.73, explaining 57% of the variance.
  source: Results, Prediction of GRAB-ACh activity from locomotion and pupil size; Figure 7B
  quote: The statistical model was able to reproduce the GRAB-ACh from training recordings ( ρ ¯ = 0.73 ±
    0.01 ; Figure 7B ), explaining over 50% of the GRAB-ACh variance ( ρ ¯ 2 = 0.57 ± 0.01 )
  expected:
  - quantity: mean correlation over training epochs
    value: 0.73
    tolerance: 0.073
  - quantity: mean squared correlation over training epochs
    value: 0.57
    tolerance: 0.057
  criterion: Methods, Behavioral to ACh predictive modeling. An input layer, an LSTM layer with a memory of
    about 8.5 s, a fully connected 256-node layer, 10% dropout and a fully connected output; about 2 min
    epochs; Adam, 150 iterations, minimizing the RMSE; correlation of predicted and observed GRAB-ACh per
    epoch. The recordings are all GRAB-ACh ones (104 from 24 mice). The 10% tolerance is used because
    0.01 fits an SEM over 834 epochs, not the spread between model fits. Open, with readings, are (1) the
    90/10 split, (a) by recording, as the Methods say, or (b) by epoch, as the counts of 834 and 93
    epochs over "104 recordings" suggest; (2) the scaling of the signals, (a) to the maximum per
    recording ("% of max", Figure 7A) or (b) z-scored per recording; (3) an iteration, (a) a pass through
    the training data or (b) one gradient step. The LSTM's number of units, the learning rate, the batch
    size and the sampling rate are not given; standard choices are used and said to be so. Reproduced
    when both values are within tolerance under one reading.
- id: fig7c-model-beats-behavior
  statement: The model's prediction correlates with GRAB-ACh better than pupil size alone does in 81.4% of
    training epochs, and better than treadmill speed alone in 97.8%.
  source: Figure 7C legend; Results, Prediction of GRAB-ACh activity from locomotion and pupil size
  quote: correlation between pupil size and observed GRAB-ACh versus correlation between predicted and
    observed GRAB-ACh (81.4% above the diagonal). Bottom; the same comparison but instead with treadmill
    speed (97.8% above the diagonal)
  expected:
  - quantity: training epochs where the model exceeds the pupil correlation
    value: 81.4
    tolerance: 8.1
    unit: "%"
  - quantity: training epochs where the model exceeds the speed correlation
    value: 97.8
    tolerance: 9.8
    unit: "%"
  criterion: The model and training epochs of fig7b-lstm-training-accuracy, with the Pearson correlation of
    raw pupil size, or treadmill speed, and GRAB-ACh in the same epochs. Reproduced when both shares
    are within tolerance; partially reproduced when both exceed 50% but one is outside.
  depends_on:
  - fig7b-lstm-training-accuracy
- id: fig7d-held-out-accuracy
  statement: The model predicts GRAB-ACh in held-out data as well as in training data, explaining 57% of the
    variance.
  source: Results, Prediction of GRAB-ACh activity from locomotion and pupil size; Figure 7D
  quote: Importantly, the model was able to correctly predict GRAB-ACh from behavior in unseen data (held-out
    validation dataset) at a performance matching training data ( Figure 7D , second from left; explained
    variance ρ ¯ 2 = 0.57 ± 0.23 )
  expected:
  - quantity: mean squared correlation over held-out epochs
    value: 0.57
    tolerance: 0.23
  criterion: The model of fig7b-lstm-training-accuracy evaluated on the held-out 10% (93 epochs in the
    paper), with the same readings; under reading (a) of the split no recording is in both sets. The
    tolerance is the paper's spread. Reproduced when the value is within tolerance and the held-out
    mean is within the paper's spread of the training mean, for "matching"; partially reproduced when one of the two holds.
    The result over several random splits is reported.
  depends_on:
  - fig7b-lstm-training-accuracy
- id: fig7d-both-variables-best
  statement: On held-out data, the model with pupil size and speed predicts GRAB-ACh better than pupil size
    alone, speed alone, circularly shuffled data, or periods outside running only.
  source: Results, Prediction of GRAB-ACh activity from locomotion and pupil size; Figure 7D
  quote: Using either behavioral metric (pupil or locomotion speed) independently led to a decrease in signal
    accuracy compared to using both variables, as did using a circularly shuffled dataset or only periods
    outside of running
  statistics:
  - about: pupil alone against pupil and speed
    test: paired t test
    p: 1.0e-5
    n: 93 held-out epochs
  - about: speed alone against pupil and speed
    test: paired t test
    p: 1.0e-7
    n: 93 held-out epochs
  - about: circularly shuffled data against pupil and speed
    test: paired t test
    p: 2.0e-34
    n: 93 held-out epochs
  - about: periods outside running against pupil and speed
    test: paired t test
    p: 3.0e-8
    n: 93 held-out epochs
  criterion: The model of fig7b-lstm-training-accuracy trained as well on pupil size and its derivative, and
    on speed and its derivative (Methods). Paired t tests of per-epoch correlations over the held-out
    epochs. Open are the null, (a) behavior circularly shifted against GRAB-ACh in the held-out epochs
    given to the trained model, or (b) a model retrained on shifted data; and the "still" case, (a) the
    trained model scored on the quiescent samples of the held-out epochs, or (b) a model trained and
    scored on quiescent samples. Reproduced when all four comparisons have p < 0.05 with the full model
    higher; partially reproduced when two or three do, the shuffled one among them.
  depends_on:
  - fig7b-lstm-training-accuracy
- id: fig7e-generalizes-across-areas
  statement: Models trained in one cortical area predict GRAB-ACh in the others as well as in their own,
    with more variability within an area than between areas.
  source: Results, Prediction of GRAB-ACh activity from locomotion and pupil size; Figure 7E
  quote: we found that the variability in model performance within a brain area was larger than the
    variability between areas ( Figure 7E ), and models trained and tested within or across areas performed
    equally well
  criterion: The model of fig7b-lstm-training-accuracy trained on the recordings of one area (VIS, SS or MO)
    and scored on held-out epochs of the same area and epochs of the other two, giving nine
    combinations of explained variance (squared correlation) with mean and spread, as in Figure 7E. No
    test is reported. Whether a panel title or an axis label names the training area is not said, so
    the nine values are read both ways. Reproduced when, for every training area, the difference between
    the area means is smaller than the SD over epochs within each area; partially reproduced when this
    holds for two of the three. The figure reads about 0.47 to 0.60 in all nine, with spreads of about
    0.25, by eye.
  depends_on:
  - fig7b-lstm-training-accuracy
- id: figs6-axon-segments-homogeneous
  statement: Responses to running are mostly similar across the axon segments within a scan.
  source: STAR Methods, Motion correction and selection of ROIs, paragraph 3; Figure S6
  quote: because responses to running were mostly homogeneous across all axon segments within a scan (
    Figure S6 ), a single mask which covered all visible axons was used
  criterion: Needs the axon movies. The axon mask of each scan is divided into 16 parts, segments under 200
    pixels are left out, and run onset-triggered GCaMP traces are made per segment, 5 s before to 10 s
    after onset (Figure S6). The paper shows this without a measure. Reproduced when, in more than half
    of the scans, the median pairwise correlation between the mean traces of the segments is above 0.5
    (a measure and bound set here, as the paper gives none for "mostly homogeneous").
- id: figs7b-artifact-with-depth
  statement: The dip in GRAB-ACh fluorescence at the onset of running is more prominent deeper in the
    cortex.
  source: STAR Methods, Characterization of and control for hemodynamic artifact, paragraph 1; Figures S7A
    and S7B
  quote: we’ve discovered that this dip is more prominent when recording at deeper cortical depths than at
    superficial depths ( Figures S7A and S7B )
  criterion: Scans with five simultaneous planes from 0 to 400 um (Figure S7A), run onset-triggered GRAB-ACh
    per plane (M1, M3, M4). No measure or test is given. The dip is read as the largest drop of the mean
    trace below an earlier value in the first 5 s after onset (a measure set here from the panel).
    Reproduced when the dip at 300 and 400 um is larger than at 0 and 100 um; partially reproduced when
    only the deepest plane exceeds the most superficial one.
- id: figs7df-correction-no-effect
  statement: Correcting the sensor trace with the mutant sensor does not change the peak, the rise time or
    the decay of the run-related signal, for rACh (two channels) or GRAB-ACh (two fields).
  source: STAR Methods, Characterization of and control for hemodynamic artifact, paragraph 2; Figures S7D
    and S7F
  quote: correcting the rACh trace with the mut trace did not result in qualitative or quantitative
    differences in the rACh signal ... While correcting the GRAB-ACh trace with the mut trace did remove the
    artifact from run onset, it again did not result in qualitative or quantitative differences in the
    GRAB-ACh signal
  criterion: The corrected trace is the sensor trace minus the mutant trace after matching their means
    outside running (Figure S7 legend). Runs, 24 from 6 ROIs in 1 mouse (rACh) and 45 from 8 ROIs in 3
    mice (GRAB-ACh). Maximum response (O2), rise time (O1) and tau (O3) of the sensor against the
    corrected trace, Kruskal-Wallis tests (legend), six in all. A claim of absence, judged under the (a)
    readings, reproduced when none has p < 0.05, partially reproduced when one does, not reproduced
    otherwise. Printed medians, sensor and corrected, are 25.68 and 25.37%, -1.77 and -1.80 s, 6.86
    and 6.86 s (rACh), and 5.10 and 5.28%, -0.12 and -0.89 s, 6.69 and 6.06 s (GRAB-ACh).
EOF
python tools/claims_check.py claims/neyhart-2024.yaml paper/*.txt; grep -n "—\|–\|[Rr]ather" claims/neyhart-2024.yaml
cd $TMPDIR; mkdir -p code/z; curl -sL -o code/z.zip https://zenodo.org/api/records/13362427/files/wiener_deconv-main.zip/content; unzip -qo code/z.zip -d code/z; for f in deconv.py causal_deconv.py README.md test_deconv.ipynb; do cmp code/z/wiener_deconv-main/$f code/wd/$f && echo same $f; done
```

Result: the fetched text is not kept.

**Agent**

The file passes the checker, and the Zenodo and GitHub code are identical. I'm doing a last consistency check, then counting for the report.

**Agent calls Bash**

```bash
sed -i 's/^# Code read. Zenodo 10.5281\/zenodo.13362427, the same project as github.com\/reimerlab\/wiener_deconv$/# Code read. Zenodo 10.5281\/zenodo.13362427, the same files as github.com\/reimerlab\/wiener_deconv/' claims/neyhart-2024.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/neyhart-2024.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')],sum(len(x.get('statistics',[])) for x in c))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids])
E
grep -n "Zenodo 10" claims/neyhart-2024.yaml; python tools/claims_check.py claims/neyhart-2024.yaml paper/*.txt; rm -rf $TMPDIR/sup $TMPDIR/code $TMPDIR/v $TMPDIR/scr; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/neyhart-2024.yaml`, and the claims checker finds no problems. It isn't committed.

## Text read
- **Main text:** I read the version of record (PMC11755675) from `paper/`: main text, STAR Methods and legends.
- **Supplement:** `paper/` has no PDF or supplement, and `papers/manifest.yaml` lists 0 supplements. I read Figures S1 to S7 and the main figure images from PubMed Central's open bucket. The supplement's md5 matches the one in the article's XML. I didn't watch the videos.
- **Code:** I read `reimerlab/wiener_deconv` at commit 1408ad4; its scripts, README and notebook match the Zenodo deposit. It covers only the deconvolution, not event detection, statistics, coherence, the axon-to-ACh model or the LSTM.
- **Dataset:** I didn't open any data or files.

## Claims
| | Claims |
|---|---|
| Total | 51 |
| With a quote | 50 |
| Inferred (Figure S2B, supplement only) | 1 |
| With statistics (45 entries) | 22 |
| With expected values | 29 |
| With a criterion | 51 |

Many expected values are medians printed only in the figures, and they are labelled that way.

## Details the paper leaves open
- **Time of rise:** trough of the trace, last upward baseline crossing, or steepest rise. The figures favor the trough.
- **Peak ΔF/F:** within the event, or within the plotted window. Figure 4E needs a wider window, with two readings.
- **Decay constant:** exponential fit with or without a constant offset.
- **Matching across areas:** nearest neighbor, or equal numbers per bin.
- **Runs entering the quartiles:** all runs, runs with a quiet window, or runs with 15 s of quiescence. The reported counts are well below the total number of runs.
- **Dilation magnitude:** change from start to end, or maximum within 2 s.
- **Coherence and cross-correlation:** how quiescent stretches are windowed or joined, and the Figure S4 window.
- **Figure 5B:** correlation over distance bins 1 to 5 or 0 to 5. The spike deconvolution settings are not given.
- **Axon-to-ACh model:** signal scaling (two readings), starting values and bounds. The printed sigmoid is ambiguous.
- **LSTM:** split by recording or by epoch, signal scaling, what an iteration is, and how the shuffled and "still" cases were run. Layer size, learning rate, batch size and sampling rate are missing.
- **Deconvolution:** the Methods and the code differ on the formula and on the rACh decay time (580 ms against 245 ms). The Methods are the main reading and the code is a variant.

Where the paper gives no measure or threshold, such as "highly coherent" or "mostly homogeneous", the criterion sets one and says so. The "partially reproduced" rules are also mine.

## Where the paper disagrees with itself
- **Dilation-linked ACh by area:** the Discussion says it is largest in visual cortex, but Figure 3D shows it smallest there. The claim follows the figure.
- **Figure 4B and 4F:** the text gives 1.03 s, 4.4 times and about 200 ms. The printed medians give 1.01 s, 4.9 times and 150 ms.
- **Model decay time:** the text prints "τr ∼ 12 s" where it means τd.

## Missing from the supplied paper
The supplement should be added to the paper store. The second reader will need it for the Figure S2B, S3D and S7 numbers and the Figure S1 bin edges.

## End of run

34 turns, 6 minutes, $2.25 at API prices, result: success.
