# zheng-2026 · claims-check · run 51944932976

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*.txt; grep -n -A60 'Reader' docs/protocol.md | head -200; python tools/claims_check.py claims/zheng-2026.yaml paper/*.txt
```

**Agent calls Read**

```json
{
 "file_path": "claims/zheng-2026.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Zheng et al. (2026), "Transcranial focused ultrasound modulates spiking, LFP, and
2	# BOLD activity in the primate thalamus", Nature Communications, on OPENNEURO:ds008610.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record as served by Europe PMC (PMC13500481, open access JATS,
8	# flattened), with its Results, figure legends, Discussion and Methods, and the Supplementary
9	# Information PDF (Figures S1 to S7, Tables S1 to S5), whose pages were also viewed. The images
10	# of the main figures were not available to the reader: anything shown only as a mark in a main
11	# figure (which 50-ms columns carry asterisks in Figure 3, the unmarked comparisons of Figure
12	# 6c and 6e to 6i) is named as unseen where it matters.
13	#
14	# Code: the paper links none and has no code availability statement. It says "custom-written
15	# codes in Matlab" with FieldTrip, Offline Sorter, NeuroExplorer and GraphPad Prism 10. The
16	# figshare record it cites (doi:10.6084/m9.figshare.32329938) lists source-data spreadsheets for
17	# Figures 1 to 6, S4 and S6 and no code. The spreadsheets were not opened.
18	#
19	# What the reader knew of the dataset: its title and the description (README) shown on its
20	# archive page, and, from the registry's target list, its counts of files by type. No data,
[... 758 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,190p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 190,390p paper/*.txt; ls -la paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 103,260p docs/protocol.md; grep -n -B2 -A25 '^checks' claims/a*.yaml | head -90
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
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 12,60p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 61,110p paper/*.txt | cut -c1-9000 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 111,189p paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR" && python -I - <<'E'
import fitz,glob
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(d): p.get_pixmap(dpi=130).save(f'p{i+1}.png')
print(len(d))
E
pwd; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-75826-8.supp-41467_2026_75826_MOESM1_ESM.pdf",
 "pages": "1-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
from math import comb
from functools import lru_cache
@lru_cache(None)
def c(m,n,u):
    if u<0: return 0
    if m==0 or n==0: return int(u==0)
    return c(m-1,n,u-n)+c(m,n-1,u)
def p(m,n,U): return 2*sum(c(m,n,u) for u in range(U+1))/comb(m+n,m)
import sys; sys.setrecursionlimit(10000)
print(p(6,41,51),p(6,41,0),p(5,41,0),p(4,41,27),p(4,4,0))
from math import sqrt
print(.85*sqrt(7),.61*sqrt(7),1.18*sqrt(35),.69*sqrt(35))
E
ls tools; grep -n "def \|partial\|data:" tools/claims_check.py | head -40; git status --short
```

```
0.01975325336554173 1.862618303037381e-07 1.4590510040459484e-06 0.025611597704620962 0.02857142857142857
2.248888614404902 1.6139082997494003 6.980974144057547 4.082095050338735
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
which mutool gs convert qpdf node uv pip chromium google-chrome firefox; python -c "import pypdf" ; python -c "import pdfplumber"; python -c "import PIL;print('pil')"; python -c "import numpy,scipy,matplotlib;print('sci')"; timeout 60 pip download pymupdf --no-deps -d "$TMPDIR/w" 2>&1 | tail -3
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL;print('pil')
    ^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
Traceback (most recent call last):
[... 7 more lines not kept]
```

**Agent**

The text and claims are read; the quote checker passes. PyMuPDF is downloadable, so I'll render the supplement in a temporary folder to check the figure-only claims (S4, S5, S6).

**Agent calls Bash**

```bash
T=/tmp/claude-1001; R=$PWD; mkdir -p $T/lib $T/img && pip install -q --no-deps --target $T/lib $T/w/*.whl 2>&1 | tail -1
python -I - "$T" "$R" <<'E'
import sys,glob
T,R=sys.argv[1:]; sys.path.insert(0,T+'/lib')
import pymupdf
d=pymupdf.open(glob.glob(R+'/paper/*.pdf')[0])
for i,p in enumerate(d): p.get_pixmap(dpi=170).save(f'{T}/img/p{i+1}.png')
print(len(d))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent**

The supplement figures match what the claims read from them (S1, S4, S6, S7, Tables S3 and S4). I'll run some arithmetic checks on the inconsistency notes before editing.

**Agent calls Bash**

```bash
python - <<'E'
from math import *
def tp(t,df):
    # two-sided p by numeric integration
    c=exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(df*pi)
    n=200000; hi=1.0
    # substitute x=t+u/(1-u)
    s=0
    for i in range(n):
        u=(i+.5)/n; x=t+u/(1-u); s+=c*(1+x*x/df)**(-(df+1)/2)/(1-u)**2
    return 2*s/n
for lab,d,ns in (('1d VPL .0023',.85,(7,49)),('1d ins .0075',.61,(7,49)),('1e VPL .0016',1.18,(35,245)),('1e ins .0047',.69,(35,245))):
    print(lab,[(n,'%.2g'%tp(d*sqrt(n),n-1)) for n in ns])
N=102*227; sd=sqrt(N*330/12)
for U,s in((5946,.692),(6101,.7068)):
    print(U,1-U/N,'p from U %.2g'%erfc((N/2-U)/sd/sqrt(2)),'p from sup %.2g'%erfc((s-.5)*N/sd/sqrt(2)))
# max SD of a latency confined to 0-500 with these means, vs SEM*sqrt(41)
for m,s in((144.49,45.30),(341,99.01)): print(sqrt(m*(500-m)*41/40), s*sqrt(41))
E
```

```
1d VPL .0023 [(7, '0.066'), (49, '3e-07')]
1d ins .0075 [(7, '0.16'), (49, '9.2e-05')]
1e VPL .0016 [(35, '4.7e-08'), (245, '3e-48')]
1e ins .0047 [(35, '0.00026'), (245, '1.8e-22')]
5946 0.743197719616481 p from U 1.7e-12 p from sup 2.5e-08
6101 0.7365034119374623 p from U 6.8e-12 p from sup 2e-09
229.45986772745252 290.061527955708
235.74239118156072 633.9733307482263
```

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/edit.py <<'E'
p='claims/zheng-2026.yaml'
s=open(p,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)

# header
r("""# - Figure 5d and 5e: the printed superiority probabilities (0.692, 0.7068) do not follow from
#   the printed U with 102 and 227 units (0.743, 0.737).
# - Figure 1d: an effect size d_z of 0.85 over 7 runs gives a paired t of 2.25, not enough for
#   the printed p of 0.0023, so the unit of that test is not the run, and is not stated.
""","""# - Figure 2f: the FUS latencies are printed as 144.49 +/- 45.30 and 341.00 +/- 99.01 ms, and
#   Statistical analysis says all spreads are SEM. As SEMs over 41 runs they would mean SDs of 290
#   and 634 ms, more than latencies confined to 0 to 500 ms can have, so they may be SDs.
# - Figure 5d and 5e: the printed superiority probabilities (0.692, 0.7068) do not follow from
#   the printed U with 102 and 227 units (0.743, 0.737). The printed p-values agree with the
#   superiority probabilities and not with those U, so fewer units may have entered the tests.
# - Figure 1d and 1e: the printed effect sizes and p-values fit neither runs nor epochs. In 1d,
#   d_z = 0.85 gives p = 0.07 over 7 runs and 3e-7 over 49 epochs (printed 0.0023); in 1e, d_z =
#   1.18 gives p = 5e-8 over 35 runs (printed 0.0016). The unit of these tests is not stated.
# - Gamma is 30 to 80 Hz in the Results and 31 to 80 Hz in the Methods and the Figure 3 legend.
#   The latter is used. The Results cite the beta band as Figure 3i; by the legend's order it is 3h.
# - Hemisphere: Figure S1 (fMRI) names the left VPL; the electrophysiology is in the right VPL.
""")
# fig1d
r("""The readings are (a) runs and (b) epochs pooled over runs; the printed effect
    size and p do not fit 7 runs.""","""The readings are (a) runs and (b) epochs pooled over runs; the printed effect
    sizes and p-values fit neither 7 runs nor their 49 epochs.""")
r("""    readings. Reproduced when both regions increase at p < 0.05. The paper names no archive for the
    images.""","""    readings; the printed effect sizes and p-values do not fit 35 runs or their epochs either.
    Reproduced when both regions increase at p < 0.05. The paper names no archive for the images.""")
r("""    where amplitude and time to peak are read. The readings are (a) the event-averaged time course
    and (b) the double-gamma function fitted to it (Figure 1 legend). The paper names no archive
    for the images.""","""    where amplitude and time to peak are read. The readings are (a) the peak of the event-averaged
    time course and (b) the peak of the double-gamma function fitted to it (Figure 1 legend); for
    the amplitude also (c) the mean percentage signal change over the 16-s stimulation, the
    measure the Methods define for BOLD signal change (MRI data acquisition and analysis). The
    paper names no archive for the images.""")
# fig2c
r("evokes LFP changes mainly at its onset and at its offset.","evokes LFP power changes mainly at its onset and at its offset.")
r("""    finding, so the outcome rests on that assumption.
""","""    finding, so the outcome rests on that assumption. Figure 2c, which the sentence cites, plots
    the LFP time course and not power, so a second reading applies the same rule to the absolute
    deviation of the run-averaged trace (fig2e-tactile-lfp-larger) from its baseline mean, averaged
    in 50-ms steps.
""")
r("""  depends_on:
  - fig3-low-frequency-power-increase
  criterion: The paper reports no test. Tactile""","""  depends_on:
  - fig2e-tactile-lfp-larger
  - fig3-low-frequency-power-increase
  criterion: The paper reports no test. Tactile""")
# fig2d
r("""    Reproduced when both hold, partially reproduced when one does. The strongest channels are
    chosen in the no-FUS runs by the same rule as in the FUS runs.""","""    Reproduced when both hold, partially reproduced when one does. Neither rule is the paper's, so
    the outcome rests on that assumption. The strongest channels are chosen in the no-FUS runs by
    the same rule as in the FUS runs, which the paper does not say.""")
# fig2f
r("""    when the tests and direction hold and a mean does not. The printed p""","""    when the tests and direction hold and a mean does not. The printed spreads are the tolerances
    whether they are SEMs, as Statistical analysis says, or SDs, as their size suggests (header).
    The printed p""")
# fig3
r("""    peri-event period. Under (a)""","""    peri-event period. The values of Figure S4 (delta near 0.015, theta 0.008, alpha 0.002 at most
    in the median) sum to far less than 1, which fits (b) better than (a). Under (a)""")
# tactile vs FUS
r("""  depends_on:
  - fig3-low-frequency-power-increase
  criterion: Power method, test and readings of""","""  depends_on:
  - fig2c-tactile-lfp-onset-offset
  - fig3-low-frequency-power-increase
  criterion: Power method, test and readings of""")
r("""    and (b) 0 to 1000 ms, which takes in the offset response and the post window of Figure S4.""","""    and (b) 0 to 1000 ms, which takes in the offset response and the post window of Figure S4. The
    increases after tactile onset and offset are judged in fig2c-tactile-lfp-onset-offset.""")
# spikes
r("""    acquisition and analysis, Data acquisition and Analysis. Spike events detected online by
    amplitude threshold; units""","""    acquisition and analysis, Data acquisition and Analysis. Spike events detected online by
    amplitude threshold and waveform shape criteria; units""")
r("""    stated; the readings are (a) thalamus runs only and (b) all FUS runs.
""","""    stated; the readings are (a) thalamus runs only and (b) all FUS runs. (5) Runs. The spike
    analyses used the same subset of target locations as the LFP, 41 thalamus and 4 insula runs
    (Methods, FUS parameters and presentation paradigm for electrophysiology, paragraph 2), whose
    selection rule is not stated; the readings are those of fig2e-tactile-lfp-larger, detail 4. The
    tactile runs used for spikes are not stated; (a) the 6 runs of the LFP analysis, (b) all
    tactile runs in the data.
""")
# fig5ab
r("""  - about: tactile, bins after onset and after offset against baseline (marks in Figure S6C)
    p: 0.001
    p_relation: "<"
    n: 227 tactile-responsive units
""","""  - about: tactile, three bins after onset and three after offset against baseline (marks in
      Figure S6C)
    p: 0.001
    p_relation: "<"
    n: 227 tactile-responsive units
  - about: tactile, the fourth bin after onset against baseline (mark in Figure S6C)
    p: 0.05
    p_relation: "<"
    n: 227 tactile-responsive units
""")
r("""    marked bins fall within 100 ms of onset or offset. The baseline""","""    marked bins fall within 100 ms of onset or offset; judging by such blocks is an assumption, not
    the paper's rule. The baseline""")
# figs5
r("""    reproduced when the two bins of the cycle, pulse on and pulse off, hold similar counts over the
    FUS-responsive units. If no defensible""","""    reproduced when the two bins of the cycle, pulse on and pulse off, hold similar counts over the
    FUS-responsive units. The paper does not say how close is similar, so the author states the
    limit as an assumption and gives both counts. Figure S5 shows no waveforms, and Figure 4b shows
    them for FUS only, so the mean FUS and tactile waveforms are shown side by side and the
    likeness is reported, not judged. If no defensible""")
# fig6j
r("""    but the bins are not. The number of units""","""    but the bins are not. The paper gives no count of bins, so this limit is an assumption. The number
    of units""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, Figure 1d and 1e. The note covered 1d only and blamed the run as unit. Recomputed, the printed effect sizes and p-values fit neither runs nor epochs in either panel; the note and the criteria of fig1d-vpl-fus-bold-increase and fig1e-insula-fus-bold-increase now say so.
  - Header, Figure 5d and 5e. Added that the printed p-values agree with the superiority probabilities and not with the printed U for 102 and 227 units.
  - Header and fig2f-tactile-lfp-faster. Added that the FUS latency spreads are too large to be SEMs over 41 runs for latencies within 0 to 500 ms, so they may be SDs. The tolerances stay the printed spreads.
  - Header. Added three inconsistencies of the paper that were missing, the gamma limits (30 or 31 Hz), the beta panel cited as Figure 3i, and the left VPL of Figure S1.
  - fig1d-vpl-stronger-faster-than-insula. Added reading (c) for the amplitude, the mean over the 16-s stimulation, because the Methods define BOLD signal change that way.
  - fig2c-tactile-lfp-onset-offset. The statement said LFP changes and the paper says LFP power changes; corrected. Added a reading on the LFP trace, because the cited Figure 2c plots the trace, and the claim that gives its method under depends_on.
  - fig2d-fus-lfp-deflection. Said that neither rule of judgement, nor the channel choice in the no-FUS runs, is stated by the paper.
  - fig3-low-frequency-power-increase. Added that the scale of Figure S4 fits normalisation by the total over all time steps better than by the total at each step.
  - fig3-tactile-fus-temporal-patterns. The statement includes the brief tactile increases, which the criterion did not judge; it now points to fig2c-tactile-lfp-onset-offset, added under depends_on.
  - fig5-responsive-unit-fractions. Added the waveform shape criteria of spike detection (Methods, Data acquisition), and the runs used for spikes, which the Methods give for FUS and leave open for tactile stimulation.
  - fig5ab-sustained-vs-phasic-spiking. One of the four marked onset bins in Figure S6C is at p < 0.05, not p < 0.001; the statistics now list it apart. The 100-ms blocks are named as an assumption.
  - figs5-no-pulse-locking. The criterion left the waveform half of the statement unjudged without saying so, and "similar" without a limit. It now says that the paper gives no limit and that Figure S5 shows no waveforms.
  - fig6j-insula-fus-spiking. The limit of more than one bin of 25 is not in the paper; it is now named as an assumption.
  - Open. The images of the main figures were not available, so the marked columns of Figure 3, the unmarked comparisons of Figure 6 and the direction of the difference in Figure 6c could not be checked.
  - Open. The Figure 2e p-value is < 0.001 in the Results and 0.0198 in the legend. Only the legend's value fits U = 51 with 6 and 41 runs; both are kept.
  - Open. Channel choice, z-scoring, run selection, the confidence bound for responsive units and spike sorting settings are not given in the paper. The criteria name readings, and outcomes that depend on them rest on assumptions.
  - Open. The raster trial counts (1300 FUS, 3500 tactile, 340 insula) exceed or do not match the trials of the stated runs where these are few (6 tactile runs of at most 50 trials, 4 insula runs), so trials may be counted per unit or come from more runs.
  - Open. The figshare source data were not opened, and the header's account of that record and of the archive page was not checked.
"""
open(p,'w',encoding='utf8').write(s)
E
python /tmp/claude-1001/edit.py && python tools/claims_check.py claims/zheng-2026.yaml paper/*.txt
python -c "
import yaml;d=yaml.safe_load(open('claims/zheng-2026.yaml'))
print(len(d['claims']),all(isinstance(x,str) for x in d['checks'][0]['changes']),d['checks'][0]['date'])
ids={c['id'] for c in d['claims']};print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])"
grep -niE "\brather\b|—" claims/zheng-2026.yaml; git diff --stat; git status --short claims paper; rm -rf /tmp/claude-1001/lib /tmp/claude-1001/w /tmp/claude-1001/img /tmp/claude-1001/edit.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/zheng-2026.yaml: 30 claims, 29 quotes, 45 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). The original was sound: quotes, expected values and tolerances match the paper. The claims read from supplementary figures S1, S4, S6 and S7 and Tables S3 and S4 also match the rendered PDF. Every main finding has a claim, and none comes from outside the paper. No ids changed and no claims were added.

**Changes by claim**
- **Header, `fig1d-vpl-fus-bold-increase`, `fig1e-insula-fus-bold-increase`:** the printed effect sizes and p-values fit neither runs nor epochs. The file had said this only for 1d and only for runs.
- **Header (other notes):**
  - The Figure 5d and 5e p-values agree with the printed superiority probabilities, not with the printed U.
  - The paper is inconsistent on the gamma limits, the beta panel label and the hemisphere.
- **`fig1d-vpl-stronger-faster-than-insula`:** added the Methods' own amplitude measure, the 16-s mean, as a reading.
- **`fig2c-tactile-lfp-onset-offset`:** the statement now says "LFP power changes", as the paper does. Added a reading on the LFP trace, which is what Figure 2c plots.
- **`fig2d-fus-lfp-deflection`, `fig6j-insula-fus-spiking`:** judging rules that are not the paper's are now labelled as assumptions.
- **`fig2f-tactile-lfp-faster`:** the ultrasound latency spreads are too large to be SEMs for latencies within the stimulation, so they may be SDs. Tolerances are unchanged.
- **`fig3-low-frequency-power-increase`:** noted that the scale of Figure S4 favours normalising by total power over all time steps.
- **`fig3-tactile-fus-temporal-patterns`:** the brief tactile increases in the statement now point to the claim that judges them.
- **`fig5-responsive-unit-fractions`:** added the waveform criteria for spike detection, and which runs the spike analysis used.
- **`fig5ab-sustained-vs-phasic-spiking`:** one marked tactile bin is p < 0.05, not p < 0.001, and is now listed separately. The 100-ms blocks are labelled as an assumption.
- **`figs5-no-pulse-locking`:** now says the paper sets no limit for "similar" and that Figure S5 shows no waveforms, so waveform likeness is reported, not judged.

**Still open**
- The main-figure images were not available. I could not check the marked columns in Figure 3, the unmarked comparisons in Figure 6, or which target has the longer latency in Figure 6c.
- The Figure 2e p-value differs between the Results (< 0.001) and the legend (0.0198). Only the legend's value fits the printed U; both are kept.
- The paper does not give the channel choice, z-scoring, run selection, confidence bound for responsive units or spike-sorting settings. The criteria name readings, so outcomes that depend on them rest on assumptions.
- The raster trial counts (1300, 3500 and 340) do not all match the stated runs.
- I did not open the figshare source data, or check the header's description of it and of the archive page.

Nothing was committed or pushed.

## End of run

21 turns, 3 minutes, $1.34 at API prices, result: success.
