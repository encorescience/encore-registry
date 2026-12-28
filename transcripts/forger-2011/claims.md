# forger-2011 · claims · run 52171152828

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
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
[... 800 more lines not kept]
```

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
ls -laR paper | head -50; wc paper/*.txt; ls claims tools; head -20 paper/*.txt | cut -c1-600; grep -rl -i sgamp --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1002089.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/forger-2011.yaml papers/match/physionet-sgamp.yaml; grep -n -B3 -A25 sgamp papers/manifest.yaml; grep -n -A25 '"sgamp"' targets/physionet.json | cut -c1-1500; cat transcripts/match/physionet-sgamp/paper-match-report.md; (which antiword catdoc libreoffice soffice; file paper/*.doc; strings -n 6 paper/*.doc | head -80; strings -el -n 6 paper/*.doc | head -80); sed -n 1,60p tools/claims_check.py; ls docs/agents
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/agents/claims.md; cat schemas/claims.schema.json; grep -l -i "simulat" claims/*.yaml | head; grep -h -i -A3 -B12 "simulation of the model\|no recording\|model simulation" claims/*.yaml | head -90; sed -n 60,140p tools/claims_check.py
```

```
You are the reader for paper `{key}` in the reproduction registry; its data are in {dataset}.{reader_several} The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.

Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.

{existing}

Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.

Provenance for the opening comment: written by an agent (model "{model}", Claude Code, runner "{runner}"), {date}, protocol as stated in docs/protocol.md.

Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).

Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.

Run every command in the foreground and wait for it to finish.
{

[... 505 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && for n in 3 4 6 7; do curl -sSL -m 60 -o fig$n.png "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1002089.g00$n"; done; file fig*.png
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && for n in 2 5; do curl -sSL -m 60 -o fig$n.png "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1002089.g00$n"; done; file fig*.png; pwd
```

**Agent calls Bash**

```bash
echo $TMPDIR; ls $TMPDIR; mkdir -p paper/figs && cp $TMPDIR/fig*.png paper/figs/; git status --short; git check-ignore paper
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
rm -r paper/figs; ls paper
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig3.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig7.png"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 2009x1087, displayed at 2000x1082. Multiply coordinates by 1.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent**

The figures loaded, and they settle several details the text leaves out: axis ranges, pulse scaling and correlation ranges. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/forger-2011.yaml <<'EOF'
# Claims for Forger, Paydarfar & Clay (2011), "Optimal Stimulus Shapes for Neuronal Excitation",
# PLoS Computational Biology. Dataset named by the registry: PhysioNet sgamp.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md (version pilot-20, Reader). The reader did not
# look at the dataset's data or files, only its title and description on the archive.
#
# Text read. The full text as served by PubMed Central (PMC3131391, open access JATS), in
# paper/10.1371-journal.pcbi.1002089.txt (main text, Methods, legends), and the supplement Text S1
# (paper/10.1371-journal.pcbi.1002089.supp-pcbi.1002089.s003.doc). No PDF was supplied. The images
# of Figures 2 to 7 were read from the journal's website for what the text does not give (axes,
# ranges); values read from them are approximate and are marked as read from the figure. Figures S1
# and S2 (TIF) were not seen. Equations 1, 3 and 4 are images missing from the text, as is the
# denominator in "d . s / was used in Figure 7".
#
# Code. The paper links none. It names Matlab's bvp4c and Mathematica for the calculus of variations
# and LabView for the stimulus.
#
# The data the paper used.
# - Preparation: squid giant axons, membrane potential and applied current. Species, sampling rate
#   and temperature in degrees are not given (the model's phi of 1.5 is said to match the temperature).
# - Noise stimulus: sums of excitatory and inhibitory model post-synaptic currents (PSCs), generated
#   independently as Poisson processes, identical in profile, so that the mean current is zero. Rise
#   time constant 0.25 msec, decay time constant 1 msec unless otherwise noted. Intensity was set so
#   that spikes were rare (0.05 to 1 Hz).
# - Conditions: (1) balanced PSCs, 1 msec decay, seven axons (Figures 3 and 4); (2) inhibitory PSCs
#   only (Figure 6); (3) balanced PSCs with 20 msec decay against 1 msec (Figure 7A, B); (4) as 3 with
#   raised intracellular pH (Figure 7C). The number of axons is given for condition 1 only.
# - Current pulses: the spike-triggered average replayed as a stimulus, rectangular pulses of 1 to 10
#   msec with the same RMS current, and the calculus of variations waveforms (Figure 3C and Results).
# - Model results (Figures 2, 5A, S1, S2) use no recordings.
#
# Where the paper disagrees with itself.
# - Trial length: 100 sec (Results; Figure 3A), 10 sec periods (Methods, Experimental).
# - Poisson rate: 1 per msec (Figure 3 legend), 10 per msec for each type (Methods, Experimental).
# Neither enters a criterion except the trial length in fig3b-twenty-one-spikes.
#
# Details open for all the claims on recordings, with the readings the paper allows. The criteria
# call them "the shared readings". The author runs each of them.
# - Spike detection: no threshold is given. Spikes are aligned at the maximum overshoot potential
#   (Figure 3 legend), so a spike is a peak above 0 mV, aligned at that peak. The spikes in Figure 3
#   stand about 100 mV above rest, so the threshold is a standard choice that should not matter.
# - End of the 20 msec window: (W1) at the peak voltage, the point of alignment (Results, Optimization
#   using noisy perturbations, paragraph 1); (W2) at the start of the upstroke. Figure 3C cuts the
#   stimulus near the upstroke, and the average peaks about 3 msec before the peak voltage in Figure
#   3B but about 2 msec before time 0 in Figure 4, which suggests W2 for Figures 4 to 7. The paper
#   does not define the upstroke; the maximum of the second derivative of voltage in the 5 msec
#   before the peak is a standard choice.
# - Trials entering one axon's average: (T1) one trial, as in Figure 3; (T2) all trials of the axon
#   with the same PSC condition, pooled. In both, only trials with a rate of 0.05 to 1 Hz (Results,
#   Optimization using noisy perturbations, paragraph 1).
# - The minimum number of spikes in an average is not given; the number is reported for each.
# - Which axons: the paper analyses seven for condition 1 and does not name them. All axons that have
#   the condition are used. For conditions 2 to 4 the paper gives no number of axons, so results are
#   given for each axon; the rule "more than half of the axons" in those criteria is the reader's.
schema_version: 2
paper: doi:10.1371/journal.pcbi.1002089
claims:
- id: fig2b-depolarizing-rms
  statement: In the Hodgkin and Huxley model, the calculus of variations stimulus that takes the
    model from rest to the threshold state reached by a 4 msec depolarizing pulse uses about 40%
    less RMS current than that pulse.
  source: Results, Stimulus optimization in the Hodgkin & Huxley model, paragraph 1; Figure 2A and 2B
  quote: The RMS current of the calculus of variations stimulus over its 20 msec duration is
    approximately 40% less than that of the 4 msec duration rectangular pulse
  data: elsewhere
  where: no data; a computation on the model given in Methods, Theoretical, with no recordings
  expected:
    quantity: reduction in RMS current, optimized stimulus against 4 msec rectangular pulse
    value: 40
    tolerance: 4
    unit: "%"
  criterion: The model of Methods, Hodgkin & Huxley model (phi 1.5, the stated rates and Nernst
    potentials; the conductances, 120, 36 and 0.3 mS/cm2, are those of the 1952 model it cites).
    The L2 norm of I_stim over 20 msec is minimized from the resting state to V 7.91 mV, m 0.1173,
    n 0.3548, h 0.5954 (Methods, Calculus of variations) by solving the Euler equations as a boundary
    value problem. Equations 3 and 4 are missing from the text and follow from the
    functional described there. The pulse is a 4 msec depolarizing pulse of slightly suprathreshold
    amplitude (Methods, same section). How the RMS of the pulse is normalized is open. The readings
    are (a) both over the same 20 msec, and (b) each over its own duration, 20 and 4 msec. Reproduced
    when the reduction is within tolerance under either.
- id: fig2b-oscillatory-component
  statement: The optimized depolarizing stimulus of the model has an oscillatory component before the
    final depolarization, seen as a loop around the resting state in phase space.
  source: Results, Stimulus optimization in the Hodgkin & Huxley model, paragraph 1; Figure 2A (arrow)
    and 2B
  quote: the stimulus obtained from the calculus of variations contains an oscillatory component, seen
    as a loop around α 0 in Figure 2A (arrow) coinciding with the oscillations in stimulus current
    and membrane potential shown in Figure 2B
  data: elsewhere
  where: no data; a computation on the model given in Methods, Theoretical, with no recordings
  depends_on:
  - fig2b-depolarizing-rms
  criterion: From the optimized stimulus of fig2b-depolarizing-rms. Reproduced when the current is
    first positive, then negative, then positive before the end of the 20 msec, as in Figure 2B, and
    the membrane potential goes above and then below rest before the final depolarization.
- id: fig2c-rebound-rms
  statement: For post-inhibitory rebound in the model, the calculus of variations stimulus uses about
    22% less RMS current than the 10 msec hyperpolarizing rectangular pulse.
  source: Results, Stimulus optimization in the Hodgkin & Huxley model, paragraph 1; Figure 2A and 2C
  quote: In this case the RMS current throughout its 20 msec duration is ∼22% less than that of the 10
    msec duration rectangular pulse
  data: elsewhere
  where: no data; a computation on the model given in Methods, Theoretical, with no recordings
  expected:
    quantity: reduction in RMS current, optimized stimulus against 10 msec hyperpolarizing pulse
    value: 22
    tolerance: 2.2
    unit: "%"
  criterion: As fig2b-depolarizing-rms, with a 10 msec hyperpolarizing pulse whose amplitude is raised
    until a spike follows (Results, same paragraph; Methods, Calculus of variations). The end state is
    the model's state at the end of that pulse, which the paper does not print; it is computed. The
    same two readings of the pulse's RMS apply, (a) over 20 msec and (b) over the pulse's own 10 msec.
    Reproduced when the reduction is within tolerance under either.
- id: figs1-endogenous-similar
  statement: Optimal stimuli constrained to be synaptic currents, through a conductance that cannot be
    negative, are not substantially different from the unconstrained ones, at least when the synaptic
    reversal potential is far from the membrane potential.
  source: Results, Stimulus optimization in the Hodgkin & Huxley model, paragraph 2; Text S1; Figures
    S1 and S2
  quote: are not substantially different from the results in Figure 2 at least when E syn is far from
    the membrane potential V ( t )
  data: elsewhere
  where: no data; a computation on the model given in Methods, Theoretical, and Text S1, with no
    recordings
  criterion: The problem of Text S1 (equations S1 to S3, z of 50 kOhm cm2) solved to V 7.2 mV, m 0.112,
    n 0.3485, h 0.5435 for E_syn 25 mV, and to V -3 mV, m 0.035, n 0.270, h 0.68 for E_syn -25 mV,
    against the unconstrained optimum. Which end state the unconstrained curves use is open; the
    readings are (a) the same end state and (b) that of Figure 2. The paper gives no measure of
    similarity. The one it defines, the cosine of the angle between two signals (Methods, Convolutions
    and correlations), is used over the 20 msec. No threshold is given; the paper calls values of
    about 0.6 to 0.9 "close to a correlation value of one" (Results, Post-synaptic current duration
    and optimality; range read from Figure 7B, panel a), so 0.6 is taken as the lower bound.
    Reproduced when the cosine is at least 0.6 for both values of E_syn, partially reproduced for one.
- id: fig3b-twenty-one-spikes
  statement: In the example axon, a 100 second trial of balanced excitatory and inhibitory PSCs with a
    1 msec decay evoked twenty-one action potentials, a rate below 1 Hz.
  source: Figure 3A and 3B, legend; Results, Optimization using noisy perturbations, paragraph 1
  quote: B ) All twenty-one action potentials from the trial were superimposed by aligning their peak
    voltages, i.e., the maximum overshoot potential
  expected:
    quantity: action potentials in the example trial of 100 seconds
    value: 21
    tolerance: 2.1
    unit: spikes
  criterion: Spikes counted by the shared rule (a peak above 0 mV). The paper does not say which axon
    this is. What the trial is can be read as (a) one continuous recording of 100 sec (Results;
    Figure 3A) or (b) successive 10 sec periods of one axon and one stimulus setting that add up to
    100 sec (Methods, Experimental). Reproduced when a balanced, 1 msec trial of that length under
    either reading has a count within tolerance. If several candidates exist, the counts of all are
    shown.
- id: fig3c-optimal-elicits-spike
  statement: The spike-triggered average of the stimulus, applied as a stimulus to the axon it came
    from, elicits an action potential.
  source: Results, Optimization using noisy perturbations, paragraph 1; Figure 3C
  quote: we applied this stimulus to the same axon from which the results in Figure 3A were obtained and
    found that it did, in fact, elicit an action potential
  criterion: From the trials in which the average itself was applied (Figure 3C). Reproduced when the
    trial in the example axon has a spike (peak above 0 mV) during the stimulus or directly after it.
    The paper reports the result for one axon in the figure and as confirmed in all seven (Results,
    paragraph 3 of the same section; claim seven-axons-confirmed). The number of trials and of spikes
    is given for every axon with such a stimulus. How close in amplitude the applied stimulus was to
    the average is not stated and is reported.
- id: fig3c-rectangular-pulses-fail
  statement: Rectangular depolarizing pulses of 1 to 10 msec with the same RMS current as the optimal
    stimulus do not elicit an action potential in the same axon.
  source: Results, Optimization using noisy perturbations, paragraph 1; Figure 3C
  quote: Rectangular pulses having the same RMS current amplitude as the optimal stimulus and with
    durations ranging between 1 and 10 msec were applied to the axon. None of the pulses elicited a
    spike
  depends_on:
  - fig3c-optimal-elicits-spike
  criterion: From the rectangular pulses of 1 to 10 msec applied to an axon in which the optimal
    stimulus evoked a spike. Same RMS is taken over a common window, because the pulse amplitude in
    Figure 3C falls as the duration grows; the pulse's integral of squared current is then equal to
    that of the optimal stimulus. This is checked and reported, with a 10% tolerance on RMS
    (the protocol's default). Reproduced when no such pulse evokes a spike (peak above 0 mV) in the
    example axon; not reproduced when any does. Larger pulses are not part of the test.
- id: fig3d-index-gaussian
  statement: The similarity between the optimal stimulus and every 20 msec portion of the noise input
    has a distribution very close to a Gaussian.
  source: Results, Optimization using noisy perturbations, paragraph 2; Figure 3D
  quote: The results are given by the histogram in Figure 3D which is very close to a Gaussian
    distribution
  criterion: The index is the dot product d . s of the 20 msec of input before each time point with the
    candidate optimal stimulus s, scaled to unit norm (Methods, Convolutions and correlations, which
    names this quantity for Figure 3), in SD from its mean over the trial (Figure 3D legend). The
    shared readings apply. The paper gives no measure of closeness, so a standard one is fixed here,
    the share of time points within 1 and within 2 SD of the mean, against 68.3% and 95.4% for a
    Gaussian. Reproduced when both are within 10% of those values in the example axon, or in all axons
    if the example cannot be identified; partially reproduced when one is. Skewness and excess
    kurtosis are reported.
- id: fig3d-spikes-above-2sd
  statement: Every 20 msec stimulus segment that preceded an action potential had a similarity to the
    optimal stimulus more than 2 SD above the mean.
  source: Results, Optimization using noisy perturbations, paragraph 2; Figure 3D
  quote: Every one of these signals that elicited an action potential (shown by arrows in Figure 3D )
    were greater than 2 standard deviations from the mean in this histogram
  depends_on:
  - fig3d-index-gaussian
  expected:
    quantity: share of spikes in the example axon with an index above 2 SD
    value: 100
    tolerance: 0
    unit: "%"
  criterion: The index of fig3d-index-gaussian at the end of the window that precedes each spike.
    Tolerance is zero because the paper says every one. The shared readings of the window's end and of
    the trials apply; the window used for the spikes is the one used for the average. Reproduced when
    all spikes of the example axon exceed 2 SD, or of every axon if the example cannot be identified.
    The average includes the spike being scored, as in the paper; the result with that spike left out
    of the average is shown as a variant. The share of all time points above 2 SD is given as the
    reference.
- id: seven-axons-confirmed
  statement: The results of Figure 3B to 3D, a consistent average stimulus, a spike evoked by it but not
    by rectangular pulses of the same RMS current, and an index above 2 SD before spikes, were confirmed
    in all seven axons tested.
  source: Results, Optimization using noisy perturbations, paragraph 3; Figure 3 legend
  quote: The experimental protocol and analysis illustrated in Figure 3 was carried out on a total of
    seven axon preparations. In all seven we confirmed the results shown in Figure 3B–D
  depends_on:
  - fig3c-optimal-elicits-spike
  - fig3c-rectangular-pulses-fail
  - fig3d-spikes-above-2sd
  expected:
    quantity: axon preparations with balanced PSCs of 1 msec decay in which the results hold
    value: 7
    tolerance: 0
    unit: axons
  criterion: For each axon with balanced, 1 msec PSCs, the tests of the three claims it depends on.
    Tolerance is zero because the paper says all seven. Reproduced when seven axons can be tested and
    all parts hold in each; partially reproduced when they hold in some axons, or when only some parts
    can be tested in an axon and those hold. If the dataset has more than seven such axons, the paper
    does not say which were used; the claim is then reproduced when at least seven pass, and the others
    are reported.
- id: fig4-two-phases
  statement: The noise-derived optimal stimuli have two clear phases, a marked hyperpolarization followed
    by a depolarizing phase just before the spike.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 1; Figures 3C
    and 4
  quote: "The experimental results have two clear phases: a marked hyperpolarization followed by
    depolarizing phase just prior to spike initiation"
  criterion: The spike-triggered average of the current over the 20 msec before the spike, for each axon
    with balanced, 1 msec PSCs (Results, Optimization using noisy perturbations, paragraph 1; Figure
    4), under the shared readings, against zero current, which is the mean of the balanced input
    (Methods, Experimental). An axon has the two phases when its average has a minimum below zero
    followed by a maximum above zero, each more than 2 SEM from zero (the band of Figure 3B).
    Reproduced when all axons do, partially reproduced when more than half do.
- id: fig4-peak-few-msec
  statement: In all seven axons the optimal stimulus has its maximum within a few msec before the spike.
  source: Figure 4 legend
  quote: Each signal was normalized to its maximum value that occurred within a few msec before a spike
  depends_on:
  - fig4-two-phases
  criterion: The time of the maximum of each axon's average (fig4-two-phases). "A few msec" is not
    defined. The maxima lie about 1 to 2.5 msec before time 0 in Figure 4 and about 3 msec before the
    peak voltage in Figure 3B (read from the figures), so up to 5 msec before the peak voltage is
    taken as a few. Reproduced when this holds in all axons, partially reproduced when in more than
    half.
- id: fig4-early-depolarization-varies
  statement: A slight depolarizing phase early in the optimal stimulus, before the hyperpolarization, is
    seen in some axons but not in all.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 2; Figure 4
  quote: Both of these results have a slight depolarizing phase in the early portion of each respective
    signal, a feature not apparent in all experimental results ( Figure 4 )
  depends_on:
  - fig4-two-phases
  criterion: For each axon's average (fig4-two-phases), an early depolarizing phase is a positive
    maximum before the hyperpolarizing minimum. The paper gives no rule for when it is apparent; the
    readings are (a) more than 2 SEM above zero, the band of Figure 3B, and (b) more than 0.1 of the
    late maximum, about the size of the early phase of the model curve in Figure 5A (read from the
    figure). Its time is taken within 8 to 14 msec before the end of the window, where Figure 5A and 5B
    show it. Reproduced when at least one axon has the phase and at least one lacks it.
- id: results-model-waveforms-fail
  statement: The two calculus of variations waveforms of Figure 2, scaled to the RMS current of the
    noise-derived optimal stimulus, did not elicit a spike from the axon of Figure 3.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 1 (results not
    shown)
  quote: neither of the waveforms in Figure 2 elicited a spike from the axon preparation described in
    Figure 3 when the RMS amplitude was adjusted to match the RMS level of the noise stimulus
  depends_on:
  - fig3c-optimal-elicits-spike
  criterion: From trials in which these two waveforms (Figure 2B and 2C, red) were applied to the axon
    of Figure 3. Whether the RMS is matched to the optimal stimulus or to the noise input is open; the
    next sentence compares with the noise-derived optimal shape, which supports the first. The RMS of
    the applied waveforms is reported against both. Reproduced when neither evokes a spike (peak above
    0 mV); not reproduced when either does.
- id: fig5a-two-minima-rms
  statement: Refining the end states of the model gives two separate local minima, one mainly
    depolarizing and one mainly hyperpolarizing before the spike, and the RMS current of the first is
    38% less than that of the second.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 2; Figure 5A
  quote: the RMS current of the blue curve is 38% less than that of the green curve, which suggests that
    it is the more optimal result
  data: elsewhere
  where: no data; a computation on the model given in Methods, Theoretical, with no recordings
  depends_on:
  - fig2b-depolarizing-rms
  - fig2c-rebound-rms
  expected:
    quantity: reduction in RMS current, depolarizing (blue) against hyperpolarizing (green) optimum
    value: 38
    tolerance: 3.8
    unit: "%"
  criterion: A coordinate search over the end state (V, m, n, h), started from the ends of the two pulses
    of Figure 2, changing one variable at a time and keeping a change that gives a spike with a lower
    RMS current, until a local minimum is reached; each minimum is checked by a small perturbation of
    the end state (Methods, Calculus of variations). The step sizes and the refined end states are not
    given. The step cannot matter if the search converges, which the author shows with two step sizes.
    RMS is over the 20 msec of the optimization. Reproduced when two distinct minima are found and the
    reduction is within tolerance; partially reproduced when the depolarizing one has the lower RMS
    current but the reduction is outside it.
- id: fig5b-model-matches-noise
  statement: The more optimal waveform of the Hodgkin and Huxley model closely matches the noise-derived
    optimal stimulus of the example axon.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 2; Figure 5B
  quote: This waveform compares favorably with the optimal stimulus determined from the noise analysis in
    Figure 3 , as shown in Figure 5B
  data: with_inputs
  depends_on:
  - fig4-two-phases
  - fig5a-two-minima-rms
  criterion: The depolarizing optimum of fig5a-two-minima-rms, computed from the equations in the paper,
    against the average of the example axon, both scaled to their maximum, over the 15 msec plotted in
    Figure 5. The paper compares them by eye. The measure used is its own, the cosine of the angle
    between two signals (Methods, Convolutions and correlations). Alignment is open; the readings are
    (a) the end of the model stimulus at the end of the 20 msec window, as Figure 5B is drawn, and
    (b) maxima aligned. No threshold is given; 0.6 is the lower bound of what the paper calls close to
    one (Figure 7B, panel a, read from the figure). Reproduced when the cosine is at least 0.6 and
    higher than with the hyperpolarizing optimum, for the example axon, or for more than half of the
    axons if the example cannot be identified. All axons are shown.
- id: fig5c-revised-model-matches
  statement: With the revised Hodgkin and Huxley model, the optimal waveform lacks the initial
    depolarizing phase and closely matches the noise-derived stimulus of another axon.
  source: Results, Comparison of the noise and calculus of variations methods, paragraph 2; Figure 5C
  quote: Analysis comparable to that of Figure 5A on our modified version of the Hodgkin & Huxley model
    noted above [14] produced a waveform without the initial depolarizing phase ( Figure 5C ). The
    revised model provides an excellent description of some of our results
  data: with_inputs
  depends_on:
  - fig4-two-phases
  criterion: The search of fig5a-two-minima-rms with beta_n replaced by 0.125 phi exp(-V/20) (Methods,
    Hodgkin & Huxley model), and the comparison of fig5b-model-matches-noise. The initial values for this
    model are only said to be slightly different and are computed from its resting state. The axon is
    not named, and the paper says some of the results, so one matching axon is enough. Without the
    initial phase is read from Figure 5C, where the early current stays below 0.1 of the maximum.
    Reproduced when the early maximum is below 0.1 of the late one and at least one axon has a cosine of
    at least 0.6 that is as high as or higher than with the original model; partially reproduced when
    one of the two parts holds.
- id: fig6a-inhibitory-ratio
  statement: With inhibitory PSCs only, the hyperpolarizing phase of the optimal stimulus is about twice
    as large as the depolarizing phase just before the spike.
  source: Results, Post-synaptic current polarity and optimality, paragraph 1; Figure 6A
  quote: We note that the depth of the hyperpolarizing phase is approximately twice as large as the
    depolarizing phase just prior to spike initiation
  expected:
    quantity: depth of the hyperpolarizing phase over height of the depolarizing phase, inhibitory PSCs
    value: 2
    tolerance: 0.5
    unit: ratio
  criterion: The spike-triggered average over 20 msec, made as in Figure 3 from trials with inhibitory
    PSCs only (Figure 6 legend), under the shared readings. The ratio is the depth of the minimum over
    the height of the maximum that follows it. The baseline is not given, and the input has a nonzero
    mean here (Methods, Experimental). The readings are (a) the mean current of the trial and (b) the
    level at the start of the 20 msec trace (mean of its first 5 msec). The tolerance is 0.5 because the
    paper says approximately and its own Figure 6A gives about 2.4 from the start of the trace (read
    from the figure). Reproduced when the ratio is within tolerance under either reading in more than
    half of the axons with this condition.
- id: fig4-balanced-ratio
  statement: With mixed excitatory and inhibitory PSCs, the hyperpolarizing and depolarizing phases have
    about the same amplitude, unlike with inhibitory PSCs only.
  source: Results, Post-synaptic current polarity and optimality, paragraph 1; Figure 4
  quote: By contrast the amplitudes of these phases are approximately the same when mixed inhibitory and
    excitatory PSCs are used
  depends_on:
  - fig4-two-phases
  - fig6a-inhibitory-ratio
  criterion: The ratio of fig6a-inhibitory-ratio for each axon with balanced, 1 msec PSCs, against zero
    current. No tolerance is given for approximately the same. In Figure 4 the minima are about 0.45 to
    0.9 of the maxima (read from the figure), so the accepted range is 0.4 to 1.1, that is 0.45 to 1
    widened by 10%. Reproduced when the median ratio over axons is in that range and below the ratio
    with inhibitory PSCs only; partially reproduced when one of the two holds.
- id: fig6b-inhibitory-matches-second-optimum
  statement: The optimal stimulus with inhibitory PSCs only is qualitatively similar to the less optimal,
    hyperpolarizing waveform of the model, a slight depolarizing phase followed by a strong
    hyperpolarizing phase.
  source: Results, Post-synaptic current polarity and optimality, paragraph 1; Figure 6A and 6B
  quote: is qualitatively similar to the green curve in Figure 5A (also shown in Figure 6B ) in that both
    have a slight depolarizing phase followed by a strong hyperpolarizing phase
  data: with_inputs
  depends_on:
  - fig5a-two-minima-rms
  - fig6a-inhibitory-ratio
  criterion: The average of fig6a-inhibitory-ratio against the hyperpolarizing optimum of
    fig5a-two-minima-rms, computed from the equations in the paper. The paper's stated ground is the
    order of phases. Reproduced when both have a maximum above baseline followed by a minimum, with the
    maximum smaller than the depth of the minimum, under either baseline of fig6a-inhibitory-ratio, in
    more than half of the axons with this condition. The cosine (Methods, Convolutions and correlations)
    with each of the two optima is reported, with the ends aligned and with the minima aligned, as
    alignment is not given; it does not decide, because the paper calls the similarity qualitative.
- id: fig7a-short-excite-long-inhibit
  statement: Between 5 and 10 msec before a spike, the optimal stimulus is excitatory with short (1 msec)
    PSCs and inhibitory with long (20 msec) PSCs.
  source: Results, Post-synaptic current duration and optimality, paragraph 1; Figure 7A
  quote: Note that 5–10 milliseconds before a spike, the short PSC signal is excitatory ( Figure 7A ,
    blue), whereas the long PSC signal is inhibitory ( Figure 7A , green)
  criterion: The averages for balanced PSCs with a 1 msec and with a 20 msec decay in the same axon, made as
    in Figure 3 (Results, same paragraph), at normal intracellular pH, under the shared readings. The
    measure is the mean current from 10 to 5 msec before the spike. The figure marks no zero. The
    readings of the baseline are (a) zero current, the mean of a balanced input (Methods, Experimental),
    and (b) the start of the trace, its first 5 msec. Reproduced when the short signal is above and the
    long signal below the baseline in more than half of the axons with both conditions. Partially
    reproduced when the short signal is only higher than the long one. In Figure 7A the short signal is
    itself above its early level for only the first part of this interval and then falls to its minimum
    (read from the figure), so the signals over the interval are also plotted.
- id: fig7b-correlations
  statement: Noise segments before spikes correlate well with the average stimulus of their own PSC
    duration and poorly with that of the other duration.
  source: Results, Post-synaptic current duration and optimality, paragraph 1; Figure 7B, panels a to d
  quote: These results shown in Figure 7B (panel a ) are, not surprisingly, clustered close to a
    correlation value of one. A correlation of the 20 millisecond portion of the noise signal preceding
    each spike in the short PSC case with the spike-triggered average from the long PSC experiment (
    Figure 7B , panel c ) gave correlation values between 0 and 1, indicating a poor correlation
  depends_on:
  - fig7a-short-excite-long-inhibit
  criterion: For each spike, the 20 msec of input before it against the short and the long average of
    fig7a-short-excite-long-inhibit. The measure is the cosine of the angle between the signals, d . s
    over the norm of d with s of unit norm (Methods, Convolutions and correlations). Whether the mean is
    removed is not said; the cosine as defined is the main reading and the Pearson correlation the
    other. The paper says it tested significance by this analysis but gives no test or p-value, so the
    medians are compared. Reproduced when, in more than half of the axons with both conditions, the
    median is higher with the own average than with the other one for both the short (panel a against c)
    and the long spikes (panel b against d); partially reproduced when for one. Ranges read from the
    figure, for comparison only, are a 0.6 to 0.9, b -0.2 to 1 with most above 0.8, c 0 to 0.8, d 0.1
    to 0.9. The result with the scored spike left out of its own average is shown as a variant.
- id: fig7c-high-ph-shapes
  statement: In an axon made more excitable by a raised internal pH, the optimal stimulus with short PSCs is
    a growing sinusoid that alternates between excitation and inhibition, and that with long PSCs is mainly
    inhibitory.
  source: Results, Post-synaptic current duration and optimality, paragraph 2; Figure 7C
  quote: We found that the optimal shape with short PSCs consisted of a growing sinusoidal stimulus with
    alternating periods of excitation and inhibition ( Figure 7C ). The long PSC signal consisted mainly of
    inhibition, with a less prominent superimposed sinusoidal fluctuation
  criterion: The averages of fig7a-short-excite-long-inhibit from axons with raised intracellular pH (the
    value is not given; the paper cites its reference 15). The current is taken against zero, the mean of a
    balanced input (Methods, Experimental). Growing sinusoid is read as at least two cycles of alternating
    maxima above and minima below zero in the 20 msec, as Figure 7C shows, with the last maximum and
    minimum larger than those before; mainly inhibition as a negative mean over the 20 msec with more than
    half of the time points below zero. Reproduced when both hold in more than half of the axons with the
    condition, partially reproduced when one does.
- id: fig7c-difference-more-pronounced
  statement: The difference between the optimal stimuli for short and long PSCs is more pronounced when the
    axon's excitability is increased by a raised internal pH.
  source: Results, Post-synaptic current duration and optimality, paragraph 2; Figure 7C legend
  quote: For the axon with enhanced excitability, the difference between the optimal signals comprised of
    short PSCs and those comprised of long PSCs was more pronounced
  depends_on:
  - fig7a-short-excite-long-inhibit
  - fig7c-high-ph-shapes
  criterion: The short and long averages at raised pH (fig7c-high-ph-shapes) against those at normal pH
    (fig7a-short-excite-long-inhibit). The paper gives no measure of the difference. The readings are (a)
    the cosine between the short and the long average (Methods, Convolutions and correlations), lower at
    raised pH, and (b) the mean difference, short minus long, from 10 to 5 msec before the spike, the
    interval the paper singles out, with each average scaled to its maximum as in Figure 4, larger at
    raised pH. Whether the two pH conditions are from one axon is not said; they are compared within axon
    where possible and otherwise between the medians of the axons. Reproduced when the difference is
    larger at raised pH under both readings.
EOF
python tools/claims_check.py claims/forger-2011.yaml paper/10.1371-journal.pcbi.1002089.txt
grep -n -i "—\|rather\|–" claims/forger-2011.yaml
python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/forger-2011.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],[x.get('data','dataset') for x in c],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
EOF
rm /tmp/claude-1001/fig?.png; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/forger-2011.yaml` with 24 claims. The quote checker reports 24 quotes and 0 problems, and nothing was committed or pushed.

**Text read**
- I read the full text as served by PubMed Central (PMC3131391) and supplement Text S1. The paper links no code, and I did not open any dataset files.
- No PDF was supplied, so I read Figures 2 to 7 on the journal's website for axes and ranges. Values taken from them are marked as read from the figure, and no image was kept.

**Claims**

| | Count |
|---|---|
| With a quote | 24 |
| With a criterion | 24 |
| With expected numbers | 7 |
| With statistics | 0 (the paper reports no p-values or intervals; it says it "tested the significance" for Figure 7 but gives no result) |
| Resting on recordings (`dataset`) | 16 |
| Comparing recordings with the computed model (`with_inputs`) | 3 |
| Model only (`elsewhere`, with "no data" under `where`) | 5 |

**Details the paper leaves open, with the readings named**
- **End of the 20 msec window:** the peak voltage, or the start of the upstroke.
- **Trials in one axon's average:** one trial, or all trials of that condition pooled.
- **The 100 sec example trial:** one continuous recording, or successive 10 sec periods. The Results and Methods disagree on this, and also on the Poisson rate (1 or 10 per msec).
- **RMS of the rectangular pulses in the model:** over the common 20 msec, or over the pulse's own duration.
- **Baseline for Figures 6 and 7A:** mean or zero current, or the start of the trace.
- **Early depolarizing phase (Figure 4):** more than 2 SEM above zero, or more than 0.1 of the late maximum.
- **Correlation in Figure 7B:** the cosine as the Methods define it, or the Pearson correlation.
- **Model against noise alignment:** ends aligned, or maxima aligned.
- **"More pronounced" in Figure 7C:** a lower cosine between the averages, or a larger difference 5 to 10 msec before the spike.
- **End state for the endogenous current comparison (Text S1):** the same end state, or that of Figure 2.

**Thresholds I set, for the second reader to check**
- **Similarity:** a cosine of at least 0.6 counts as similar. This is the low end of what the paper calls "close to" one.
- **Gaussian check:** the shares of time points within 1 and 2 SD must be within 10% of the Gaussian values.
- **Number of axons:** "more than half of the axons" applies to Figures 6 and 7, where the paper gives no number.
- **Phase ratios:** 2 ± 0.5 with inhibitory currents only, and 0.4 to 1.1 with mixed currents. Both ranges are set so that the paper's own figures would pass.

**Missing from the paper or the files supplied**
- **Equations 1, 3 and 4:** they are absent from the text, as is one denominator in the Methods. The sodium and leak conductances appear in Text S1. The potassium value (36) is the standard 1952 one, from my own knowledge and not checked against a source.
- **Model states:** the rebound end state and the refined end states behind Figure 5A are not given, so they must be computed.
- **Figures S1 and S2:** I did not see them. One model-only claim cites them, and it rests on the main text and Text S1.
- **Experimental details:** the paper does not identify the seven axons, the spike threshold, the raised pH value, or the number of axons for Figures 6 and 7.

## End of run

19 turns, 3 minutes, $1.35 at API prices, result: success.
