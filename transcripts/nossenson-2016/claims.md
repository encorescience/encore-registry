# nossenson-2016 · claims · run 51146726486

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper; wc paper/*.txt; ls claims | head -50
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl "bst-1" --include=* . | grep -v '^./.git/' | head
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
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper; wc paper/*; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/crcns-bst-1.yaml papers/datasets/nossenson-2016.yaml; grep -n -B3 -A25 "nossenson" papers/manifest.yaml; grep -n -A12 "bst-1" targets/crcns.json | cut -c1-1500; ls claims | grep -i crcns; git status --short | head
```

```
# Whether each paper CRCNS.org:bst-1 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: crcns
  id: bst-1
date: '2026-12-22'
papers:
- doi: 10.1016/j.neucom.2015.10.007
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: checks
  reason: The archive says the paper describes the dataset, and the paper names no dataset.
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neucom.2015.10.007
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,560p paper/10.1016-j.neucom.2015.10.007.txt
```

**Agent calls Bash**

```bash
sed -n 561,1100p paper/10.1016-j.neucom.2015.10.007.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1101,1626p paper/10.1016-j.neucom.2015.10.007.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 14000 paper/bst-1.data-description.txt; grep -n -i "code\|matlab" paper/bst-1.data-description.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neucom.2015.10.007.txt",
 "offset": 40,
 "limit": 525
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neucom.2015.10.007.txt",
 "offset": 560,
 "limit": 560
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#####" paper/bst-1.data-description.txt; grep -n -i "appendix\|^Table\|^Figure\|Page \|^Contents" paper/bst-1.data-description.txt | sed -n 1,200p; pip list 2>/dev/null | grep -i -E "mupdf|pdf"; which pdftoppm
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1693,2030p paper/bst-1.data-description.txt | cut -c1-600 | grep -vE '^[-0-9. ]*$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 2030,4345p paper/bst-1.data-description.txt | grep -vE '^[-−0-9. ]*$' | awk 'length>25'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 4335,4720p paper/bst-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 3880,4000p paper/bst-1.data-description.txt | tr '\n' '|'; python3 -c "import fitz" ; which pdftotext mutool gs convert
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neucom.2015.10.007.pdf",
 "pages": "4,15,20-28"
}
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR" && pip install --target "$TMPDIR/pm" pymupdf 2>&1 | tail -2; R= cat > r.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import fitz
d=fitz.open(sys.argv[1]); print(len(d))
for p in (20,21,23,25,27,28): d[p-1].get_pixmap(dpi=110).save(f"{sys.argv[3]}/p{p}.png")
E
python3 -I r.py $R/paper/10.1016-j.neucom.2015.10.007.pdf "$TMPDIR/pm" "$TMPDIR"; ls "$TMPDIR"; echo "$TMPDIR"; cd $R; python -c "import yaml,jsonschema;print('ok')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p23.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p25.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p28.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p27.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p21.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd "$TMPDIR" && sed -i 's/for p in (.*): /for p in (4,15): /' r.py && python3 -I r.py paper/10.1016-j.neucom.2015.10.007.pdf "$TMPDIR/pm" "$TMPDIR" 2>/dev/null; cd - >/dev/null
sed -n 2875,2995p paper/bst-1.data-description.txt | tr '\n' '|'; echo; sed -n 3254,3420p paper/bst-1.data-description.txt | tr '\n' '|'; echo; sed -n 1745,1830p paper/bst-1.data-description.txt | tr '\n' '|'; ls claims | head; git log --oneline | head -3
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p15.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cat > claims/nossenson-2016.yaml <<'E'
# Claims for Nossenson, Magal & Messer (2016), "Detection of stimuli from multi-neuron activity:
# Empirical study and theoretical implications", Neurocomputing; data in CRCNS:bst-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (main text with Methods, from the PDF supplied under paper/;
# Figures 3, 5, 6, 7, 8 and 9 were read on the PDF pages). The supplement is not a file of its own
# under paper/. Its text (preprint dated 2015-11-07) is reproduced in the archive's documentation,
# paper/bst-1.data-description.txt, and was read there, as the paper's supplement: its legends and
# its Table 1. Its figures were not available as images, so no value or curve was read from them.
# Every quote is from the main text. The main text cites "Appendix B.5" (ROC curves) and "Appendix C"
# (stimulus timing); in the supplement as read these are its Figure 5 and its Table 1.
#
# Code: the main text links none. The archive's documentation says that the detector code is
# distributed with the data (MUA_detector_code.zip, top script
# MUA_real_data_detection_carmen_test_bench.m). It was NOT read, because it is one of the dataset's
# files, which a reader does not open. A detail called open below is open in the paper; that code
# may settle it, and the protocol then says to follow it where the Methods are silent.
#
# The data the paper used: 20 multi-unit recordings from the inferior colliculus and pontine
# nucleus of 8 anesthetized adult male Sprague Dawley rats, by a twisted platinum wire tetrode or a
# Si-TiN array; white noise at 70 dB to the right ear, stimuli of 400 to 470 ms, onsets 2.45 to
# 15.5 s apart; voltage digitized at 15 kHz, stored with the stimulus start times. The Methods say
# 60 stimuli per recording. Supplement Table 1 lists, per file, the electrode, depth, stimulus
# duration Ts, onset interval and number of stimuli, and gives other counts for files 1 (56),
# 2 (43), 9 (47) and 20 (144). File numbers below are those of that table; Figures 6 and 7 are
# file 15, Figures 5, 8 and 9 are file 5, and the exception of section 3.2.3 is recording 1.
#
# SHARED METHOD, cited by the criteria.
# M1 Preprocessing (section 2.3.5): causal operations only. Recordings already filtered at 300 to
#    3000 Hz are down sampled by an integer factor to the rate closest to, and not below, 6000 Hz;
#    unfiltered ones are first filtered from 300 Hz to half the new rate with a four pole
#    Butterworth filter. Power line harmonics at 250 and 450 Hz are removed with narrow two pole
#    Butterworth stop bands. One channel per recording, the one with the best response to stimulus.
#    Open: the width of the stop bands and any anti-alias filter (standard choices, to be stated),
#    and how the best channel was chosen (the archive's documentation says that a file supplied
#    with the data lists the channel used for each recording).
# M2 Outlier removal (section 3.2.2): samples with voltages larger than six times the standard
#    deviation of the raw signal during stimulus presence are set to zero. Figure 8b shows it applied
#    to the signal both detectors receive. Open: whether the standard deviation is taken from
#    (a) all stimuli of the recording or (b) the first 10 only (the part used for estimation,
#    section 2.2.1). "Larger" is read as absolute value, as the outliers of Figure 8a go both ways.
# M3 Detection zone and probabilities (section 2.1): the zone of each stimulus is its interval
#    [onset, onset + Ts] delayed by toffset. PD is the proportion of the time inside the zones that
#    the flag is on; PFA is the proportion of the stimulus-free time, outside the zones, that the
#    flag is on. Both are counted over samples. A ROC curve is PD against PFA as the threshold
#    varies. Open: the thresholds used (every distinct value of the statistic is a standard
#    choice); the value of toffset (section 2.1 says known for each subject from preliminary
#    tests, section 2.2.1 says estimated by fitting the variance curve; no value is given, so it
#    is taken from that fit, M5); and the part of the recording scored, (a) all of it, as Figure 6b
#    averages 60 stimuli, or (b) all of it after the first 10 stimuli, on which the model is fitted.
# M4 Energy detector (section 2.2.2, equations 10 and 11, Figure 3b): the squared signal through a
#    leaky integrator with decay rate alphaLR = 1/Tmemory, thresholded. Tmemory is Ts/32, Ts/8 and
#    Ts/2 (section 3.1.3; Figures 6, 7 and 9). The scale beta does not change a ROC curve. The
#    Methods chose the best Tmemory per data set, from the whole recording, and show it with a
#    longer and a shorter one; the supplement's Figure 5 uses these three in the files whose legends
#    the text preserves.
# M5 Model fit (section 2.2.1, equations 3 to 9): from the first 10 stimulus responses, toffset, R0,
#    R1 and ggain are first fitted to the empirical variance curve by minimum mean square error,
#    with t1 = t2; the spike shape g(t) comes from the difference of the spectra during the steady
#    state response and without stimulus, scaled by equation 9; all but toffset are then refined by
#    a gradient search for the maximum likelihood.
# M6 Model based detector (section 2.2.1, Figure 3a): an array of chained Kalman filters with the
#    covariance of the fitted model, a register array, the log likelihood ratio of stimulus
#    presence to absence, and a fixed threshold. The paper gives only this overview and refers to
#    Nossenson & Messer (2011), doi:10.1162/NECO_a_00257, for the derivation. Open in this paper:
#    the state dimension of the filters, the number of filters and the offset range each covers,
#    the prior weights of the registers and the stopping rule of the gradient search. No reading of
#    them can be named from the text; they are to be taken from the cited article, which the
#    paper gives as the definition of the detector, or from the code distributed with the data.
#    Without either, the claims that need this detector are methods_underspecified.
#
# The paper reports no hypothesis test, p-value or interval, so no claim has statistics.
#
# Not written as claims: the conjecture that neural tissue executes a modified energy detection
# scheme (section 4.4, Figure 10, Table 1), which the paper offers as a conjecture and supports only
# with published results of others; and the remarks on computational cost (section 4.2), which are
# arguments and not measurements.
schema_version: 2
paper: doi:10.1016/j.neucom.2015.10.007
claims:
- id: outliers-in-13-of-20-files
  statement: In 13 of the 20 recordings the voltage contains a few very short, very intense
    outliers; the other 7 are free of them.
  source: Results 3.1.1, Raw Electrode Voltage Data, paragraph 1; headings of 3.2.1 and 3.2.2
  quote: of 20 files there were few cases of very short yet very intense outliers that may have been
    caused by a single spiking neuron situated extremely close to the electrode
  expected:
  - quantity: recordings with outliers, out of 20
    value: 13
    tolerance: 1.3
    unit: recordings
  criterion: Per recording, after M1, count the samples whose absolute voltage exceeds six times the
    standard deviation of the signal during stimulus presence (the threshold of section 3.2.2, M2).
    A recording has outliers when it has at least one such sample. The paper does not say that
    the 13 were counted with this threshold, which it gives only for the removal; it is the only
    definition of an outlier in the paper. The two readings of M2 for the standard deviation are both
    run. Reproduced when the count is within tolerance under one of them. The number of outliers in
    each recording is reported, as is whether files 5 and 20 have them and file 15 does not
    (Figure 8a; supplement Figure 1 legend; section 3.2.1).
- id: fig4-wider-histogram-during-stimulus
  statement: The voltage fluctuates more during the stimulus than in its absence, so the amplitude
    histogram is wider, in all recordings.
  source: Results 3.1.1, paragraphs 1 and 2; Figure 4
  quote: The Gaussian bell of the histograms taken during stimulus presence was wider compared to the
    Gaussian bell in the absence of a stimulus, indicating that the variance during stimulus
    presence is
  criterion: Per recording, after M1, the standard deviation of the voltage during stimulus presence
    against that in the absence of stimulus. Reproduced when it is larger during the stimulus in all
    20 recordings, since section 3.1.1 says that all twenty files resembled the example. Two
    readings of stimulus presence are allowed, (a) onset to onset + Ts (section 3.1.1), and (b)
    that interval delayed by toffset (Figure 4 legend, "during the response to stimulus"). The paper
    does not say whether outliers were removed for the histograms, so both are run, without
    removal and with M2.
- id: fig4-gaussian-shape
  statement: The amplitude histograms, during the stimulus and in its absence, have a Gaussian-like
    bell shape.
  source: Results 3.1.1, paragraph 2; Figure 4
  quote: sence of stimulus both exhibited a Gaussian like bell shape
  criterion: The paper judges this by eye on the probability density of the voltage (Figure 4) and gives
    no measure or limit of closeness to a Gaussian. It also says that the Gaussian fails in the tails
    (section 4.3). The histograms of Figure 4 are made for every recording, with the same readings of
    stimulus presence and of outlier removal as fig4-wider-histogram-during-stimulus, and shown
    with the Gaussian of the same mean and variance. How close is close enough is open, and the
    text names no reading of it; the author states the measure used as an assumption, or blocks the
    claim as methods_underspecified. The bin width is a plotting choice.
- id: mean-response-near-zero
  statement: The stimulus-aligned mean of the multi-unit response is close to zero and approaches zero
    as more responses are averaged, at the rate expected for averaging noise.
  source: Results 3.1.2, paragraph 1; supplement Figure 3 (50 repetitions)
  quote: The empirical mean of the multi-unit response to stimulus was close to zero and it further
    approached zero as the number of waveform averages grew
  expected:
  - quantity: amplitude of the 50-repetition mean over the amplitude of the raw signal (one over the
      square root of 50)
    value: 0.141
    tolerance: 0.0141
  criterion: Per recording, after M1, average the voltage over stimulus-aligned responses. The
    supplement's Figure 3 uses fifty repetitions, shows about 0 to 0.8 s, and says that the envelope of
    the fluctuations fell by about the square root of 50 compared with the raw data, as expected.
    Recordings with fewer than fifty stimuli use all they have, with the square root of that number.
    Two parts are tested. The amplitude of the mean falls as the number of averages grows, and its
    ratio to the raw amplitude at fifty repetitions is within tolerance. The amplitude is
    the standard deviation over the window; "envelope" may also be read as the peak
    absolute value, which is run as the second reading. Which fifty repetitions is open; the
    readings are the first fifty and all of them (with the matching square root). Outlier removal is
    not mentioned, so both are run. Reproduced when both parts hold in all 20 recordings under one
    reading, and partially reproduced when only the first does. The number of recordings within
    tolerance is reported.
- id: fig5-variance-peak-and-plateau
  statement: In all 20 recordings the response variance rises sharply after stimulus onset to a peak and
    then decays to a steady level that is above the level before the stimulus and below the peak.
  source: Results 3.1.2, paragraph 2; Figure 5 (file 5); supplement Figure 4 (all files)
  quote: Shortly after stimulus onset, the variance rises sharply to a peak level, and then decays in an
    exponential manner to a new steady state level which is higher than the level prior to stimulus
    ... onset but lower than the peak level
  criterion: Per recording, after M1, the empirical variance as a function of time from onset, over ten
    stimulus repetitions, smoothed over twenty adjacent samples (section 3.1.2). The ten are taken as
    the first 10, the part used for estimation (section 2.2.1). Reproduced when peak > steady level >
    level before the stimulus in all 20 recordings, as the paper says that all files share the
    shape. The paper gives no windows. The readings are (a) the levels of the fitted model
    curve (M5; the solid line of Figure 5), and (b) the empirical curve with windows read from
    Figure 5, which are -0.1 to 0 s for the level before the stimulus, 0.1 s to offset for the steady
    level (the solid line is flat there) and the maximum between onset and 0.1 s for the peak. Under
    (b) a maximum of a noisy curve is biased upward, so the size of peak over steady level
    is reported. Whether outliers were removed is not said, so both are run.
- id: fig5-variance-undershoot-after-offset
  statement: In all 20 recordings the variance drops sharply after stimulus offset to below the level
    before the stimulus, and then rises back to it.
  source: Results 3.1.2, paragraph 2; Figure 5 (file 5); supplement Figure 4 (all files)
  quote: starts and the variance sharply declines to a level which is lower than the level prior to
    stimulus onset. The variance then rises in an exponential manner back to its initial level
  criterion: The variance curve and the two readings of fig5-variance-peak-and-plateau. Under (a) the
    fitted curve's minimum after offset is below its level before the stimulus. Under (b) the mean of
    the empirical curve just after the delayed offset (offset + toffset) is below its mean from -0.1 to
    0 s, and its mean from there to the end of the plotted window (0.9 s) is closer to that level. The
    length of the window after offset is not given; in Figure 5 the solid line is below its first level
    for about 0.1 s, which is used. Reproduced when it holds in all 20 recordings, partially
    reproduced when it holds in most of them. Reading (a) alone cannot show an undershoot that
    the data lack, because the model imposes one whenever it has a response, so an outcome under (a)
    only is reported as such.
- id: fig5-model-fits-variance
  statement: The time course of the response variance is consistent with the prediction of the authors'
    two-state neuron population model.
  source: Results 3.1.2, paragraph 2; Figure 5 (file 5); supplement Figure 4 (all files)
  quote: Observe that the response-variance is consistent with the prediction of the model by Nossenson
    & Messer (2010, 2011)
  criterion: Per recording, fit toffset, R0, R1 and ggain to the empirical variance curve by minimum
    mean square error with equations 3 to 8 and t1 = t2 (M5), and draw both curves as in Figure 5. The
    paper gives no measure of fit. What it calls consistent is that the features described in
    fig5-variance-peak-and-plateau and fig5-variance-undershoot-after-offset, found in the empirical
    curve, are those the model predicts. Reproduced when both claims hold on the empirical curve
    (their reading b) and the fitted curve shows the same features in all 20 recordings. Whether Figure
    5 shows the first fit or the one refined by maximum likelihood is open; the text calls the line
    "a result of parametric fit of the variance", which supports the first, and the refined
    one is the second reading. The residual of the fit is reported.
  depends_on:
  - fig5-variance-peak-and-plateau
  - fig5-variance-undershoot-after-offset
- id: fig6-energy-noise-falls-with-memory
  statement: In the absence of stimulus, the energy statistic with the longest integration time (Ts/2)
    is the least noisy and the one with the shortest (Ts/32) the noisiest.
  source: Results 3.1.3, paragraph 1; Figure 6 (file 15)
  quote: the energy test statistics, the detector with integration time Ts/2 has the lowest noise level,
    and the detector with integration time Ts/32 has the highest noise level
  criterion: On file 15, after M1, the three energy statistics of M4, scaled as average power (beta equal
    to alphaLR, which gives the three the common baseline seen in Figure 6b). Reproduced when the noise
    level in the absence of stimulus orders Ts/32 > Ts/8 > Ts/2. The noise level can be read as (a) the
    standard deviation over time in the stimulus-free time (Figure 6a) or (b) the standard deviation
    over the 60 stimulus-aligned responses, averaged over times before onset (the dashed lines
    of Figure 6b). Stimulus-free time still holds the decay of the Ts/2 statistic after each
    stimulus, which raises (a) for that detector, so the part just before onset is shown as well.
- id: fig6-likelihood-ratio-flat-baseline
  statement: In the absence of stimulus the likelihood ratio of the model based detector is almost flat,
    whereas the three energy statistics are noisier.
  source: Results 3.1.3, paragraphs 1 and 2; Figure 6 (file 15)
  quote: the base line level of the true likelihood ratio (optimal detector) is almost flat with only
    tiny fluctuations, whereas the three energy test statistics are more noisy
  criterion: On file 15, the log likelihood ratio (M5, M6) and the three energy statistics (M4). The noise
    level is read in the two ways given in fig6-energy-noise-falls-with-memory. The likelihood ratio
    is a pure number and the energy statistics are powers, and the paper does not say how their
    noise is compared. By Figure 6 the comparison is with the size of the response in the same
    trace, so each noise level is divided by the rise of the mean trace from baseline to its maximum
    during the stimulus. Reproduced when this is smaller for the likelihood ratio than for all three
    energy statistics under one reading.
- id: fig6b-shapes-after-onset
  statement: All four statistics rise sharply at stimulus onset; the likelihood ratio then stays
    elevated, while the energy statistic with the shortest memory follows the variance, with an
    emphasized onset, and its transient becomes longer and smoother as the memory grows.
  source: Results 3.1.3, paragraph 2; Figure 6b (file 15)
  quote: The energy test statistic of the energy detector with the shortest memory is similar to the
    empiri ... cal variance and it exhibits an emphasized response to stimuli edges ... (Tmemory)
    grows, the transient response of the energy statistic due to stimuli edges ... becomes longer and
    smother
  criterion: On file 15, the average of each statistic over the 60 stimulus-aligned responses, as in Figure
    6b. The paper describes shapes and gives no measure. By its description and figure, reproduced when
    (i) all four averages rise after onset and stay above baseline until the delayed offset, (ii) the
    Ts/32 energy statistic peaks near onset and falls to a lower steady level, and (iii) the
    time from onset to maximum increases with Tmemory over Ts/32, Ts/8 and Ts/2 (in Figure 6b the
    Ts/2 statistic is still rising at offset). Partially reproduced when only the energy statistics,
    or only some of the three parts, agree.
- id: fig6b-likelihood-ratio-drops-at-offset
  statement: When the stimulus stops, the likelihood ratio falls sharply below its baseline, whereas the
    energy statistics fall more slowly, and less steeply the longer the integration time.
  source: Results 3.1.3, paragraph 2; Figure 6b (file 15)
  quote: When the stimulus stops, the true likelihood ratio de clines sharply below the baseline level,
    whereas the decline of the energy test statistic ... is generally slower and it becomes less steep
    as the integration time grows
  criterion: On file 15, the averages of fig6b-shapes-after-onset. Reproduced when the average likelihood
    ratio falls below its level before onset after the delayed offset, and the decline of the
    average energy statistics after it becomes slower from Ts/32 to Ts/8 to Ts/2. The paper gives no
    measure of steepness. The readings are (a) the time to fall halfway from the value at offset to
    baseline and (b) the largest slope after offset as a fraction of that fall. The same measure for
    the likelihood ratio is reported.
- id: fig7a-model-detector-90-percent
  statement: In file 15, a recording free of outliers, the model based detector reaches 90% detection at a
    false alarm probability below 5 in a million.
  source: Results 3.2.1, paragraph 2; Figure 7a (file 15)
  quote: optimal detector crosses the 90 percent detection probability with less than five out of ... one
    million (PF A < 5E -6) false alarm probability
  criterion: On file 15, the ROC curve (M3) of the model based detector (M5, M6). Reproduced when the
    smallest PFA at which PD is at least 0.9 is below 5E-6, under one of the readings of the part
    scored (M3). Partially reproduced when it is above that and still at least 1000 times lower than
    the PFA at which the first energy detector reaches 0.9 (the paper's comparison, in the same
    paragraph). A recording of this length has so few stimulus-free samples that 5E-6 is
    a handful of samples, so the count of false alarm samples is reported.
- id: fig7a-energy-detector-90-percent
  statement: In file 15 the first energy detector to reach 90% detection is the one with the intermediate
    integration time (Ts/8), at a false alarm probability of 0.007.
  source: Results 3.2.1, paragraph 2; Figure 7a (file 15)
  quote: to cross this detection probability is the detector with the intermediate integration time
    (Tmemory = Ts/8), and it reaches 90% detection probability at a false alarm probabil ity of 0.007
  expected:
  - quantity: false alarm probability at which the Ts/8 energy detector reaches 90% detection
    value: 0.007
    tolerance: 0.0007
  criterion: On file 15, the ROC curves (M3) of the three energy detectors (M4). Reproduced when, among the
    three, Ts/8 reaches PD = 0.9 at the lowest PFA and that PFA is within tolerance, under one of the
    readings of the part scored (M3). Partially reproduced when only the order holds.
- id: fig7-energy-near-optimal-from-one-percent
  statement: In file 15 the energy detector with the intermediate integration time (Ts/8) detects almost as
    well as the model based detector from a false alarm probability of about 0.01 upward.
  source: Results 3.2.1, paragraph 3; Figure 7a and 7b (file 15)
  quote: ergy detectors with intermediate integration times (Nint = Ns/8) is very close to the optimal
    model based detector starting from a false alarm probability of one hundredth
  criterion: On file 15, the difference in PD between the model based detector and the Ts/8 energy detector
    at equal PFA, from PFA = 0.01 upward. "Very close" is not defined. The one comparison the
    paper offers is its own curves in Figure 7a, where the two differ by about 0.04 at PFA 0.01 and by
    less from there on. Reproduced when the difference is at most that (0.04, widened by 10% to 0.044)
    at every PFA from 0.01 upward. The largest difference is reported.
- id: fig7-long-memory-lags
  statement: In file 15 the energy detector with the longest integration time (Ts/2) lags behind and joins
    the other two at a false alarm probability of about 0.2.
  source: Results 3.2.1, paragraph 3; Figure 7b (file 15)
  quote: The energy detector with the highest integration time lags behind and joins the other two energy
    detectors at false alarm probability of about two tenth
  expected:
  - quantity: false alarm probability at which the Ts/2 energy detector joins the other two
    value: 0.2
    tolerance: 0.02
  criterion: On file 15, the ROC curves of the three energy detectors. Reproduced when the PD of Ts/2 is
    below that of both others at PFA below 0.2 and has joined them there. When curves have joined is
    not defined. The readings are (a) the difference from the lower of the other two is no larger than
    0.01, about the smallest separation visible in Figure 7b, with the PFA at which this first holds
    within tolerance; and (b) the difference at PFA 0.2 itself is no larger than 0.01, since the paper
    says "about". Partially reproduced when Ts/2 lags and approaches the others at another PFA.
- id: fig8-outlier-saturates-model-detector
  statement: In file 5 an outlier drives the likelihood ratio to extreme values and keeps the model based
    detection flag on for longer than the flag of the energy detector, which is less affected.
  source: Results 3.2.2, The effect of outliers; Figure 8a (file 5)
  quote: The figure shows that the outlier leads to an infinite true likelihood ratio values and to a full
    time assertion of the optimal detection flag. The test statistic and the detection flag of the
    energy detector are less affected and asserted for a shorter time
  criterion: On file 5 without outlier removal, the statistics and flags of the model based detector
    (M5, M6) and of the energy detector with Ts/8 (Figure 8a legend), each with the threshold that gives
    PFA = 0.035 (section 3.2.2), around the outlier at about 77.5 s from recording start (section
    3.1.1; it is outside the stimuli). Reproduced when the outlier turns both flags on and the
    model based flag stays on longer. The two durations are reported. The printed PFA of 0.035 is
    higher than Figure 9a suggests for the flags drawn (at 0.015 both detectors already exceed 90%
    detection there), so 0.0035 is run as a second reading, a possible misprint. Whether the model
    was fitted with the outliers in is open; both are run where the first 10 stimuli have any.
- id: fig9a-energy-better-with-outliers
  statement: In file 5, before outlier removal, the model based detector no longer outperforms at very low
    false alarm probabilities, and the energy detectors with Ts/32 and Ts/8 do better there.
  source: Results 3.2.2, The effect of outliers; Figure 9a (file 5)
  quote: Note that in the presence of outlier, the optimal detector no longer outperforms the energy
    detector at very low probabilities of false alarm and the energy detectors with Tmemory = {Ts/32,
    Ts/8} perform better at these operating points
  criterion: On file 5 without outlier removal, the ROC curves (M3) of the four detectors. The paper does not
    bound "very low". By Figure 9a the Ts/32 curve is above the model based one up to a PFA of about
    0.004 and the Ts/8 curve up to about 0.005. Reproduced when there is a range of PFA below 0.005 in
    which both energy detectors have a higher PD than the model based detector. Partially
    reproduced when only one of them does. The PFA at which the curves cross is reported.
- id: fig9b-model-better-after-removal
  statement: In file 5, once outliers are removed, the model based detector detects better than the energy
    detectors at every false alarm probability.
  source: Results 3.2.2, Solution to the outlier effect; Figure 9b (file 5)
  quote: of true detection of the optimal detector combined with outlier removal is higher than ... the
    detection probability of the energy detector for all false alarm probabilities
  criterion: On file 5, the ROC curve of the model based detector after outlier removal (M2) against those of
    the three energy detectors. Reproduced when its PD is higher than that of each energy detector at
    every PFA; where both have reached PD = 1 the tie is not counted against it. Two choices are
    open. The energy detectors run on (a) the cleaned signal, as Figure 8b and the change of their
    curves from Figure 9a to 9b show, or (b) the raw signal, as the sentence names removal for the
    optimal detector only. The range of PFA is (a) all of it, as the sentence says, or (b) 0 to
    0.015, as Figure 9b shows. Any PFA range where the order is reversed is reported with its size.
- id: fig9b-detection-at-low-false-alarm
  statement: In file 5 after outlier removal, at a false alarm probability of 1.178E-4, the model based
    detector detects 95.5% of the stimulus time and the energy detector 18.27%.
  source: Results 3.2.2, Solution to the outlier effect; Figure 9b (file 5)
  quote: at PF A = 1.178E -4 , the optimal detector reaches 95.5% true detection (Pd = 0.955) whereas the
    energy detects only 18.27% of total stimuli time
  expected:
  - quantity: detection probability of the model based detector at PFA 1.178E-4
    value: 0.955
    tolerance: 0.0955
  - quantity: detection probability of the energy detector at PFA 1.178E-4
    value: 0.1827
    tolerance: 0.01827
  criterion: The curves of fig9b-model-better-after-removal, read at PFA = 1.178E-4. The paper does not say
    which energy detector the 18.27% is for, and the marker in Figure 9b sits where the Ts/32 and Ts/8
    curves overlap. The readings are Ts/32 and Ts/8; Ts/2 is excluded, as its curve is near zero
    there. Reproduced when both values are within tolerance under one reading. Partially reproduced
    when only the model based value is, and the energy detectors are far below it.
- id: outlier-removal-restores-roc
  statement: In the 13 recordings with outliers, setting the outliers to zero is enough to restore ROC curves
    like those of the outlier-free recordings.
  source: Results 3.2.2, Solution to the outlier effect; supplement Figure 5
  quote: times in 13 files, we found that the naive solution of forcing the outliers to zero was
    sufficient for restoring the typical ROC curves that were obtained in outlier free files
  criterion: On every recording found to have outliers in outliers-in-13-of-20-files, the ROC curves with and
    without removal (M2). The typical curve of an outlier-free file is described in section 3.2.1 as
    the model based detector being much better at very low PFA. Reproduced when, after
    removal, the model based detector has a higher PD than all three energy detectors over the PFA
    range 0 to 0.015 (the range of supplement Figure 5) in all of these recordings. Recording 1, which
    the paper treats as a separate case, is above only up to PFA 0.5, so it is included here. The
    number of recordings in which the order without removal is reversed at low PFA is reported.
  depends_on:
  - outliers-in-13-of-20-files
- id: model-better-in-19-of-20
  statement: In 19 of the 20 recordings the model based detector, combined with outlier removal, detects
    better than the energy detector at every false alarm probability; the remaining one is mixed.
  source: Discussion 4.1; Results 3.2, paragraph 1; supplement Figure 5
  quote: The empirical tests presented here showed that in 19 out of 20 recordings, the model ... based
    detector obtained better detection results compared with the energy detector for every probability
    of false alarm
  expected:
  - quantity: recordings in which the model based detector is better at every false alarm probability
    value: 19
    tolerance: 1.9
    unit: recordings
  criterion: Per recording, the comparison of fig9b-model-better-after-removal, with its open choices (the
    signal given to the energy detectors, and the range of PFA) and those of M2, M3 and M6. A recording
    counts when the model based detector has a higher PD than each of the three energy detectors at
    every PFA in the range, ties at PD = 1 aside. The range of all PFA is the better supported, as the
    text says "every" and the exception of section 3.2.3 lies above 0.5. Reproduced when the count is
    within tolerance under one combination of the readings, and every combination is reported.
    Partially reproduced when the model based detector is better in most recordings but fewer than
    that. The recordings that fail are named.
- id: gap-large-only-at-low-false-alarm
  statement: Across recordings the advantage of the model based detector is substantial mainly at very low
    false alarm probabilities, and the energy detector is close to optimal at moderate and high ones.
  source: Introduction, last paragraph but two; Discussion 4.1 and 4.2; supplement Figure 5
  quote: also show that the performance gap in favor of the optimal detector is substantial mainly in very
    low probabilities of false alarm. Thus, in moderate to high probabilities of false alarm, the energy
    detector is close to optimum
  criterion: Per recording, after outlier removal, the difference in PD between the model based detector and
    the best of the three energy detectors (section 2.2.2 presents the best per data set) as a function
    of PFA. The paper does not bound the ranges. Its worked cases give "very low" as below 5E-6
    (section 3.2.1) and 1.178E-4 (section 3.2.2), and near optimal performance from 0.01 upward
    (section 3.2.1), so the difference at 1.178E-4 is compared with that at 0.01 and above. Reproduced
    when it is larger at 1.178E-4 than at every PFA from 0.01 upward in at least 19 recordings (the
    paper sets recording 1 apart). The sizes at 1.178E-4, 0.01, 0.1 and 0.5 are reported for every
    recording, since the paper puts no number on "substantial" or "close".
- id: recording-1-mixed-result
  statement: In recording 1, which has intense fluctuations outside the stimuli, the model based detector is
    better only up to a false alarm probability of 0.5 and worse above it.
  source: Results 3.2.3 and footnote 9
  quote: of the model based detector had a superior performance only up to a false alarm prob ability of 0.5
    and had an inferior performance in higher probabilities of false alarm
  expected:
  - quantity: false alarm probability at which the ROC curves cross in recording 1
    value: 0.5
    tolerance: 0.05
  criterion: On recording 1 (footnote 9; file 1 of supplement Table 1), the ROC curves of the model based and
    energy detectors after outlier removal, with the readings of fig9b-model-better-after-removal.
    Reproduced when the model based detector is above below the crossing and under it beyond, with the
    crossing within tolerance. Which energy detector the crossing is with is open; the readings are the
    best of the three for this recording (section 2.2.2) and each of the three. Partially
    reproduced when they cross at another PFA.
- id: recording-1-lower-performance
  statement: Both detectors perform worse in recording 1, the one with intense fluctuations outside the
    stimuli, than in the other recordings.
  source: Results 3.2.3
  quote: high intensity fluctuations outside the auditory stimuli intervals. This resulted-in lower
    detection performance with both detectors
  criterion: The ROC curves of model-better-in-19-of-20. The paper gives no summary of performance and does
    not say what "lower" is compared with; the other recordings are the only comparison it
    holds. Performance is PD at a given PFA (section 2.1), taken at the PFA values the paper uses for its
    examples, 1.178E-4 and 0.01. Reproduced when recording 1 is below the median of the other 19 for
    the model based detector and for the best energy detector at both values. Its rank among the 20
    is reported.
E
python tools/claims_check.py claims/nossenson-2016.yaml paper/10.1016-j.neucom.2015.10.007.txt; grep -n "—\|–\|[Rr]ather" claims/nossenson-2016.yaml; sed -n 4000,4345p paper/bst-1.data-description.txt | grep -c "Ns/8"; sed -n 3850,4345p paper/bst-1.data-description.txt | grep -n "Ns/\|Nint" | sort -k2 | awk -F: '{print $2}' | sort | uniq -c
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement doesn't use the same three memory lengths in every file, so I'm checking which files differ before correcting that note.

**Agent calls Bash**

```bash
sed -n 3840,4345p paper/bst-1.data-description.txt | grep -n -A3 "Ns/\|Nint\|Optimal\|Figure 5" | grep -E "Ns/|Optimal|Figure|-[0-9]+$" | grep -vE '\-0$' | tail -120 | tr '\n' ' '; sed -n 1693,1830p paper/bst-1.data-description.txt | grep -n "Appendix"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "square&\|Ns/128" paper/bst-1.data-description.txt; sed -n 3805,3882p paper/bst-1.data-description.txt | tr '\n' '|'; echo; sed -n 4125,4345p paper/bst-1.data-description.txt | tr '\n' '|'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 4040,4072p paper/bst-1.data-description.txt | tr '\n' '|'; cat > "$TMPDIR/e.py" <<'E'
p='claims/nossenson-2016.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""longer and a shorter one; the supplement's Figure 5 uses these three in the files whose legends
#    the text preserves.""","""longer and a shorter one. The legends of supplement Figure 5 give the three used in each file:
#    Ts/32, Ts/8 and Ts/2 in all files but 1 and 2 (Ts/16, Ts/2 and 2Ts), 10 (Ts/8, Ts/4 and Ts/2)
#    and 13 (Ts/128, Ts/32 and Ts/8). "The three energy detectors" of a recording are these. The
#    supplement says the intermediate one is the best for the file. Section 2.2.2 gives the range
#    tested as Ts/32 to Ts, which 2Ts and Ts/128 exceed; the supplement's own list is followed.""")
r("""range 0 to 0.015 (the range of supplement Figure 5) in all of these recordings.""","""range 0 to 0.015 (the range of Figures 7a and 9b) in all of these recordings.""")
r("Introduction, last paragraph but two;","Introduction, last paragraph but one;")
r("best of the three for this recording (section 2.2.2) and each of the three.","best of the three for this recording (Ts/2, the intermediate one in supplement Figure 5) and\n    each of the three (Ts/16, Ts/2 and 2Ts).")
open(p,'w').write(s)
E
python "$TMPDIR/e.py" && python tools/claims_check.py claims/nossenson-2016.yaml paper/10.1016-j.neucom.2015.10.007.txt; grep -c "^  criterion" claims/nossenson-2016.yaml; grep -c "^  expected" claims/nossenson-2016.yaml; git status --short claims; rm -rf "$TMPDIR/pm" "$TMPDIR"/p*.png "$TMPDIR"/*.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The temp-file cleanup was blocked, and because it was in the same command, the edits weren't applied either. I'll leave the temp files alone and rerun only the edits.

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/e.py <<'E'
p='claims/nossenson-2016.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""longer and a shorter one; the supplement's Figure 5 uses these three in the files whose legends
#    the text preserves.""","""longer and a shorter one. The legends of supplement Figure 5 give the three used in each file:
#    Ts/32, Ts/8 and Ts/2 in all files but 1 and 2 (Ts/16, Ts/2 and 2Ts), 10 (Ts/8, Ts/4 and Ts/2)
#    and 13 (Ts/128, Ts/32 and Ts/8). "The three energy detectors" of a recording are these. The
#    supplement says the intermediate one is the best for the file. Section 2.2.2 gives the range
#    tested as Ts/32 to Ts, which 2Ts and Ts/128 exceed; the supplement's own list is followed.""")
r("""range 0 to 0.015 (the range of supplement Figure 5) in all of these recordings.""","""range 0 to 0.015 (the range of Figures 7a and 9b) in all of these recordings.""")
r("Introduction, last paragraph but two;","Introduction, last paragraph but one;")
r("best of the three for this recording (section 2.2.2) and each of the three.","best of the three for this recording (Ts/2, the intermediate one in supplement Figure 5) and\n    each of the three (Ts/16, Ts/2 and 2Ts).")
open(p,'w').write(s)
E
python /tmp/claude-1001/e.py && python tools/claims_check.py claims/nossenson-2016.yaml paper/10.1016-j.neucom.2015.10.007.txt; grep -c "^  criterion" claims/nossenson-2016.yaml; grep -c "^  expected" claims/nossenson-2016.yaml; git status --short claims; sed -n 4040,4072p paper/bst-1.data-description.txt | tr '\n' '|'
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/nossenson-2016.yaml` with 24 claims. The quote and schema checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the version of record with its Methods, plus the PDF pages for Figures 3 and 5 to 9.
- **Supplement:** it is not a separate file under `paper/`. Its text (preprint of 2015-11-07) is inside `paper/bst-1.data-description.txt`. I read it there as the paper's supplement, for its legends and Table 1, and did not treat it as missing. That is a judgement for the second reader to confirm. Its figures were not available as images. All quotes are from the main text.

**Counts**

| | Claims |
|---|---|
| With a quote | 24 |
| With a criterion | 24 |
| With expected values | 7 |
| With statistics | 0 (the paper reports no tests, p-values or intervals) |

**Details left open, with the readings named in the file**
- **Six-SD outlier threshold:** SD from all stimuli or the first 10 only. The paper does not say the 13 outlier files were counted with this rule.
- **Response delay (`toffset`):** no value is given, so it is taken from the variance fit.
- **Part of the recording scored:** all of it, or all after the first 10 stimuli.
- **Signal given to the energy detectors:** cleaned or raw.
- **"Every" false alarm probability:** the full range, or 0 to 0.015.
- **18.27% energy detector value (Figure 9b):** Ts/32 or Ts/8.
- **Variance levels:** from the fitted curve, or from windows read off Figure 5.
- **False alarm rate in Figure 8:** printed as 0.035, but Figure 9a suggests 0.0035. Both are run.
- **Vague terms:** "noise level", "steepness" and "joins" have named readings. For "very close", "very low" and "lower performance" I took single limits from the paper's figures and worked examples.
- **Gaussian shape of the histograms:** the paper gives no measure and allows no named reading. The author must state an assumption or block the claim.

**Missing for the claims**
- **Model-based detector:** the paper gives only an overview. Filter dimension and number, prior weights and the stopping rule are open with no readings to name. They must come from Nossenson & Messer (2011) or the code; otherwise the claims that need this detector are `methods_underspecified`.
- **Detector code:** the paper links none. It is distributed inside the dataset (`MUA_detector_code.zip`), so I did not open it.

**Inconsistencies noted in the file**
- The Methods say 60 stimuli per recording, but supplement Table 1 lists other counts for files 1, 2, 9 and 20.
- Files 1, 2, 10 and 13 use different energy detector memory lengths from the rest.

I left out the neural-tissue conjecture and the computational cost remarks, because they are not findings from these recordings.

Cleanup of my temporary files (a PDF renderer and page images in `/tmp/claude-1001`) was blocked, so they remain there, outside the repository.

## End of run

30 turns, 4 minutes, $1.63 at API prices, result: success.
