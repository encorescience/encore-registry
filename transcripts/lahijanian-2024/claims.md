# lahijanian-2024 · claims · run 52697380883

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; cat tools/claims_check.py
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
ls -la paper claims | head -60; ls tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat tools/claims_check.py | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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
head -c 45000 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; grep -n 'Supplement\|^## \|^### \|github\|vailab' paper/*.txt | cut -c1-300; python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.find('Figure 2 c illustrates the average'); print(t[i:i+24000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.find('Figure 2 c illustrates the average'); print(t[i+24000:i+53000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext; pdftotext -layout paper/*MOESM1_ESM.pdf - | head -250; cat papers/datasets/lahijanian-2024.yaml; grep -rl ds005048 --include=* . 2>/dev/null | grep -v '^./.git/' | head; python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d)[:9000])"
```

**Agent calls Bash**

```bash
head -90 claims/alasfour-2024.yaml; tail -30 claims/alasfour-2024.yaml
```

Result: not kept, because it reads the paper's text.

```
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
# figures (per-feature accuracies, confidence intervals, the finite chance level, the
# per-participant matrices and curves) are not known here.
#
# Code read. None. The paper links no analysis code and names no software or toolbox.
#
# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
# Post-surgical days 3 to 7 only. ECoG at 1 kHz, preprocessed as in AJILE12 (median removed,
[... 100 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-024-63727-z.supp-41598_2024_63727_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds005048.yaml; grep -A25 'lahijanian\|s41598-024-63727' papers/manifest.yaml | head -50; python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if any(v=='ds005048' for v in o.values()): print(json.dumps(o)[:3000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/openneuro.json')))
E
python3 -c "import pypdf" ; python3 -c "import fitz"
```

```
Exit code 1
# Whether each paper OpenNeuro:ds005048 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005048
date: '2026-12-30'
papers:
- doi: 10.1038/s41598-024-63727-z
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OpenNeuro:ds005048 and no other dataset.
  - doi: 10.1038/s41598-024-63727-z
    status: stored
[... 33 more lines not kept]
```

**Agent**

The text and supplement are complete, and the paper links no analysis code. Next I'm checking whether the preprocessing pipeline it cites, and its figures, settle details the Methods leave open.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n 'Makoto\|miyakoshi' paper/*.txt | cut -c1-400 | tail -3; mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; for n in 1 2 4; do curl -sS -m 40 -L -o f$n.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-024-63727-z/MediaObjects/41598_2024_63727_Fig${n}_HTML.png"; done; ls -la; echo $TMPDIR
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f2.png"
}
```

Result: no output.

## Prompt

[Image: original 1574x2344, displayed at 1343x2000. Multiply coordinates by 1.17 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f4.png"
}
```

Result: no output.

**Message**

[Image: original 1702x2207, displayed at 1542x2000. Multiply coordinates by 1.10 to map to original image.]

**Agent calls WebFetch**

```json
{
 "url": "https://sccn.ucsd.edu/wiki/Makoto's_preprocessing_pipeline",
 "prompt": "List verbatim the pipeline's recommended parameter values: high-pass filter, line noise removal method, bad channel rejection criteria, ASR (clean_rawdata) burst criterion SD and window criterion, ICA algorithm, dipole residual variance threshold, dipole inside brain, ICLabel threshold."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n '^62\|62 \. \|Makoto\|Miyakoshi' paper/*.txt | tail -2 | cut -c1-300; sed -n '223,$p' paper/*.txt | head -c 600
```

Result: not kept, because it reads the paper's text.

**Agent calls WebFetch**

```json
{
 "url": "https://eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline",
 "prompt": "List verbatim the pipeline's recommended parameter values: high-pass filter, line noise removal method, bad channel rejection criteria, ASR (clean_rawdata) burst criterion SD and window criterion, ICA algorithm, dipole residual variance threshold, dipole inside brain, ICLabel threshold, and anything on dipole density plots FWHM."
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig; curl -sS -m 40 -L -o f3.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-024-63727-z/MediaObjects/41598_2024_63727_Fig3_HTML.png"; ls -l f3.png
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline",
 "offset": 100000,
 "prompt": "Quote verbatim recommended values: ASR/clean_rawdata burst criterion SD, window criterion, channel correlation criterion, dipole residual variance threshold, inside-brain criterion, ICLabel threshold, dipole density FWHM."
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f3.png"
}
```

Result: no output.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/lahijanian-2024.yaml <<'E'
# Claims for Lahijanian, Aghajan & Vahabi (2024), Sci. Rep., "Auditory gamma-band entrainment
# enhances default mode network connectivity in dementia patients", doi:10.1038/s41598-024-63727-z,
# on OpenNeuro ds005048.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC11161471, open access JATS), in
# paper/10.1038-s41598-024-63727-z.txt, with Methods, legends and Discussion, and the
# supplement (MOESM1, PDF, Supplementary Tables 1 and 2). No PDF of the paper was supplied, so
# Figures 1 to 4 were read from the image files on the publisher's site. Values said below to be
# read from a figure are approximate and are never used as expected values.
#
# Code read. None. The paper links no analysis code. It names EEGLAB with DIPFIT (Methods, EEG
# recording and preprocessing; Source (dipole) localization), BrainNet Viewer, and "Makoto's
# preprocessing pipeline" (its reference 62), a public wiki page
# (eeglab.ucsd.edu/wiki/Makoto's_preprocessing_pipeline). About the first 200,000 of its 251,513
# characters were consulted, through a page summary, for the values in O1; the page is a living
# document and may differ from the version the authors used.
#
# Seen of the dataset. Its title ("40Hz Auditory Entrainment") and the registry's own archive
# listing in targets/openneuro.json, which was printed in looking for the description and gives
# file names, counts and sizes (35 subjects, one EEGLAB recording and one events file each). No
# file of the dataset was opened. No criterion rests on that listing.
#
# Data the paper used. Thirty-five volunteers (17 females, 54 to 89 years) with memory
# complaints; P6 and P13 excluded, leaving 33 (Methods, Participants), which fits the t(32) of
# every paired test. Supplementary Table 1 gives code, MMSE, gender, age and dementia state.
# Counted from it, the 33 are 10 Normal (P1, P3, P8, P9, P10, P12, P22, P25, P26, P31), 6 MCI
# (P17, P18, P19, P27, P28, P32), 16 Mild AD and 1 Moderate AD (P24).
# EEG from 19 channels of the 10/20 system at 250 Hz, eyes open; reference earlobes (short
# session) or FCz (long session). One minute of rest was recorded before the task. The stimulus,
# a 5 kHz tone gated at 40 Hz with a 4% duty cycle, came in trials of 40 s interleaved with 20 s
# of silence; 6 trials in the short session and 10 in the long (Methods, Entrainment session).
#
# Method fixed by the paper. Criteria refer to these by number.
# M1 Participants. The 33 included in Supplementary Table 1 (P6 and P13 left out).
# M2 Preprocessing, in this order (Methods, EEG recording and preprocessing). High-pass above 1
#    Hz; line noise removed; bad channels rejected and interpolated; average reference; ASR;
#    average reference again; ICA; dipole fitting; bad dipoles rejected; then each channel
#    normalised to zero mean and unit variance.
# M3 Conditions. Stimulus is the 40 s trials; rest is the 20 s silences between them (Methods,
#    Entrainment session). The one-minute recording before the task is not the rest condition.
# M4 ES. The z-score of the PSD at 40 Hz among the frequency samples from 38 to 42 Hz (Methods,
#    Entrainment score/response), per channel. ER is ES in the stimulus minus ES at rest, taken
#    at Fz to rank participants.
# M5 Sites. Bipolar differences of the normalised channels. Frontal Fp1, Fp2, F3, Fz, F4;
#    parietal P3, Pz, P4, O1, O2. 10 F2F, 25 F2P and 10 P2P sites (Methods, Bipolar setup;
#    Supplementary Table 2).
# M6 PLV. Each site bandpassed around the frequency with a second-order Butterworth filter, 0.5
#    Hz on both sides (39.5 to 40.5 Hz for 40 Hz); Hilbert phase; then cut into 20 s windows;
#    PLV is the modulus of the mean phase-difference vector in a window. Averaged over the
#    windows and trials of a condition, then over the pairs of sites within a set that share no
#    channel (Methods, Phase locking value). That leaves 15 pairs in F2F, 200 in F2P and 15 in
#    P2P, counted here from Supplementary Table 2. Centre frequencies 1 to 45 Hz in 0.5 Hz steps
#    for the spectrum.
# M7 Time course. M6 at 40 Hz in 2 s windows with 90% overlap (Results, Connectivity over time;
#    Figure 4 legend).
# M8 Tests. Paired-sample t-test between stimulus and rest over participants; Wilcoxon rank-sum
#    between diagnostic groups; Pearson correlation; p < 0.05 (Methods, Statistical analyses). No
#    correction for multiple comparisons is mentioned. The number of tails is not stated; the
#    printed p-values are the two-sided values of the printed t with 32 degrees of freedom.
#
# Details the paper leaves open, with the readings it allows. An outcome that rests on one of
# them rests on an assumption.
# O1 Cleaning parameters. The Methods name the steps and cite the pipeline page, with no value
#    for the bad-channel rule, the ASR cutoff, the ICA algorithm or the dipole rule. Readings:
#    (a) the values the page gives where it gives one, ASR burst criterion 20 SD and dipoles
#    kept when inside the brain with residual variance below 15%, and EEGLAB defaults for the
#    rest; (b) M2 without the ICA-based rejection of sources, since the text does not say
#    whether rejected sources were subtracted from the channel data. If the deposited recordings
#    prove to be already preprocessed, they are used as deposited and no step is repeated,
#    except the final normalisation if it is absent.
# O2 PSD estimator. Not given. Figure 1c shows ES up to about 8.7, and a z-score of one sample
#    among n cannot exceed (n - 1)/sqrt(n), so 38 to 42 Hz must hold about 78 samples or more,
#    a spacing of about 0.05 Hz or finer. Readings: (a) the spectrum of 20 s segments (0.05 Hz,
#    81 samples), the window the paper uses for PLV and the length of a rest interval, averaged
#    over the segments of a trial; (b) the spectrum of each whole interval (40 s stimulus, 20 s
#    rest). Window taper and dB or linear power are not given either; linear power is used, as
#    the Methods speak of power, with dB as a variant, and a Hann taper is a standard choice.
#    Spectra at 0.5 Hz spacing are ruled out by the bound (9 samples, at most 2.67).
# O3 ES per participant. The Methods say both that ES is "calculated independently for each
#    participant" and that for the paired analysis it "was calculated for each trial"; the test
#    has 32 degrees of freedom, so it is on participants. Readings: (a) ES per trial, averaged
#    over trials; (b) ES of the PSD averaged over trials.
# O4 PLV filter. "Second-order" and the direction of filtering can be read as (a) a design call
#    of order 2 (a fourth-order bandpass) or (b) a bandpass of total order 2, each applied (i)
#    once forward or (ii) forward and backward. The text's "near-linear phase response" favours
#    (i). All four are run; (a)(i) is the main one.
# O5 Rest intervals and trials counted. (a) Every silence between two trials; (b) also the 20 s
#    after the last trial, when recorded. Figure 4a shows six stimulus and five rest cycles,
#    which favours (a). All trials of each participant's session are used for Figures 1 to 3.
# O6 Time stamp of a 2 s window. Figure 4a starts at about 2 s and the epochs of Figure 4b at
#    about -8 s on an axis starting at -10 s, which fits (a) the window's end; (b) its centre is
#    a variant.
# O7 Trials in the time courses. Figure 4a spans 340 s, the first six trials and the five rests
#    between them, so participants with ten trials contribute their first six. Figure 4b, "the
#    average of all trials", can be (a) all trials of each session or (b) the first six.
#    The epoch is -10 to 50 s from stimulus onset (Figure 4b axis). A trial with no recorded
#    part of the epoch contributes where it has data. The curves of Figure 4a look smoother than
#    those of 4b; no smoothing is described, and none is applied.
# O8 AD group. (a) Mild and Moderate AD together (17); (b) Mild AD only (16). Figure 4 has the
#    three groups Normal, MCI and AD and no participant is said to be left out, which favours (a).
# O9 "Most responsive ICs". Neither the number nor the ER threshold is given. Readings: (a) the
#    IC with the highest ER in each participant; (b) all retained ICs, density weighted by ER;
#    (c) all retained ICs with ER of 1 or more (a threshold of this file, one SD of the
#    neighbouring bins).
# O10 Density and anatomy. The kernel of the density map, the atlas that named the regions and
#    the DMN map are not given. The density uses the EEGLAB dipoleDensity default kernel, a
#    standard choice. Regions are named with the AAL atlas and the DMN is that of Yeo et al.
#    (2011, 7 networks), both choices of this file.
# Unless a criterion says otherwise, it is judged under every reading above that touches it, and
# the outcome is the one they all give; when they differ, the reading named as favoured (or the
# first) is adopted as an assumption.
#
# Points where the paper disagrees with itself. The last paragraph of the Introduction says
# entrainment "significantly increases the amount of synchrony between all sites of the three
# sets"; the Results and Figure 2b find no significant increase for F2F, and the claims follow
# the Results. Diagnoses (Supplementary Table 1) are the paper's own; if the dataset lacks them
# they are joined by participant code from that table.
schema_version: 2
paper: doi:10.1038/s41598-024-63727-z
claims:
- id: fig1a-psd-peak-40hz
  statement: The power spectrum averaged over participants, channels and trials has a peak at 40 Hz
    during the stimulus, showing the population's response to it, and none at rest.
  source: Figure 1a; Results, Variability in entrainment response, paragraph 1
  quote: Notably, there is a significant increase in power at the frequency of the entraining
    stimulus during the stimulus interval, which indicates the population's response to the
    external stimulus
  criterion: PSD per participant averaged over all 19 channels and trials (Figure 1a legend), for
    stimulus and rest (M1 to M3, O1, O2). The text calls the increase significant but reports no
    test for it. Judged here by the paper's test for stimulus against rest (M8), a paired t-test
    over participants of log power at the 40 Hz sample. Reproduced when it is higher in the
    stimulus at p < 0.05 and, in the mean spectrum between 38 and 42 Hz, 40 Hz is the maximum
    in the stimulus and not at rest. Partially reproduced when only one of the two parts holds.
- id: fig1b-topography
  statement: During the stimulus, entrainment is highest over frontal, parietal and occipital
    channels, with F3, Fz, F4, P3, Pz, P4, O1 and O2 showing the highest entrainment scores.
  source: Figure 1b; Results, Variability in entrainment response, paragraph 2
  quote: entrainment is primarily observed in the frontal, parietal, and occipital channels, with F3,
    Fz, F4, P3, Pz, P4, O1, and O2 exhibiting the highest levels of entrained responses
  criterion: ES per channel in the stimulus (M4, O2, O3), averaged over the 33 participants
    (Figure 1b legend). The paper gives no test. "Highest levels" can be read as (a) the mean ES of
    the eight channels as a group exceeds the mean of the other eleven, or (b) the eight are the
    top eight. Reproduced when (a) or (b) holds; not reproduced otherwise. The rank of all 19
    channels is reported. In the published map P8 appears to be above Pz and P3, so (b) may fail on
    the paper's own figure.
- id: discussion-temporal-lower
  statement: The entrainment response is weaker in temporal channels than in the frontal, parietal
    and occipital channels, although the stimulus is auditory.
  source: Discussion, Exploring the effect of auditory entrainment in temporal areas, paragraph 1;
    Figure 1b
  quote: despite the auditory nature of the stimulus, there appears to be a less pronounced
    entrainment response in temporal channels, which are associated with the initial stages of
    auditory processing
  criterion: Channel ES in the stimulus averaged over participants, as in fig1b-topography. The paper
    does not list the temporal channels. Readings are (a) T7 and T8 (T3 and T4 in the older names),
    and (b) T7, T8, P7 and P8 (T5 and T6 in the older names). The comparison set is the eight
    channels the Results name (F3, Fz, F4, P3, Pz, P4, O1, O2). No test is reported. Reproduced when,
    under one reading, the mean over the temporal channels is below the means of the frontal (F3,
    Fz, F4), parietal (P3, Pz, P4) and occipital (O1, O2) channels each; partially reproduced when
    it is below only some of them.
  depends_on:
  - fig1b-topography
- id: fig1c-es-fz-stimulus-vs-rest
  statement: The entrainment score at Fz is significantly higher during the stimulus than at rest.
  source: Figure 1c; Results, Variability in entrainment response, paragraph 3
  quote: Our analysis reveals a significant difference in the ES for channel Fz between the stimulus
    and rest intervals (paired t-test, t 32 = 6.9475, p-value = 7.2124e−08)
  statistics:
  - test: paired t-test
    statistic: t(32) = 6.9475
    p: 7.2124e-08
    n: 33 participants
  criterion: ES at Fz per participant in each condition (M1 to M4, O1 to O3, O5), paired t-test (M8).
    Reproduced when stimulus exceeds rest at p < 0.05. The t obtained is reported beside the paper's.
- id: fig1c-es-variability
  statement: Participants differ in how strongly they respond to the stimulus; not all show
    notable entrainment.
  source: Results, Variability in entrainment response, paragraph 3; Figure 1c
  quote: the distribution of the ES during the stimulus interval demonstrates that not all
    participants exhibit equally strong responses to the stimulus, resulting in a range of response
    powers
  criterion: ES at Fz in the stimulus per participant, as in fig1c-es-fz-stimulus-vs-rest. The paper
    shows the distribution with no test or threshold, so the rule is this file's. Reproduced when at
    least one participant's stimulus ES lies within the range of the 33 rest values and at least
    one lies above twice the group's mean stimulus ES; partially reproduced when only one of the two
    holds. The full range and SD are reported.
  depends_on:
  - fig1c-es-fz-stimulus-vs-rest
- id: fig2b-rest-f2p-highest
  statement: At rest, the 40 Hz phase locking value is significantly higher among frontal-to-parietal
    (F2P) sites than among parietal (P2P) or frontal (F2F) sites.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 4; Figure 2b
  quote: we observe a statistically significant higher level of synchronization in the long-range F2P
    connections compared to both the local connections in F2F and P2P sites (paired t-test, t 32 =
    8.9443, p-value = 3.2280e−10 for comparison of F2P with P2P, and t 32 = 5.8607, p-value =
    1.6253e−06 for comparison of F2P with F2F during rest
  statistics:
  - about: F2P against P2P at rest
    test: paired t-test
    statistic: t(32) = 8.9443
    p: 3.2280e-10
    n: 33 participants
  - about: F2P against F2F at rest
    test: paired t-test
    statistic: t(32) = 5.8607
    p: 1.6253e-06
    n: 33 participants
  criterion: Rest PLV at 40 Hz per participant and set (M5, M6, O1, O4, O5), paired t-tests over
    participants (M8). Reproduced when F2P is higher than each of the others at p < 0.05; partially
    reproduced when this holds for one of them.
- id: fig2b-f2p-increase
  statement: The 40 Hz phase locking value of F2P sites rises significantly from rest to stimulus.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 5; Figure 2b, center
  quote: Figure 2 b demonstrates a significant increase in the PLV from rest to stimulus for the F2P
    sites (paired t-test, t 32 = 4.8957, p-value = 2.6901e−05
  statistics:
  - test: paired t-test
    statistic: t(32) = 4.8957
    p: 2.6901e-05
    n: 33 participants
  criterion: PLV at 40 Hz per participant, averaged over the F2P pairs with no common channel, in
    stimulus and rest (M5, M6, O1, O4, O5); paired t-test (M8). Reproduced when stimulus exceeds rest
    at p < 0.05.
- id: fig2b-p2p-increase
  statement: The 40 Hz phase locking value of P2P sites rises significantly from rest to stimulus.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 5; Figure 2b, right
  quote: Similarly, the P2P sites exhibit a significant increase in synchronization from rest to
    stimulus (paired t-test, t 32 = 3.5254, p-value = 0.0013
  statistics:
  - test: paired t-test
    statistic: t(32) = 3.5254
    p: 0.0013
    n: 33 participants
  criterion: As fig2b-f2p-increase, for the P2P pairs. Reproduced when stimulus exceeds rest at p <
    0.05.
- id: fig2b-f2f-no-increase
  statement: The 40 Hz phase locking value of F2F sites does not rise significantly from rest to
    stimulus.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 5; Figure 2b, left
  quote: the slight increment in PLV from rest to stimulus among the F2F sites is not statistically
    significant (paired t-test, t 32 = 1.3039, p-value = 0.2016
  statistics:
  - test: paired t-test
    statistic: t(32) = 1.3039
    p: 0.2016
    n: 33 participants
  criterion: A claim of absence, judged on the paper's paired t-test over participants at 0.05 (M8),
    on PLV computed as in fig2b-f2p-increase for the F2F pairs, with filter reading (a)(i) of O4 and
    rest reading (a) of O5. Reproduced when p is 0.05 or more, not reproduced when p < 0.05. The mean
    difference with its 95% confidence interval is given either way, and the other readings are
    shown as variants.
- id: fig2c-order-of-enhancement
  statement: The rise in 40 Hz phase locking from rest to stimulus is largest for F2P sites,
    followed by P2P and then F2F.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 3; Figure 2c, lower panel
  quote: According to this plot, F2P sites exhibit the highest enhancement in connectivity, followed
    by P2P and F2F
  criterion: Stimulus minus rest PLV at 40 Hz, averaged over participants, per set (M5, M6, O1, O4,
    O5). The paper compares the means by eye with no test. Reproduced when the means are ordered F2P
    above P2P above F2F; partially reproduced when F2P is highest but the other two are reversed.
- id: fig2c-only-40hz
  statement: Across 1 to 45 Hz, only the 40 Hz bin shows a stimulus-driven rise in phase locking.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 3; Figure 2c, lower panel
  quote: This plot underscores that only the 40 Hz enhancement in connectivity is stimulus-driven
  criterion: Stimulus minus rest PLV for each centre frequency from 1 to 45 Hz in 0.5 Hz steps (M6),
    averaged over participants. The paper judges the plot by eye. The passband is 0.5 Hz on both
    sides, so the bins at 39.5 and 40.5 Hz reach 40 Hz and are not counted as other bins. Reproduced
    when, for both F2P and P2P, the 40 Hz difference is the largest of the spectrum and exceeds
    twice the largest absolute difference outside 39.5 to 40.5 Hz (the factor of two is this file's
    rule; the published peaks stand well clear of it for F2P). Partially reproduced when 40 Hz is the
    largest for both but the factor is met for one or none. F2F is reported and not judged, as it has
    no significant rise.
  depends_on:
  - fig2b-f2p-increase
  - fig2b-p2p-increase
- id: fig2c-rest-f2p-all-bins
  statement: Even at rest, F2P sites are more synchronised than F2F and P2P sites across all
    frequency bins.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 3; Figure 2c, middle panel
  quote: even during rest, there is a substantial amount of synchronization between F2P sites
    compared to the other sets across all frequency bins
  criterion: Rest PLV per set and centre frequency from 1 to 45 Hz (M6), averaged over participants.
    No test is reported per bin. Reproduced when the F2P mean is above both others at all 89 bins;
    partially reproduced when it is at 80 or more of them (90%, this file's rule).
- id: fig2c-theta-alpha-peaks
  statement: The phase locking spectrum peaks in the theta band for F2P sites and in the alpha band
    for P2P and F2F sites, in both stimulus and rest cycles.
  source: Results, Entrainment-induced synchronization and connectivity in frontoparietal networks,
    paragraph 3; Figure 2c, upper and middle panels
  quote: a distinct peak is observed in the theta band for F2P connectivity. In contrast, for the P2P
    and F2F sites a peak in connectivity occurs in the alpha band. It is noteworthy to point out the
    presence of these peaks during both stimulus and rest cycles
  criterion: For each set and condition, the centre frequency of the largest participant-mean PLV
    between 1 and 30 Hz (the search range is this file's, to leave out the 40 Hz response). The paper
    gives no band limits; the usual ones are taken, theta 4 to 8 Hz and alpha 8 to 13 Hz, with 8 Hz
    accepted for either. Reproduced when all six peaks (three sets, two conditions) fall in the
    stated band; partially reproduced when four or five do. In the published figure the peaks are
    near 6 Hz (F2P) and 8 to 9 Hz (P2P, F2F).
- id: fig2d-er-f2p-correlation
  statement: Across participants, the entrainment response correlates strongly with the rise in 40 Hz
    phase locking among F2P sites (r = 0.894).
  source: Results, Individual-level analysis, paragraph 1; Figure 2d
  quote: A significant positive correlation is observed between F2P connectivity and the ER value
    from rest to stimulus (corr. coeff. = 0.894, p-value = 2.5737e−12)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.894
    p: 2.5737e-12
    n: 33 participants
  expected:
  - quantity: Pearson r between ER at Fz and the F2P PLV difference at 40 Hz
    value: 0.894
    tolerance: 0.0894
  criterion: ER at Fz (M4, O2, O3) against stimulus minus rest PLV at 40 Hz averaged over F2P pairs
    (M6, O4, O5), Pearson correlation over participants (M8). Reproduced when r is within tolerance
    and positive at p < 0.05; partially reproduced when it is positive at p < 0.05 but outside
    tolerance.
- id: fig2d-er-p2p-correlation
  statement: Across participants, the entrainment response correlates moderately with the rise in 40
    Hz phase locking among P2P sites (r = 0.595).
  source: Results, Individual-level analysis, paragraph 1; Figure 2d
  quote: a moderate correlation is observed between P2P synchronization and the ER value (corr.
    coeff. = 0.595, p-value = 2.6000e−04)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.595
    p: 2.6000e-04
    n: 33 participants
  expected:
  - quantity: Pearson r between ER at Fz and the P2P PLV difference at 40 Hz
    value: 0.595
    tolerance: 0.0595
  criterion: As fig2d-er-f2p-correlation, for the P2P pairs. Reproduced when r is within tolerance
    and positive at p < 0.05; partially reproduced when it is positive at p < 0.05 but outside
    tolerance.
- id: fig2d-er-f2f-no-correlation
  statement: Across participants, the entrainment response does not correlate significantly with the
    change in 40 Hz phase locking among F2F sites (r = 0.247).
  source: Results, Individual-level analysis, paragraph 1; Figure 2d
  quote: in the case of F2F sites, there is no significant correlation between entrainment-induced
    synchronization and the ER value (corr. coeff. = 0.247, p-value = 0.1667)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.247
    p: 0.1667
    n: 33 participants
  criterion: A claim of absence, judged on the paper's test, the Pearson correlation over
    participants at 0.05 (M8), with ER and PLV as in fig2d-er-f2p-correlation for the F2F pairs and
    reading (a) of O2, O3 and O5 and (a)(i) of O4. Reproduced when p is 0.05 or more, not reproduced
    when p < 0.05. The r obtained is reported beside 0.247, and the other readings are shown as
    variants.
- id: fig3-sources-overlap-dmn
  statement: The sources with the strongest entrainment response are concentrated in the superior and
    inferior parietal lobes, precuneus, supramarginal, superior frontal and superior temporal
    regions, which overlap with the default mode network.
  source: Figure 3; Results, Effect of entrainment on default mode network connectivity, paragraph 2
  quote: a notable concentration of sources in the superior parietal lobe, inferior parietal lobe,
    precuneus, supramarginal, superior frontal, and superior temporal regions which all overlap with
    active areas within the DMN
  data: with_inputs
  criterion: ICA and DIPFIT dipoles with the MNI boundary element template, bilateral pairs where
    scalp maps are symmetric, and an ER per IC (Methods, Source (dipole) localization; M2, M4 applied
    to IC activity, O1 to O3). The most responsive ICs are chosen by each reading of O9 and their
    density and anatomy follow O10. The paper judges the overlap by eye, so the rule is this file's.
    Reproduced when the mean density in the six named regions together, and the mean density inside
    the DMN map, are each higher than in the rest of the cortex; partially reproduced when only one
    of them is. The density of each named region is reported. The outside data are the EEGLAB head
    template, the AAL atlas and a DMN map; the paper names only the first.
- id: fig3-majority-parietal
  statement: Most of the entrained sources lie in parietal regions when the left and right sides are
    taken together.
  source: Results, Effect of entrainment on default mode network connectivity, paragraph 3; Figure 3
  quote: the majority of the identified ICs are located in the parietal regions when considering both
    the left and right sides together
  data: with_inputs
  depends_on:
  - fig3-sources-overlap-dmn
  criterion: The ICs selected in fig3-sources-overlap-dmn, each dipole given the lobe of its nearest
    AAL region (O10; for reading (b) of O9, ICs are weighted by ER). The paper gives no count.
    "Majority" can be read as (a) more than half of the ICs or (b) more than in any other lobe.
    Reproduced when either holds. The counts per lobe are reported.
- id: fig4a-stimulus-above-rest-each-trial
  statement: Over the session, the mean 40 Hz phase locking value in each stimulus trial exceeds that
    of the rest intervals for F2P and P2P sites.
  source: Results, Connectivity over time, paragraph 2; Figure 4a
  quote: Despite its variability in time, the mean PLV during each stimulus trial consistently
    exceeds the mean of the rest intervals for both F2P and P2P sites
  criterion: Time course M7 averaged over participants for the first six trials and the five rests
    between them (O4, O6, O7), then averaged within each interval. "The mean of the rest intervals"
    can be (a) the mean over all rests or (b) each neighbouring rest. No test is reported. Reproduced
    when, under one reading, all six trials exceed rest for both sets; partially reproduced when
    this holds for one set.
- id: fig4a-f2p-highest-throughout
  statement: Phase locking at 40 Hz is higher among F2P sites than among F2F and P2P sites throughout
    the session.
  source: Results, Connectivity over time, paragraph 2; Figure 4a
  quote: synchronization between the distant F2P sites consistently shows higher levels throughout the
    task compared to the intraregional F2F and P2P sites
  criterion: Time courses as in fig4a-stimulus-above-rest-each-trial, averaged over participants. No
    test is reported. Reproduced when the F2P mean is above both others in every 2 s window;
    partially reproduced when it is in at least 90% of windows (this file's rule).
- id: fig4a-no-cumulative-effect
  statement: The effect of the stimulus on 40 Hz phase locking does not build up over successive
    trials.
  source: Results, Connectivity over time, paragraph 2; Figure 4a
  quote: no cumulative effect is observed across trials and over the entire duration of the task
  criterion: A claim of absence for which the paper names no test; it is read from the curves of
    Figure 4a. The closest test is this file's choice. For each participant and set, the slope of the
    mean PLV in each stimulus trial against trial number (1 to 6; M7, O4, O7), and a t-test of the 33
    slopes against zero at 0.05 (the t-test and threshold follow M8). Reproduced when no set has a
    significant positive slope; not reproduced when F2P or P2P has one; partially reproduced when
    only F2F has one. The slopes with 95% confidence intervals are given, and all ten trials of the
    long sessions are shown as a variant. The outcome rests on an assumption.
- id: fig4b-onset-latency
  statement: After stimulus onset, phase locking rises gradually and reaches its maximum after about 5
    s for F2P sites and about 4 s for P2P sites.
  source: Results, Connectivity over time, paragraph 3; Figure 4b, left
  quote: the initiation of each stimulus trial sees a gradual increase in PLV, reaching its maximum
    value after about 5 s for F2P and about 4 s for P2P sites
  expected:
  - quantity: time from stimulus onset to maximum PLV, F2P
    value: 5
    tolerance: 1
    unit: s
  - quantity: time from stimulus onset to maximum PLV, P2P
    value: 4
    tolerance: 1
    unit: s
  criterion: Onset-locked time course averaged over trials and participants (M7, O4, O6, O7). The
    tolerance is 1 s because the times are given as "about" in whole seconds and each value covers a
    2 s window. How the maximum was found is not stated. Readings are (a) the first local maximum
    after onset that reaches the mean level of the stimulus from 10 to 40 s, and (b) the time of the
    highest value in the 40 s stimulus. The published curves have their highest values later than the
    stated times (F2P late in the stimulus, P2P near 6 to 7 s), so (a) fits the text better.
    Reproduced when both times are within tolerance under one reading; partially reproduced when one
    is.
- id: fig4b-offset-decay
  statement: After the stimulus ends, phase locking falls gradually, undershoots, and returns to its
    initial level after about 10 s for F2P sites and 5 s for P2P sites.
  source: Results, Connectivity over time, paragraph 3; Figure 4b, left
  quote: At stimulus termination, a gradual decrease is observed in PLV, taking about 10 s for F2P and
    5 s for P2P sites, during which they return to their initial values after undergoing an
    undershoot effect
  expected:
  - quantity: time from stimulus end to return to the initial PLV, F2P
    value: 10
    tolerance: 1
    unit: s
  - quantity: time from stimulus end to return to the initial PLV, P2P
    value: 5
    tolerance: 1
    unit: s
  criterion: The time course of fig4b-onset-latency, from 40 s to 50 s after onset, the end of the
    paper's axis, continued to 60 s where rest is recorded. The tolerance has the same reason as there
    (for F2P it is also 10%). The initial value is not defined. Readings are (a) the mean PLV before
    onset (the windows of the 10 s before onset) and (b) the value at onset. An undershoot is present
    when the curve falls below the initial value after the stimulus ends; the return is the first
    time after its lowest point that the curve reaches the initial value again. Reproduced when both
    sets undershoot and both times are within tolerance under one reading; partially reproduced when
    both undershoot but one or both times are not.
- id: fig4b-p2p-faster
  statement: Phase locking changes faster among P2P sites than among F2P sites when the stimulus
    starts or stops.
  source: Results, Connectivity over time, paragraph 3; Figure 4b, left
  quote: P2P sites exhibit faster temporal dynamic changes at the onset of stimulus changes compared to
    F2P sites
  depends_on:
  - fig4b-onset-latency
  - fig4b-offset-decay
  criterion: The paper rests this on the times in the two claims above and reports no test.
    Reproduced when, under the reading adopted in each, the time to maximum and the time to return are
    both shorter for P2P than for F2P; partially reproduced when one is.
- id: fig4b-f2f-separates-ad
  statement: Among F2F sites, 40 Hz phase locking separates the AD group from the Normal and MCI groups
    more than it separates those two from each other.
  source: Results, Connectivity over time, paragraph 4; Figure 4b, right, upper panel
  quote: The F2F sites demonstrate the most amount of separation between the AD group and the other two
    groups (MCI and Normal)
  statistics:
  - about: AD against Normal and AD against MCI, at the time samples marked in the figure
    test: Wilcoxon rank-sum test at each time sample
    p: 0.05
    p_relation: "<"
    n: 17 AD, 10 Normal and 6 MCI participants (counted from Supplementary Table 1)
  criterion: Onset-locked F2F time course per participant (M7, O4, O6, O7), groups by O8, Wilcoxon
    rank-sum test at each time sample from -8 to 50 s for each pair of groups, p < 0.05 uncorrected
    (M8; Figure 4 legend). Separation is read as the number of significant samples, the only measure
    the figure offers. Reproduced when Normal against AD and MCI against AD each have more significant
    samples than Normal against MCI; partially reproduced when one does. The counts are also given
    for the 0 to 40 s stimulus alone.
- id: fig4b-f2p-p2p-separate-mci
  statement: Among F2P and P2P sites, 40 Hz phase locking separates the MCI group from the AD and
    Normal groups more than it separates those two from each other.
  source: Results, Connectivity over time, paragraph 4; Figure 4b, right, middle and lower panels
  quote: The F2P and P2P sites display the most amount of separation between the MCI group and the other
    two groups (AD and Normal)
  statistics:
  - about: MCI against AD and MCI against Normal, at the time samples marked in the figure
    test: Wilcoxon rank-sum test at each time sample
    p: 0.05
    p_relation: "<"
    n: 17 AD, 10 Normal and 6 MCI participants (counted from Supplementary Table 1)
  criterion: As fig4b-f2f-separates-ad, for F2P and P2P. Reproduced when, in both sets, MCI against AD
    and MCI against Normal each have more significant samples than Normal against AD; partially
    reproduced when this holds in one set, or when in both sets only one of the two pairs does.
- id: fig4b-group-order
  statement: Phase locking is lower in AD than in the Normal and MCI groups, and higher in MCI than in
    Normal, especially among F2P and P2P sites.
  source: Results, Connectivity over time, paragraph 4; Figure 4b, right
  quote: while the connectivity performance is markedly lower in AD patients than both the Normal and
    MCI groups, higher values of connectivity are observed for the MCI groups compared to the Normal
    group, especially in the F2P and P2P sites
  criterion: Per participant and set, the mean of the onset-locked time course over the 0 to 40 s
    stimulus (M7, O7), averaged within groups (O8). The paper reports no test of these means, only
    those at single time samples. Reproduced when AD is below Normal and below MCI in all three sets
    and MCI is above Normal in F2P and P2P; partially reproduced when that order (AD below Normal
    below MCI) holds in F2P or P2P but not all parts hold. Rank-sum tests (M8) of the pairs are
    reported.
E
python tools/claims_check.py claims/lahijanian-2024.yaml paper/*.txt; grep -n '—\|–\|\brather\b' claims/lahijanian-2024.yaml; python -c "
import yaml;c=yaml.safe_load(open('claims/lahijanian-2024.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])"; rm -rf $TMPDIR/fig; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lahijanian-2024.yaml`: 27 claims, all 27 with a quote and a criterion, 10 with statistics, and 4 with expected values.

The checker finds every quote and the schema is valid, but it exits non-zero on two p-values. The paper prints them with trailing zeros, "3.2280e−10" and "2.6000e−04", and the checker looks for 3.228e-10 and 0.00026. I confirmed both by reading and left the checker alone.

**Text read**
- I read the full text as served by PubMed Central (PMC11161471), with Methods and legends, and the supplement PDF (Supplementary Tables 1 and 2).
- No PDF of the paper was supplied, so I read Figures 1 to 4 from the publisher's image files.
- The paper links no analysis code. I consulted the preprocessing wiki page it cites through page summaries, covering about 200,000 of its 251,513 characters.

**Exposure to the dataset:** while looking for its description, I printed the registry's archive listing for ds005048, which gives file names, counts and sizes. I opened no dataset file, no criterion uses the listing, and the file's header says so.

**Details the paper leaves open, with the readings named (O1 to O10 in the header)**

| Detail | Readings |
|---|---|
| Cleaning parameters | the wiki's values, or no source rejection; recordings already preprocessed are used as deposited |
| Spectrum estimator | 20 s segments, or whole intervals; the scores in Figure 1c rule out 0.5 Hz spacing |
| Entrainment score per participant | mean over trials, or from the trial-averaged spectrum |
| Filter for phase locking | two meanings of "second-order", each run one-way or forward and backward |
| Rest intervals | between trials only, or also after the last trial |
| Time stamp of 2 s windows | window end, or centre |
| Trials in Figure 4b | all trials, or the first six |
| AD group | with or without the one Moderate AD participant |
| "Most responsive" sources | top one per participant, all weighted by response, or response of 1 or more |
| Density kernel, atlas and default mode network map | not given; choices of this file |

Some claims have further readings in their own criteria, such as how the time to maximum or the initial level is defined.

**Missing from the paper**
- **Tests:** several findings are judged by eye with no test (Figures 1b, 2c, 3 and 4a, and the Figure 4b timings). Their decision rules are this file's and are labelled so. The "no cumulative effect" claim rests on an assumption.
- **Source claims:** the two Figure 3 claims need an outside atlas, and the first also needs a default mode network map. The paper names neither, so both are marked `with_inputs`.

**Inconsistencies in the paper**
- The Introduction says synchrony rises significantly in all three sets of sites, but the Results find no significant rise for the frontal set. The claims follow the Results.
- In Figure 1b, P8 looks higher than Pz and P3, although the text does not list it among the highest channels.

## End of run

26 turns, 4 minutes, $1.45 at API prices, result: success.
