# zhang-2022 · claims · run 51897131183

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims tools | head -80; grep -n "^#" docs/protocol.md; wc paper/*.txt docs/protocol.md claims/fouke-2025.yaml
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/30dc5d08-354e-48e4-a870-1a00caf61851/tool-results/b3sjtgmi0.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,198p docs/protocol.md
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
[... 138 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,640p paper/*.txt; ls -la paper; cat tools/claims_check.py; ls schemas; grep -rl 21647423 --include=* claims entries queue targets papers 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 640,888p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 9,330p paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 9,330p paper/*.txt | tail -c +28001; cat papers/datasets/zhang-2022.yaml papers/match/figshare-21647423.yaml; cat schemas/claims.schema.json; grep -n -i -A8 -B3 21647423 targets/figshare.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 644,888p paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 644,888p paper/*.txt | tail -c +28001; grep -n -i "supplement\|github\|Extended Data" paper/*.txt | cut -c1-300; grep -A20 '"id": "21647423"' -A60 targets/figshare.json | sed -n 10,60p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -t claims | head; for f in $(grep -l "archive: figshare\|figshare" claims/*.yaml | head -3); do head -60 $f; done; git log --oneline | head -3
```

```
zynudheen-2026.yaml
zhu-2022.yaml
zhong-2026.yaml
zhu-2026.yaml
zhuang-2025.yaml
zhu-2023.yaml
zhai-2025.yaml
zheng-2022.yaml
zhao-2024.yaml
zempolich-2026.yaml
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
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import numpy as np
from scipy import stats as s
def welch(m,se,n):
    m,se,n=map(np.array,(m,se,n));w=1/se**2;W=w.sum();mw=(w*m).sum()/W;k=len(m)
    A=(w*(m-mw)**2).sum()/(k-1);L=((1-w/W)**2/(n-1)).sum()
    B=1+2*(k-2)/(k*k-1)*L;d=(k*k-1)/(3*L);return A/B,d,s.f.sf(A/B,k-1,d)
def d(m,se,n,i,j):
    sd=np.array(se)*np.sqrt(n);return (m[i]-m[j])/np.sqrt(((n[i]-1)*sd[i]**2+(n[j]-1)*sd[j]**2)/(n[i]+n[j]-2))
for nm,m,se,n in [("amp",[68.51,74.69,60.40],[2.35,3.94,1.64],[67,48,102]),("lat",[402.39,405.83,162.75],[13.72,17.51,7.99],[67,48,102]),
 ("isi",[88.17,89.67,42.12],[7.28,6.62,2.91],[67,48,102]),("burst",[.10,.10,.23],[.01,.01,.02],[67,48,102]),("theta",[.07,.08,.05],[.01,.01,.005],[67,48,102]),("width",[133.97,138.66,109.38],[5.42,4.73,2.29],[9,9,102])]:
    print(nm,welch(m,se,n),[round(d(m,se,n,i,j),2) for i,j in((0,1),(0,2),(1,2))])
for V,n in((7.98,9),(7.98,36),(13.69,29),(13.69,116),(4.76,9),(6.54,22)):
    u=V*np.sqrt(2/n);print("V",V,n,u,s.norm.sf(u))
for t in([[77,25],[6,109]],[[9,93],[87,28]],[[9,93],[88,27]]):
    print(t,[s.chi2_contingency(t,correction=c)[0] for c in(0,1)])
for t,df in((6.03,28),(4.04,28),(5.31,28),(1.70,28),(.51,8),(.40,8),(.29,8),(-.45,8),(2.51,27),(-.36,24),(4.35,27),(-.52,24)):
    print(t,df,2*s.t.sf(abs(t),df),s.t.sf(abs(t),df))
print(s.f.sf(5.26,2,78),s.f.sf(3.36,2,78),s.f.sf(5.26,2,48))
from scipy.special import kolmogi;print("KS ne",(kolmogi(.142)/.165)**2)
for z in(.76,.63,.04,.02,.001):print(z,np.exp(-z))
E
python3 -I $TMPDIR/c.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "import yaml,jsonschema;print('ok')"; pip install -q --target $TMPDIR/lib numpy scipy 2>&1 | tail -2; PYTHONPATH=$TMPDIR/lib python3 $TMPDIR/c.py
```

```
ok
amp (np.float64(7.857566167748649), np.float64(101.78186763119199), np.float64(0.0006708516481919333)) [np.float64(-0.27), np.float64(0.46), np.float64(0.69)]
lat (np.float64(159.8023564359879), np.float64(100.96292163366924), np.float64(5.223413042455011e-32)) [np.float64(-0.03), np.float64(2.54), np.float64(2.55)]
isi (np.float64(33.61923174311494), np.float64(94.92752743092402), np.float64(9.150943099874468e-12)) [np.float64(-0.03), np.float64(1.05), np.float64(1.34)]
burst (np.float64(18.68869694217685), np.float64(139.86320638706385), np.float64(6.409941155196093e-08)) [np.float64(0.0), np.float64(-0.79), np.float64(-0.76)]
theta (np.float64(4.387710618456242), np.float64(101.02001457681882), np.float64(0.01488355012785651)) [np.float64(-0.13), np.float64(0.31), np.float64(0.53)]
width (np.float64(19.990985298399927), np.float64(14.554370726665018), np.float64(6.685484019442072e-05)) [np.float64(-0.31), np.float64(1.08), np.float64(1.3)]
V 7.98 9 3.761808075912433 8.434473651933759e-05
V 7.98 36 1.8809040379562165 0.029992486920834904
V 13.69 29 3.595170131699203 0.00016208982741416808
V 13.69 116 1.7975850658496015 0.03612139334852562
V 4.76 9 2.243885518965311 0.012419884052861953
V 6.54 22 1.9718841935385742 0.024311414054889673
[[77, 25], [6, 109]] [np.float64(113.01847181833415), np.float64(110.06280022751616)]
[[9, 93], [87, 28]] [np.float64(97.86478521115593), np.float64(95.17443063107532)]
[[9, 93], [88, 27]] [np.float64(100.2210926912226), np.float64(97.50110743628841)]
6.03 28 1.6882288015551356e-06 8.441144007775678e-07
4.04 28 0.0003774374842935153 0.00018871874214675764
5.31 28 1.1889450423031664e-05 5.944725211515832e-06
1.7 28 0.10021505049648999 0.050107525248244994
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/zhang-2022.yaml <<'E'
# Claims for Zhang, Grieves & Jeffery (2022), J. Neurosci., "Environment Symmetry Drives a
# Multidirectional Code in Rat Retrosplenial Cortex", on Figshare item 21647423.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the version of record from PubMed Central (PMC9761682, JATS XML flattened), in
# paper/10.1523-jneurosci.0619-22.2022.txt, with Methods, Results, Tables 1 to 3, the legends of
# Figures 1 to 10 and the Discussion. The text cites no supplement. No PDF was supplied, so the
# figures were not seen and every claim rests on the text, the tables and the legends.
#
# Code read: none. The paper links no code repository. The Figshare item is titled "Data + code for
# Zhang et al J Neurosci 2022", so analysis code is probably inside its one zip file, which the
# reader does not open. The author should read it first. It may settle the details named as open.
#
# Data the paper used.
# - 18 adult male Lister hooded rats with tetrodes in left or right retrosplenial cortex (RSC), Axona
#   system. 14 rats in the 2-box (575 cells), 8 in the 4-box (743 cells), 4 of them in both (973, 974,
#   975 and 976 in Table 2). Table 2 gives, per rat, all cells, HD cells, MD cells and recording site.
#   4-box rats 973, 974, 975, 976, 978, 006, 015, 027. 2-box rats 863, 872, 887, 889, 890, 891, 892,
#   910, 911, 912, 973, 974, 975, 976.
# - Environments. 4-box, 120 x 120 cm, four square compartments (lemon 1, lemon 2, vanilla 1,
#   vanilla 2) turned by 90 degrees from one to the next. 2-box, two 120 x 60 cm rectangles (lemon,
#   vanilla) turned by 180 degrees. 1-box, an open arena of 100 cm diameter (2-box experiment) or a
#   cylinder of 80 cm with a cue card (all 4-box sessions and a few 2-box sessions).
# - A session has seven trials (Table 1). 1 1-box, 2 box baseline, 3 box rotated, 4 and 5 door closed
#   (one half each), 6 final box baseline, 7 1-box. Box trials last 16 min (4-box) or 10 min (2-box),
#   door-closed trials 8 or 5 min, 1-box trials 8 or 10 min. Two dark trials follow in some 4-box
#   sessions (n = 28), and extra trials with a rotated cylinder in 8 2-box and 43 4-box sessions.
# - Variables. Spike times of sorted units, head direction and position at 50 Hz from two LEDs, LFP,
#   waveforms, and the recording depth with histology.
# - The paper says "Summarized datasets are available on Figshare" (Data availability).
#
# Groups. HD, classic head direction cell. TD, tetradirectional (4-box). BD, bidirectional (2-box).
# MD, TD and BD together. BC, between-compartment (the pattern appears only across compartments). WC,
# within-compartment (the pattern appears inside single compartments).
#
# Shared methods, cited by number in the criteria. All are from Materials and Methods, Electrophysiological
# data analyses, in the subsection named.
# M1 Tuning curve (HD polar plot). Per trial, never combining trials, 60 bins of 6 degrees, spikes over
#    dwell time, boxcar of width 5. Peak rate is the maximum of the smoothed curve and the preferred
#    firing direction (PFD) is its bin.
# M2 Scores (Multidirectional scores). Pearson circular autocorrelogram in 6-degree steps. BD score is
#    the mean correlation at +/-180 minus the mean at +/-90 degrees. TD score is the mean at +/-90 and
#    +/-180 minus the mean at +/-45 and +/-135 degrees. Since 45 is not a multiple of 6, the troughs
#    fall between bins. The paper does not say how this is handled. Open, readings (a) the mean of the
#    bins at 42 and 48, (b) the bin at 42 or at 48 alone.
# M3 Rayleigh vector length, RVL (Directional specificity). Mean resultant length of the heading at each
#    spike, with the heading doubled (BD) or quadrupled (TD) modulo 2 pi where stated.
# M4 Shuffle (Shuffle control procedure). The spike train is shifted circularly by a random interval of at
#    least 20 s (30 s in the egocentric analysis), 100 times per cell and trial, and every measure is
#    recomputed. "95% shuffle" is the 95th percentile of the cell's own shuffles.
# M5 Cell classes (Selection criteria), all applied to both box baseline trials (trials 2 and 6).
#    HD: peak rate at least 1 Hz and RVL > 0.26.
#    BD: peak rate at least 1 Hz, BD score above 95% shuffle, angle-doubled RVL above either 95% shuffle
#    or 0.18. TD: peak rate at least 1 Hz, TD score above 95% shuffle, angle-quadrupled RVL above either
#    95% shuffle or 0.15.
#    Open: a cell that meets both the HD and an MD definition. The paper's groups do not overlap (102 HD
#    and 115 MD make 217 cells), and it does not say which has precedence. Readings (a) such a cell is
#    HD, (b) it is MD.
# M6 Subgroups (Selection criteria), first box baseline trial (trial 2), each compartment alone.
#    BC-BD: RVL in each compartment above 95% shuffle, or mean RVL over compartments above 0.18, and BD
#    score in each compartment not above shuffle. WC-BD: mean angle-doubled RVL over compartments above
#    0.18 and BD score in each compartment above 0.26. BC-TD: RVL above 0.15 in at least three
#    compartments and TD score of single compartments not above shuffle. WC-TD: TD score and
#    angle-quadrupled RVL above 0.15 in at least three compartments.
#    A sample is in the compartment the position falls in. The paper names no margin at the doorway.
#    Using the walls as the limits is a standard choice.
# M7 Symmetry analysis (Symmetry analyses). Circular cross-correlogram (Pearson, 6-degree steps) of two
#    tuning curves. 2-box, lemon against vanilla. 4-box, the four adjacent pairs, averaged. 1-box, the two
#    baseline trials. Autocorrelograms within one compartment likewise. The shuffle is treated the same.
# M8 Kolmogorov-Smirnov (KS) tests of correlograms against shuffle (Results). Two-sample KS. What forms the
#    two samples is not said. Open, readings (a) the coefficients at all lags of all cells in the group
#    against those of all their shuffles, (b) the group's mean correlogram against the mean shuffled
#    correlogram, one value per lag.
# M9 V-test (Results; Statistical analysis, CircStat toolbox). One angle per cell, that of the largest
#    peak of its cross-correlogram from M7. The printed V and p agree with n equal to the number of
#    cells (9, 29, 9 and 22) and not with n equal to the number of compartment pairs.
# M10 Statistics (Statistical analysis). Two-tailed, threshold 0.05, unless stated. Three-group comparisons
#    in Table 3 are Welch's ANOVA with Games-Howell post hoc tests.
#
# Inconsistencies in the text, noted for the author.
# - The population shuffle counts 478 cells (2-box) and 660 cells (4-box), against 575 and 743 recorded.
# - Figure 3B's test is called a repeated-measures ANOVA, but F(2,78) is the count for independent
#   groups of 28, 28 and 25 cells.
# - The WC-TD score in lemon 2, t(28) = 1.70 with p = 0.05, is a one-tailed value (0.10 two-tailed).
# - Table 3's +/- values are standard errors. They give the printed effect sizes only when read so.
# - Table 3's interspike interval latencies (42 to 90 ms) are mostly longer than the 50 ms window of Methods.
# - Table 3's tuning width effect sizes and F degrees of freedom agree with 9 TD, 9 BD and 102 HD cells,
#   the numbers of BC-TD, BC-BD and all HD cells. The printed F (11.33) is not the one those means and
#   standard errors give (about 20.0). Worked out by the reader from Table 3.
#
# Not made into claims: single example cells (Figure 1B, 1D, 7A, 7B), histology images (Figure 8A) and
# the Discussion's models.
schema_version: 2
paper: doi:10.1523/jneurosci.0619-22.2022
claims:
- id: fig1-td-cells-4box
  statement: In the fourfold-symmetric 4-box, 67 of 743 retrosplenial cells (9%) are tetradirectional,
    with four tuning peaks 90 degrees apart (mean firing rate 5.0 Hz).
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 1; Figure 1B to 1D; Table 2
  quote: This fourfold directionality was quantified as a TD score; 67/743 (9%) of cells (mean firing
    rates, 5.0 Hz) met the criteria for tetradirectionality
  expected:
  - quantity: TD cells as a share of all 4-box cells
    value: 9.0
    tolerance: 0.9
    unit: "%"
  - quantity: mean firing rate of TD cells
    value: 5.0
    tolerance: 0.5
    unit: Hz
  criterion: Cells of the 4-box experiment classed as TD by M1 to M5, over all 4-box cells. Open in the
    paper are the trough bins (M2) and cells that meet both the HD and the TD definition (M5), with the
    readings given there. The trials of the mean firing rate are not stated; the readings are the first
    box baseline, which the paper uses for basic features, and the mean of both baselines. Reproduced
    when the share is within tolerance under one reading and the firing rate also is; partially
    reproduced when only the share is; not reproduced otherwise.
- id: fig1-hd-cells-4box
  statement: In the 4-box, 75 of 743 cells (10.1%) are classic unidirectional head direction cells.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 1; Table 2
  quote: in the 4-box, in addition to canonical unidirectional HD cells (n = 75/743, 10.1%), we saw many
    cells with a fourfold-symmetric four-leaf clover firing pattern
  expected:
    quantity: HD cells as a share of all 4-box cells
    value: 10.1
    tolerance: 1.01
    unit: "%"
  criterion: Cells classed as HD by M1, M3 and M5 (peak rate at least 1 Hz and Rayleigh vector length
    above 0.26 in both box baseline trials), over all 4-box cells. Cells that also meet the TD definition
    are counted under both readings of M5.
- id: table2-td-after-2box-experience
  statement: The fourfold pattern also occurs in rats with earlier 2-box experience (15 cells, in three
    of the four such rats), while the twofold pattern does not carry over to the 4-box, where one cell
    from one of these rats was bidirectional in both baselines.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraphs 1 and 7; Table 2
  quote: The fourfold pattern also occurred in three of the four animals with previous 2-box experience
    (n cells = 15), whereas the twofold symmetric pattern, described below, did not. ... one cell,
    recorded from one animal that had experience in the 2-box, showed a BD pattern in both 4-box
    baselines
  depends_on:
  - fig1-td-cells-4box
  expected:
  - quantity: TD cells in the 4-box from rats 973, 974, 975 and 976
    value: 15
    tolerance: 1.5
    unit: cells
  - quantity: cells with a BD pattern in both 4-box baselines
    value: 1
    tolerance: 0
    unit: cells
  criterion: The rats with experience of both boxes are the four that Table 2 lists under both
    experiments. TD cells as in fig1-td-cells-4box, and BD cells by the BD definition of M5 applied to
    the 4-box baselines. The tolerance of the BD count is zero because the paper's point is that the
    pattern is all but absent. Reproduced when both counts are within tolerance and the TD cells come
    from three of the four rats; partially reproduced when only one count is.
- id: fig2a-bc-td-share
  statement: Nine of the 67 TD cells (13%) are between-compartment tetradirectional (BC-TD), being
    unidirectional in single compartments and fourfold only across compartments.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 2; Figure 2A
  quote: we named the unidirectional cells between-compartment tetradirectional (BC-TD) because the
    tetradirectional pattern only emerged when comparing firing between compartments (Figs. 1B, 2A). We
    found 9/67 TD cells (13%) with this pattern.
  depends_on:
  - fig1-td-cells-4box
  expected:
    quantity: BC-TD cells as a share of TD cells
    value: 13
    tolerance: 1.3
    unit: "%"
  criterion: BC-TD cells by M6 in the first box baseline, over all TD cells. The paper does not say in how
    many compartments the TD score must stay within the shuffle. The readings are (a) all four
    compartments and (b) the three or more compartments that pass the Rayleigh criterion.
- id: fig2a-bc-td-single-compartments
  statement: Within single compartments BC-TD cells have TD scores near zero, Rayleigh vector lengths of
    0.22 to 0.32, and single-peaked autocorrelograms that differ from shuffle in every compartment.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 2; Figure 2Aii
  quote: Loss of tetradirectionality within a compartment was shown by TD scores near zero (mean, vanilla
    1 = 0.00; vanilla 2 = −0.02; lemon 1 = −0.03; lemon 2 = 0.03; p > 0.6 in all cases).
    Unidirectionality within a compartment was shown by a high Rayleigh vector score (median, vanilla 1
    = 0.27; vanilla 2 = 0.22; lemon 1 = 0.25; lemon 2 = 0.32) and single-peaked within-compartment
    autocorrelations significantly different from a shuffle in every subcompartment
  statistics:
  - about: TD score, each of the four compartments
    p: 0.6
    p_relation: ">"
    n: 9 BC-TD cells
  - about: autocorrelogram against shuffle, vanilla 1
    test: Kolmogorov-Smirnov test
    statistic: D = 0.67
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, vanilla 2
    test: Kolmogorov-Smirnov test
    statistic: D = 0.66
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, lemon 1
    test: Kolmogorov-Smirnov test
    statistic: D = 0.72
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, lemon 2
    test: Kolmogorov-Smirnov test
    statistic: D = 0.52
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2a-bc-td-share
  expected:
  - quantity: median Rayleigh vector length, vanilla 1
    value: 0.27
    tolerance: 0.027
  - quantity: median Rayleigh vector length, vanilla 2
    value: 0.22
    tolerance: 0.022
  - quantity: median Rayleigh vector length, lemon 1
    value: 0.25
    tolerance: 0.025
  - quantity: median Rayleigh vector length, lemon 2
    value: 0.32
    tolerance: 0.032
  criterion: BC-TD cells, first box baseline, per compartment, with M2, M3, M7 and M8. The TD score is
    tested against zero with a one-sample t-test, two-tailed at 0.05. The paper names no test for it; this
    is the test it reports for the BD scores of the same cells (paragraph 4). Reproduced when no
    compartment's TD score differs from zero, the mean autocorrelogram has a single peak at 0 degrees
    and differs from shuffle (KS, p < 0.05) in all four compartments, and the four medians are within
    tolerance. Partially reproduced when all but the medians hold. Which samples the KS test compares is
    open (M8).
- id: fig2a-bc-td-rotates-90
  statement: The preferred direction of BC-TD cells rotates by about 90 degrees between adjacent
    compartments, following the compartment layout.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 3; Figure 2Aiii and 2Aiv
  quote: the global preferred firing direction in each subcompartment rotated by 90° in successive
    subcompartments; cross-correlations of tuning curves from adjacent subcompartment pairs peaked at
    ∼90° (circular V-test against 90°, V = 7.98, p < 0.001) and differed from a shuffle
  statistics:
  - about: angle of the cross-correlogram peak against 90 degrees
    test: circular V-test
    statistic: V = 7.98
    p: 0.001
    p_relation: "<"
  - about: cross-correlogram against shuffle
    test: Kolmogorov-Smirnov test
    statistic: D = 0.68
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2a-bc-td-share
  criterion: BC-TD cells, first box baseline, each compartment against the one clockwise adjacent (Figure
    2 legend), averaged over the four pairs (M7), one peak angle per cell (M9). Reproduced when the V-test
    against 90 degrees and the KS test against shuffle (M8, readings there) both have p < 0.05.
    Partially reproduced when only the V-test does. Not reproduced otherwise.
- id: bc-td-not-bidirectional
  statement: BC-TD cells show no bidirectional pattern in single compartments, with BD scores not
    different from zero.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment, paragraph 4
  quote: BC-TD cells did not show a bidirectional pattern in single compartments, having BD scores not
    significantly different from zero
  statistics:
  - about: BD score against zero, vanilla 1 (mean 0.07)
    test: t-test
    statistic: t(8) = 0.51
    p: 0.62
  - about: BD score against zero, vanilla 2 (mean 0.08)
    test: t-test
    statistic: t(8) = 0.40
    p: 0.7
  - about: BD score against zero, lemon 1 (mean 0.04)
    test: t-test
    statistic: t(8) = 0.29
    p: 0.78
  - about: BD score against zero, lemon 2 (mean -0.09)
    test: t-test
    statistic: t(8) = -0.45
    p: 0.67
  depends_on:
  - fig2a-bc-td-share
  criterion: A claim of absence, judged on the paper's test. One-sample t-test of the BD score (M2) of the
    BC-TD cells against zero in each compartment of the first box baseline, two-tailed at 0.05.
    Reproduced when no compartment is significant, not reproduced when any is. The four means are
    reported either way.
- id: fig2b-wc-td-share
  statement: Twenty-nine of the 67 TD cells (43%) are within-compartment tetradirectional (WC-TD),
    multidirectional even in single compartments.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 5; Figure 2B
  quote: A second subgroup of TD-pattern cells, which we call within-compartment tetradirectional
    (WC-TD; n = 29/67, 43%; Figs. 1B, 2B) exhibited a multidirectional pattern even in single
    subcompartments
  depends_on:
  - fig1-td-cells-4box
  expected:
    quantity: WC-TD cells as a share of TD cells
    value: 43
    tolerance: 4.3
    unit: "%"
  criterion: WC-TD cells by M6 in the first box baseline, over all TD cells. The Selection criteria can be
    read as asking (a) that the TD score and the angle-quadrupled Rayleigh vector length both exceed 0.15
    in the same three or more compartments, or (b) that each exceeds 0.15 in at least three, not
    necessarily the same.
- id: fig2b-wc-td-single-compartments
  statement: Within single compartments WC-TD cells have TD scores above the shuffle control (means 0.41,
    0.36, 0.35 and 0.23) and autocorrelograms that differ from shuffle.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 5; Figure 2Bii
  quote: The within-compartment fourfold symmetry was revealed by TD scores significantly greater than the
    shuffle control (mean, vanilla 1 = 0.41, t(28) = 6.03, p < 0.001; vanilla 2 = 0.36, t(28) = 4.04, p <
    0.001; lemon 1 = 0.35, t(28) = 5.31, p < 0.001; lemon 2 = 0.23, t(28) = 1.70, p = 0.05). Also, the
    coefficient of within-compartment autocorrelations was significantly different from shuffle
  statistics:
  - about: TD score against shuffle, vanilla 1
    test: t-test
    statistic: t(28) = 6.03
    p: 0.001
    p_relation: "<"
  - about: TD score against shuffle, vanilla 2
    test: t-test
    statistic: t(28) = 4.04
    p: 0.001
    p_relation: "<"
  - about: TD score against shuffle, lemon 1
    test: t-test
    statistic: t(28) = 5.31
    p: 0.001
    p_relation: "<"
  - about: TD score against shuffle, lemon 2
    test: t-test
    statistic: t(28) = 1.70
    p: 0.05
  - about: autocorrelogram against shuffle, vanilla 1
    test: Kolmogorov-Smirnov test
    statistic: D = 0.49
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, vanilla 2
    test: Kolmogorov-Smirnov test
    statistic: D = 0.47
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, lemon 1
    test: Kolmogorov-Smirnov test
    statistic: D = 0.52
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, lemon 2
    test: Kolmogorov-Smirnov test
    statistic: D = 0.50
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2b-wc-td-share
  expected:
  - quantity: mean TD score, vanilla 1
    value: 0.41
    tolerance: 0.041
  - quantity: mean TD score, vanilla 2
    value: 0.36
    tolerance: 0.036
  - quantity: mean TD score, lemon 1
    value: 0.35
    tolerance: 0.035
  - quantity: mean TD score, lemon 2
    value: 0.23
    tolerance: 0.023
  criterion: WC-TD cells, first box baseline, per compartment. A t-test on 29 cells (28 degrees of freedom)
    of the TD score (M2) against the shuffle. What stands for the shuffle is open. The readings are (a) a
    paired test against each cell's mean shuffled TD score and (b) a one-sample test against zero, as for
    the BC-TD cells. The test is one-tailed, since the printed t and p for lemon 2 agree only so; the
    two-tailed p is shown too. The KS samples are open (M8). Reproduced when both tests have p at or
    below 0.05 in all four compartments and the means are within tolerance; partially reproduced when the
    tests hold in at least three compartments; not reproduced otherwise.
- id: fig2b-wc-td-rotates-90
  statement: The largest of the four peaks of WC-TD cells usually rotates by 90 degrees between adjacent
    compartments.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 6; Figure 2Biii and 2Biv
  quote: the direction of the largest peak usually rotated 90° between adjacent subcompartments, with
    peaks at ∼90° (Fig. 2Biii, iv); circular V-test against 90°, V = 13.69, p < 0.001) that
    significantly differed from a shuffle
  statistics:
  - about: angle of the cross-correlogram peak against 90 degrees
    test: circular V-test
    statistic: V = 13.69
    p: 0.001
    p_relation: "<"
  - about: cross-correlogram against shuffle
    test: Kolmogorov-Smirnov test
    statistic: D = 0.47
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2b-wc-td-share
  criterion: As for fig2a-bc-td-rotates-90, on the WC-TD cells (M7, M8, M9). The Figure 2 legend adds that
    the mean cross-correlogram has four peaks with the one at 90 degrees the largest; this is reported.
    Reproduced when the V-test against 90 degrees and the KS test both have p < 0.05, partially
    reproduced when only the V-test does, not reproduced otherwise.
- id: td-unclassified-share
  statement: The remaining 29 of 67 TD cells (43%) are not directional in single compartments and stay
    unclassified.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment, paragraph 7
  quote: The third group of cells (29/67, 43%) were not directional in individual subcompartments and
    remained unclassified.
  depends_on:
  - fig2a-bc-td-share
  - fig2b-wc-td-share
  expected:
    quantity: TD cells that are neither BC-TD nor WC-TD, as a share of TD cells
    value: 43
    tolerance: 4.3
    unit: "%"
- id: no-hierarchy-of-compartments
  statement: No cell keeps its direction across the two lemon or the two vanilla compartments while
    rotating between lemon and vanilla, so there is no sign of a hierarchy of compartments.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment, paragraph 7
  quote: we did not see any cells that were directionally consistent across both lemon or both vanilla
    compartments but that rotated between lemon and vanilla (i.e., there was no apparent hierarchy of
    subcompartment encoding)
  criterion: A claim of absence for which the paper names no test, measure or threshold, so all of it is
    open. The text allows (a) the preferred directions in single compartments (M1) of cells directional
    in them, or (b) the peak angles of the pairwise cross-correlograms (M7), each compared within an odor
    and between odors. The paper gives no limit for "consistent" or "rotated". A limit of 45 degrees,
    halfway between no rotation and the 90 degrees between compartments, is an assumption of the reader.
    Reproduced when no cell shows a shift below the limit within both odor pairs and above it between
    odors; the count is reported either way.
- id: fig2c-fourfold-in-all-cells
  statement: Across all recorded cells, and not only those selected as TD, the autocorrelograms repeat at
    90 degrees in the 4-box but not in the 1-box.
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 8; Figure 2C
  quote: although we analyzed a threshold-determined subset of TD cells in the analyses above, the
    fourfold-symmetric pattern is evident to some extent in all the cells, in the 4-box but not the
    1-box (Fig. 2C)
  criterion: Autocorrelograms (M1, M2) of all cells recorded in the 4-box experiment, in the first box
    baseline and in the associated 1-box trial (Methods, Symmetry analyses; Figure 2 legend). The paper
    shows heat maps and no test. Symmetry is read, as Methods say, from the number of peaks. Reproduced
    when the mean autocorrelogram over all cells has local peaks near 90 and 180 degrees in the 4-box
    and none near 90 degrees in the 1-box; partially reproduced when both have them but the mean TD score
    is higher in the 4-box; not reproduced otherwise. The share of cells with a TD score above zero in
    each environment is reported, since "in all the cells" is qualified by "to some extent". Which of the
    two 1-box trials is used is open; the readings are the first and the last.
- id: fig3-td-kept-in-dark
  statement: In darkness 75% of TD cells keep the four-way pattern in the first dark trial (21 of 28),
    64% in the second (16 of 25) and 44% in both (11 of 25).
  source: Results, A new tetradirectional firing pattern in a fourfold symmetric environment,
    paragraph 9; Figure 3A
  quote: We found that 75% maintained their four-way pattern in the first dark trial (n = 21/28), 64% in
    the second dark trial (n = 16/25), and 44% in both (n = 11/25).
  depends_on:
  - fig1-td-cells-4box
  expected:
  - quantity: TD cells that keep the pattern in dark trial 1
    value: 75
    tolerance: 7.5
    unit: "%"
  - quantity: TD cells that keep the pattern in dark trial 2
    value: 64
    tolerance: 6.4
    unit: "%"
  - quantity: TD cells that keep the pattern in both dark trials
    value: 44
    tolerance: 4.4
    unit: "%"
  criterion: TD cells of the 4-box sessions with dark trials. A cell keeps the pattern when it meets the TD
    definition (M5) in that trial alone, since "The same criteria were also used in analyzing cell
    activity in 4-box darkness trials" (Selection criteria).
- id: fig3b-dark-weaker-tuning
  statement: TD scores and Rayleigh vector lengths of TD cells fall from light to the first dark trial and
    do not differ between the two dark trials.
  source: Figure 3B legend
  quote: significantly different in TD scores (repeated-measures ANOVA, F(2,78) = 5.26, p = 0.007) and
    Rayleigh vector length within the group (F(2,78) = 3.36, p = 0.04). Between-group comparisons of TD
    scores, significant for light versus dark 1 (t test, t(27) = 2.51, p = 0.018), but not significant
    for dark 1 versus dark 2 (t(24) = −0.36, p = 0.725). Between-group comparisons of Rayleigh vector
    length ... significant for light versus dark 1 (t(27) = 4.35, p < 0.001) but not significant between
    two dark trials (t(24) = −0.52, p = 0.61)
  statistics:
  - about: TD score over light, dark 1 and dark 2
    test: repeated-measures ANOVA
    statistic: F(2,78) = 5.26
    p: 0.007
  - about: Rayleigh vector length over light, dark 1 and dark 2
    test: repeated-measures ANOVA
    statistic: F(2,78) = 3.36
    p: 0.04
  - about: TD score, light against dark 1
    test: t-test
    statistic: t(27) = 2.51
    p: 0.018
  - about: TD score, dark 1 against dark 2
    test: t-test
    statistic: t(24) = -0.36
    p: 0.725
  - about: Rayleigh vector length, light against dark 1
    test: t-test
    statistic: t(27) = 4.35
    p: 0.001
    p_relation: "<"
  - about: Rayleigh vector length, dark 1 against dark 2
    test: t-test
    statistic: t(24) = -0.52
    p: 0.61
  depends_on:
  - fig3-td-kept-in-dark
  criterion: TD cells with dark trials (28, of which 25 have a second one). Light is the first box baseline
    (Figure 3 legend). Paired t-tests, as the degrees of freedom show, two-tailed at 0.05. The ANOVA is
    called repeated-measures but its degrees of freedom are those of independent groups, so both forms are
    readings. The paper does not say whether the Rayleigh vector length is angle-quadrupled here; the
    readings are quadrupled, as in the TD definition, and plain. Reproduced when, for both measures under
    one reading, the ANOVA and the light against dark 1 test have p < 0.05 with lower values in the
    dark, and dark 1 against dark 2 has p > 0.05. Partially reproduced when that holds for one measure.
- id: fig3c-crosscorrelation-stable
  statement: The average cross-correlogram of TD tuning curves between light and dark 1 does not differ
    from that between dark 1 and dark 2.
  source: Figure 3C legend
  quote: Cross correlograms of all TD tuning curves in the light and dark 1 trials (left) and the dark 1
    and dark 2 trials (right). (Bottom) The average of these cross-correlations. These did not differ
    (Kolmogorov–Smirnov test, D = 0.165, p = 0.142).
  statistics:
  - test: Kolmogorov-Smirnov test
    statistic: D = 0.165
    p: 0.142
  depends_on:
  - fig3-td-kept-in-dark
  criterion: A claim of absence, judged on the paper's test, a two-sample KS test at 0.05. Cross-correlograms
    as in M7, between the whole-box tuning curves of the two trials. The samples are open. The legend
    supports (a) the two average cross-correlograms, one value per lag; the other reading is (b) the
    coefficients of all cells and lags pooled. The printed D and p imply an effective sample of about 49
    (asymptotic p), which is neither two curves of 60 bins (30) nor all cells and bins pooled (about
    790), so neither reading is confirmed. Reproduced when p > 0.05 and not reproduced when p < 0.05,
    under (a), the reading the legend best supports, with (b) shown.
- id: fig4-bd-cells-2box
  statement: In the twofold-symmetric 2-box, 48 of 575 cells (8.3%) are bidirectional, with two tuning
    peaks 180 degrees apart (mean firing rate 5.4 Hz).
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 1;
    Figure 4A; Table 2
  quote: This was quantified with a bidirectionality score and angle-doubled Rayleigh vector length;
    48/575 cells (8.3%; mean firing rates 5.4 Hz) passed the criteria for bidirectionality.
  expected:
  - quantity: BD cells as a share of all 2-box cells
    value: 8.3
    tolerance: 0.83
    unit: "%"
  - quantity: mean firing rate of BD cells
    value: 5.4
    tolerance: 0.54
    unit: Hz
  criterion: Cells of the 2-box experiment classed as BD by M1 to M5, over all 2-box cells. Cells that meet
    both the HD and the BD definition are open (M5). The trials of the mean firing rate are open, with the
    readings of fig1-td-cells-4box. Reproduced when the share and the firing rate are within tolerance
    under one reading, partially reproduced when only the share is, not reproduced otherwise.
- id: fig4-hd-cells-2box
  statement: In the 2-box, 27 of 575 cells (4.7%) are classic head direction cells.
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 1;
    Table 2
  quote: As well as classic HD cells (27/575, 4.7%), and consistent with our previous findings (Jacob et
    al., 2017), we found directionally tuned cells expressing bidirectional tuning curves
  expected:
    quantity: HD cells as a share of all 2-box cells
    value: 4.7
    tolerance: 0.47
    unit: "%"
  criterion: As for fig1-hd-cells-4box, on the cells of the 2-box experiment.
- id: fig4b-bc-bd-share
  statement: Nine of the 48 BD cells (19%) are between-compartment bidirectional (BC-BD).
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 2;
    Figure 4B
  quote: the so-called BC-BD cells (n = 9/48, 19%; Fig. 4B) showed a different firing pattern within
    single subcompartments
  depends_on:
  - fig4-bd-cells-2box
  expected:
    quantity: BC-BD cells as a share of BD cells
    value: 19
    tolerance: 1.9
    unit: "%"
  criterion: BC-BD cells by M6 in the first box baseline, over all BD cells.
- id: fig4b-bc-bd-single-compartments
  statement: Within single compartments BC-BD cells have BD scores close to zero, Rayleigh vector lengths of
    0.22 (lemon) and 0.23 (vanilla), and single-peaked autocorrelograms that differ from shuffle.
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 2;
    Figure 4Bii
  quote: with a bidirectionality score close to zero (mean, lemon = 0.15; vanilla = −0.12, p > 0.3 in all
    cases) and significant unidirectionality. The latter was shown by a significant Rayleigh vector
    score (median, lemon = 0.22; vanilla = 0.23), and within-compartment autocorrelations that were
    single peaked at zero (Fig. 4B ii, iii) and significantly different from a shuffle
  statistics:
  - about: BD score, both compartments
    p: 0.3
    p_relation: ">"
    n: 9 BC-BD cells
  - about: autocorrelogram against shuffle, lemon
    test: Kolmogorov-Smirnov test
    statistic: D = 0.65
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, vanilla
    test: Kolmogorov-Smirnov test
    statistic: D = 0.59
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig4b-bc-bd-share
  expected:
  - quantity: median Rayleigh vector length, lemon
    value: 0.22
    tolerance: 0.022
  - quantity: median Rayleigh vector length, vanilla
    value: 0.23
    tolerance: 0.023
  criterion: BC-BD cells, first box baseline, per compartment. The BD score is tested against zero with a
    one-sample t-test, two-tailed at 0.05, as the paper reports for the BD scores of BC-TD cells; it names
    no test here. Reproduced when neither BD score differs from zero, both mean autocorrelograms have a
    single peak at 0 degrees and differ from shuffle (KS, p < 0.05, samples open as in M8), and both
    medians are within tolerance. Partially reproduced when all but the medians hold.
- id: fig4b-bc-bd-rotates-180
  statement: The tuning of BC-BD cells rotates by about 180 degrees between the two compartments
    (cross-correlation peak at 174 degrees).
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 2;
    Figure 4Biii
  quote: for these cells only the global pattern was bidirectional (cross-correlations significantly
    different from shuffle, Kolmogorov–Smirnov test, D = 0.58, p < 0.001; peaked at 174°, circular
    V-test for concentration at 180°, V = 4.76, p = 0.012)
  statistics:
  - about: cross-correlogram against shuffle
    test: Kolmogorov-Smirnov test
    statistic: D = 0.58
    p: 0.001
    p_relation: "<"
  - about: angle of the cross-correlogram peak against 180 degrees
    test: circular V-test
    statistic: V = 4.76
    p: 0.012
  depends_on:
  - fig4b-bc-bd-share
  expected:
    quantity: angle of the cross-correlation peak
    value: 174
    tolerance: 17.4
    unit: degrees
  criterion: BC-BD cells, lemon against vanilla in the first box baseline (M7), one angle per cell (M9). The
    174 degrees can be read as (a) the circular mean of the cells' peak angles or (b) the peak of the mean
    cross-correlogram. Differences are taken on the circle. Reproduced when the V-test against 180 degrees
    and the KS test (M8) both have p < 0.05 and the angle is within tolerance under one reading;
    partially reproduced when only the V-test and the angle hold; not reproduced otherwise.
- id: fig4c-wc-bd-share
  statement: Twenty-two of the 48 BD cells (46%) are within-compartment bidirectional (WC-BD).
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 3;
    Figure 4C
  quote: the WC-BD cells (n = 22/48, 46%; Fig. 4C) expressed a bidirectional pattern even within single
    subcompartments
  depends_on:
  - fig4-bd-cells-2box
  expected:
    quantity: WC-BD cells as a share of BD cells
    value: 46
    tolerance: 4.6
    unit: "%"
  criterion: WC-BD cells by M6 in the first box baseline, over all BD cells.
- id: fig4c-wc-bd-single-compartments
  statement: Within single compartments WC-BD cells have BD scores above the shuffle control (means 0.80 in
    lemon and 0.68 in vanilla) and autocorrelograms that differ from shuffle.
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 3;
    Figure 4Cii
  quote: BD scores above shuffle control; mean, lemon = 0.80; vanilla = 0.68; within-compartment
    autocorrelations significantly differed from a shuffle; Kolmogorov–Smirnov test, lemon, D = 0.52, p
    < 0.001; vanilla, D = 0.52, p < 0.001
  statistics:
  - about: autocorrelogram against shuffle, lemon
    test: Kolmogorov-Smirnov test
    statistic: D = 0.52
    p: 0.001
    p_relation: "<"
  - about: autocorrelogram against shuffle, vanilla
    test: Kolmogorov-Smirnov test
    statistic: D = 0.52
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig4c-wc-bd-share
  expected:
  - quantity: mean BD score, lemon
    value: 0.80
    tolerance: 0.08
  - quantity: mean BD score, vanilla
    value: 0.68
    tolerance: 0.068
  criterion: WC-BD cells, first box baseline, per compartment. Reproduced when both mean BD scores are within
    tolerance and above the 95th percentile of the shuffled BD scores (M4), and both autocorrelograms
    differ from shuffle (KS, p < 0.05, samples open as in M8). Partially reproduced when all but the
    tolerances hold. The paper gives no test for the BD scores.
- id: fig4c-wc-bd-rotates-180
  statement: The larger peak of WC-BD cells rotates by about 180 degrees between the compartments (mean
    change in preferred direction 188 degrees).
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 3;
    Figure 4Cii and 4Ciii
  quote: the direction of the large/small peaks rotated by ∼180° between the two subcompartments (Fig.
    4C ii, iii); between-compartment correlations were significantly different from shuffle,
    Kolmogorov–Smirnov test, D = 0.51, p < 0.001; mean ΔPFD = 188°, circular V-test against 180°, V =
    6.54, p = 0.024
  statistics:
  - about: cross-correlogram against shuffle
    test: Kolmogorov-Smirnov test
    statistic: D = 0.51
    p: 0.001
    p_relation: "<"
  - about: change in preferred direction against 180 degrees
    test: circular V-test
    statistic: V = 6.54
    p: 0.024
  depends_on:
  - fig4c-wc-bd-share
  expected:
    quantity: mean change in preferred firing direction between compartments
    value: 188
    tolerance: 18.8
    unit: degrees
  criterion: WC-BD cells, first box baseline, all 22 as the printed V and p imply. The angle per cell can be
    read as (a) the difference of the preferred directions (largest peaks, M1) in the two compartments or
    (b) the peak of the cross-correlogram (M7). The mean is circular. Reproduced when the V-test against
    180 degrees and the KS test (M8) both have p < 0.05 and the mean is within tolerance under one
    reading; partially reproduced when only the V-test and the mean hold; not reproduced otherwise.
- id: bd-unclassified-share
  statement: The remaining 17 of 48 BD cells (35%) are below the threshold for directionality in single
    compartments and stay unclassified.
  source: Results, Bidirectional tuning curves emerged in a twofold-symmetric environment, paragraph 3
  quote: A third category of BD-pattern cells (17/48, 35%) fell below the statistical threshold for
    directionality in the subcompartment analysis and remained unclassified.
  depends_on:
  - fig4b-bc-bd-share
  - fig4c-wc-bd-share
  expected:
    quantity: BD cells that are neither BC-BD nor WC-BD, as a share of BD cells
    value: 35
    tolerance: 3.5
    unit: "%"
- id: fig5b-bd-in-open-arena
  statement: In the open arena, 14 of 32 former BD cells (44%) show broad unidirectional tuning in both
    1-box baselines (median Rayleigh vector lengths 0.12 and 0.13) and 56% lose directionality; as a
    population their cross-correlogram between the baselines has a central peak and differs from shuffle.
  source: Results, The multidirectional firing pattern is specific to multifold symmetric environments,
    paragraph 2; Figure 5B
  quote: the cross-correlation between the two baselines had a tall central peak that significantly
    differed from the shuffle (Kolmogorov–Smirnov test, D = 0.63, p < 0.001), indicating above-chance
    directionality at the population level. ... 14/32 cells (BD, 44%) had Rayleigh vector lengths higher
    than the shuffle of the cell in both baseline trials (median, circular baseline 1 = 0.12; circular
    baseline 2 = 0.13), showing a broad unidirectional pattern; and 56% lost directional specificity
  statistics:
  - about: cross-correlogram between 1-box baselines against shuffle
    test: Kolmogorov-Smirnov test
    statistic: D = 0.63
    p: 0.001
    p_relation: "<"
    n: 32 cells
  depends_on:
  - fig4-bd-cells-2box
  expected:
  - quantity: former BD cells unidirectional in both open-arena baselines
    value: 44
    tolerance: 4.4
    unit: "%"
  - quantity: median Rayleigh vector length, circular baseline 1
    value: 0.12
    tolerance: 0.012
  - quantity: median Rayleigh vector length, circular baseline 2
    value: 0.13
    tolerance: 0.013
  criterion: BD cells whose 1-box was the open arena. Plain Rayleigh vector length (M3) above the 95th
    percentile of the cell's shuffle in both 1-box baselines (Methods, Directional specificity). The
    medians can be read as over (a) all 32 cells or (b) the 14 that pass. Cross-correlogram between the
    two baselines (M7) against shuffle (M8). Reproduced when the share and, under one reading, both medians
    are within tolerance, the mean cross-correlogram peaks at 0 degrees and the KS test has p < 0.05.
    Partially reproduced when the share or the population result holds alone. The Methods' other measure of
    broad unidirectionality (area under the correlation curve above the 95th percentile of its shuffle) is
    a variant.
- id: fig5c-md-in-cylinder
  statement: In the cue-controlled cylinder, 28 of 73 former MD cells (38%; 26 TD and 2 BD) are
    unidirectional in both 1-box baselines (median Rayleigh vector lengths 0.17 and 0.18) and 62% lose
    directionality; the population cross-correlogram has a single central peak and differs from shuffle.
  source: Results, The multidirectional firing pattern is specific to multifold symmetric environments,
    paragraph 3; Figure 5C
  quote: 28/73 (38%) cells (26 were TD, 2 were BD) had Rayleigh vector lengths higher than their shuffle
    in both baseline trials (median, circular baseline 1 = 0.17; circular baseline 2 = 0.18), and 45/73
    (62%) cells lost the directional specificity. ... the cross-correlations of the cells between the
    two 1-box baselines showed a single central peak (Fig. 5C) that was significantly different from
    shuffle
  statistics:
  - about: cross-correlogram between 1-box baselines against shuffle
    test: Kolmogorov-Smirnov test
    statistic: D = 0.67
    p: 0.001
    p_relation: "<"
    n: 73 cells
  depends_on:
  - fig1-td-cells-4box
  - fig4-bd-cells-2box
  expected:
  - quantity: former MD cells unidirectional in both cylinder baselines
    value: 38
    tolerance: 3.8
    unit: "%"
  - quantity: median Rayleigh vector length, circular baseline 1
    value: 0.17
    tolerance: 0.017
  - quantity: median Rayleigh vector length, circular baseline 2
    value: 0.18
    tolerance: 0.018
  criterion: As for fig5b-bd-in-open-arena, on the MD cells recorded in the cylinder (8 former BD and 65
    former TD, pooled). The medians can again be read as over all 73 cells or over the 28 that pass. The
    paper does not say why 65 of the 67 TD cells are used.
- id: fig5-no-multidirectional-in-1box
  statement: Former MD cells do not keep a multidirectional pattern in the 1-boxes. Only 3 of 32 BD cells in
    the open arena, and 1 of 8 BD and 3 of 65 TD cells in the cylinder, have BD or TD scores above
    shuffle.
  source: Results, The multidirectional firing pattern is specific to multifold symmetric environments,
    paragraphs 2 and 3
  quote: They did not show bidirectional pattern either; only 3/32 cells had BD scores higher than the
    shuffle. ... They did not show a multidirectional pattern in 1-box trials; either only 1/8 had a BD
    score higher than shuffle, and 3/65 cells had TD scores higher than the shuffle in both trials.
  depends_on:
  - fig5b-bd-in-open-arena
  - fig5c-md-in-cylinder
  expected:
  - quantity: former BD cells with a BD score above shuffle, open arena
    value: 3
    tolerance: 0.3
    unit: cells of 32
  - quantity: former BD cells with a BD score above shuffle, cylinder
    value: 1
    tolerance: 0.1
    unit: cells of 8
  - quantity: former TD cells with a TD score above shuffle, cylinder
    value: 3
    tolerance: 0.3
    unit: cells of 65
  criterion: BD or TD score (M2) above the 95th percentile of the cell's shuffle (M4) in the 1-box baselines.
    For the cylinder the paper requires both trials. For the open arena it does not say; the readings are
    (a) both trials and (b) either trial. A claim of absence with no test in the paper. Reproduced when
    the three counts match, partially reproduced when a count differs but in each group fewer cells are
    multidirectional than are unidirectional in both baselines, not reproduced otherwise.
- id: fig5d-cue-rotation
  statement: In the cylinder the tuning of some former MD cells follows rotation of the cue card, though not
    consistently.
  source: Results, The multidirectional firing pattern is specific to multifold symmetric environments,
    paragraph 3; Figure 5D
  quote: Confirming the sensitivity to local visual cues, some cells responded to cue rotation (Fig. 5D),
    although this was inconsistent
  depends_on:
  - fig5c-md-in-cylinder
  criterion: Former MD cells of the sessions with extra rotated-cylinder trials (43 4-box and 8 2-box
    sessions) whose Rayleigh vector length exceeds the 95% shuffle in three consecutive 1-box trials
    (Methods, Directional specificity). The paper gives no count and no rule for "responded", so this is
    open. The readings are (a) the cross-correlogram between the baseline and the rotated trial (M7) peaks
    nearer to the card's rotation than to 0 degrees and (b) the same for the change in preferred
    direction (M1). Reproduced when at least two cells, the number Figure 5D shows, follow the card under
    one reading and at least one does not; partially reproduced when all or one do; not reproduced when
    none does.
- id: fig6a-preferred-directions-uniform
  statement: The preferred firing directions of TD, BD and HD cells are uniformly distributed around the
    circle.
  source: Results, Multidirectional firing does not arise from egocentric boundary relationships,
    paragraph 2; Figure 6A
  quote: we found the directional firing distributions to be uniform around the circle (Fig. 6A; Rayleigh
    test, TD, z = 0.76, p = 0.47; BD, z = 0.63, p = 0.53; HD, z = 0.04, p = 0.96)
  statistics:
  - about: TD cells
    test: Rayleigh test
    statistic: z = 0.76
    p: 0.47
  - about: BD cells
    test: Rayleigh test
    statistic: z = 0.63
    p: 0.53
  - about: HD cells
    test: Rayleigh test
    statistic: z = 0.04
    p: 0.96
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  criterion: A claim of absence, judged on the paper's Rayleigh test (circ_rtest) at 0.05 on one preferred
    direction per cell, the angle of the largest peak for MD cells (Methods, HD polar plot). The trial is
    not named; the first box baseline, on which the paper bases its other single-trial analyses, is
    taken. Reproduced when none of the three groups has p < 0.05, not reproduced when any has.
- id: fig6b-dwell-times-uniform
  statement: The time rats spent facing each direction is uniform in the 4-box and the 2-box, as a whole and
    in the single compartments.
  source: Results, Multidirectional firing does not arise from egocentric boundary relationships,
    paragraph 2; Figure 6B
  quote: There were no inhomogeneities in direction for each of the environments as a whole or for the
    subcompartments
  statistics:
  - about: 4-box, whole apparatus
    test: Rayleigh test
    statistic: z = 0.02
    p: 0.981
  - about: 4-box, lemon 1
    test: Rayleigh test
    statistic: z = 0.001
    p: 0.996
  - about: 4-box, vanilla 1
    test: Rayleigh test
    statistic: z = 0.02
    p: 0.982
  - about: 4-box, lemon 2
    test: Rayleigh test
    statistic: z = 0.003
    p: 0.997
  - about: 4-box, vanilla 2
    test: Rayleigh test
    statistic: z = 0.02
    p: 0.977
  - about: 2-box, whole apparatus
    test: Rayleigh test
    statistic: z = 0.02
    p: 0.982
  - about: 2-box, lemon
    test: Rayleigh test
    statistic: z = 0.06
    p: 0.941
  - about: 2-box, vanilla
    test: Rayleigh test
    statistic: z = 0.001
    p: 0.999
  criterion: A claim of absence, judged on the paper's Rayleigh test at 0.05 on directional dwell times,
    averaged over the sessions in which directional cells were recorded (Figure 6B legend). The trial is
    not named; the first box baseline is taken. How a dwell-time curve enters the Rayleigh test decides
    the sample size and so the result, and it is open. The readings are (a) the 60 bins of the mean curve
    weighted by dwell time in seconds and (b) the same weighted by dwell time as a share of the total.
    Reproduced when none of the eight curves has p < 0.05. The mean resultant length, which does not
    depend on the reading, is reported for each.
- id: fig7-few-egocentric-cells
  statement: Almost no directional cells are egocentric boundary cells. Four pass the egocentric boundary
    (EB) criterion.
  source: Results, Multidirectional firing does not arise from egocentric boundary relationships,
    paragraph 3; Figure 7
  quote: The vast majority of directional cells did not display an evident EB firing field or pass the EB
    criterion (see Fig. 7A for an, example of one of the four cells that did)
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  expected:
    quantity: directional cells that pass the EB criterion
    value: 4
    tolerance: 0.4
    unit: cells
  criterion: All directional cells (HD, TD, BD), with the Methods' Egocentric spatial tuning analyses. Movement
    direction as reference, boundary angles in 3-degree steps, 20 distance bins up to half the most
    distant boundary, rate map smoothed with a 2D Gaussian of width 5, mean resultant length (MRL) and
    angle, preferred distance from a Weibull fit. A cell passes when its MRL exceeds the 99th percentile
    of its shuffle (shifts of at least 30 s), its preferred distance shifts by less than 50% and its angle
    by less than 45 degrees between the halves of the trial. Results say fields were computed in two
    baseline trials in the 1-box and the multicompartment box but not how these combine. The readings are
    a pass in both baseline trials (a) of either environment, (b) of the 1-box, which Figure 7A shows, or
    (c) of the multicompartment box. Reproduced when the count is 4 under one reading, partially
    reproduced when another count is found but stays below 5% of the 217 cells (the usual chance rate,
    a limit set by the reader), not reproduced otherwise.
- id: fig7-single-trial-eb-md-over-hd
  statement: In a single trial, more MD cells than HD cells pass the egocentric boundary criterion by
    chance, and TD and BD cells do not differ.
  source: Results, Multidirectional firing does not arise from egocentric boundary relationships, paragraph 3
  quote: significantly more by-chance EB firing in a single trial was seen in the MD cells than in the HD
    cells (chi-square test, TD vs HD, χ2 (1, N = 169) = 15.92, p < 0.001; BD vs HD, χ2 (1, N = 150) =
    17.62, p < 0.001; TD vs BD, χ2 (1, N = 115) = 0.16, p = 0.691)
  statistics:
  - about: TD against HD cells
    test: chi-square test
    statistic: chi2(1, N = 169) = 15.92
    p: 0.001
    p_relation: "<"
    n: 67 TD and 102 HD cells
  - about: BD against HD cells
    test: chi-square test
    statistic: chi2(1, N = 150) = 17.62
    p: 0.001
    p_relation: "<"
    n: 48 BD and 102 HD cells
  - about: TD against BD cells
    test: chi-square test
    statistic: chi2(1, N = 115) = 0.16
    p: 0.691
    n: 67 TD and 48 BD cells
  depends_on:
  - fig7-few-egocentric-cells
  criterion: Cells that pass the EB criterion of fig7-few-egocentric-cells in a single trial, compared by
    chi-square tests at 0.05. Which trial or trials count is open. The readings are a pass (a) in any one
    of the baseline trials of the 1-box and the multicompartment box, (b) in any one multicompartment
    baseline and (c) in any one 1-box baseline. Reproduced when, under one reading, TD and BD each exceed
    HD with p < 0.05 and TD against BD has p > 0.05; partially reproduced when only one of TD and BD
    exceeds HD; not reproduced otherwise.
- id: fig8b-md-in-dysgranular
  statement: A larger share of MD cells (76%) than of HD cells (9%) is found in dysgranular RSC.
  source: Results, Comparisons of MD cells with HD cells, paragraph 1; Figure 8B; Table 2
  quote: a significantly higher proportion of MD cells (76%) than HD cells (9%) was found in the
    dysgranular RSC (Table 2; Fig. 8; chi-square test, χ2 (2, N = 217) = 101.89, p < 0.001)
  statistics:
  - test: chi-square test
    statistic: chi2(2, N = 217) = 101.89
    p: 0.001
    p_relation: "<"
    n: 115 MD and 102 HD cells
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  expected:
  - quantity: MD cells in dysgranular RSC
    value: 76
    tolerance: 7.6
    unit: "%"
  - quantity: HD cells in dysgranular RSC
    value: 9
    tolerance: 0.9
    unit: "%"
  criterion: Each directional cell's subregion, assigned from the histology and the tetrode depth (Methods,
    Histology). Table 2 gives the site per rat only, and most rats have both subregions, so the assignment
    per cell must come from the data. Chi-square test at 0.05. Its 2 degrees of freedom point to three cell
    groups (TD, BD, HD) by two subregions. Reproduced when the test has p < 0.05 and both shares are
    within tolerance, partially reproduced when the test holds with a higher share for MD but a share is
    outside tolerance.
- id: fig9-waveforms-md-larger-broader
  statement: MD cells have taller and broader waveforms than HD cells (peak amplitude 68.5 and 74.7 against
    60.4 µV, peak-trough latency 402 and 406 against 163 µs, for TD and BD against HD).
  source: Results, Comparisons of MD cells with HD cells, paragraph 2; Figure 9A and 9B; Table 3
  quote: the waveforms of MD cells in general were taller and broader (Fig. 9A, B) with higher peak
    amplitudes (ANOVA, F(2,101.87) = 7.84, p = 0.001), longer peak-trough latencies (F(2,100.98) =
    159.73, p < 0.001)
  statistics:
  - about: peak amplitude, three groups
    test: Welch's ANOVA
    statistic: F(2,101.87) = 7.84
    p: 0.001
  - about: peak amplitude, TD against HD
    test: Games-Howell post hoc
    statistic: d = 0.46
    p: 0.015
  - about: peak amplitude, BD against HD
    test: Games-Howell post hoc
    statistic: d = 0.69
    p: 0.004
  - about: peak-trough latency, three groups
    test: Welch's ANOVA
    statistic: F(2,100.98) = 159.73
    p: 0.001
    p_relation: "<"
  - about: peak-trough latency, TD against HD
    test: Games-Howell post hoc
    statistic: d = 2.54
    p: 0.001
    p_relation: "<"
  - about: peak-trough latency, BD against HD
    test: Games-Howell post hoc
    statistic: d = 2.54
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  expected:
  - quantity: peak amplitude, TD
    value: 68.51
    tolerance: 2.35
    unit: µV
  - quantity: peak amplitude, BD
    value: 74.69
    tolerance: 3.94
    unit: µV
  - quantity: peak amplitude, HD
    value: 60.40
    tolerance: 1.64
    unit: µV
  - quantity: peak-trough latency, TD
    value: 402.39
    tolerance: 13.72
    unit: µs
  - quantity: peak-trough latency, BD
    value: 405.83
    tolerance: 17.51
    unit: µs
  - quantity: peak-trough latency, HD
    value: 162.75
    tolerance: 7.99
    unit: µs
  criterion: Waveform amplitude and width (peak-to-trough latency) per cell from the first box baseline
    (Methods, Basic electrophysiological features). Tolerances are the paper's standard errors (Table 3).
    The tetrode channel is not named; the channel with the largest mean waveform is a standard choice.
    Welch's ANOVA and Games-Howell tests over 67 TD, 48 BD and 102 HD cells. Reproduced when both ANOVAs
    and the four tests against HD have p < 0.05 with higher values in TD and BD, and the six means are
    within tolerance; partially reproduced when the tests hold but a mean is outside tolerance, or when
    only one of the two measures holds.
- id: fig9b-gmm-clusters
  statement: A two-component Gaussian mixture on the waveform features separates the classes. Of 102 HD
    cells 77 (75.5%) fall in the short-latency cluster 1, against 6 of 115 MD cells (94.8% of MD cells are
    in cluster 2), and the clusters differ in latency and amplitude.
  source: Results, Comparisons of MD cells with HD cells, paragraph 2; Figure 9B
  quote: The two fitted clusters were significantly different in their peak-trough latency (t(215) =
    20.66, p < 0.001) and peak amplitude (t(215) = 3.98, p < 0.001). Of the 102 HD cells, 77 were in the
    low-latency cluster 1, whereas of the 115 MD cells, only 6 were in cluster 1
  statistics:
  - about: peak-trough latency, cluster 1 against cluster 2
    test: t-test
    statistic: t(215) = 20.66
    p: 0.001
    p_relation: "<"
    n: 83 and 134 cells
  - about: peak amplitude, cluster 1 against cluster 2
    test: t-test
    statistic: t(215) = 3.98
    p: 0.001
    p_relation: "<"
    n: 83 and 134 cells
  # The paper prints this p as "p < 0.00,001", which the quote checker cannot match.
  - about: cluster membership, HD against MD cells
    test: chi-square test
    statistic: chi2(1, N = 217) = 113.0185
    p: 0.00001
    p_relation: "<"
  depends_on:
  - fig9-waveforms-md-larger-broader
  expected:
  - quantity: HD cells in cluster 1
    value: 75.5
    tolerance: 7.55
    unit: "%"
  - quantity: MD cells in cluster 2
    value: 94.8
    tolerance: 9.48
    unit: "%"
  criterion: Two-component Gaussian mixture on peak-trough latency and peak amplitude of all 217 directional
    cells, each cell assigned to the component with the higher posterior (Methods, Waveform; MATLAB
    fitgmdist). The covariance type and the starts are not given. A full covariance, the function's
    default, and the best of several random starts are standard choices. Cluster 1 is the one with the
    shorter latency. The printed chi-square is the one without continuity correction. Reproduced when both
    shares are within tolerance and the chi-square and both t-tests have p < 0.05, partially reproduced
    when the chi-square test holds with most HD cells in cluster 1 and most MD cells in cluster 2.
- id: fig10a-isi-latency
  statement: HD cells fire at shorter intervals than MD cells, their latency to the interspike interval
    half-peak being about half (42 ms against 88 ms for TD and 90 ms for BD).
  source: Results, Comparisons of MD cells with HD cells, paragraphs 2 and 3; Figure 10A, left; Table 3
  quote: HD cells had a higher firing rate, evidenced in interpsike intervals of around half those of the
    TD and BD cells
  statistics:
  - about: three groups
    test: Welch's ANOVA
    statistic: F(2,94.87) = 33.64
    p: 0.001
    p_relation: "<"
  - about: TD against HD
    test: Games-Howell post hoc
    statistic: d = 1.05
    p: 0.001
    p_relation: "<"
  - about: BD against HD
    test: Games-Howell post hoc
    statistic: d = 1.34
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  expected:
  - quantity: latency to interspike interval half peak, TD
    value: 88.17
    tolerance: 7.28
    unit: ms
  - quantity: latency to interspike interval half peak, BD
    value: 89.67
    tolerance: 6.62
    unit: ms
  - quantity: latency to interspike interval half peak, HD
    value: 42.12
    tolerance: 2.91
    unit: ms
  criterion: First box baseline. Interspike intervals within a 50 ms window, density by an Epanechnikov kernel of
    bandwidth 6, measure at half of the maximum (Methods, Interspike interval). Open is the measure itself.
    Methods describe (a) the latency between the points where the density crosses half of its maximum, and
    Table 3 names (b) the latency to the half peak. The TD and BD means exceed the 50 ms window, so the
    printed unit or window cannot both be right. Tolerances are the paper's standard errors. Reproduced
    when, under one reading, the ANOVA and both tests against HD have p < 0.05 with HD lowest and the
    three means are within tolerance; partially reproduced when the tests hold but the means do not match;
    not reproduced otherwise. The ratio of HD to TD and BD means is reported.
- id: fig10a-burst-index
  statement: HD cells are burstier than MD cells (burst index 0.23 against 0.10 for both TD and BD).
  source: Results, Comparisons of MD cells with HD cells, paragraph 3; Figure 10A, right; Table 3
  quote: were also significantly burstier than MD cells (Fig. 10A; Table 3)
  statistics:
  - about: three groups
    test: Welch's ANOVA
    statistic: F(2,140.61) = 24.81
    p: 0.001
    p_relation: "<"
  - about: TD against HD
    test: Games-Howell post hoc
    statistic: d = -0.9
    p: 0.001
    p_relation: "<"
  - about: BD against HD
    test: Games-Howell post hoc
    statistic: d = -0.87
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  expected:
  - quantity: burst index, TD
    value: 0.10
    tolerance: 0.01
  - quantity: burst index, BD
    value: 0.10
    tolerance: 0.01
  - quantity: burst index, HD
    value: 0.23
    tolerance: 0.02
  criterion: Share of all spikes that fall within 6 ms in the interspike interval histogram, first box baseline
    (Methods, Burst index). Whether this counts (a) intervals of 6 ms or less over all intervals or (b)
    spikes with such an interval on either side over all spikes is open. Tolerances are the paper's
    standard errors. Reproduced when, under one reading, the ANOVA and both tests against HD have
    p < 0.05 with HD highest and the means are within tolerance; partially reproduced when the tests hold
    but a mean does not match; not reproduced otherwise.
- id: fig10b-theta-no-difference
  statement: The strength of theta phase modulation does not differ between TD, BD and HD cells.
  source: Results, Comparisons of MD cells with HD cells, paragraph 3; Figure 10B; Table 3
  quote: There was a degree of modulation of some cells by theta phase (Fig. 10B), but this did not differ
    between cell types (Table 3).
  statistics:
  - about: three groups
    test: Welch's ANOVA
    statistic: F(2,108.37) = 2.98
    p: 0.055
  - about: TD against BD
    test: Games-Howell post hoc
    statistic: d = -0.22
    p: 0.523
  - about: TD against HD
    test: Games-Howell post hoc
    statistic: d = 0.25
    p: 0.252
  - about: BD against HD
    test: Games-Howell post hoc
    statistic: d = 0.44
    p: 0.07
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  criterion: A claim of absence, judged on the paper's test, Welch's ANOVA at 0.05 over the three groups.
    Modulation strength is the mean resultant length of the theta phases of a cell's spikes in the first
    box baseline, with the LFP filtered at 6 to 12 Hz (fourth-order Butterworth, filtfilt), Hilbert phase
    and linear interpolation at spike times (Methods, LFP phase and spiking activity). Reproduced when
    p > 0.05, not reproduced when p < 0.05. The group means are reported against 0.07, 0.08 and 0.05 (TD,
    BD, HD).
- id: fig10c-tuning-width
  statement: In single compartments HD cells have narrower tuning curves (109 degrees) than MD cells that
    are unidirectional there (134 degrees for TD and 139 degrees for BD).
  source: Results, Comparisons of MD cells with HD cells, paragraph 4; Figure 10C; Table 3
  quote: comparing TD and BD cells with HD cells recorded in single compartments. HD cells had narrower
    tuning curves (Fig. 10C).
  statistics:
  - about: three groups
    test: Welch's ANOVA
    statistic: F(2,14.55) = 11.33
    p: 0.001
    p_relation: "<"
  - about: TD against HD
    test: Games-Howell post hoc
    statistic: d = 1.08
    p: 0.004
  - about: BD against HD
    test: Games-Howell post hoc
    statistic: d = 1.30
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2a-bc-td-share
  - fig4b-bc-bd-share
  - fig1-hd-cells-4box
  - fig4-hd-cells-2box
  expected:
  - quantity: tuning curve width, TD
    value: 133.97
    tolerance: 5.42
    unit: degrees
  - quantity: tuning curve width, BD
    value: 138.66
    tolerance: 4.73
    unit: degrees
  - quantity: tuning curve width, HD
    value: 109.38
    tolerance: 2.29
    unit: degrees
  criterion: The legend says "a subset of multidirectional and HD cell in single-compartment trials". The
    subset is taken as the BC-TD and BC-BD cells, those that "had become unidirectional in the single
    compartments", with all HD cells; the effect sizes and degrees of freedom of Table 3 agree with 9, 9
    and 102 cells. The paper does not define tuning width. The one width rule it gives, for the interspike
    interval histogram, is the distance between crossings of half of the maximum. The readings are the
    width of the smoothed curve (M1) at half height measured (a) from zero and (b) from the curve's
    minimum. Also open is the trial, as (c) the compartments of the first box baseline, as in M6, or (d)
    the door-closed trials, and how a cell's compartments combine, for which the mean is taken as an
    assumption. Tolerances are the paper's standard errors. Reproduced when, under one reading, the ANOVA
    and both tests against HD have p < 0.05 with HD narrowest and the means are within tolerance;
    partially reproduced when the tests hold but a mean does not match; not reproduced otherwise.
- id: cluster-quality-no-difference
  statement: Isolation distance, L ratio and refractory period contamination do not differ between the
    directional cells and the recorded population as a whole, so cluster quality does not explain the
    findings.
  source: Materials and Methods, Electrophysiological data analyses, Cell identification
  quote: None of these measures differed between directional cells and the recording population as a whole.
  depends_on:
  - fig1-td-cells-4box
  - fig1-hd-cells-4box
  - fig4-bd-cells-2box
  - fig4-hd-cells-2box
  criterion: A claim of absence for which the paper names the three measures but no test and no values.
    Isolation distance and L ratio use the Mahalanobis distance (Schmitzer-Torbert et al., 2005), and
    contamination is the share of a trial's spikes inside the 2 ms refractory period. The spike features
    behind the Mahalanobis distance are not named. The test is open. The Statistical analysis section
    allows (a) a parametric test (t-test or ANOVA) and (b) a nonparametric one, two-tailed at 0.05. The
    groups are directional cells against all recorded cells, or unidirectional against multidirectional
    cells, as the section also puts it. Reproduced when no measure differs under any reading, not
    reproduced when one differs under all; otherwise the test is not specified enough to decide.
E
python tools/claims_check.py claims/zhang-2022.yaml paper/*.txt; grep -n -i "rather\|—" claims/zhang-2022.yaml; awk 'length>112' claims/zhang-2022.yaml; grep -c "statistics:" claims/zhang-2022.yaml; grep -c "criterion:" claims/zhang-2022.yaml; grep -c " expected:" claims/zhang-2022.yaml; git status --short; head -c 0 /dev/null; grep -n -i "grieves\|author" paper/*.txt | cut -c1-200 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/zhang-2022.yaml';s=open(p).read()
s=s.replace('# Claims for Zhang, Grieves & Jeffery (2022), J. Neurosci., "Environment','# Claims for Zhang et al. (2022), J. Neurosci., "Environment')
s=s.replace("bins at 42 and 48, (b) the bin at 42 or at 48 alone.","bins on either side (42 and 48, 132 and 138), (b) one of the two alone.")
s=s.replace("""# Not made into claims:""","""# The quote checker reports one value it cannot find, the p of fig9b-gmm-clusters. The paper prints it
# as "p < 0.00,001"; it was confirmed by reading.
#
# Not made into claims:""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/zhang-2022.yaml paper/*.txt; head -16 claims/zhang-2022.yaml; git status --short claims; python3 -c "
import yaml
d=yaml.safe_load(open('claims/zhang-2022.yaml'))['claims'];ids={c['id'] for c in d}
print(len(ids),[k for c in d for k in c.get('depends_on',[]) if k not in ids],[sum(f in c for c in d) for f in('quote','statistics','expected','criterion')])
print([c['id'] for c in d if 'criterion' not in c])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/zhang-2022.yaml` with 41 claims. All 41 quotes match the paper word for word, and the file passes the schema. The checker still exits non-zero on one item: it can't find the p-value in `fig9b-gmm-clusters`. The paper misprints it as "p < 0.00,001"; I confirmed it by reading and recorded it as 0.00001.

## Text read
- **Paper:** the version of record (PMC9761682), including Methods, Tables 1 to 3 and all figure legends. It cites no supplement.
- **Figures:** no PDF was supplied, so I did not see them.
- **Code:** none read. The paper links no repository, but the Figshare item is titled "Data + code", so the code is probably inside its zip. The author should read it first, as it may settle the open details below.

## Counts
Of the 41 claims, 41 have quotes, 23 have statistics (76 p-values), 28 have expected values and 39 have criteria. The two without a criterion are the unclassified shares, which their expected values settle.

## Details the paper leaves open
| Detail | Readings named |
|---|---|
| Trough bins of the tetradirectional (TD) score (45° is not a multiple of 6°) | mean of the bins on either side; one of them alone |
| Cells that meet both the head direction (HD) and a multidirectional definition | counted as HD; counted as multidirectional |
| Samples in the Kolmogorov-Smirnov tests | all cells and lags pooled; mean correlograms |
| Subgroup rules for TD cells in single compartments | between-compartment: all four or only the passing compartments; within-compartment: same or any three |
| Shuffle comparison for within-compartment TD scores | paired with each cell's shuffle mean; against zero |
| Dark trials | Rayleigh length quadrupled or plain; ANOVA repeated-measures or independent |
| 1-box results | medians over all cells or passing cells; arena bidirectional score in both trials or either |
| Rotation angles (174° and 188°) | mean of per-cell angles or peak of the mean curve; preferred-direction change or correlogram peak |
| Dwell-time Rayleigh test | weights in seconds; weights as shares |
| Egocentric boundary pass | which baseline trials and environments count |
| Interspike interval latency | width at half maximum; latency to half peak |
| Burst index | share of intervals; share of spikes |
| Tuning width | half height from zero or from the minimum; baseline or door-closed trials |
| Cluster quality test | parametric; nonparametric |

Smaller open points, such as which trial a mean firing rate uses, are in the criteria.

**Limits I set:** the paper gives none for two claims, so I chose them and marked them as mine. They are 45° for `no-hierarchy-of-compartments` and 5% for a partial result in `fig7-few-egocentric-cells`. For `fig5d-cue-rotation` the paper gives no rule for "responded", so its readings and the two-cell minimum are also mine.

## Inconsistencies in the paper
These are listed in the file's opening comment:
- The shuffle counts cover 478 and 660 cells, against 575 and 743 recorded.
- The "repeated-measures" F(2,78) has the degrees of freedom of independent groups.
- One t-test, t(28) = 1.70 with p = 0.05, is one-tailed.
- Most interspike interval latencies exceed the stated 50 ms window.
- The tuning width F of 11.33 does not follow from Table 3's means and errors, which give about 20.0. The effect sizes do fit groups of 9, 9 and 102 cells, and the criterion uses those.

## Missing from the paper
- A definition of tuning width.
- The dysgranular or granular assignment of each cell; Table 2 gives recording sites per rat only.
- Any test or values for cluster quality.
- Any count or rule for cue-rotation responses.

## End of run

17 turns, 5 minutes, $1.83 at API prices, result: success.
