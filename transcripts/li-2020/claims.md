# li-2020 · claims · run 52762992549

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls -la paper paper/* claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^##+ .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 29000
```

```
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

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 23000 paper/*7-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +23001 paper/*7-5.txt; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat papers/datasets/li-2020.yaml; grep -rl li-2020 --include=*.yaml . | head; which pdftotext; pdftotext -layout paper/*MOESM3*.pdf $TMPDIR/s.txt && head -c 25000 $TMPDIR/s.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement here is one PDF of three (MOESM3), so I'm checking what it holds, since ROI definitions and test results are in Tables S2 and S3.

**Agent calls Bash**

```bash
cd paper; python3 -c "
import importlib
for m in ['pypdf','PyPDF2','fitz','pdfplumber','pdfminer']:
    try: importlib.import_module(m); print('ok',m)
    except Exception as e: print(m,e)"; which mutool qpdf gs pdftoppm; grep -n "supp\|MOESM" ../.github/workflows/papers.yml | head -20; grep -n -A12 "s41598-020-67327-5" ../papers/keys.yaml | head -30
```

```
pypdf No module named 'pypdf'
PyPDF2 No module named 'PyPDF2'
fitz No module named 'fitz'
pdfplumber No module named 'pdfplumber'
pdfminer No module named 'pdfminer'
313:  10.1038/s41598-020-67327-5: li-2020
314-  10.1038/s41598-020-70216-6: filzmayer-2020
315-  10.1038/s41598-020-72362-3: sippel-2020
316-  10.1038/s41598-020-74457-3: moaddab-2020
317-  10.1038/s41598-021-01772-8: liebherr-2021
318-  10.1038/s41598-021-03248-1: havton-2021
319-  10.1038/s41598-021-83209-w: rizza-2021
320-  10.1038/s41598-022-10687-x: moerel-2022
321-  10.1038/s41598-023-30796-5: scarano-2023
322-  10.1038/s41598-023-39388-9: medina-aguinaga-2023
323-  10.1038/s41598-023-40385-1: calderon-juarez-2023
324-  10.1038/s41598-024-51677-5: liu-2024-object
325-  10.1038/s41598-024-56090-6: kuo-2024
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-020-67327-5.supp-41598_2020_67327_MOESM3_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -rn -A14 "ds005935" --include=*.yaml --include=*.md --include=*.json . | cut -c1-600 | head -60; python3 - <<'E'
import json
d=json.load(open('schemas/claims.schema.json'))
p=d['properties']['claims']['items']['properties']
for k in ('data','where','datasets'): print(k,json.dumps(p.get(k)))
print(json.dumps(d['properties']['claims']['items'].get('allOf')))
E
```

```
grep: ./.mcp.json: Permission denied
./targets/openneuro.json:29132:   "id": "ds005935",
./targets/openneuro.json-29133-   "name": "Mirror Neuron Study",
./targets/openneuro.json:29134:   "url": "https://openneuro.org/datasets/ds005935/versions/1.0.0",
./targets/openneuro.json:29135:   "doi": "10.18112/openneuro.ds005935.v1.0.0",
./targets/openneuro.json-29136-   "published_version": "1.0.0",
./targets/openneuro.json-29137-   "git_commit": "32bcc1c57b3534e0025c8e87879111dba24a01f7",
./targets/openneuro.json-29138-   "versions": 1,
./targets/openneuro.json-29139-   "latest": true,
./targets/openneuro.json-29140-   "published": "2025-02-19",
./targets/openneuro.json-29141-   "license": "CC0",
./targets/openneuro.json-29142-   "bids_version": "1.8.0",
./targets/openneuro.json-29143-   "modalities": [
./targets/openneuro.json-29144-    "nirs"
./targets/openneuro.json-29145-   ],
./targets/openneuro.json-29146-   "subjects": 21,
./targets/openneuro.json-29147-   "sessions": [
./targets/openneuro.json-29148-    "01"
./targets/openneuro.json-29149-   ],
--
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/f && cd $TMPDIR/f; curl -sSL -m 60 -o fig7.png -w '%{http_code} %{content_type}\n' "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-020-67327-5/MediaObjects/41598_2020_67327_Fig7_HTML.png"; curl -sSL -m 60 -o art.html -w '%{http_code}\n' https://www.nature.com/articles/s41598-020-67327-5; curl -sSL -m 60 -w '%{http_code}\n' -o tree.json "https://api.github.com/search/repositories?q=homer2+fnirs"; ls -la; head -c 1500 tree.json
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/f; for n in 3 4 5 6; do curl -sSL -m 60 -o fig$n.png -w '%{http_code}\n' "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-020-67327-5/MediaObjects/41598_2020_67327_Fig${n}_HTML.png"; done; pwd
grep -o 'href="[^"]*MOESM[^"]*"' art.html | sort -u; grep -io 'github.com/[^"< ]*' art.html | sort -u | head
for r in BUNPC/Homer2 BUNPC/homer2 BUNPC/Homer3 fNIRS/homer2; do curl -sSL -m 30 -o /dev/null -w "$r %{http_code}\n" https://api.github.com/repos/$r; done
curl -sSL -m 60 "https://api.github.com/orgs/BUNPC/repos?per_page=100" | grep '"full_name"'
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/fig7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/fig4.png"
}
```

Result: no output.

## Prompt

[Image: original 2008x1088, displayed at 2000x1084. Multiply coordinates by 1.00 to map to original image.]

Result: no output.

**Message**

[Image: original 1944x2481, displayed at 1567x2000. Multiply coordinates by 1.24 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/fig5.png"
}
```

Result: no output.

**Message**

[Image: original 1881x2481, displayed at 1516x2000. Multiply coordinates by 1.24 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/fig6.png"
}
```

Result: no output.

**Message**

[Image: original 1925x2481, displayed at 1552x2000. Multiply coordinates by 1.24 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/f; for r in tCCA-GLM Homer3; do curl -sSL -m 60 "https://api.github.com/repos/BUNPC/$r/git/trees/HEAD?recursive=1" -o $r.json; grep -m1 '"sha"' $r.json; grep -iE '"path".*(DeconvHRF|hmrR_GLM|MotionCorrect|SplineSG|PruneCh|bandpass)' $r.json; curl -sSL -m 60 "https://api.github.com/repos/BUNPC/$r/commits?per_page=1" | grep -m1 '"sha"'; done
```

Result: the fetched text is not kept.

**Agent**

The HOMER2 function the paper names is in the same lab's tCCA-GLM repository. I'll read it, along with the pruning, band-pass and spline-SG functions.

**Agent calls Bash**

```bash
cd $TMPDIR/f; B=https://raw.githubusercontent.com/BUNPC/tCCA-GLM/e51f1b3e6e6a5ce822de237dfaa2b042bbf9c37b/Homer%20Functions
curl -sSfL -m 60 "$B/hmrDeconvHRF_DriftSS.m" -o d.m; curl -sSfL -m 60 "$B/enPruneChannels.m" -o p.m; curl -sSfL -m 60 "$B/hmrBandpassFilt.m" -o b.m
curl -sSfL -m 60 https://raw.githubusercontent.com/BUNPC/Homer3/a2bdfcf65e932478110cd9abdd4f0d1b773c5217/FuncRegistry/UserFunctions/hmrR_MotionCorrectSplineSG.m -o sg.m
wc -l *.m; head -420 d.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/f; cat p.m b.m; head -60 sg.m
```

Result: the fetched text is not kept.

```
% SD = enPruneChannels(d,SD,tInc,dRange,SNRthresh,SDrange,reset)
%
% UI NAME:
% Prune_Channels
%
%
% Prune channels from the measurement list if their signal is too weak, too
% strong, or their standard deviation is too great. This function
% updates SD.MeasListAct based on whether data 'd' meets these conditions
% as specified by'dRange' and 'SNRthresh'.
%
% INPUTS:
% d - data (nTpts x nChannels )
% SD - data structure describing the probe
% dRange - if mean(d) < dRange(1) or > dRange(2) then it is excluded as an
%      active channel
% SNRthresh - if mean(d)/std(d) < SNRthresh then it is excluded as an
%      active channel
% SDrange - will prune channels with a source-detector separation <
%           SDrange(1) or > SDrange(2)
[... 178 more lines not kept]
```

**Agent**

The HOMER2 functions settle several defaults. Table S2 lists five right IPL channels, but the figure icons seem to show six, so I'll zoom in on that and Figure 3.

**Agent calls Bash**

```bash
cd $TMPDIR/f; python3 -c "
from PIL import Image
i=Image.open('fig4.png').convert('RGB')
a=i.crop((90,900,300,1080)).resize((840,720));b=i.crop((1080,900,1290,1080)).resize((840,720))
o=Image.new('RGB',(1680,720));o.paste(a,(0,0));o.paste(b,(840,0));o.save('z.png')" && echo ok; curl -sSL -m 60 -o fig1.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-020-67327-5/MediaObjects/41598_2020_67327_Fig1_HTML.png"; ls -la *.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f/fig3.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,70p claims/amjad-2025.yaml; grep -n "Common\|common pipeline" claims/*2020*.yaml | head -5; pip list 2>/dev/null | grep -i pillow
```

```
# Claims for Amjad, Mahajan, Choi, Shrivastav, Murray, Somich, Coyne and Schwerdt (2025),
# "Microinvasive Probes for Monitoring Electrical and Chemical Neural Activity in Nonhuman
# Primates", ACS Chem Neurosci 16:2237-2247, on dandiset 002013.
# Source: the full text, open access under CC-BY 4.0 (PMC12183687), read from its Results,
# figure legends and Methods.
#
# The paper is mostly about fabrication. Its numbers are the insertion yields, the days
# post-implant of the example sites and the recording parameters; its neural results
# (Figures 3 to 5) are example traces and trial averages shown without statistics. The claims
# below turn each figure panel into a test that can be run on the dandiset.
#
# When these criteria were written the author had seen the data check only: the file
# contents; the event codes, which repeat about five times each in the events tables and were
# deduplicated; the trial conditions decoded from the event codes, and that the 09/26/2024
# selections match the paper's trial lists on Zenodo (zenodo-link); the applied FSCV waveform;
# the sampling rates and filter settings; that the raw 09/26/2024 ephys is offset from the
# trial clock, that the raw FSCV current could not be matched to the trial-aligned FSCV traces
# and shows no reward contrast at its stored times, and that Monkey P's spike times are offset
# from its raw signal. For zenodo-link the author had also already seen that beta power computed
# here correlates with the paper's example trace at r = 0.94, so that criterion was written after
[... 55 more lines not kept]
```

**Agent**

Everything needed is in hand. The figures show a sixth right IPL channel that Table S2 omits, and I'll record that as a named reading. Writing the file now.

**Agent calls Bash**

```bash
cat > claims/li-2020.yaml <<'EOF'
# Claims for Li, Krol, Jahani, Boas, Tager-Flusberg and Yucel (2020), "Brain correlates of motor
# complexity during observed and executed actions", Scientific Reports, on OpenNeuro ds005935.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC7335074): main text and
# Methods, and the supplement PDF (MOESM3: Tables S1 to S3 and the supplementary figures). The other
# two supplementary files (MOESM1, MOESM2) are mp4 videos and were not viewed. Figures 3 to 7 were
# viewed on the publisher's site; Figures 8 to 11 were read through their legends and the Results
# only. The supplement's figure legends number Figures S1 to S5 twice over: the optode figure and the
# observation simple figure are both labelled "Fig S1". The main text calls the five channel-wise
# figures S2 to S6. Claims below give both numbers.
# The dataset's data and files were not seen. Its archive title is "Mirror Neuron Study".
#
# CODE. The paper links no analysis code and says its data are available on request. It names
# HOMER2 and its function hmrDeconvHRF_DriftSS. That function, enPruneChannels and hmrBandpassFilt
# were read in the copy in github.com/BUNPC/tCCA-GLM (commit
# e51f1b3e6e6a5ce822de237dfaa2b042bbf9c37b), and hmrR_MotionCorrectSplineSG in
# github.com/BUNPC/Homer3 (commit a2bdfcf65e932478110cd9abdd4f0d1b773c5217), a later version of the
# software. They are general software, not the paper's scripts: they show what the named functions
# do, and not which parameters the authors passed.
#
# DATA THE PAPER USED. 21 healthy adults (33.5 +- 15.5 years, 12 female, 19 right-handed). fNIRS,
# TechEn CW7, 690 and 830 nm, 25 Hz; 16 sources, 24 long-separation detectors (about 3 cm) and 8
# short-separation detectors (about 8 mm), giving 60 channels (52 long, 8 short). Three runs of
# 350 s, each with a 15 s baseline and 35 trials of 4 s (7 per condition, so 21 per condition over
# the runs), inter-stimulus interval 2 to 17 s. Five conditions: observation simple (video of a card
# put into an open box), observation complex (video of a card inserted through a narrow slot),
# execution simple, execution complex (the same actions, with the right hand), and visual control
# (video with no hand action). Optodes were digitized; the digitization of 3 participants was excluded.
#
# COMMON METHOD, used by every criterion below. From Methods, Data analysis and statistics, unless
# another source is named.
#  M1 Raw signals to optical density. Channels below 80 dB or above 140 dB excluded.
#  M2 Motion correction by the hybrid spline and Savitzky-Golay method (the paper's reference 37).
#  M3 Band-pass 0.01 to 0.5 Hz, six-order Butterworth.
#  M4 Modified Beer-Lambert law, partial pathlength factor 6, to HbO and HbR.
#  M5 GLM by ordinary least squares (hmrDeconvHRF_DriftSS). HRF from -2 to 15 s as Gaussians of SD
#     1 s with means 1 s apart. One short-separation regressor per long channel, the short channel
#     most correlated with it, chosen separately for HbO and HbR as the function does.
#  M6 Baseline: the mean of the HRF from -2 to 0 s is subtracted.
#  M7 Regions of interest: the HRFs of the channels of a region are averaged. Channels from Table S2:
#       right IFG/PMv 17, 18, 22, 30          left IFG/PMv 35, 38, 39, 54
#       right M1      27, 29                  left M1      55, 56
#       right IPL/SMG 9, 13, 24, 25, 26       left IPL/SMG 44, 47, 57, 59, 60
#       right MOG     4                       left MOG     53
#       right TPJ     2, 5, 8                 left TPJ     48, 49, 52
#       right STS     7, 10                   left STS     41, 45
#     Channel numbers are the paper's (Figure 1b, Table S2 with MNI coordinates). They are to be
#     matched to source and detector pairs by position. The eight numbers absent from the
#     channel-wise supplementary figures (3, 12, 21, 28, 33, 42, 51, 58) are read here as the short
#     channels; none is in a region.
#  M8 Test: for each participant the HbO HRF of the region is averaged over the time window of the
#     contrast, and the two conditions are compared with a paired t test. Windows (Results and
#     Table S3): execution complex against simple 2 to 8 s; observation complex against visual
#     control 7 to 10 s; observation complex against simple 6 to 12 s.
#  M9 Benjamini-Hochberg correction at a false discovery rate of 0.05, "to each hemisphere": within a
#     contrast, over the six regions of one hemisphere.
#  Standard choices the paper does not state: the t tests are two-sided (the MATLAB default). A
#  region's average uses its remaining channels, and a participant with none left is out of that
#  region's test. The Shapiro-Francia test the Methods mention is reported; the paper gives no
#  other test to use when it fails.
#
# DETAILS THE PAPER LEAVES OPEN, and the readings of each. The base analysis takes reading (a) of
# every item; each other reading is then run alone, changing one item at a time. The outcome is
# the one they all give. When they differ, the protocol's rule for open details applies.
#  R1 Participants in the region tests. (a) all 21, since the regions come from group coordinates;
#     (b) the 18 with usable digitization ("excluded from further analysis"). The paper does not name
#     the three, so (b) can be run only if the dataset identifies them.
#  R2 Scale of the 80 and 140 dB limits, which the paper applies to "optical density".
#     (a) 20 log10 of the channel's mean raw intensity; (b) 10 log10 of it. A channel fails when
#     either wavelength fails (as in enPruneChannels).
#  R3 Motion correction parameters. Not given; the software's documented values are used
#     (spline p = 0.99, Savitzky-Golay frame 10 s). Only this reading is named.
#  R4 The six-order filter. (a) one Butterworth band-pass of order 6, run forwards and backwards;
#     (b) HOMER2's hmrBandpassFilt, a third-order low-pass and a fifth-order high-pass, each run
#     forwards and backwards.
#  R5 Order of the polynomial drift in the GLM. (a) 3, the order a comment in the function's code
#     mentions; (b) 0, a constant only, since the band-pass already removes drift.
#  R6 Combining the three runs. (a) one GLM per run, HRFs averaged over runs weighted by the number of
#     trials; (b) one GLM over the concatenated runs, with separate drift terms for each run.
#  R7 Channels of the right IPL/SMG. (a) the five of Table S2; (b) those five and channel 14, since
#     the icons of Figures 4c, 5c, 6c and 7 mark six channels there, and channel 14 (labelled
#     SupraMarginal_R, no region in Table S2) is the neighbour that would complete the block.
#     It bears on right IPL/SMG and, through the correction, on the right hemisphere's other regions.
schema_version: 2
paper: doi:10.1038/s41598-020-67327-5
claims:
- id: fig4a-exec-right-ifg-pmv
  statement: In the right pars opercularis IFG/PMv, HbO increases more during execution of the complex
    hand action than during execution of the simple one.
  source: Results, Motor complexity during action execution, paragraph 1; Figure 4a, right column;
    Table S3, fourth column
  quote: In comparison to the execution of the simple hand action, there was a significant increase in
    the concentration changes of HbO during the execution of the complex hand action at three ROIs in
    the right hemisphere
  statistics:
  - about: execution complex against execution simple, right IFG/PMv, 2 to 8 s
    test: paired t test
    p: 0.01
    p_relation: "<"
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 2 to 8 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for execution complex. Not
    reproduced otherwise.
- id: fig4b-exec-bilateral-m1
  statement: In M1 of both hemispheres, HbO increases more during execution of the complex hand action
    than during execution of the simple one.
  source: Results, Motor complexity during action execution, paragraph 1; Figure 4b; Table S3, fourth
    column
  quote: The one exception to this ipsilateral lateralization was the M1 where the response was
    strongly bilateral
  statistics:
  - about: execution complex against execution simple, left M1, 2 to 8 s
    test: paired t test
    p: 0.04
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: execution complex against execution simple, right M1, 2 to 8 s
    test: paired t test
    p: 0.01
    p_relation: "<"
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 2 to 8 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 with execution complex higher in both left and right
    M1. Partially reproduced when this holds in one hemisphere only.
- id: fig4c-exec-right-ipl
  statement: In the right IPL/supramarginal gyrus, HbO increases more during execution of the complex
    hand action than during execution of the simple one.
  source: Results, Motor complexity during action execution, paragraph 1; Figure 4c, right column;
    Table S3, fourth column
  quote: there was a significant increase in the concentration changes of HbO during the execution of
    the complex hand action at three ROIs in the right hemisphere ... IPL and supramarginal gyrus
  statistics:
  - about: execution complex against execution simple, right IPL/supramarginal gyrus, 2 to 8 s
    test: paired t test
    p: 0.01
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 2 to 8 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for execution complex. Not
    reproduced otherwise.
- id: fig4d-exec-right-mog
  statement: In the right middle occipital gyrus, a visual area, HbO increases more during execution of
    the complex hand action than during execution of the simple one.
  source: Results, Motor complexity is represented in visual areas during execution, paragraph 1;
    Figure 4d, right column; Table S3, fourth column
  quote: In the middle occipital gyrus, the HbO change during the execution of the complex hand action
    was significantly higher than the HbO change during the execution of the simple hand action
  statistics:
  - about: execution complex against execution simple, right MOG, 2 to 8 s
    test: paired t test
    p: 0.04
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 2 to 8 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for execution complex. Not
    reproduced otherwise.
- id: fig4-exec-left-not-significant
  statement: The effect of motor complexity during execution is ipsilateral to the acting right hand
    outside M1. In the left hemisphere, IFG/PMv, IPL/supramarginal gyrus and MOG show no
    significant difference between execution complex and simple.
  source: Results, Motor complexity during action execution, heading and paragraph 1; Figure 4a, 4c and
    4d, left column; Table S3, fourth column
  quote: Motor complexity during action execution is more strongly represented in the ipsilateral
    hemisphere
  statistics:
  - about: execution complex against execution simple, left IFG/PMv, 2 to 8 s
    test: paired t test
    p: 0.08
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: execution complex against execution simple, left IPL/supramarginal gyrus, 2 to 8 s
    test: paired t test
    p: 0.08
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: execution complex against execution simple, left MOG, 2 to 8 s
    test: paired t test
    p: 0.12
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: A claim of absence, judged on the paper's test. Common method M1 to M9, window 2 to 8 s
    (Results; Table S3), with readings R1 to R7. Reproduced when none of the three left regions has a
    corrected p below 0.05, not reproduced when any does. The mean differences are given either way. The
    paper did not compare the hemispheres directly (Discussion, paragraph 4), so no such test decides
    the claim.
- id: exec-left-ipl-right-sts-uncorrected
  statement: HbO is also higher for execution complex than simple in the left IPL/supramarginal gyrus
    and the right STS, but these differences do not survive the FDR correction.
  source: Results, Motor complexity during action execution, paragraph 1; Figure 4c, left column, and
    4f, right column; Table S3, fourth column
  quote: Although the HbO response was higher during the execution complex condition compared to the
    execution simple condition in the left IPL/supramarginal gyrus as well as right STS, the
    statistical significance levels did not survive FDR correction
  statistics:
  - about: execution complex against execution simple, left IPL/supramarginal gyrus, 2 to 8 s
    test: paired t test
    p: 0.08
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: execution complex against execution simple, right STS, 2 to 8 s
    test: paired t test
    p: 0.07
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 2 to 8 s (Results; Table S3), with readings R1 to R7.
    Reproduced when, in both regions, the mean is higher for execution complex, the uncorrected p is
    below 0.05 and the corrected p is 0.05 or more. Partially reproduced when this holds in one
    region. That the uncorrected p was below 0.05 is read from "did not survive"; the paper prints no
    uncorrected value.
- id: fig5a-obs-control-right-ifg-pmv
  statement: In the right pars opercularis IFG/PMv, HbO is higher during observation of the complex
    hand action than during the visual control condition.
  source: Results, Brain response showed lateralization during the observation task, paragraph 1;
    Figure 5a, right column; Table S3, third column
  quote: Compared to the control condition, HbO changes were significantly higher during observation of
    complex hand actions at three ROIs in the right hemisphere
  statistics:
  - about: observation complex against visual control, right IFG/PMv, 7 to 10 s
    test: paired t test
    p: 0.01
    p_relation: "<"
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 7 to 10 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for observation complex. Not
    reproduced otherwise.
- id: fig5b-obs-control-right-m1
  statement: In the right M1, HbO is higher during observation of the complex hand action than during
    the visual control condition.
  source: Results, Brain response showed lateralization during the observation task, paragraph 1;
    Figure 5b, right column; Table S3, third column
  quote: HbO changes were significantly higher during observation of complex hand actions at three ROIs
    in the right hemisphere ... M1
  statistics:
  - about: observation complex against visual control, right M1, 7 to 10 s
    test: paired t test
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 7 to 10 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for observation complex. Not
    reproduced otherwise. Table S3 prints the corrected p as 0.05 where the Results say below 0.05, so
    the paper's own result sits at the threshold; the p is to be reported to three decimals.
- id: fig5c-obs-control-right-ipl
  statement: In the right IPL/supramarginal gyrus, HbO is higher during observation of the complex hand
    action than during the visual control condition.
  source: Results, Brain response showed lateralization during the observation task, paragraph 1;
    Figure 5c, right column; Table S3, third column
  quote: HbO changes were significantly higher during observation of complex hand actions at three ROIs
    in the right hemisphere ... IPL/supramarginal gyrus
  statistics:
  - about: observation complex against visual control, right IPL/supramarginal gyrus, 7 to 10 s
    test: paired t test
    p: 0.05
    p_relation: "<"
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 7 to 10 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for observation complex. Not
    reproduced otherwise. Table S3 prints the corrected p as 0.05 where the Results say below 0.05, so
    the paper's own result sits at the threshold; the p is to be reported to three decimals.
- id: fig5-obs-control-left-not-significant
  statement: The response to observing the complex action is lateralized to the right hemisphere. No
    left-hemisphere region differs significantly between observation complex and visual control.
  source: Results, Brain response showed lateralization during the observation task, heading; Figure
    5, left column; Table S3, third column
  quote: Brain response showed lateralization during the observation task
  statistics:
  - about: observation complex against visual control, left IFG/PMv, 7 to 10 s
    test: paired t test
    p: 0.61
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, left M1, 7 to 10 s
    test: paired t test
    p: 0.2
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, left IPL/supramarginal gyrus, 7 to 10 s
    test: paired t test
    p: 0.2
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, left MOG, 7 to 10 s
    test: paired t test
    p: 0.2
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, left TPJ, 7 to 10 s
    test: paired t test
    p: 0.09
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, left STS, 7 to 10 s
    test: paired t test
    p: 0.75
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: A claim of absence, judged on the paper's test. Common method M1 to M9, window 7 to 10 s
    (Results; Table S3), with readings R1 to R6. Reproduced when none of the six left regions has a
    corrected p below 0.05, not reproduced when any does. The mean differences are given either way.
- id: obs-simple-control-none
  statement: Observation of the simple hand action does not differ significantly from the visual control
    condition in any region of interest.
  source: Results, Brain response showed lateralization during the observation task, paragraph 1
  quote: We did not observe any significant difference between observation of simple hand actions and
    the control condition in any of the ROIs
  criterion: A claim of absence, judged on the paper's test. Common method M1 to M9 on observation
    simple against visual control, all twelve regions, with readings R1 to R7. The paper gives no time
    window for this contrast. The readings are (a) 7 to 10 s, its window for observation complex
    against visual control, taken as the base, and (b) 6 to 12 s, its window for observation complex
    against simple. Reproduced when no region has a corrected p below 0.05, not reproduced when any
    does. The mean differences are given either way.
- id: fig6a-obs-complexity-right-ifg-pmv
  statement: In the right pars opercularis IFG/PMv, HbO is higher during observation of the complex
    hand action than during observation of the simple one.
  source: Results, Differing motor complexity is represented in the IFG/PMv and M1 during observation,
    paragraph 1; Figure 6a, right column; Table S3, second column
  quote: The comparison of mean peak activation of HbO changes (averaged from 6 to 12 s) between
    observation complex and simple conditions showed significant differences (see Table S3 , second
    column) in right pars opercularis IFG/PMv
  statistics:
  - about: observation complex against observation simple, right IFG/PMv, 6 to 12 s
    test: paired t test
    p: 0.01
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 6 to 12 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 and the mean is higher for observation complex (the
    direction is that of Figure 6a and of the Conclusions). Not reproduced otherwise.
- id: fig6b-obs-complexity-bilateral-m1
  statement: In M1 of both hemispheres, HbO is higher during observation of the complex hand action than
    during observation of the simple one.
  source: Results, Differing motor complexity is represented in the IFG/PMv and M1 during observation,
    paragraph 1; Figure 6b; Table S3, second column
  quote: between observation complex and simple conditions showed significant differences ... as well as
    bilateral M1s
  statistics:
  - about: observation complex against observation simple, left M1, 6 to 12 s
    test: paired t test
    p: 0.01
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against observation simple, right M1, 6 to 12 s
    test: paired t test
    p: 0.01
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 6 to 12 s (Results; Table S3), with readings R1 to R7.
    Reproduced when the corrected p is below 0.05 with observation complex higher (the direction of
    Figure 6b) in both left and right M1. Partially reproduced when this holds in one hemisphere only.
- id: fig6c-obs-complexity-right-ipl-marginal
  statement: In the right IPL/supramarginal gyrus, the difference between observation complex and simple
    is marginally significant after FDR correction.
  source: Results, Differing motor complexity is represented in the IFG/PMv and M1 during observation,
    paragraph 1; Figure 6c, right column; Table S3, second column
  quote: The contrast in the right IPL/supramarginal gyrus was also marginally significant after FDR
    correction
  statistics:
  - about: observation complex against observation simple, right IPL/supramarginal gyrus, 6 to 12 s
      (printed as approximately 0.05)
    test: paired t test
    p: 0.05
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: Common method M1 to M9, window 6 to 12 s (Results; Table S3), with readings R1 to R7.
    The paper does not define "marginally significant" and prints the corrected p as about 0.05.
    Reproduced when the mean is higher for observation complex (the direction of Figure 6c) and the
    corrected p rounds to 0.05 at two decimals (0.045 to 0.055), the precision of Table S3. Partially
    reproduced when the mean is higher for observation complex and the corrected p is below 0.045, a
    stronger effect than reported. Not reproduced otherwise.
- id: fig5d-6d-obs-mog-no-difference
  statement: Activation in the middle occipital gyrus does not differ among the observation and visual
    control conditions.
  source: Results, Motor complexity is represented in visual areas during execution, paragraph 1;
    Figures 5d and 6d; Table S3, second and third columns
  quote: On the other hand, the activation in MOG did not differ among observation and visual control
    conditions
  statistics:
  - about: observation complex against observation simple, left MOG, 6 to 12 s
    test: paired t test
    p: 0.54
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against observation simple, right MOG, 6 to 12 s
    test: paired t test
    p: 0.42
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, left MOG, 7 to 10 s
    test: paired t test
    p: 0.2
    corrected: Benjamini-Hochberg, FDR 0.05
  - about: observation complex against visual control, right MOG, 7 to 10 s
    test: paired t test
    p: 0.2
    corrected: Benjamini-Hochberg, FDR 0.05
  criterion: A claim of absence, judged on the paper's test. Common method M1 to M9 in left and right
    MOG, windows 6 to 12 s and 7 to 10 s (Results; Table S3), with readings R1 to R7. Reproduced when
    no corrected p is below 0.05 in the four tests of Table S3 (two contrasts, two hemispheres), not
    reproduced when any is. The mean differences are given either way. Observation simple against
    visual control is judged in obs-simple-control-none.
- id: fig7-group-hbo-peak-times
  statement: In the example region of Figure 7 (right IPL/supramarginal gyrus), the group average HbO
    peaks at around 8 to 12 s during observation of the complex action and at around 4 s after
    stimulus onset during its execution.
  source: Results, Observation and execution produced HRFs with different temporal characteristics,
    paragraph 1; Figure 7 (the region is named in the figure)
  quote: While the HbO change peaked around 8 to 12 s during the observation task, it peaked at an
    earlier time point, around 4 s after stimulus onset, during the execution task
  expected:
  - quantity: Time of the group average HbO maximum, observation complex, right IPL/supramarginal gyrus
      (midpoint of the reported 8 to 12 s; the bounds are widened by 10% in the criterion)
    value: 10
    tolerance: 3.2
    unit: s
  - quantity: Time of the group average HbO maximum, execution complex, right IPL/supramarginal gyrus
      (tolerance of half a second, as the paper says around 4 s, to the whole second)
    value: 4
    tolerance: 0.5
    unit: s
  criterion: Common method M1 to M7 with readings R1 to R7, averaged over participants for observation
    complex and execution complex (Figure 7). The peak is the maximum of the group HbO trace after
    stimulus onset. Reproduced when the observation peak lies between 7.2 and 13.2 s (8 to 12 s, each
    bound widened by 10%) and the execution peak between 3.5 and 4.5 s. Partially reproduced when one
    of them does and the execution peak is the earlier.
- id: hbo-peaks-earlier-in-execution
  statement: Across participants, HbO peaks significantly earlier during the execution task (5.76 s) than
    during the observation task (9.70 s).
  source: Results, Observation and execution produced HRFs with different temporal characteristics,
    paragraph 1
  quote: The HbO changes peaked significantly earlier during the execution task than during the
    observation task (pair t test, p-value < 0.05) ... Mean HbOobservation = 9.70 ± 2.90 s ... Mean
    HbOexecution = 5.76 ± 3.59 s
  statistics:
  - about: HbO time to peak, execution against observation
    test: paired t test
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: Mean HbO time to peak, observation (tolerance is the reported spread)
    value: 9.7
    tolerance: 2.9
    unit: s
  - quantity: Mean HbO time to peak, execution (tolerance is the reported spread)
    value: 5.76
    tolerance: 3.59
    unit: s
  criterion: Common method M1 to M7 with readings R1 to R7. For each participant, the time of the
    maximum of the HbO HRF; execution and observation compared with a paired t test at p < 0.05, with
    no correction (Results). Three details are open. Region, (a) right IPL/supramarginal gyrus, the
    region of Figure 7, which this passage describes, or (b) the average of the twelve regions.
    Conditions, (a) observation complex and execution complex, as in Figure 7 and the Discussion, or
    (b) the simple and complex HRFs of each task averaged. Search interval, (a) 0 to 15 s, or (b) the
    whole HRF from -2 to 15 s. The base takes (a) of each, and each (b) is run alone. Reproduced when
    execution is significantly earlier and both means are within tolerance. Partially reproduced when
    the test holds and a mean is outside. The tolerances are wide, so the test carries the claim, and
    the differences from the reported means are to be stated.
- id: hbr-peak-time-no-difference
  statement: The time to peak of HbR does not differ significantly between the observation (8.22 s) and
    execution (9.06 s) tasks.
  source: Results, Observation and execution produced HRFs with different temporal characteristics,
    paragraph 1
  quote: The time to peak for HbR changes did not significantly differ between conditions ... Mean
    HbRobservation = 8.22 ± 4.91 s ... Mean HbRexecution = 9.06 ± 2.15 s
  expected:
  - quantity: Mean HbR time to peak, observation (tolerance is the reported spread)
    value: 8.22
    tolerance: 4.91
    unit: s
  - quantity: Mean HbR time to peak, execution (tolerance is the reported spread)
    value: 9.06
    tolerance: 2.15
    unit: s
  criterion: A claim of absence, judged on the paper's test, a paired t test at p < 0.05 with no
    correction. As in hbo-peaks-earlier-in-execution, with the same open details and readings, for
    HbR, whose peak is its maximal decrease (Results), so the time of the minimum. Reproduced when the
    test finds no difference and both means are within tolerance. Partially reproduced when it finds
    none and a mean is outside. Not reproduced when it finds a difference. The size of the difference is
    given either way.
- id: hbr-lags-hbo-in-execution
  statement: HbO and HbR peak times match better during observation, while during execution the HbR peak
    is delayed by around 3 s relative to the HbO peak.
  source: Results, Observation and execution produced HRFs with different temporal characteristics,
    paragraph 1; Figure 7
  quote: the HbO and HbR peak timings did match better for the observation condition ... whereas the HbR
    peak was delayed around 3 s in contrast to the HbO peak for the execution task
  depends_on:
  - hbo-peaks-earlier-in-execution
  - hbr-peak-time-no-difference
  expected:
  - quantity: Mean HbR time to peak minus mean HbO time to peak, execution (tolerance of half a second,
      as the paper says around 3 s, to the whole second; its own means give 3.30 s)
    value: 3
    tolerance: 0.5
    unit: s
  criterion: From the mean peak times of the two claims this one depends on, under the same readings.
    The paper tests neither statement. Reproduced when the HbR minus HbO difference in execution is
    within tolerance and the absolute difference in observation (1.48 s from the paper's means) is
    smaller than that in execution. Partially reproduced when the observation difference is the smaller
    and HbR lags HbO in execution by an amount outside tolerance.
- id: fig8-11-image-peak-windows
  statement: In the reconstructed images, HbO and HbR both peak within 6 to 15 s for observation of the
    complex action, while for its execution HbO peaks within 3 to 9 s and HbR later, around 6 to 12 s.
  source: Results, Observation and execution produced HRFs with different temporal characteristics,
    paragraph 1; Figures 8 to 11
  quote: In the observation complex condition, the peak activation of HbO occurred in time windows of
    6–15 s, and the corresponding HbR peak happened in the same time windows, whereas in the
    execution of the complex condition, HbO peaked in the time range of 3–9 s, while the HbR peak was
    around 6–12 s
  data: with_inputs
  criterion: Common method M1 to M6 with readings R1 to R6, then image reconstruction as in Methods,
    Data analysis and statistics, last paragraph. X = A'(AA' + 0.01 I)^-1 y, where A is the sensitivity
    matrix from Monte Carlo photon simulation on the Colin atlas registered to the digitized optodes,
    and y is the mean HRF of each channel in a time window; windows are -2 to 0 s and each 3 s after
    onset (0 to 3, up to 12 to 15). Outside inputs are the Colin atlas and AtlasViewer, which the
    Methods name. The maps are group means (legends of Figures 8 to 11), left and right hemisphere. The
    paper reads the peak windows from the maps by eye. The readings of a map's peak are (a) the window
    with the most extreme vertex value (maximum for HbO, minimum for HbR) and (b) the window with the
    most extreme mean over the vertices the probe is sensitive to. The Methods do not give a
    sensitivity cut-off for (b); the display range of Figure 1b (log10 from -2 to 0) is used.
    Reproduced when, in both hemispheres, all four peaks (HbO and HbR, observation complex and execution
    complex) fall in windows inside the reported ranges. Partially reproduced when the HbO peaks do and
    an HbR peak does not.
- id: right-handed-only-unchanged
  statement: Excluding the two left-handed participants does not change the results.
  source: Discussion, limitations paragraph
  quote: Thus, we also performed all the analysis excluding the two left-handed subjects. We did not
    find any change in the results presented in this work
  criterion: The region tests of Table S3 (common method M1 to M9, readings R1 to R7) repeated without
    the two left-handed participants. The paper does not say what counts as a change; it is read here as
    a region and contrast moving across the corrected threshold of 0.05. Reproduced when the 36 tests
    (three contrasts, twelve regions) fall on the same side of the threshold with and without them, not
    reproduced when any moves, and those that move are listed with both p values. The paper counts 19
    right-handed among 21. Handedness must be known for each participant.
- id: figs2-obs-simple-against-baseline
  statement: During observation of the simple action, HbO is significantly above baseline in channel 53
    (left MOG) and channel 50 only.
  source: Supplement, legend of the channel-wise observation simple figure (Figure S2 in the main
    text's numbering, labelled "Fig S1" in the supplement)
  inferred: Stated in a legend of the supplement PDF, which has no text file for a quote to be checked
    against; the p-values are read from the labels printed over the channels.
  statistics:
  - about: observation simple against baseline, channel 53
    test: paired t test
    p: 0.03
    corrected: FDR
  - about: observation simple against baseline, channel 50
    test: paired t test
    p: 0.03
    corrected: FDR
  criterion: Common method M1 to M6 with readings R1 to R6. For each of the 52 long channels, HbO
    averaged from 7 to 11 s against its mean from -2 to 0 s, paired t test, FDR corrected (figure
    legend), over the channels of one hemisphere (Methods, "to each hemisphere"). Reproduced when
    channels 50 and 53 have corrected p below 0.05 with HbO above baseline and no other channel does.
    Partially reproduced when at least one of the two does.
- id: figs3-obs-complex-against-baseline
  statement: During observation of the complex action, HbO is significantly above baseline in channels of
    bilateral MOG and TPJ and the right superior temporal region.
  source: Supplement, legend of the channel-wise observation complex figure (Figure S3 in the main
    text's numbering, labelled "Fig S2" in the supplement)
  inferred: Stated in a legend of the supplement PDF, which has no text file for a quote to be checked
    against; the channels and p-values are read from the labels printed over the channels.
  statistics:
  - about: observation complex against baseline, channel 4 (right MOG)
    test: paired t test
    p: 0.01
    corrected: FDR
  - about: observation complex against baseline, channel 53 (left MOG)
    test: paired t test
    p: 0.02
    corrected: FDR
  - about: observation complex against baseline, channel 2 (right TPJ)
    test: paired t test
    p: 0.01
    corrected: FDR
  - about: observation complex against baseline, channel 5 (right TPJ)
    test: paired t test
    p: 0.03
    corrected: FDR
  - about: observation complex against baseline, channel 8 (right TPJ)
    test: paired t test
    p: 0.03
    corrected: FDR
  - about: observation complex against baseline, channel 49 (left TPJ)
    test: paired t test
    p: 0.04
    corrected: FDR
  - about: observation complex against baseline, channel 7 (right STS)
    test: paired t test
    p: 0.03
    corrected: FDR
  criterion: Common method M1 to M6 with readings R1 to R6. For each of the 52 long channels, HbO
    averaged from 7 to 11 s against its mean from -2 to 0 s, paired t test, FDR corrected (figure
    legend), over the channels of one hemisphere (Methods, "to each hemisphere"). Reproduced when each of
    the five regions (left and right MOG, left and right TPJ, right STS, channels from Table S2) has at
    least one channel with corrected p below 0.05 and HbO above baseline. Partially reproduced when
    three or four do. The figure also marks channels 1, 6 and 50, which are in no region; all
    significant channels are to be listed.
- id: figs4-exec-simple-against-baseline-none
  statement: During execution of the simple action, no channel shows a significant HbO change from
    baseline.
  source: Supplement, legend of the channel-wise execution simple figure (Figure S4 in the main text's
    numbering, labelled "Fig S3" in the supplement)
  inferred: Stated in a legend of the supplement PDF, which has no text file for a quote to be checked
    against.
  criterion: A claim of absence, judged on the paper's test. Common method M1 to M6 with readings R1 to
    R6. For each of the 52 long channels, HbO averaged from 2 to 6 s against its mean from -2 to 0 s,
    paired t test, FDR corrected (figure legend), over the channels of one hemisphere (Methods, "to each
    hemisphere"). Reproduced when no channel has a corrected p below 0.05, not reproduced when any does.
    The mean changes are given either way.
- id: figs5-exec-complex-against-baseline
  statement: During execution of the complex action, HbO is significantly above baseline in some channels
    of the right pars opercularis IFG/PMv and the right IPL/supramarginal gyrus.
  source: Supplement, legend of the channel-wise execution complex figure (Figure S5 in the main text's
    numbering, labelled "Fig S4" in the supplement)
  inferred: Stated in a legend of the supplement PDF, which has no text file for a quote to be checked
    against; the channels and p-values are read from the labels printed over the channels.
  statistics:
  - about: execution complex against baseline, channel 9 (right IPL/supramarginal gyrus)
    test: paired t test
    p: 0.005
    corrected: FDR
  - about: execution complex against baseline, channel 18 (right IFG/PMv; printed 0.05 and marked
      significant)
    test: paired t test
    p: 0.05
    corrected: FDR
  criterion: Common method M1 to M6 with readings R1 to R6. For each of the 52 long channels, HbO
    averaged from 2 to 6 s against its mean from -2 to 0 s, paired t test, FDR corrected (figure
    legend), over the channels of one hemisphere (Methods, "to each hemisphere"). Reproduced when each of
    the two regions (channels from Table S2) has at least one channel with corrected p below 0.05 and HbO
    above baseline. Partially reproduced when one does. The figure also marks channels 1, 6, 14, 15, 16
    and 43, in no region, and channel 26 (right IPL/supramarginal gyrus, printed 0.05), which the
    legend lists as significant before correction only; all significant channels are to be listed.
- id: figs6-control-against-baseline-none
  statement: During the visual control condition, no channel shows a significant HbO change from
    baseline.
  source: Supplement, legend of the channel-wise control condition figure (Figure S6 in the main text's
    numbering, labelled "Fig S5" in the supplement)
  inferred: Stated in a legend of the supplement PDF, which has no text file for a quote to be checked
    against.
  criterion: A claim of absence, judged on the paper's test. Common method M1 to M6 with readings R1 to
    R6. For each of the 52 long channels, HbO averaged from 7 to 11 s against its mean from -2 to 0 s,
    paired t test, FDR corrected (figure legend), over the channels of one hemisphere (Methods, "to each
    hemisphere"). The legend gives the 7 to 11 s window for "observation simple condition", read here as
    a slip for the control condition the figure shows. Reproduced when no channel has a corrected p
    below 0.05, not reproduced when any does. The mean changes are given either way.
EOF
python tools/claims_check.py claims/li-2020.yaml paper/10.1038-s41598-020-67327-5.txt; grep -nE "—|[Rr]ather" claims/li-2020.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/li-2020.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/li-2020.yaml';s=open(p).read()
a="""The supplement's figure legends number Figures S1 to S5 twice over: the optode figure and the
# observation simple figure are both labelled "Fig S1"."""
assert a in s
s=s.replace(a,"""In the supplement the optode figure and the observation simple figure are both labelled
# "Fig S1", and the channel-wise figures run from S1 to S5.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/li-2020.yaml paper/10.1038-s41598-020-67327-5.txt | grep -v VALUE; sed -n 6,20p claims/li-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/li-2020.yaml` with 26 claims. It passes the schema, and all 21 quotes match the text. Nothing was committed.

**Checker exit code:** `claims_check.py` still exits non-zero. It lists 20 p-values as "VALUE NOT FOUND (confirm by reading)", because they appear only in the supplement PDF, which has no text file. I read each one from Table S3 or the figure labels in that PDF.

## Text read
- **Paper:** the version of record from PubMed Central (PMC7335074), main text and Methods.
- **Supplement:** the MOESM3 PDF, with Tables S1 to S3 and the supplementary figures. MOESM1 and MOESM2 are mp4 videos, which I did not view.
- **Figures:** there is no main PDF, so I viewed Figures 3 to 7 on the publisher's site. Figures 8 to 11 were read only through their legends and the Results.
- **Code:** the paper links no analysis code. I read public copies of the HOMER2 functions, plus Homer3's version of the motion correction; the commits are recorded in the file. They show what the functions do, not the settings the authors used.

## Counts

| | Claims |
|---|---|
| Quote | 21 |
| `inferred` note (supplement legends) | 5 |
| Statistics | 18 |
| Expected values | 4 |
| Criterion | 26 |

## Details left open, with the readings named
These apply across claims:
- **Participants:** all 21, or the 18 with usable digitization. The paper does not say which three were excluded.
- **80 and 140 dB limits:** 20 log10 or 10 log10 of mean raw intensity.
- **Motion correction settings:** not given. Only the software's documented values are named (p = 0.99, 10 s frame).
- **"Six-order" filter:** one order-6 band-pass, or HOMER2's low-pass and high-pass pair.
- **Drift order in the GLM:** 3 or 0.
- **Combining the three runs:** a trial-weighted average, or one concatenated GLM.
- **Right IPL channels:** the five in Table S2, or those plus channel 14. The figure icons mark six channels.

These apply to single claims:
- **Observation simple against control:** no time window is given, so 7 to 10 s or 6 to 12 s.
- **Time to peak:** region, conditions and search interval are all open, with two readings each.
- **Image reconstruction:** how a map's peak is defined has two readings.
- **"Marginally significant" and "no change" without left-handers:** neither is defined, so each criterion states how it is read.

## Missing or inconsistent in the paper
- Observation complex against control in right M1 and right IPL is "< 0.05" in the Results but 0.05 in Table S3, right at the threshold.
- No p-values are printed for observation simple against control, for the HbR time-to-peak test, or for the analysis without left-handers.
- The spread on the peak times is large (up to ± 4.91 s) and unlabelled. Used as the tolerance, it makes those expected values a weak check.
- Channel numbers are not matched to source and detector pairs in the text, so the author must match them by position.

## End of run

29 turns, 4 minutes, $1.75 at API prices, result: success.
