# abadchi-2020 · claims · run 52138435380

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la . paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la . paper claims tools; wc paper/*.txt; head -20 paper/*.txt | cut -c1-1500; grep -n '^#' docs/protocol.md
```

**Agent calls Bash**

```bash
awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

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
find paper papers -iname '*abadchi*' -o -path 'paper/*' | head -40; wc paper/*.txt; wc -L paper/*.txt; ls claims | head -30; ls tools; cat papers/datasets/abadchi-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +29001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +58001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +87001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +116001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +145001; echo; grep -n -i -o '.\{100\}\(github\|code avail\|dryad\|matlab central\|supplementary file\).\{200\}' paper/*.txt; sed -n 1,60p tools/claims_check.py; grep -n "with_labels\|with_inputs\|elsewhere" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 9000; sed -n 235,300p docs/protocol.md; grep -rl qnk98sfbb --include=* . 2>/dev/null | grep -v '^./.git/' | head; ls paper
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
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.qnk98sfbb' | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('title','abstract','methods','usageNotes','relatedWorks','versionNumber'): print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i 'software\|toolbox\|github\|matlab\|http' paper/*.txt | grep -v 'dx.doi' | cut -c1-300; grep -rl 'elife' claims/*.yaml | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; curl -sS -m 60 -L -o art.json -w '%{http_code} %{content_type}\n' https://api.elifesciences.org/articles/51972; python3 -I - <<'E'
import re
s=open('art.json',errors='replace').read()
print(len(s)); print(s[:200])
for u in sorted(set(re.findall(r'https:\\?/\\?/[^"]*?(?:fig\d[^"]*|github[^"]*|\.xlsx|\.pdf)',s)))[:80]: print(u)
E
```

Result: the fetched text is not kept.

**Agent**

The figures are reachable. I'll read the images only and leave the source-data `.mat` files alone, since they may overlap with the deposit.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; for f in fig1 fig2 fig2-figsupp2 fig2-figsupp3 fig2-figsupp4 fig2-figsupp5 fig3 fig3-figsupp1 fig4 fig4-figsupp1 fig4-figsupp2 fig5 fig5-figsupp2 fig6 fig6-figsupp1 fig6-figsupp2 fig7 fig7-figsupp1 fig7-figsupp2; do curl -sS -m 60 -o $f.jpg -w "$f %{http_code} %{size_download}\n" "https://iiif.elifesciences.org/lax/51972%2Felife-51972-$f-v3.tif/full/1500,/0/default.jpg"; done; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig6.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig7.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig7-figsupp1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3.jpg"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 1500x2392, displayed at 1254x2000. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig6-figsupp2.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp5.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig4-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig6-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2-figsupp4.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig5-figsupp2.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig7-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig3-figsupp1.jpg"
}
```

Result: no output.

**Agent**

The figures settle several points the text leaves open: subnetwork membership, region order, and which half of the asymmetry index is "A". Next I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/abadchi-2020.yaml <<'EOF'
# Claims for Karimi Abadchi et al. (2020), "Spatiotemporal patterns of neocortical activity
# around hippocampal sharp-wave ripples", eLife, doi:10.7554/eLife.51972.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text from PubMed Central (PMC7096182), with its Methods
# and the legends of every figure supplement, video and source data file. No PDF was supplied, so
# the figure images (main figures and figure supplements) were read on the publisher's site
# (iiif.elifesciences.org, version 3) for what only they show: which regions form each
# subnetwork, the order of regions, and p-values printed in panels. The source data files (.mat)
# for Figures 2, 3, 5 and 7 are part of the paper but were not opened, as they are data. The
# dataset was not looked at beyond its title and description on Dryad, which repeats the abstract.
#
# Code: the paper links no analysis code of its own. It names third-party tools only: Chronux
# (locdetrend), CircStat (Kuiper test), the Optical-Flow Analysis Toolbox of Afrashteh et al.
# (2017), Bonsai (pupil) and MATLAB built-in functions. None was read, so no repository or commit
# is recorded and nothing below is settled by code.
#
# Data the paper used
# - Imaging, n = 14 recordings, called animals in the paper, from 12 mice. 8 C57BL/6J mice with
#   voltage-sensitive dye (VSD) under urethane; 4 iGluSnFR mice (Emx-CaMKII-Ai85) in head-restrained
#   natural sleep; 2 of those 4 imaged again under urethane. So VSD 8 against iGluSnFR 6, and
#   sleep 4 against urethane 10. Right hemisphere, wide field, 100 Hz, 67 um per pixel.
# - With imaging: LFP of the ipsilateral dorsal CA1 pyramidal layer (20 kHz, 0.1 to 10000 Hz), in
#   some animals a neocortical LFP; in sleep, neck EMG and pupil video (20 Hz).
# - Unrestrained sleep: 6 C57BL/6J mice, LFP at 16 kHz from CA1, RSC, M1, M2, mouth and barrel
#   somatosensory cortex, and EMG. 4 of them are in the group data of Figure 2 supplement 5.
# - 11725 SWRs across the 14 recordings (Figure 6A iii).
#
# Shared methods, cited by the criteria as M1 to M8
# M1 SWR detection (Methods, SWRs detection). LFP downsampled to 2 kHz; 400-order band-pass FIR
#    filter; rectified; smoothed with an 8 ms rectangular window (ripple power). Detection
#    threshold is mean plus 2 SD (VSD) or 3 SD (iGluSnFR); onset and offset at 75% of it; events
#    shorter than the mean duration of all detected events dropped; center at the largest trough
#    between onset and offset; events with centers less than 50 ms apart joined. The Methods do
#    not give the band; the Introduction and the legend of Figure 1 video 1 give 100-250 Hz.
#    Open: the period over which mean and SD are taken in the sleep recordings. Readings:
#    (a) the whole recording; (b) the scored NREM periods. SWRs of the sleep recordings are
#    those in sleep (the paper studies sleep), as NREM is scored in Methods, Sleep scoring.
#    Open: the multiple of SD for the unrestrained mice. Readings: 2 and 3, the two the paper uses.
# M2 Optical signal (Methods, Preprocessing). SVD denoising; baseline F0 per pixel by locdetrend;
#    dF/F0 in percent; 0.1-6 Hz band-pass FIR filter. The legends of the videos say 0.5-6 Hz; the
#    Methods come first and 0.5-6 Hz is a variant. Open: the number of SVD components and the
#    locdetrend window. The paper gives no value; signals deposited after these steps are used as
#    they are, otherwise the choice is an assumption to be stated.
# M3 z-scoring (Methods, z-scoring). The inter-SWR intervals are permuted to give random times;
#    frames from -1 to 1 s around them give a mean and an SD stack, which z-score each peri-SWR
#    stack. The peri-SWR mean is the average of the z-scored stacks. The random seed is free.
# M4 Regions. A region's signal is the mean of a 3 x 3 pixel box in it (legend of Figure 2B).
#    Regions are placed from the sensory maps and stereotaxic coordinates (Methods, Voltage
#    sensitive dye imaging; Glutamate imaging). Open: the box positions, shown only on a schematic
#    (Figure 7 supplement 1B). Deposited coordinates or region traces are used when there are any.
#    Subnetworks (Figure 2C i): medial = RSC, PtA; visual = V2M, V1, V2L; auditory = A1 (Aud);
#    somatomotor = M1, HLS1, FLS1, ULpS1, BCS1, FLS2, HLS2, BCS2. The amplitudes that were
#    averaged (Figure 2 supplement 3C) cover RSC, V2M, PtA, AC/M2, V2L, V1, BC, M1, Aud, FLS2,
#    FLS1 and ULpS1, so somatomotor is M1, BC, FLS1, FLS2 and ULpS1. AC/M2 is in none of the
#    four subnetworks of Figure 2C i and is left out of them.
# M5 Amplitudes and times. Activation amplitude is the mean of the peri-SWR mean trace over its
#    full width at half maximum, half of the peak measured from zero (Figure 2C ii); width is
#    that interval; peak time t_p is the time of the peak (Figure 4A i). Deactivation is the
#    same for the trough before the SWR, rectified (Figure 2D). Open: the window searched for
#    the peak. Readings: (a) -200 to 200 ms, given for single traces in the legend of Figure 5
#    supplement 1A; (b) the whole -1 to 1 s trace. The trough is the minimum before the SWR
#    center, from -1 s.
# M6 Asymmetry index, AI = (after - before) / (after + before), on the means over 0 to 0.2 s and
#    -0.2 to 0 s, per SWR. The Methods write (A - B)/(A + B) with A the mean BEFORE the SWR, which
#    would reverse the sign; the Results, Figure 5A i and the Methods' own reading of AI = -1
#    (skewed to the left) all make negative AI mean activity before the SWR, which is followed.
#    Open: the RSC signal used. A band-passed or z-scored signal goes below zero, yet the paper
#    says AI lies between -1 and 1. Readings: (a) dF/F0 as filtered; (b) the z-scored signal;
#    (c) either of these with the minimum of the SWR's own peri-SWR trace subtracted, so that it
#    is not negative and the stated range holds. SWRs with AI outside -1 to 1 are counted and,
#    under (a) and (b), shown with and without them.
# M7 Hippocampal MUA (Methods, MUA calculation). LFP above 300 Hz, rectified, smoothed with a 3 ms
#    rectangular window.
# M8 Bundled ripples (Methods, Bundled ripples detection). For each SWR of M1, Morlet wavelet
#    power in 150-250 Hz of the peri-SWR LFP; bundled when it passes a threshold at least twice
#    in succession, each time for a minimum duration, with successive peaks less than 200 ms
#    apart; all other SWRs are single. Open: the threshold ("adaptively determined") and the
#    minimum duration, neither given. Readings, from the thresholds the paper states for SWRs:
#    mean plus 2 or 3 SD of the power, the mean and SD over (a) the peri-SWR trace itself or (b)
#    the recording, with the duration rule of M1 (not shorter than the mean event). The claim
#    bundled-two-ripples gives a reported number to compare each reading with.
# "Significant" is p < 0.05 throughout, the lowest level the legends mark with a star.
# Condition comparisons in the figure supplements do not name their test. The p-values printed in
# the panels (0.036, 0.008, 0.0127, 0.007992, 0.01998) equal values of an exact two-sided Wilcoxon
# rank-sum test with groups of 4 and 10 or 8 and 6, so that test is used; this is an inference.
schema_version: 2
paper: doi:10.7554/elife.51972
claims:
- id: fig1c-voltage-tracks-lfp
  statement: The optical voltage signal of a neocortical site correlates with the LFP recorded
    from the same site.
  source: Results, Experimental protocol, paragraph 1; Figure 1C ii
  quote: The wide-field optical imaging of membrane potential activity in a given region of interest
    was correlated with LFP activity recorded from the same neocortical site confirming that the
    optical voltage signal reflects underlying electrophysiological processes
  criterion: The paper shows one example trace (Figure 1C ii) and gives no coefficient, test or
    band for the LFP. In each VSD recording with a neocortical LFP, the voltage signal (M2) of the
    region at the electrode is correlated (Pearson, zero lag) with the LFP. Readings of the LFP
    are (a) as recorded and (b) filtered to the 0.1-6 Hz band of the optical signal (M2). The
    sign is free, as LFP polarity depends on depth. Reproduced when the correlation is
    significant (p < 0.05) with the same sign in every such recording.
- id: fig1s2-emg-pupil
  statement: In head-restrained mice EMG power and pupil diameter are strongly correlated at zero
    lag across sleep and waking.
  source: Figure 1, figure supplement 2B iv
  quote: Representative normalized cross-covariance between EMG power and pupil diameter signals,
    showing a strong correlation at zero lag
  criterion: Per head-restrained sleep recording, the normalized cross-covariance of EMG power
    (30-1000 Hz, legend of panel A) and pupil diameter. The paper shows one representative
    session and no number. Reproduced when the largest absolute value of the cross-covariance
    is at zero lag, within one pupil frame (50 ms, Methods, Behavioral and pupil recording), in
    at least one session; the count of sessions and the values are reported.
- id: fig2ab-deactivation-then-activation
  statement: Most neocortical regions transiently deactivate about 250 ms before the SWR center and
    then activate strongly close to the SWR.
  source: Results, Patterns of activity, paragraph 1; Figure 2A and 2B
  quote: ~250 ms before the center of SWRs (t = 0; see Materials and methods), most neocortical
    regions transiently deactivated. Deactivation was followed by a strong activation in most
    regions in close temporal proximity to SWRs
  criterion: On the peri-SWR mean trace of each region of Figure 2 supplement 3C (M1 to M5), averaged
    over the 14 recordings. "~250 ms before" can be read as (a) the trough lies at -250 ms, within
    10%, or (b) the trace is below zero at -250 ms. Reproduced when, under one reading, more than
    half of the regions show it and also have a later positive peak within 200 ms of the SWR
    center (the AI window of the Methods). Trough and peak times are reported.
- id: fig2s3c-rsc-most-modulated
  statement: Of all imaged regions the retrosplenial cortex (RSC) has the highest peri-SWR activation
    and the second highest deactivation.
  source: Results, Patterns of activity, paragraph 1; Figure 2, figure supplement 3C
  quote: Out of all imaged regions, RSC was the most strongly modulated, showing the highest peak of
    activation (Figure 3-figure supplement 3Ci) and second highest peak of deactivation
  criterion: Activation and deactivation amplitudes per region and recording (M1 to M5), averaged over
    the 14 recordings and ranked over the 12 regions of Figure 2 supplement 3C. The text says
    "peak" while the panel plots the amplitude of M5; both are readings. Reproduced when under one
    of them RSC ranks first for activation and second for deactivation; partially reproduced when
    only one rank holds. The panel puts V2M first for deactivation.
- id: fig2c-activation-by-subnetwork
  statement: Peri-SWR activation differs across neocortical subnetworks; it is strongest in the medial
    and visual subnetworks, followed by the auditory and somatomotor ones.
  source: Results, Patterns of activity, paragraph 1; Figure 2C iii
  quote: The medial subnetwork that includes RSC and posterior parietal cortex (PtA) along with the
    visual subnetwork showed the highest degrees of peri-SWR activation ... respectively, followed
    by auditory and somatomotor networks
  statistics:
  - about: effect of subnetwork
    test: repeated measure ANOVA with Greenhouse-Geisser correction
    statistic: F(3,39) = 44.303
    p: 2.2193e-10
    n: 14 animals per subnetwork
  - about: medial vs visual
    test: post-hoc multiple comparison
    p: 0.11844
    corrected: Tukey
  - about: medial vs auditory
    test: post-hoc multiple comparison
    p: 7.8147e-05
    corrected: Tukey
  - about: medial vs somatomotor
    test: post-hoc multiple comparison
    p: 1.1128e-06
    corrected: Tukey
  - about: visual vs auditory
    test: post-hoc multiple comparison
    p: 0.00024702
    corrected: Tukey
  - about: visual vs somatomotor
    test: post-hoc multiple comparison
    p: 2.9247e-05
    corrected: Tukey
  - about: auditory vs somatomotor
    test: post-hoc multiple comparison
    p: 0.19802
    corrected: Tukey
  criterion: Activation amplitude per region (M1 to M5), averaged over the regions of each subnetwork
    (M4) in each of the 14 recordings, then a repeated-measures ANOVA with Greenhouse-Geisser
    correction and Tukey post-hoc comparisons, as in the legend of Figure 2C. Reproduced when the
    ANOVA is significant, the medial and visual means both exceed the auditory and somatomotor
    means, and the four comparisons of medial or visual with auditory or somatomotor are
    significant. Partially reproduced when the ANOVA and the order hold but a comparison does not.
- id: fig2d-deactivation-by-subnetwork
  statement: The deactivation before SWRs differs across subnetworks; it is strongest in the medial and
    visual subnetworks, followed by the auditory and somatomotor ones.
  source: Results, Patterns of activity, paragraph 1; Figure 2D ii
  quote: The medial subnetwork that includes RSC and posterior parietal cortex (PtA) along with the
    visual subnetwork showed the highest degrees of peri-SWR activation ... and deactivation ...
    respectively, followed by auditory and somatomotor networks
  statistics:
  - about: effect of subnetwork
    test: repeated measure ANOVA with Greenhouse-Geisser correction
    statistic: F(3,39) = 15.508
    p: 1.1009e-05
    n: 14 animals per subnetwork
  - about: medial vs visual
    test: post-hoc multiple comparison
    p: 0.63021
    corrected: Tukey
  - about: medial vs auditory
    test: post-hoc multiple comparison
    p: 0.014438
    corrected: Tukey
  - about: medial vs somatomotor
    test: post-hoc multiple comparison
    p: 0.00076384
    corrected: Tukey
  - about: visual vs auditory
    test: post-hoc multiple comparison
    p: 0.0042707
    corrected: Tukey
  - about: visual vs somatomotor
    test: post-hoc multiple comparison
    p: 0.0014657
    corrected: Tukey
  - about: auditory vs somatomotor
    test: post-hoc multiple comparison
    p: 0.5317
    corrected: Tukey
  criterion: As fig2c-activation-by-subnetwork, on the rectified deactivation amplitudes (M5, legend of
    Figure 2D), with the same rule for reproduced and partially reproduced.
- id: fig2s4-higher-swr-threshold
  statement: The differences between subnetworks in peri-SWR activation and deactivation are similar when
    SWRs are detected with a higher threshold.
  source: Results, Patterns of activity, paragraph 1; Figure 2, figure supplement 4
  quote: Similar results were obtained using higher thresholds for detecting SWRs
  depends_on:
  - fig2c-activation-by-subnetwork
  - fig2d-deactivation-by-subnetwork
  criterion: The analyses of the two claims named, with the SWR threshold at mean plus 3 SD (VSD) or 4 SD
    (iGluSnFR), as in the legend of the supplement, which names no test for its panels iii; the
    tests of Figure 2 are used. Reproduced when both claims' rules for reproduced are met at the
    higher threshold; partially reproduced when one is.
- id: fig2s3-conditions-similar
  statement: Peri-SWR activation and deactivation patterns are similar under sleep and urethane and with
    VSD and iGluSnFR. Of the differences between pairs of subnetworks, only the auditory minus
    somatomotor activation differs, between sleep and urethane.
  source: Figure 2, figure supplement 3D to 3F
  quote: The only statistically significant result is from the difference auditory-somatosensory (auditory
    minus somatosensory) in sleep versus urethane comparison. ( F ) The same as E but for
    deactivation amplitude. There was no significant statistical difference across conditions
  depends_on:
  - fig2c-activation-by-subnetwork
  - fig2d-deactivation-by-subnetwork
  criterion: Per recording, the six differences between subnetwork amplitudes, for activation and for
    deactivation, compared between VSD (8) and iGluSnFR (6) and between sleep (4) and urethane (10),
    24 tests, uncorrected as none is mentioned. The test is not named; the exact two-sided rank-sum
    test is used, inferred from the p of 0.036 printed in panel E ii (opening comment). Reproduced
    when auditory minus somatomotor activation in sleep against urethane is the only significant
    one; not reproduced when any other is. Panel D (correlations between recordings' region
    profiles, no test named) is shown as medians per group.
- id: fig2s5-unrestrained-lfp
  statement: In unrestrained sleeping mice the peri-SWR delta-band LFP power is largest in RSC, and larger
    in the medial than in the somatomotor subnetwork.
  source: Figure 2, figure supplement 5C
  quote: RSC shows the largest delta power across all regions and animals. (ii) Grouping the data from
    four neocortical regions into neocortical subnetworks, defined in Figure 2C i, shows that medial
    subnetwork compared to the somatomotor subnetwork receive stronger modulation around
    hippocampal SWRs
  statistics:
  - about: medial against somatomotor
    test: one-sided Wilcoxon signed-rank test
    p: 0.01
    p_relation: "<"
    n: 4 animals
  criterion: Neocortical LFP filtered to 0.1-4 Hz, averaged around SWRs (M1), z-scored against traces around
    times from shuffled inter-SWR intervals, and its peak power in decibels, per region and animal
    (legend). The legend counts four regions while panel C i plots five (RSC, M1, M2, ULpS1, BC);
    all recorded ones are used. The unit of the test is open, since four pairs cannot give a
    one-sided signed-rank p below 0.0625. Readings are (a) one pair per animal, medial against the
    mean of the somatomotor regions, and (b) one pair per animal and somatomotor region, RSC
    against that region. Reproduced when RSC has the largest mean and, under (b), p < 0.01, or
    under (a), all four animals have the medial value higher (the smallest p possible).
- id: fig2s2-swr-properties-by-state
  statement: SWRs under urethane tend to have slower peak frequencies and shorter durations than SWRs in
    head-restrained and unrestrained sleep.
  source: Figure 2, figure supplement 2B and 2C
  quote: SWRs detected under urethane anesthesia tend to have slower peak frequencies. ... Note that the
    SWRs detected under urethane anesthesia tend to have shorter durations
  criterion: Median over SWRs (M1) of peak spectral frequency and of duration, per recording (legend), for
    head-restrained sleep (4), unrestrained sleep (6) and urethane (10). No test is reported. How
    the peak frequency is estimated is not said; a standard spectrum of the LFP within each SWR,
    its peak searched in 100-250 Hz, is a choice to be stated. Reproduced when the group median
    under urethane is the lowest of the three for both measures; partially reproduced for one.
- id: fig2s2e-intervals-not-poisson
  statement: Inter-SWR intervals follow an exponential distribution only above about 250 ms; shorter
    intervals are in excess, so bundled ripples do not follow the Poisson process of single ones.
  source: Results, last paragraph (after Figure 7); Figure 2, figure supplement 2E
  quote: The inter-SWR time interval distribution of SWRs occurrence was well modeled by an exponential
    curve (linear curve in logarithmic scale) only for intervals longer than ~ 250 ms
    (single/isolated ripples). However, for shorter intervals (bundled ripples), there was an excess
    of positive residuals of the fitted exponential curve
  criterion: Histogram of intervals between SWRs (M1) from 0 to 3 s, pooled per condition as in the panel,
    and a straight line fitted to its logarithm. The fitted range is open. Readings are (a) all
    intervals in 0-3 s and (b) those above 250 ms, extended below. The bin width is not given; 50 ms
    is a standard choice. Reproduced when, in each condition, the mean residual below 250 ms is
    positive under either reading; partially reproduced when it is in some conditions only.
- id: fig3c-ripple-power-by-subnetwork
  statement: Hippocampal ripple power rises around peaks of neocortical activation, more so for the visual
    and medial subnetworks than for the auditory and somatomotor ones.
  source: Results, Ripple power is distinctively correlated, paragraph 1; Figure 3C ii
  quote: Ripple power increased most around peak activations in the visual and medial compared with auditory
    and somatomotor subnetworks
  statistics:
  - about: effect of subnetwork
    test: repeated measure ANOVA with Greenhouse-Geisser correction
    statistic: F(3,39) = 14.172
    p: 1.8183e-05
    n: 14 animals per subnetwork
  - about: medial vs visual
    test: post-hoc multiple comparison
    p: 0.99476
    corrected: Tukey
  - about: medial vs auditory
    test: post-hoc multiple comparison
    p: 0.073032
    corrected: Tukey
  - about: medial vs auditory, without Greenhouse-Geisser correction
    test: post-hoc multiple comparison
    p: 0.0152
    corrected: Tukey
  - about: medial vs somatomotor
    test: post-hoc multiple comparison
    p: 0.00054029
    corrected: Tukey
  - about: visual vs auditory
    test: post-hoc multiple comparison
    p: 0.030248
    corrected: Tukey
  - about: visual vs somatomotor
    test: post-hoc multiple comparison
    p: 0.0010466
    corrected: Tukey
  - about: auditory vs somatomotor
    test: post-hoc multiple comparison
    p: 0.17794
    corrected: Tukey
  criterion: Per region, peak activations are events of dF/F0 (M2, M4) above an amplitude and a duration
    threshold (Methods, Detection of neocortical peak activation); z-scored ripple power (M1) is
    averaged around the peaks and its mean over the full width at half maximum taken (Figure 3C i),
    then averaged per subnetwork and recording. The thresholds are open, given only as different
    between regions. The Methods call the procedure similar to SWR detection, so the readings are
    the region's own mean plus 2 or plus 3 SD, with events shorter than the mean duration dropped.
    Statistics as in Figure 2C. Reproduced when the ANOVA is significant, the medial and visual
    means both exceed the auditory and somatomotor means, and medial vs somatomotor, visual vs
    auditory and visual vs somatomotor are significant (medial vs auditory is not in the paper with
    the correction). Partially reproduced when the ANOVA and the order hold but a comparison fails.
- id: fig3s1-conditions-similar
  statement: The differences between subnetworks in ripple power around neocortical peaks are similar under
    sleep and urethane and with VSD and iGluSnFR, except auditory minus somatomotor in sleep
    against urethane.
  source: Figure 3, figure supplement 1
  quote: The only statistically significant result is from the difference auditory-somatosensory (auditory
    minus somatosensory) in sleep versus urethane comparison
  depends_on:
  - fig3c-ripple-power-by-subnetwork
  criterion: Per recording, the six differences between subnetworks of the ripple power amplitudes of
    fig3c-ripple-power-by-subnetwork, compared between VSD and iGluSnFR and between sleep and
    urethane (12 tests, uncorrected). The test is not named; the exact two-sided rank-sum test is
    used, inferred from the p of 0.008 printed in the panel. Reproduced when auditory minus
    somatomotor in sleep against urethane is the only significant one; not reproduced when any
    other is.
- id: fig3s2-ripple-power-up-down-states
  statement: Hippocampal ripple power is suppressed before and elevated after the onset of neocortical
    up-states, and elevated before and suppressed after the onset of down-states.
  source: Results, Ripple power is distinctively correlated, paragraph 1; Figure 3, figure supplement 2
  quote: We found that hippocampal ripple power is suppressed (elevated) before (after) the onset of
    neocortical up-states. Similarly, hippocampal ripple power is elevated (suppressed) before
    (after) the onset of neocortical down-states
  criterion: RSC MUA (LFP above 300 Hz, rectified, 100 ms smoothing; Methods, MUA calculation) thresholded for
    amplitude and duration to find up- and down-states (Methods, Detection of neocortical
    up-/down-states), and z-scored ripple power averaged around their onsets, in the 4 animals with
    RSC LFP. No threshold is given. The Methods call the procedure similar to SWR detection, so the
    readings are mean plus (up) or minus (down) 1, 2 or 3 SD with events shorter than the mean
    duration dropped; 1 SD is added because a rectified signal may not fall 2 SD below its mean.
    The windows are open too; the readings are 200 ms (the AI window) and 500 ms on each side. No
    test is reported. Reproduced when, in the mean over animals, all four signs relative to zero
    are as stated; partially reproduced when they hold for one kind of state.
- id: fig4a-medial-to-lateral-order
  statement: Around SWRs neocortical regions peak in sequence from medial to lateral, with peak times that
    differ across regions and rise linearly by about 3.3 ms per region.
  source: Results, Neocortex tends to activate sequentially, paragraph 1; Figure 4A ii
  quote: A medial to lateral temporal gradient in peak times was observed across neocortical regions
  statistics:
  - about: effect of region
    test: repeated measure ANOVA
    statistic: F(8,104) = 8.357195
    p: 0.0001
    p_relation: "<"
    n: 14 animals, 9 regions
  - about: linear trend across the ordered regions
    test: post-hoc test for linear trend
    statistic: slope = 0.003252024 s/region
    p: 0.0001
    p_relation: "<"
    n: 14 animals, 9 regions
  expected:
  - quantity: slope of activation peak time across the ordered regions
    value: 0.003252
    tolerance: 0.000325
    unit: s/region
  criterion: Peak time t_p per region and recording (M1 to M5) for the 9 regions of Figure 4A ii, in the
    paper's order (RSC, AC/M2, M1, V2M, PtA, Aud, V1, V2L, BC); missing values filled with the
    region's mean over the other animals (legend); repeated-measures ANOVA and linear trend. The
    paper sorted the regions by their mean peak time, so the order found here is shown as a variant.
    Reproduced when ANOVA and trend are significant and the slope is within tolerance; partially
    reproduced when both are significant and the slope is positive but outside it.
- id: fig4s2-order-in-each-condition
  statement: The rise of peak times across the ordered regions is significant in each condition taken alone,
    VSD, iGluSnFR, sleep and urethane.
  source: Figure 4, figure supplement 2
  quote: "The linear trend in all the four conditions are statistically significant (repeated measure ANOVA
    follow-up test for linear trend; VSD: slope = 0.002665 s/region, iGluSnFR: slope = 0.004034
    s/region, sleep: slope = 0.003968 s/region, and urethane: slope = 0.002966 s/region"
  statistics:
  - about: each of the four conditions
    test: repeated measure ANOVA follow-up test for linear trend
    p: 0.0001
    p_relation: "<"
  depends_on:
  - fig4a-medial-to-lateral-order
  expected:
  - quantity: slope, VSD
    value: 0.002665
    tolerance: 0.000267
    unit: s/region
  - quantity: slope, iGluSnFR
    value: 0.004034
    tolerance: 0.000403
    unit: s/region
  - quantity: slope, sleep
    value: 0.003968
    tolerance: 0.000397
    unit: s/region
  - quantity: slope, urethane
    value: 0.002966
    tolerance: 0.000297
    unit: s/region
  criterion: The peak times of fig4a-medial-to-lateral-order, in the same region order, with the trend test in
    each condition. Reproduced when all four trends are significant and the slopes within
    tolerance; partially reproduced when all four are significant and positive but a slope is not.
- id: fig4s1a-rise-time-no-difference
  statement: The rise time of the peri-SWR activation does not differ across neocortical regions.
  source: Figure 4, figure supplement 1A
  quote: There is no significant difference in activation rise time across neocortical regions meaning that all
    imaged neocortical regions activate at the same rate
  criterion: Rise time from 10% to 90% of the peak of the peri-SWR mean trace (legend; M1 to M5), for the 9
    regions of the panel. The legend does not name the test or give p. The paper compares regions
    elsewhere with a repeated-measures ANOVA (Figure 4A ii), which is taken as its test, at p <
    0.05; values are missing in some regions (n = 12-14) and are filled as in Figure 4A ii.
    Reproduced when it is not significant, not reproduced when it is; region means are given
    either way. A one-way ANOVA on the unfilled values is a variant.
- id: fig4s1b-stripe-correlation
  statement: Peak activation time increases from the most medial to the most lateral of four vertical stripes
    of neocortex (r = 0.429).
  source: Figure 4, figure supplement 1B
  quote: There is a significant correlation (r = 0.429, p<0.01, two-sided t-test) between stripe number and peak
    activation timestamp (t p ) indicating that the more lateral regions activate later than medial
    ones relative to hippocampal SWRs
  statistics:
  - test: correlation, two-sided t-test
    statistic: r = 0.429
    p: 0.01
    p_relation: "<"
    n: 12 to 14 animals per stripe, one value per stripe and animal
  depends_on:
  - fig4a-medial-to-lateral-order
  expected:
  - quantity: correlation of stripe number with peak time
    value: 0.429
    tolerance: 0.0429
  criterion: Mean t_p over the regions in each stripe, per recording, correlated (Pearson) with the stripe
    number. The stripes are drawn in the panel only and cut some regions. From the boxes drawn, stripe 1
    holds AC/M2 and RSC; stripe 2 M1, PtA and V2M; stripe 3 V1, V2L and BC; stripe 4 Aud. The panel also
    shows regions that the peak time analysis leaves out for weak activation; the readings are
    (a) the 9 regions of Figure 4A ii and (b) all regions with a detected peak. Reproduced when,
    under one, r is significant (p < 0.01) and within tolerance; partially reproduced when it is
    significant and positive only.
- id: fig4a-peak-before-swr
  statement: On average neocortical activity peaks before the SWR center in almost all imaged regions.
  source: Results, Neocortical activation latency, paragraph 1; Figure 4A ii
  quote: On average, neocortical voltage and glutamate activity tended to peak before SWRs in almost all of the
    imaged regions
  depends_on:
  - fig4a-medial-to-lateral-order
  criterion: Mean over the 14 recordings of t_p (fig4a-medial-to-lateral-order) for each of the 9 regions. No
    test is reported. "Almost all" is read as at least 8 of 9. Reproduced when at least 8 means are
    negative; partially reproduced for 5 to 7.
- id: fig4b-wave-direction
  statement: Around SWRs activity in medial regions propagates in the medial to lateral direction, and the
    distribution of directions differs from that at random times in RSC and V2M but not in AC/M2.
  source: Results, Neocortex tends to activate sequentially, paragraph 2; Figure 4B
  quote: We observed that around SWRs, the waves of activity in medial neocortical regions showed the strongest
    medio-lateral directional component ... and found a statistical difference between the two circular
    distributions in several regions
  statistics:
  - about: RSC, SWR against random times
    test: Kuiper two-sample test
    p: 0.05
    p_relation: "<"
  - about: AC/M2, SWR against random times
    test: Kuiper two-sample test
    p: 0.05
    p_relation: ">"
  - about: V2M, SWR against random times
    test: Kuiper two-sample test
    p: 0.002
  criterion: Horn-Schunck optical flow on the average of about 20 randomly chosen peri-SWR stacks, at the time of
    the SWR, repeated 1000 times (Methods, Optical flow analysis); the same at times from shuffled
    inter-SWR intervals; Kuiper two-sample test per region. Open are the smoothness and iteration
    settings of the flow, for which the toolbox defaults are the standard choice, and what enters
    the test. Readings of the latter are (a) the directions of the 1000 iterations in one animal
    and (b) one mean direction per animal, 14 against 14. Reproduced when under one reading RSC
    and V2M differ, AC/M2 does not, and the mean directions of RSC and V2M at SWRs are within 45
    degrees of lateral (0 degrees). Partially reproduced when the directions hold but not the
    pattern of tests. PtA, M1, V1, V2L, Aud and BC (Figure 4 supplement 1C) are reported too.
- id: fig5s1-latency-continuum
  statement: Across single SWRs the RSC peak time relative to the SWR forms a continuum from before to after it.
  source: Results, Neocortical activation latency, paragraph 1; Figure 5, figure supplement 1A
  quote: Investigation on an individual SWR basis showed that the timings of RSC peak activity relative to SWRs
    forms a continuum spanning from negative (before) to positive (after) values
  criterion: Peak time of each peri-SWR RSC trace within -200 to 200 ms (legend). No test of continuity is
    reported. "Continuum" is read as no empty gap, judged in 10 ms bins, the frame interval of the
    imaging. Reproduced when in every recording both negative and positive times occur and, pooled
    over recordings, no bin between -200 and 200 ms is empty. The histogram is shown per recording.
- id: fig5a-negative-ai-proportion
  statement: In a median of 55% of SWRs per animal the RSC asymmetry index is negative, more than the 50%
    chance level, so RSC tends to activate before the SWR.
  source: Figure 5A ii
  quote: 55% (median, indicated by a red line) of peri-SWR RSC activity across animals have negative AI, meaning
    that on average, neocortical tendency to activate prior to hippocampal SWRs is greater than
    chance
  statistics:
  - test: one-sided one-sample Wilcoxon signed-rank test against 0.5
    p: 1.831e-04
    n: 14 animals
  expected:
  - quantity: median over animals of the percentage of SWRs with negative RSC AI
    value: 55
    tolerance: 5.5
    unit: "%"
  criterion: RSC AI per SWR (M1, M2, M4, M6, each reading of the signal), the proportion below zero per
    recording, and a one-sided signed-rank test of the 14 proportions against 0.5. Reproduced when
    the test is significant and the median is within tolerance and above 50%; partially reproduced
    when the median is above 50% without significance.
- id: rsc-ai-correlates-across-regions
  statement: The asymmetry index of RSC is strongly correlated across SWRs with that of medial and visual
    regions, and less so with that of auditory and somatomotor regions.
  source: Results, Neocortical activation latency, paragraph 1
  quote: RSC AI values were strongly correlated with AI values similarly calculated for regions in medial and
    visual subnetworks (PtA = 0.78 ± 0.03; AC/M2 = 0.78 ± 0.02; V2M = 0.897 ± 0.01; V1 = 0.67 ± 0.02;
    V2L = 0.68 ± 0.02; Aud = 0.51 ± 0.03; M1 = 0.46 ± 0.04; BC = 0.53 ± 0.02; FLS1 = 0.38 ± 0.03; ULpS1 =
    0.23 ± 0.04)
  expected:
  - quantity: correlation of RSC AI with PtA AI
    value: 0.78
    tolerance: 0.03
  - quantity: correlation of RSC AI with AC/M2 AI
    value: 0.78
    tolerance: 0.02
  - quantity: correlation of RSC AI with V2M AI
    value: 0.897
    tolerance: 0.01
  - quantity: correlation of RSC AI with V1 AI
    value: 0.67
    tolerance: 0.02
  - quantity: correlation of RSC AI with V2L AI
    value: 0.68
    tolerance: 0.02
  - quantity: correlation of RSC AI with Aud AI
    value: 0.51
    tolerance: 0.03
  - quantity: correlation of RSC AI with M1 AI
    value: 0.46
    tolerance: 0.04
  - quantity: correlation of RSC AI with BC AI
    value: 0.53
    tolerance: 0.02
  - quantity: correlation of RSC AI with FLS1 AI
    value: 0.38
    tolerance: 0.03
  - quantity: correlation of RSC AI with ULpS1 AI
    value: 0.23
    tolerance: 0.04
  criterion: Pearson correlation over SWRs of RSC AI and each region's AI (M6) per recording, then the mean over
    the 14 recordings; the paper does not name the coefficient or say how recordings are combined, but the
    values given with a spread imply one per recording. The tolerance is that spread, whose kind is not
    stated. Reproduced when all ten are within tolerance under one reading of M6; partially
    reproduced when PtA, AC/M2, V2M, V1 and V2L all exceed Aud, M1, BC, FLS1 and ULpS1.
- id: fig5b-mua-follows-rsc-timing
  statement: When RSC activity precedes the SWR, so does hippocampal MUA, and when it follows, MUA follows. The
    MUA asymmetry index is negative for SWRs in the lowest quartile of RSC AI and positive in the
    highest.
  source: Results, Neocortical activation latency, paragraph 1; Figure 5B v
  quote: the HPC AI values for SWRs in RSC QR1 were less than those for SWRs in RSC QR4, and the HPC AI values for
    SWRs in RSC QR1 and RSC QR4 were more negative and positive, respectively
  statistics:
  - about: median HPC MUA AI, RSC QR1 against RSC QR4
    test: one-sided paired Wilcoxon signed-rank test
    p: 6.103e-05
    n: 14 animals
  criterion: Per recording, SWRs with RSC AI below its first quartile (QR1) and above its third (QR4), and the
    median of the MUA AI (M6, M7) in each. One-sided paired signed-rank test, QR1 below QR4, on the
    14 pairs. Reproduced when it is significant and the median over recordings is negative for QR1
    and positive for QR4; partially reproduced when only the test holds. The readings of M6 apply.
- id: fig5s2-conditions-similar
  statement: The proportion of negative RSC AI values and the median MUA AI in RSC quartiles do not differ
    between VSD and iGluSnFR or between sleep and urethane, except the MUA AI of RSC QR4 between VSD
    and iGluSnFR.
  source: Figure 5, figure supplement 2
  quote: There is no statistically significant difference in the proportion of negative RSC AI values in VSD
    versus iGluSnFR (i) nor in sleep versus urethane (ii) conditions. ... A statistically
    significant difference was observed in comparing the HPC MUA AI median values for RSC QR4 in VSD
    versus iGluSnFR
  depends_on:
  - fig5a-negative-ai-proportion
  - fig5b-mua-follows-rsc-timing
  criterion: The per-recording values of the two claims named, compared between VSD and iGluSnFR and between sleep
    and urethane (6 tests, uncorrected). The test is not named; the exact two-sided rank-sum test is
    used, inferred from the p of 0.0127 printed in panel B i. Reproduced when the only significant
    difference is in RSC QR4 between VSD and iGluSnFR; not reproduced when any other is.
- id: fig5s3-no-delayed-activation
  statement: When RSC activates before the SWR (RSC QR1), no second, delayed neocortical activation follows the
    SWR.
  source: Discussion, Neocortex tends to activate sequentially, paragraph 4; Figure 5, figure supplement 3
  quote: We tested this idea and did not observe a delayed neocortical activation
  depends_on:
  - fig5b-mua-follows-rsc-timing
  criterion: The mean peri-SWR RSC trace of the SWRs in RSC QR1 per recording, averaged over the urethane and over
    the sleep recordings, as in the supplement, which judges it by eye and names no test, threshold
    or window. No decision rule can be taken from the paper. The traces are shown to 1 s after the
    SWR with their SEM, and any later peak above zero is reported with its size; the author
    decides, stating the assumption, or blocks the claim as underspecified.
- id: fig6a-sign-match
  statement: RSC and hippocampal MUA asymmetry have the same sign in about 61% of SWRs, above the chance level of
    50%.
  source: Results, Skewness of peri-SWR hippocampal MUA, paragraph 1; Figure 6A ii
  quote: We found that, on average, only ~ 61% of SWRs have sign-matched RSC and HPC MUA AI values
  statistics:
  - about: proportion against 50%
    test: two-sided Wilcoxon signed rank test
    p: 1.220703125e-04
    n: 14 animals
  expected:
  - quantity: percentage of SWRs with RSC and MUA AI of the same sign
    value: 61
    tolerance: 6.1
    unit: "%"
  criterion: Per recording, the proportion of SWRs whose RSC AI and MUA AI (M6, M7) have the same sign; two-sided
    signed-rank test of the 14 values against 0.5. "On average" can be the mean over recordings or
    the median (the red line of the panel); both are readings. Reproduced when the test is
    significant and the value is within tolerance under one; partially reproduced when only the test
    holds, with the proportion above 50%.
- id: fig6a-ai-correlation
  statement: RSC and hippocampal MUA asymmetry are weakly but significantly correlated across SWRs (r about 0.3).
  source: Results, Skewness of peri-SWR hippocampal MUA, paragraph 1; Figure 6A iii
  quote: the correlation coefficient between HPC MUA and RSC AI values was low but significant (r = ~0.3; n =
    11725; two-sided t-test p<10 −15
  statistics:
  - test: correlation, two-sided t-test
    statistic: r = ~0.3
    p: 1.0e-15
    p_relation: "<"
    n: 11725 SWRs pooled across 14 animals
  expected:
  - quantity: correlation of RSC AI and MUA AI over pooled SWRs
    value: 0.3
    tolerance: 0.03
  criterion: Pearson correlation over the SWRs of all 14 recordings pooled (M6, M7), with a two-sided t-test. The
    number of SWRs found is reported beside the paper's 11725. Reproduced when r is within tolerance
    and significant; partially reproduced when it is positive and significant but outside it.
- id: fig6s1-rsc-follows-mua-quartiles
  statement: RSC activity precedes SWRs that are preceded by hippocampal MUA (HPC QR1) and follows SWRs followed
    by it (HPC QR4), in both peak time and asymmetry index.
  source: Results, Skewness of peri-SWR hippocampal MUA, paragraph 1; Figure 6, figure supplement 1B
  quote: Both graphs show that mean peri-SWR activation tends to precede and follow the SWRs in HPC QR1 and QR4,
    respectively
  statistics:
  - about: peak time, HPC QR1 against QR4 (three stars in the panel)
    test: one-sided paired t-test
    p: 0.001
    p_relation: "<"
    n: 14 animals
  - about: peak time, HPC QR1 against QR2-3 and QR2-3 against QR4 (two stars in the panel)
    test: one-sided paired t-test
    p: 0.01
    p_relation: "<"
    n: 14 animals
  criterion: SWRs split by quartiles of MUA AI (M6, M7; Methods, Splitting SWRs into HPC quartiles); the peak time
    (M5) and AI of the mean RSC trace of HPC QR1, QR2-3 and QR4 per recording (legend); one-sided
    paired t-tests, earlier quartile lower. Reproduced when all three comparisons are significant
    for both measures and the mean of each is negative for QR1 and positive for QR4; partially
    reproduced when that holds for one measure.
- id: fig6s2-conditions-similar
  statement: The proportion of SWRs with sign-matched RSC and MUA asymmetry does not differ between VSD and
    iGluSnFR or sleep and urethane, and the correlation of the two indices is significant and close in all
    four.
  source: Figure 6, figure supplement 2
  quote: There is no statistically significant difference in the proportion of RSC and HPC MUA AI values with the
    same sign in VSD versus iGluSnFR (i) nor sleep versus urethane (ii) conditions. ( B ) The
    correlation coefficients between RSC and HPC MUA AI values are statistically significant across
    all four conditions and are close to each other
  depends_on:
  - fig6a-sign-match
  - fig6a-ai-correlation
  expected:
  - quantity: correlation of RSC AI and MUA AI, VSD (printed in panel B)
    value: 0.27104
    tolerance: 0.0271
  - quantity: correlation of RSC AI and MUA AI, iGluSnFR (printed in panel B)
    value: 0.33484
    tolerance: 0.0335
  - quantity: correlation of RSC AI and MUA AI, sleep (printed in panel B)
    value: 0.31359
    tolerance: 0.0314
  - quantity: correlation of RSC AI and MUA AI, urethane (printed in panel B)
    value: 0.2957
    tolerance: 0.0296
  criterion: The proportions of fig6a-sign-match compared between VSD and iGluSnFR and between sleep and urethane.
    The test is not named; the exact two-sided rank-sum test is used, as inferred for the other
    condition comparisons (opening comment). The correlation as in fig6a-ai-correlation within each
    condition. Reproduced when neither comparison is significant and the four correlations are
    significant and within tolerance; partially reproduced when a correlation is significant but
    outside it; not reproduced when a comparison is significant.
- id: fig7b-bundled-ripples-later
  statement: The asymmetry indices of both hippocampal MUA and RSC are higher for bundled than for single ripples,
    so RSC is more likely to follow bundled ripples.
  source: Results, Occurrence of single/isolated ripples versus ripple bundles, paragraph 1; Figure 7B iii and iv
  quote: This observation suggests that there is a higher chance for the neocortex to follow the bundled ripples
    compared to the single/isolated ones
  statistics:
  - about: mean HPC MUA AI, single against bundled
    test: one-sided paired Wilcoxon signed-rank test
    p: 6.103e-05
    n: 14 animals
  - about: mean RSC AI, single against bundled
    test: one-sided paired Wilcoxon signed-rank test
    p: 6.103e-05
    n: 14 animals
  criterion: SWRs split into bundled and single (M8); mean MUA AI and mean RSC AI (M6, M7) of each per recording;
    one-sided paired signed-rank tests, bundled higher. For a bundle, 0 s is its first ripple
    (legend of Figure 7E). Reproduced when both tests are significant; partially reproduced for one.
- id: fig7c-bundled-in-rsc-quartiles
  statement: Single ripples are more likely than bundled ones to fall in the lowest quartile of RSC AI, and
    bundled ripples more likely to fall in the highest.
  source: Figure 7C
  quote: Note that there is a higher chance for single/isolated ripples to lie in RSC or HPC QR1 and higher chance for
    bundled ripples to fall in RSC or HPC QR4
  statistics:
  - about: RSC quartiles, single against bundled
    test: one-sided paired Wilcoxon signed-rank test
    p: 1.221e-04
    n: 14 animals
  depends_on:
  - fig5b-mua-follows-rsc-timing
  - fig7b-bundled-ripples-later
  criterion: Per recording, the share of all single ripples, and of all bundled ripples, that lie in RSC QR1 and in
    RSC QR4 (the panel's values near 0.25 for single ripples show that each kind is its own
    denominator). One-sided paired signed-rank tests, single higher in QR1 and bundled higher in
    QR4. Reproduced when both are significant; partially reproduced for one. The legend gives one p
    for the two panels.
- id: fig7d-bundled-in-hpc-quartiles
  statement: Single ripples are more likely than bundled ones to fall in the lowest quartile of hippocampal MUA AI,
    and bundled ripples more likely to fall in the highest.
  source: Figure 7D
  quote: Note that there is a higher chance for single/isolated ripples to lie in RSC or HPC QR1 and higher chance for
    bundled ripples to fall in RSC or HPC QR4
  statistics:
  - about: HPC quartiles, single against bundled
    test: one-sided paired Wilcoxon signed-rank test
    p: 6.103e-05
    n: 14 animals
  depends_on:
  - fig7b-bundled-ripples-later
  criterion: As fig7c-bundled-in-rsc-quartiles, with the quartiles of the MUA AI (M6, M7) in place of the RSC AI.
    Reproduced when both one-sided tests are significant; partially reproduced for one.
- id: fig7s1c-activation-single-vs-bundled
  statement: Around bundled ripples the neocortex peaks later in all regions, stays active longer in all
    subnetworks, and is more strongly activated in all subnetworks but the medial one, than around
    single ripples.
  source: Results, Occurrence of single/isolated ripples versus ripple bundles, paragraph 1; Figure 7, figure
    supplement 1C
  quote: On average, neocortex stayed active for a longer time and peaked later around the bundled than
    single/isolated ripples ... Moreover, the neocortical activation was stronger around bundled than
    isolated ripples
  statistics:
  - about: weakest level marked for any significant comparison of the panel (one star)
    test: paired t-test
    p: 0.05
    p_relation: "<"
    n: 13 to 14 mice
  depends_on:
  - fig7b-bundled-ripples-later
  criterion: Peak time per region (9 regions), and amplitude and width per subnetwork (M3 to M5), from the mean
    traces around single and bundled ripples (M8) per recording. The legend says paired t-test and
    the Methods one-sided paired t-test, so one-sided is used, bundled higher, uncorrected, with
    two-sided as a variant. Where n is 13 the paper dropped an outlier outside 95% of the
    distribution (Methods, Data exclusion criterion); tests are shown with and without that.
    Reproduced when the 9 peak times, the 4 widths and the amplitudes of the visual, auditory and
    somatomotor subnetworks are significant and the medial amplitude is not; partially reproduced
    when the peak times and widths are significant in most of the regions and subnetworks.
- id: fig7s1d-deactivation-single-vs-bundled
  statement: The neocortical deactivation before SWRs is stronger in all subnetworks for bundled than for single
    ripples; it is longer in the medial subnetwork only, and its trough is later in most regions.
  source: Results, Occurrence of single/isolated ripples versus ripple bundles, paragraph 1; Figure 7, figure
    supplement 1D
  quote: Interestingly, the neocortical deactivation preceding SWRs was stronger in bundled than isolated ripples,
    pointing to the strength of neocortical down-states as a predictor of occurrence of bundled
    ripples
  statistics:
  - about: weakest level marked for any significant comparison of the panel (one star)
    test: paired t-test
    p: 0.05
    p_relation: "<"
    n: 13 to 14 mice
  depends_on:
  - fig7b-bundled-ripples-later
  criterion: As fig7s1c-activation-single-vs-bundled, on the trough before the SWR (M5). Reproduced when the
    amplitude is significantly larger for bundled ripples in all four subnetworks, the width in the
    medial one only, and the trough later in at least the six regions the panel marks (RSC, PtA, M2,
    V2M, V2L, V1). Partially reproduced when the amplitudes hold and the others do not.
- id: bundled-two-ripples
  statement: Of the bundled ripples detected, 62% consist of two ripples.
  source: Methods, Bundled ripples detection
  quote: 62 ± 0.03% (mean + SEM; n = 14 mice) of all detected bundled ripples in our data consist of two ripples
  expected:
  - quantity: mean over recordings of the percentage of bundled events with exactly two ripples
    value: 62
    tolerance: 6.2
    unit: "%"
  criterion: Bundled events by M8, counting the ripples (supra-threshold peaks) in each, per recording, then the
    mean over the 14. The printed SEM of 0.03% is not plausible beside a mean of 62% and may be 0.03
    as a proportion (3%), so 10% of the value is the tolerance. Reproduced when the mean is within
    it under one reading of M8.
- id: fig7s2-conditions-similar
  statement: The asymmetry indices of single and bundled ripples and their shares in the RSC and HPC quartiles are
    mostly alike across VSD and iGluSnFR and across sleep and urethane, with three exceptions among
    the comparisons.
  source: Figure 7, figure supplement 2
  quote: The only statistically significant difference is from comparing HPC MUA mean AI values of bundled ripples in
    VSD versus iGluSnFR conditions. ... There is no statistically significant in all eight comparisons
    here. ... There are two statistically significant differences out of eight comparisons here
  depends_on:
  - fig7b-bundled-ripples-later
  - fig7c-bundled-in-rsc-quartiles
  - fig7d-bundled-in-hpc-quartiles
  criterion: The per-recording values of the three claims named, for single and bundled ripples, compared between VSD
    and iGluSnFR and between sleep and urethane (24 tests, uncorrected). The test is not named; the
    exact two-sided rank-sum test is used, inferred from the p-values printed in the panels
    (0.007992 and 0.01998). Reproduced when the only significant differences are the paper's three,
    all between VSD and iGluSnFR (MUA AI of bundled ripples, and the shares of single ripples in HPC
    QR1 and in HPC QR4); not reproduced when any other is.
EOF
python tools/claims_check.py claims/abadchi-2020.yaml paper/10.7554-elife.51972.txt; grep -nP '—|\brather\b' claims/abadchi-2020.yaml
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/abadchi-2020.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
from scipy.stats import ranksums
E
python3 - <<'E'
from itertools import combinations
from collections import Counter
for a,b in((4,10),(6,8)):
    N=a+b;d=Counter(sum(c) for c in combinations(range(1,N+1),a));T=sum(d.values());s=0;o=[]
    for k in sorted(d):
        s+=d[k];o.append(round(2*s/T,6))
    print(a,b,o[:20])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 60,175p tools/claims_check.py; ls -la scripts; grep -o '2.2193.\{0,14\}\|7.8147.\{0,14\}\|1.1128.\{0,14\}\|2.9247.\{0,14\}\|1.1009.\{0,14\}\|1.8183.\{0,14\}\|6.103.\{0,14\}' paper/*.txt | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/abadchi-2020.yaml` with 37 claims, and it isn't committed. The checker finds every quote and reports no schema errors, but it still exits non-zero on six p-values. I confirmed those by reading. The paper prints five significant figures (e.g. 2.2193 × 10⁻¹⁰), while the checker only searches for four. I kept the exact values and left the checker alone.

**Text read**
- I read the version of record (PMC7096182) in full: main text, Methods and all supplement legends.
- No PDF was supplied, so I viewed the figure images on eLife's site for region groupings, region order and p-values printed in panels.
- I did not open the paper's source-data `.mat` files, or any dataset file beyond the Dryad title and description.
- The paper links no analysis code of its own, only third-party toolboxes, which I did not read.

**Counts**

| | Claims |
|---|---|
| Total | 37 |
| With a quote | 37 (none inferred) |
| With statistics | 18 (42 values) |
| With expected values | 9 |
| With a criterion | 37 |

**Conflicts in the paper, and what I followed**
- **Asymmetry index sign:** the Methods formula is reversed relative to the Results and Figure 5A. I followed the Results, where negative means activity before the ripple.
- **Optical band:** the Methods say 0.1–6 Hz and the video legends 0.5–6 Hz. The Methods come first and the other is a variant.
- **Unrestrained-sleep test:** p < 0.01 is impossible with four animal pairs, so two units of analysis are named.
- **Two-ripple bundles:** the printed error on the 62% (0.03%) looks wrong, so I used a 10% tolerance.

**Details left open, and the readings named**
- **Ripple threshold period in sleep:** whole recording, or NREM only.
- **Ripple threshold in unrestrained mice:** 2 or 3 SD.
- **Asymmetry index signal:** ΔF/F0, z-scored, or either with its minimum subtracted.
- **Peak search window:** ±200 ms or ±1 s.
- **Bundled-ripple threshold:** 2 or 3 SD, over the ripple's own trace or the whole recording.
- **Neocortical peak threshold:** 2 or 3 SD.
- **Up/down-state threshold:** 1, 2 or 3 SD, with 200 or 500 ms windows.
- **Optical-flow test sample:** iterations within one animal, or one direction per animal.
- **Condition comparisons:** the test is unnamed. I inferred an exact two-sided rank-sum test, because all five printed p-values are possible values of it at these group sizes.
- **Narrower choices**, such as the stripe regions and the interval-fit range, are named in their own criteria.

**Missing from the paper**
- There are no values for the number of SVD components, the baseline window, region coordinates or optical-flow settings.
- The rise-time test is not named; I assumed the paper's repeated-measures ANOVA.
- The claim of no delayed activation (`fig5s3-no-delayed-activation`) has no decision rule, so it may end up blocked.

**For the second reader:** where the paper gives no test, some cut-offs are my own reading of its wording. Examples are "almost all" as 8 of 9 regions, "most" as more than half, wave direction within 45° of lateral, and 10 ms bins for "continuum".

## End of run

38 turns, 5 minutes, $2.18 at API prices, result: success.
